"""Compiler for a small typed Python subset targeting Linux x86-64."""

from __future__ import annotations

import ast
import copy
from ast import (
    Add, And, Assign, BinOp, BoolOp, Call, Compare, Constant, Eq, Expr,
    FunctionDef, Gt, GtE, If, IfExp, Is, Load, Lt, LtE, Module, Name,
    Not, NotEq, Or, Return, Store, Sub, Subscript, Tuple, UnaryOp, USub,
    While, expr, stmt,
)

from graph import DirectedAdjList, UndirectedAdjList, analyze_dataflow, transpose
from ir import (
    Allocate, Begin, Collect, CProgramDefs, FunctionType, FunRef,
    GlobalValue, Goto, IntType, MAX_TUPLE_ELEMENTS, TailCall, TupleType, Type,
    VoidType, generate_name,
    reset_name_counter,
)
from type_checker import ControlTypeChecker, SourceTypeChecker
from x86 import (
    Argument, ByteReg, Callq, Deref, Global, Immediate, IndirectCallq,
    IndirectJump, Instr, Instruction, Jump, JumpIf, Location, Reg, TailJump,
    Variable, X86Program, X86ProgramDefs,
)

Binding = tuple[str, expr]
Temporaries = list[Binding]


def get_fresh_tmp() -> str:
    return generate_name("tmp")


def get_fresh_fun() -> str:
    return generate_name("fun")


def get_fresh_tup() -> str:
    return generate_name("tup")


CALLER_SAVED_REGISTERS = [
    Reg("rax"), Reg("rcx"), Reg("rdx"), Reg("rsi"), Reg("rdi"),
    Reg("r8"), Reg("r9"), Reg("r10"), Reg("r11"),
]
CALLEE_SAVED_REGISTERS = [
    Reg("rsp"), Reg("rbp"), Reg("rbx"), Reg("r12"), Reg("r13"),
    Reg("r14"), Reg("r15"),
]
ALLOCATABLE_REGISTERS = [
    Reg("rbx"), Reg("rcx"), Reg("rdx"), Reg("rsi"), Reg("r8"),
    Reg("r9"), Reg("r10"), Reg("r12"), Reg("r13"), Reg("r14"), Reg("rdi"),
]
ARGUMENT_REGISTERS = [
    Reg("rdi"), Reg("rsi"), Reg("rdx"), Reg("rcx"), Reg("r8"), Reg("r9"),
]

ROOT_STACK_BYTES = 8 * 1024 * 1024
INITIAL_HEAP_BYTES = 16 * 1024


def create_block(statements: list[stmt], blocks: dict[str, list[stmt]]) -> list[stmt]:
    if len(statements) == 1 and isinstance(statements[0], Goto):
        return statements
    if statements:
        block_label = generate_name("block")
        blocks[block_label] = statements
        return [Goto(block_label)]
    return []


def create_function_entry(
    statements: list[stmt], blocks: dict[str, list[stmt]], function_name: str
) -> list[stmt]:
    if statements:
        block_label = function_name + "start"
        blocks[block_label] = statements
        return [Goto(block_label)]
    return []


def locations_in(argument: Argument) -> set[Location]:
    if isinstance(argument, (Reg, Variable, ByteReg)):
        return {argument}
    return set()


class CompilerError(RuntimeError):
    """A compilation stage failed for the supplied source program."""


class Compiler:

    def __init__(self) -> None:
        self._reset_state()

    def _reset_state(self) -> None:
        self.main_started = False
        self.source_function_types = {}
        self.function_symbols = {}
        self.live_after_by_function = {}
        self.stack_bytes_by_function = {}
        self.root_stack_bytes_by_function = {}
        self.used_callee_registers_by_function = {}
        self.homes_by_function = {}
        self.live_variables_by_function = {}
        self.variable_types_by_function = {}

    @staticmethod
    def tmps_into_stmts(tmps: Temporaries) -> list[stmt]:
        return [Assign([Name(name)], value) for name, value in tmps]

    def shrink_exp(self, e: expr) -> expr:
        match e:
            case Call(_, _, keywords) if keywords:
                raise ValueError("keyword arguments are not supported")
            case Call(exp, exps, []):
                return Call(self.shrink_exp(exp), [self.shrink_exp(e) for e in exps])
            case BoolOp(And(), [left, right]):
                return IfExp(
                    self.shrink_exp(left),
                    self.shrink_exp(right),
                    Constant(False),
                )
            case BoolOp(Or(), [left, right]):
                return IfExp(
                    self.shrink_exp(left),
                    Constant(True),
                    self.shrink_exp(right),
                )
            case BoolOp(_, _):
                raise ValueError(
                    "and/or expressions must contain exactly two operands"
                )
            case Compare(_, operators, _) if len(operators) != 1:
                raise ValueError("chained comparisons are not supported")
            case _:
                return self._shrink_exp(e)

    def _runtime_type(self, ty: Type, *, allow_procedure: bool = False) -> Type:
        """Map source procedure results to the backend's integer zero value."""

        if isinstance(ty, VoidType):
            if allow_procedure:
                return IntType()
            raise ValueError("None is only valid as a function return type")
        if isinstance(ty, TupleType):
            return TupleType(
                [self._runtime_type(item) for item in ty.types]
            )
        if isinstance(ty, FunctionType):
            return FunctionType(
                [self._runtime_type(item) for item in ty.parameter_types],
                self._runtime_type(ty.return_type, allow_procedure=True),
            )
        return ty

    def shrink_stmt(
        self, s: stmt, inside_func: bool, procedure: bool = False
    ) -> stmt:
        match s:
            case FunctionDef(var, params, stmts, decorators, ret_type, _):
                if self.main_started:
                    raise ValueError('functions must be defined before top-level statements')
                if decorators:
                    raise ValueError("function decorators are not supported")
                if getattr(s, "type_params", []):
                    raise ValueError("generic function type parameters are not supported")
                is_procedure = (
                    isinstance(ret_type, Constant) and ret_type.value is None
                )
                annotation_checker = SourceTypeChecker()
                if isinstance(params, ast.arguments):
                    for parameter in params.args:
                        if parameter.annotation is not None:
                            parameter.annotation = self._runtime_type(
                                annotation_checker.parse_annotation(
                                    parameter.annotation
                                )
                            )
                if ret_type is not None:
                    ret_type = self._runtime_type(
                        annotation_checker.parse_annotation(ret_type),
                        allow_procedure=True,
                    )
                func_stmts = [
                    self.shrink_stmt(statement, True, is_procedure)
                    for statement in stmts
                ]
                if is_procedure:
                    func_stmts.append(Return(Constant(0)))
                return FunctionDef(var, params, func_stmts, None, ret_type, None)
            case Return(None) | Return(Constant(None)):
                if not inside_func:
                    raise ValueError("return outside a function")
                if inside_func and not procedure:
                    raise ValueError(
                        "bare return and return None require a -> None function"
                    )
                return Return(Constant(0))
            case Return(exp):
                if not inside_func:
                    raise ValueError("return outside a function")
                if procedure:
                    raise ValueError("a -> None function cannot return a value")
                return Return(self.shrink_exp(exp))
            case _:
                if not inside_func:
                    self.main_started = True
                return self._shrink_stmt(s, inside_func, procedure)

    def shrink(self, p: Module) -> Module:
        func_defs = []
        main_stmts = []
        for statement in p.body:
            shrunk_statement = self.shrink_stmt(statement, False)
            if self.main_started:
                main_stmts.append(shrunk_statement)
            else:
                func_defs.append(shrunk_statement)
        main_stmts.append(Return(Constant(0)))
        return Module(func_defs + [FunctionDef('main', [], main_stmts, None, IntType(), None)])

    def reveal_exp(self, e: expr) -> expr:
        match e:
            case Tuple(els, op):
                return Tuple([self.reveal_exp(e) for e in els], op)
            case Call(exp, exps):
                return Call(self.reveal_exp(exp), [self.reveal_exp(e) for e in exps])
            case BinOp(e1, op, e2):
                return BinOp(self.reveal_exp(e1), op, self.reveal_exp(e2))
            case BoolOp(op, [e1, e2]):
                return BoolOp(op, [self.reveal_exp(e1), self.reveal_exp(e2)])
            case UnaryOp(op, e):
                return UnaryOp(op, self.reveal_exp(e))
            case Compare(e1, [op], [e2]):
                return Compare(self.reveal_exp(e1), [op], [self.reveal_exp(e2)])
            case IfExp(test, body, orelse):
                return IfExp(self.reveal_exp(test), self.reveal_exp(body), self.reveal_exp(orelse))
            case Subscript(e1, e2, ctx):
                return Subscript(self.reveal_exp(e1), self.reveal_exp(e2), ctx)
            case _:
                return e

    def reveal_stmt(self, s: stmt) -> stmt:
        match s:
            case FunctionDef(var, params, stmts, _, ret_type, _):
                internal_name = self.function_symbols.get(var, (var, None))[0]
                parameter_names = {name for name, _ in params}
                referenced_names = {
                    node.id
                    for statement in stmts
                    for node in ast.walk(statement)
                    if isinstance(node, Name)
                }
                function_bindings = [
                    Assign(
                        [Name(source_name)],
                        FunRef(symbol, len(function_type.parameter_types)),
                    )
                    for source_name, (symbol, function_type) in self.function_symbols.items()
                    if source_name in referenced_names
                    and source_name not in parameter_names
                ]
                body = function_bindings + [self.reveal_stmt(s) for s in stmts]
                return FunctionDef(internal_name, params, body, None, ret_type, None)
            case Return(exp):
                return Return(self.reveal_exp(exp))
            case Expr(e):
                return Expr(self.reveal_exp(e))
            case Assign([Subscript(value, index, ctx)], rhs):
                return Assign(
                    [Subscript(self.reveal_exp(value), self.reveal_exp(index), ctx)],
                    self.reveal_exp(rhs),
                )
            case Assign([lhs], rhs):
                return Assign([lhs], self.reveal_exp(rhs))
            case If(e, thn, els):
                return If(self.reveal_exp(e), [self.reveal_stmt(s) for s in thn], [self.reveal_stmt(s) for s in els])
            case While(e, body, _):
                return While(self.reveal_exp(e), [self.reveal_stmt(s) for s in body], [])
            case While(e, body):
                return While(self.reveal_exp(e), [self.reveal_stmt(s) for s in body])
            case _:
                return s

    def reveal_functions(self, p: Module) -> Module:
        SourceTypeChecker().check(p)
        definitions = [
            statement for statement in p.body
            if isinstance(statement, FunctionDef) and statement.name != "main"
        ]
        self.source_function_types = {
            definition.name: p.var_types[definition.name]
            for definition in definitions
        }
        self.function_symbols = {
            definition.name: (
                f".L.compiler.function.{index}",
                self.source_function_types[definition.name],
            )
            for index, definition in enumerate(definitions)
        }
        return Module([self.reveal_stmt(s) for s in p.body])

    def limit_exp(self, e: expr, tuple_params, tuple_name) -> tuple[expr, Temporaries]:
        match e:
            case Name(var):
                if var in tuple_params:
                    return (Subscript(Name(tuple_name), Constant(tuple_params.index(var)), Load()), [])
                else:
                    return (e, [])
            case FunRef(func_name, arity):
                return (FunRef(func_name, min(arity, 6)), [])
            case Call(exp, exps):
                new_exp, callee_tmps = self.limit_exp(exp, tuple_params, tuple_name)
                new_exps = []
                for expression in exps:
                    new_argument, argument_tmps = self.limit_exp(
                        expression, tuple_params, tuple_name
                    )
                    if argument_tmps:
                        new_argument = Begin(
                            self.tmps_into_stmts(argument_tmps), new_argument
                        )
                    new_exps.append(new_argument)
                if callee_tmps:
                    new_exp = Begin(self.tmps_into_stmts(callee_tmps), new_exp)
                if len(new_exps) > 6:
                    if len(new_exps) - 5 > MAX_TUPLE_ELEMENTS:
                        raise ValueError(
                            f'functions may have at most {MAX_TUPLE_ELEMENTS + 5} arguments'
                        )
                    statements = []
                    callee_name = get_fresh_fun()
                    statements.append(Assign([Name(callee_name)], new_exp))
                    argument_names = []
                    for argument in new_exps:
                        argument_name = get_fresh_tmp()
                        statements.append(Assign([Name(argument_name)], argument))
                        argument_names.append(Name(argument_name))
                    tuple_name = get_fresh_tup()
                    statements.append(
                        Assign([Name(tuple_name)], Tuple(argument_names[5:], Load()))
                    )
                    limited_call = Call(
                        Name(callee_name),
                        argument_names[:5] + [Name(tuple_name)],
                    )
                    return (Begin(statements, limited_call), [])
                return (Call(new_exp, new_exps), [])
            case BinOp(e1, op, e2):
                new_e1, tmps1 = self.limit_exp(e1, tuple_params, tuple_name)
                new_e2, tmps2 = self.limit_exp(e2, tuple_params, tuple_name)
                return (BinOp(new_e1, op, new_e2), tmps1 + tmps2)
            case BoolOp(op, [e1, e2]):
                new_e1, tmps1 = self.limit_exp(e1, tuple_params, tuple_name)
                new_e2, tmps2 = self.limit_exp(e2, tuple_params, tuple_name)
                return (BoolOp(op, [new_e1, new_e2]), tmps1 + tmps2)
            case UnaryOp(op, e):
                new_e, tmps = self.limit_exp(e, tuple_params, tuple_name)
                return (UnaryOp(op, new_e), tmps)
            case Compare(e1, [op], [e2]):
                new_e1, tmps1 = self.limit_exp(e1, tuple_params, tuple_name)
                new_e2, tmps2 = self.limit_exp(e2, tuple_params, tuple_name)
                return (Compare(new_e1, [op], [new_e2]), tmps1 + tmps2)
            case IfExp(test, body, orelse):
                new_test, tmps1 = self.limit_exp(test, tuple_params, tuple_name)
                new_body, tmps2 = self.limit_exp(body, tuple_params, tuple_name)
                new_orelse, tmps3 = self.limit_exp(orelse, tuple_params, tuple_name)
                if tmps1:
                    new_test = Begin(self.tmps_into_stmts(tmps1), new_test)
                if tmps2:
                    new_body = Begin(self.tmps_into_stmts(tmps2), new_body)
                if tmps3:
                    new_orelse = Begin(self.tmps_into_stmts(tmps3), new_orelse)
                return (IfExp(new_test, new_body, new_orelse), [])
            case Subscript(e1, e2, ctx):
                new_e1, tmps1 = self.limit_exp(e1, tuple_params, tuple_name)
                new_e2, tmps2 = self.limit_exp(e2, tuple_params, tuple_name)
                return (Subscript(new_e1, new_e2, ctx), tmps1 + tmps2)
            case Begin(body, exp):
                new_exp, tmps = self.limit_exp(exp, tuple_params, tuple_name)
                new_body = []
                for statement in body:
                    new_body += self.limit_stmt(statement, tuple_params, tuple_name)
                return (Begin(new_body, new_exp), tmps)
            case _:
                return (e, [])

    def limit_stmt(self, s: stmt, tuple_params, tuple_name) -> list[stmt]:
        match s:
            case Return(exp):
                new_exp, tmps = self.limit_exp(exp, tuple_params, tuple_name)
                return self.tmps_into_stmts(tmps) + [Return(new_exp)]
            case Expr(exp):
                new_exp, tmps = self.limit_exp(exp, tuple_params, tuple_name)
                return self.tmps_into_stmts(tmps) + [Expr(new_exp)]
            case Assign([Subscript(value, index, ctx)], rhs):
                new_rhs, rhs_tmps = self.limit_exp(rhs, tuple_params, tuple_name)
                new_value, value_tmps = self.limit_exp(
                    value, tuple_params, tuple_name
                )
                new_index, index_tmps = self.limit_exp(
                    index, tuple_params, tuple_name
                )
                return self.tmps_into_stmts(
                    rhs_tmps + value_tmps + index_tmps
                ) + [
                    Assign(
                        [Subscript(new_value, new_index, ctx)],
                        new_rhs,
                    )
                ]
            case Assign([lhs], rhs):
                new_rhs, tmps = self.limit_exp(rhs, tuple_params, tuple_name)
                if isinstance(lhs, Name) and lhs.id in tuple_params:
                    lhs = Subscript(
                        Name(tuple_name),
                        Constant(tuple_params.index(lhs.id)),
                        Store(),
                    )
                return self.tmps_into_stmts(tmps) + [Assign([lhs], new_rhs)]
            case If(exp, thn, els):
                new_exp, tmps = self.limit_exp(exp, tuple_params, tuple_name)
                new_thn = []
                for s in thn:
                    new_thn += self.limit_stmt(s, tuple_params, tuple_name)
                new_els = []
                for s in els:
                    new_els += self.limit_stmt(s, tuple_params, tuple_name)
                return self.tmps_into_stmts(tmps) + [If(new_exp, new_thn, new_els)]
            case While(exp, body, els):
                new_exp, tmps = self.limit_exp(exp, tuple_params, tuple_name)
                new_body = []
                for s in body:
                    new_body += self.limit_stmt(s, tuple_params, tuple_name)
                new_els = []
                for s in els:
                    new_els += self.limit_stmt(s, tuple_params, tuple_name)
                if tmps:
                    new_exp = Begin(self.tmps_into_stmts(tmps), new_exp)
                return [While(new_exp, new_body, new_els)]
            case _:
                return [s]

    def limit_type(self, ty: Type) -> Type:
        if isinstance(ty, TupleType):
            return TupleType([self.limit_type(item) for item in ty.types])
        if isinstance(ty, FunctionType):
            parameters = [self.limit_type(item) for item in ty.parameter_types]
            result = self.limit_type(ty.return_type)
            if len(parameters) > 6:
                if len(parameters) - 5 > MAX_TUPLE_ELEMENTS:
                    raise ValueError(
                        f"Callable types may contain at most "
                        f"{MAX_TUPLE_ELEMENTS + 5} parameters"
                    )
                parameters = parameters[:5] + [TupleType(parameters[5:])]
            return FunctionType(parameters, result)
        return ty

    def limit_func_defs(self, s: stmt) -> stmt:
        match s:
            case FunctionDef(var, params, body, _, ret_type, _):
                params = [(name, self.limit_type(ty)) for name, ty in params]
                ret_type = self.limit_type(ret_type)
                if len(params) > 6:
                    if len(params) - 5 > MAX_TUPLE_ELEMENTS:
                        raise ValueError(
                            f'function {var!r} may have at most '
                            f'{MAX_TUPLE_ELEMENTS + 5} parameters'
                        )
                    last_param_name = get_fresh_tup()
                    tuple_params = params[5:]
                    last_param = (last_param_name, TupleType([par[1] for par in tuple_params]))
                    new_params = params[:5] + [last_param]
                    new_body = []
                    for s in body:
                        new_body += self.limit_stmt(s, [t[0] for t in tuple_params], last_param_name)
                else:
                    new_params = params
                    new_body = []
                    for s in body:
                        new_body += self.limit_stmt(s, [], '')
                return FunctionDef(var, new_params, new_body, None, ret_type, None)
            case _:
                return s

    def limit_functions(self, p: Module) -> Module:
        return Module([self.limit_func_defs(s) for s in p.body])

    def expose_exp(self, e: expr) -> expr:
        match e:
            case Call(exp, exps):
                return Call(self.expose_exp(exp), [self.expose_exp(e) for e in exps])
            case Subscript(e1, e2, op):
                return Subscript(self.expose_exp(e1), self.expose_exp(e2), op)
            case _:
                return self._expose_exp(e)

    def expose_stmt(self, s: stmt) -> stmt:
        match s:
            case FunctionDef(var, params, stmts, _, ret_type, _):
                return FunctionDef(var, params, [self.expose_stmt(s) for s in stmts], None, ret_type, None)
            case Return(exp):
                return Return(self.expose_exp(exp))
            case _:
                return self._expose_stmt(s)

    def expose_allocation(self, p: Module) -> Module:
        SourceTypeChecker().check(p)
        return Module([self.expose_stmt(s) for s in p.body])

    def rco_exp(self, e: expr, need_atomic: bool) -> tuple[expr, Temporaries]:
        match e:
            case FunRef(_, _):
                if need_atomic:
                    var_name = get_fresh_fun()
                    tmp = (var_name, e)
                    return (Name(var_name), [tmp])
                return (e, [])
            case Call(exp, exps):
                new_exp, tmps = self.rco_exp(exp, True)
                atmoic_exps = [self.rco_exp(e, True) for e in exps]
                new_exps = []
                for atm, tmp in atmoic_exps:
                    tmps += tmp
                    new_exps.append(atm)
                if need_atomic:
                    var_name = get_fresh_tmp()
                    tmp = (var_name, Call(new_exp, new_exps))
                    tmps.append(tmp)
                    return (Name(var_name), tmps)
                return (Call(new_exp, new_exps), tmps)
            case Tuple(_):
                return (e, [])
            case _:
                return self._rco_exp(e, need_atomic)

    def rco_stmt(self, s: stmt) -> list[stmt]:
        match s:
            case FunctionDef(var, params, stmts, None, ret_type, None):
                new_stmts = []
                for s in stmts:
                    new_stmts += self.rco_stmt(s)
                return [FunctionDef(var, params, new_stmts, None, ret_type, None)]
            case Return(exp):
                new_exp, tmps = self.rco_exp(exp, False)
                return self.tmps_into_stmts(tmps) + [Return(new_exp)]
            case Assign([Name() as var], Call(exp, exps)):
                new_call, tmps = self.rco_exp(Call(exp, exps), False)
                return self.tmps_into_stmts(tmps) + [Assign([var], new_call)]
            case _:
                return self._rco_stmt(s)

    def remove_complex_operands(self, p: Module) -> Module:
        match p:
            case Module(body):
                new_ast = []
                for statement in body:
                    new_ast += self.rco_stmt(statement)
                return Module(new_ast)

    def explicate_tail(self, e: expr, basic_blocks) -> list[stmt]:
        match e:
            case Call(Name(name), _) if name in {"input_int", "len"}:
                return [Return(e)]
            case Call(func, exps):
                return [TailCall(func, exps)]
            case IfExp(cond, body, orelse):
                new_body = self.explicate_tail(body, basic_blocks)
                new_orelse = self.explicate_tail(orelse, basic_blocks)
                return self.explicate_pred(cond, new_body, new_orelse, basic_blocks)
            case Begin(body, result):
                body_stmts = self.explicate_tail(result, basic_blocks)
                for s in reversed(body):
                    body_stmts = self.explicate_stmt(s, body_stmts, basic_blocks)
                return body_stmts
            case _:
                return [Return(e)]

    def explicate_effect(self, e, cont, basic_blocks) -> list[stmt]:
        match e:
            case _:
                return self._explicate_effect(e, cont, basic_blocks)

    def explicate_assign(self, rhs, lhs, cont, basic_blocks) -> list[stmt]:
        match rhs:
            case _:
                return self._explicate_assign(rhs, lhs, cont, basic_blocks)

    def explicate_pred(self, cnd, thn, els, basic_blocks) -> list[stmt]:
        match cnd:
            case Call(exp, exps):
                var_name = get_fresh_tmp()
                return self.tmps_into_stmts([(var_name, Call(exp, exps))]) + self.explicate_pred(Name(var_name), thn, els, basic_blocks)
            case _:
                return self._explicate_pred(cnd, thn, els, basic_blocks)

    def explicate_def(self, func_name, stmts, func_blocks) -> dict:
        new_stmts = []
        for statement in reversed(stmts):
            new_stmts = self.explicate_stmt(statement, new_stmts, func_blocks)
        create_function_entry(new_stmts, func_blocks, func_name)
        return func_blocks

    def explicate_stmt(self, s: stmt, cont, basic_blocks) -> list[stmt]:
        match s:
            case FunctionDef(var, params, stmts, None, ret_type, None):
                return [FunctionDef(var, params, self.explicate_def(var, stmts, {}), None, ret_type, None)] + cont
            case Return(exp):
                return self.explicate_tail(exp, basic_blocks)
            case _:
                return self._explicate_stmt(s, cont, basic_blocks)

    def explicate_control(self, p: Module):
        match p:
            case Module(body):
                new_body = []
                for s in reversed(body):
                    new_body = self.explicate_stmt(s, new_body, {})
                return CProgramDefs(new_body)

    def operand_to_cc(self, op) -> str:
        match op:
            case _:
                return self._comparison_condition_code(op)

    def select_call(self, call) -> list[Instruction]:
        new_instrs = []
        match call:
            case Call(Name('len'), [tup]):
                arg_tup = self.select_arg(tup)
                new_instrs.append(Instr('movq', [arg_tup, Reg('r11')]))
                new_instrs.append(Instr('movq', [Deref('r11', 0), Reg('rax')]))
                new_instrs.append(Instr('sarq', [Immediate(1), Reg('rax')]))
                new_instrs.append(Instr('andq', [Immediate(63), Reg('rax')]))
            case Call(Name(f_name), args):
                direct_call = False
                if f_name in ['print', 'input_int']:
                    direct_call = True
                for i in range(len(args)):
                    new_instrs.append(Instr('movq', [self.select_arg(args[i]), ARGUMENT_REGISTERS[i]]))
                if direct_call:
                    f_label = {'print': 'print_int', 'input_int': 'read_int'}[f_name]
                    new_instrs.append(Callq(f_label, len(args)))
                else:
                    new_instrs.append(IndirectCallq(Variable(f_name), len(args)))
            case TailCall(Name(f_name), args):
                for i in range(len(args)):
                    new_instrs.append(Instr('movq', [self.select_arg(args[i]), ARGUMENT_REGISTERS[i]]))
                new_instrs.append(TailJump(Variable(f_name), len(args)))
        return new_instrs

    def select_arg(self, e: expr) -> Argument:
        match e:
            case Reg(var):
                return Reg(var)
            case _:
                return self._select_atom(e)

    def select_assign(self, s: stmt) -> list[Instruction]:
        new_instrs = []
        match s:
            case Assign([assignee], Call(Name(f_name), args)):
                arg_assignee = self.select_arg(assignee)
                new_instrs = self.select_call(Call(Name(f_name), args))
                new_instrs.append(Instr('movq', [Reg('rax'), arg_assignee]))
            case Assign([assignee], FunRef(func_name, _)):
                arg_assignee = self.select_arg(assignee)
                return [Instr('leaq', [Global(func_name), arg_assignee])]
            case Assign([assignee], Compare(lhs, [op], [rhs])):
                arg_assignee = self.select_arg(assignee)
                arg_left = self.select_arg(lhs)
                arg_right = self.select_arg(rhs)
                cmpq = Instr('cmpq', [arg_right, arg_left])
                set_instr = Instr('set' + self.operand_to_cc(op), [ByteReg('al')])
                movzbq = Instr('movzbq', [ByteReg('al'), arg_assignee])
                return [cmpq, set_instr, movzbq]
            case Assign([assignee], UnaryOp(Not(), rhs)):
                arg_assignee = self.select_arg(assignee)
                argument = self.select_arg(rhs)
                if arg_assignee == argument:
                    return [Instr('xorq', [Immediate(1), arg_assignee])]
                return [Instr('movq', [argument, arg_assignee]), Instr('xorq', [Immediate(1), arg_assignee])]
            case Assign([assignee], BinOp(left, Add(), right)):
                arg_assignee = self.select_arg(assignee)
                left_arg = self.select_arg(left)
                right_arg = self.select_arg(right)
                if left_arg == arg_assignee:
                    new_instrs.append(Instr('addq', [right_arg, arg_assignee]))
                elif right_arg == arg_assignee:
                    new_instrs.append(Instr('addq', [left_arg, arg_assignee]))
                else:
                    new_instrs.append(Instr('movq', [left_arg, arg_assignee]))
                    new_instrs.append(Instr('addq', [right_arg, arg_assignee]))
            case Assign([assignee], BinOp(left, Sub(), right)):
                arg_assignee = self.select_arg(assignee)
                left_arg = self.select_arg(left)
                right_arg = self.select_arg(right)
                if left_arg == arg_assignee:
                    new_instrs.append(Instr('subq', [right_arg, arg_assignee]))
                elif right_arg == arg_assignee:
                    new_instrs.append(Instr('negq', [arg_assignee]))
                    new_instrs.append(Instr('addq', [left_arg, arg_assignee]))
                else:
                    new_instrs.append(Instr('movq', [left_arg, arg_assignee]))
                    new_instrs.append(Instr('subq', [right_arg, arg_assignee]))
            case Assign([assignee], UnaryOp(USub(), atm)):
                arg_assignee = self.select_arg(assignee)
                argument = self.select_arg(atm)
                if arg_assignee == argument:
                    new_instrs.append(Instr('negq', [arg_assignee]))
                else:
                    new_instrs.append(Instr('movq', [argument, arg_assignee]))
                    new_instrs.append(Instr('negq', [arg_assignee]))
            case Assign([assignee], Subscript(tup, Constant(n), _)):
                arg_assignee = self.select_arg(assignee)
                arg_tup = self.select_arg(tup)
                new_instrs.append(Instr('movq', [arg_tup, Reg('r11')]))
                new_instrs.append(Instr('movq', [Deref('r11', 8 * (n + 1)), arg_assignee]))
            case Assign([Subscript(tup, Constant(n), _)], rhs):
                arg_tup = self.select_arg(tup)
                arg_rhs = self.select_arg(rhs)
                new_instrs.append(Instr('movq', [arg_tup, Reg('r11')]))
                new_instrs.append(Instr('movq', [arg_rhs, Deref('r11', 8 * (n + 1))]))
            case Assign([assignee], Allocate(length, TupleType(types))):
                arg_assignee = self.select_arg(assignee)
                free_ptr = Global('free_ptr')
                pointer_mask = sum(
                    1 << index
                    for index, item_type in enumerate(types)
                    if isinstance(item_type, TupleType)
                )
                tag = 1 + (length << 1) + (pointer_mask << 7)
                new_instrs.append(Instr('movq', [free_ptr, Reg('r11')]))
                new_instrs.append(Instr('addq', [Immediate(8 * (length + 1)), free_ptr]))
                new_instrs.append(Instr('movq', [Immediate(tag), Deref('r11', 0)]))
                new_instrs.append(Instr('movq', [Reg('r11'), arg_assignee]))
            case Assign([assignee], atm):
                arg_assignee = self.select_arg(assignee)
                argument = self.select_arg(atm)
                new_instrs.append(Instr('movq', [argument, arg_assignee]))
        return new_instrs

    def select_stmt(self, s: stmt, func_name) -> list[Instruction]:
        match s:
            case Return(exp):
                assign_instrs = self.select_assign(Assign([Reg('rax')], exp))
                return assign_instrs + [Jump(f'{func_name}conclusion')]
            case TailCall(_, _):
                return self.select_call(s)
            case Expr(Call(name, args)):
                return self.select_call(Call(name, args))
            case _:
                return self._select_statement(s, func_name)

    def select_def(self, func_def):
        match func_def:
            case FunctionDef(var, params, stmts, None, ret_type, None):
                new_body = {}
                for block_id, statements in stmts.items():
                    new_body[block_id] = []
                    if block_id == var + 'start':
                        for i, param in enumerate(params):
                            new_body[block_id].append(Instr('movq', [ARGUMENT_REGISTERS[i], Variable(param[0])]))
                    for statement in statements:
                        new_body[block_id] += self.select_stmt(statement, var)
                ret = FunctionDef(var, [], new_body, None, ret_type, None)
                ret.var_types = func_def.var_types
                return ret
            case _:
                raise ValueError('invalid function during instruction selection: ' + repr(func_def))

    def select_instructions(self, p: Module) -> X86ProgramDefs:
        ControlTypeChecker().check(p)
        defs = []
        match p:
            case CProgramDefs(func_defs):
                for func_def in func_defs:
                    defs.append(self.select_def(func_def))
        return X86ProgramDefs(defs)

    def read_vars(self, i: Instruction) -> set[Location]:
        match i:
            case TailJump(func_name, arity) | IndirectCallq(func_name, arity):
                ret_value = set()
                for i in range(arity):
                    ret_value.add(ARGUMENT_REGISTERS[i])
                ret_value.add(func_name)
                return ret_value
            case Instr('leaq', [s, _]):
                return locations_in(s)
            case Instr('salq', [s, d]):
                return locations_in(s) | locations_in(d)
            case _:
                return self._read_variables(i)

    def write_vars(self, i: Instruction) -> set[Location]:
        match i:
            case Callq(_, _) | IndirectCallq(_, _):
                return set(CALLER_SAVED_REGISTERS)
            case Instr('leaq', [_, d]):
                return locations_in(d)
            case Instr('salq', [_, d]):
                return locations_in(d)
            case _:
                return self._written_variables(i)

    def control_flow_graph(self, basic_blocks: dict[str, list[Instruction]]) -> DirectedAdjList:
        cfg = DirectedAdjList()
        for block_id, block_items in basic_blocks.items():
            cfg.add_vertex(block_id)
            for i in block_items:
                match i:
                    case Jump(block_label) | JumpIf(_, block_label):
                        cfg.add_edge(block_id, block_label)
        return cfg

    def transfer(self, basic_blocks, block_id, l_after: set[Location], func_name):
        if 'conclusion' in block_id:
            l_before = {Reg('rax'), Reg('rsp')}
        else:
            l_before = set()
        for inst in reversed(basic_blocks[block_id]):
            self.live_after_by_function[func_name][inst] = l_after
            l_before = l_after - self.write_vars(inst) | self.read_vars(inst)
            l_after = l_before
        return l_before

    def uncover_live_blocks(self, basic_blocks, func_name) -> dict[Instruction, set[Location]]:
        cfg = self.control_flow_graph(basic_blocks)
        analyze_dataflow(transpose(cfg), lambda block_label, l_after: self.transfer(basic_blocks, block_label, l_after, func_name), set(), lambda a, b: a.union(b))
        return self.live_after_by_function[func_name]

    def build_interference(self, body: dict, live_blocks) -> UndirectedAdjList:
        graph = UndirectedAdjList()
        for _, vs in live_blocks.items():
            for v in vs:
                graph.add_vertex(v)
        for _, instrs in body.items():
            for inst in instrs:
                l_after = live_blocks[inst]
                match inst:
                    case Instr('movq', [s, d]) | Instr('movzbq', [s, d]):
                        for v in l_after:
                            if v != s and v != d and (not graph.has_edge(v, d)):
                                graph.add_edge(v, d)
                    case Callq(_, _) | IndirectCallq(_, _):
                        for v in l_after:
                            for v2 in CALLER_SAVED_REGISTERS:
                                if v != v2 and (not graph.has_edge(v, v2)):
                                    graph.add_edge(v, v2)
                    case _:
                        for v in l_after:
                            for d in self.write_vars(inst):
                                if v != d and (not graph.has_edge(v, d)):
                                    graph.add_edge(v, d)
        return graph

    def _select_spill_candidate(self, graph: UndirectedAdjList):
        max_spiller = None
        for v in graph.vertices():
            if max_spiller is None:
                max_spiller = v
                continue
            k_max = len(graph.adjacent(max_spiller))
            k_v = len(graph.adjacent(v))
            if k_v > k_max:
                max_spiller = v
        return max_spiller

    def _available_color(self, graph: UndirectedAdjList, v: Location, colors: list[Location], func_name):
        possible_colors = colors.copy()
        for adjacent in graph.adjacent(v):
            neighbor_color = self.homes_by_function[func_name].get(adjacent)
            if neighbor_color is not None and neighbor_color in possible_colors:
                possible_colors.remove(neighbor_color)
            elif type(adjacent) == Reg and adjacent in possible_colors:
                possible_colors.remove(adjacent)
        return possible_colors[0] if len(possible_colors) else None

    def _is_tuple_variable(self, vertex, func_name):
        if not isinstance(vertex, Variable):
            return False
        return isinstance(
            self.variable_types_by_function[func_name].get(vertex.name),
            TupleType,
        )

    def color_vertices(self, graph: UndirectedAdjList, stack: list[Location], colors: list[Location], func_name):
        while len(stack) > 0:
            v = stack.pop(0)
            if type(v) != Variable:
                continue
            if self._is_tuple_variable(v, func_name):
                if v not in self.homes_by_function[func_name]:
                    self.root_stack_bytes_by_function[func_name] += 8
                    self.homes_by_function[func_name][v] = Deref(
                        'r15', -self.root_stack_bytes_by_function[func_name]
                    )
                    continue
            self.live_variables_by_function[func_name].append(v)
            possible_color = self._available_color(graph, v, colors, func_name)
            if possible_color is None:
                continue
            if (
                possible_color in CALLEE_SAVED_REGISTERS
                and possible_color
                not in self.used_callee_registers_by_function[func_name]
            ):
                self.used_callee_registers_by_function[func_name].append(
                    possible_color
                )
            self.homes_by_function[func_name][v] = possible_color
        return self.homes_by_function[func_name]

    def _find_low_degree_vertex(self, graph: UndirectedAdjList, k):
        for v in graph.vertices():
            if len(graph.adjacent(v)) >= k:
                continue
            return v
        return None

    def color_graph(self, graph: UndirectedAdjList, colors: list[Location], func_name):
        k = len(colors)
        stack = []
        copy_graph = copy.deepcopy(graph)
        while len(graph.vertices()) > 0:
            v = self._find_low_degree_vertex(graph, k)
            if v is not None:
                stack.append(v)
                graph.remove_vertex(v)
                continue
            possibly_spilled = self._select_spill_candidate(graph)
            stack.append(possibly_spilled)
            graph.remove_vertex(possibly_spilled)
        return self.color_vertices(copy_graph, stack, colors, func_name)

    def assign_homes_arg(self, a: Argument, home: dict[Variable, Argument], func_name) -> Argument:
        match a:
            case Variable(_):
                if a not in home:
                    if a not in self.live_variables_by_function[func_name]:
                        return ALLOCATABLE_REGISTERS[0]
                    if not self._is_tuple_variable(a, func_name):
                        self.stack_bytes_by_function[func_name] += 8
                        callee_save_bytes = 8 * len(
                            self.used_callee_registers_by_function[func_name]
                        )
                        home[a] = Deref(
                            'rbp',
                            -(
                                callee_save_bytes
                                + self.stack_bytes_by_function[func_name]
                            ),
                        )
                return home[a]
            case _:
                return a

    def assign_homes_instr(self, i: Instruction, home: dict[Variable, Argument], func_name) -> Instruction:
        match i:
            case TailJump(tail_func, arity):
                return TailJump(self.assign_homes_arg(tail_func, home, func_name), arity)
            case IndirectCallq(indirect_func, arity):
                return IndirectCallq(self.assign_homes_arg(indirect_func, home, func_name), arity)
            case Instr(op, [arg1, arg2]):
                return Instr(op, [self.assign_homes_arg(arg1, home, func_name), self.assign_homes_arg(arg2, home, func_name)])
            case Instr(op, [arg1]):
                return Instr(op, [self.assign_homes_arg(arg1, home, func_name)])
            case _:
                return i

    def assign_homes_instrs(self, ss: list[Instruction], home: dict[Variable, Argument], func_name) -> list[Instruction]:
        new_instrs = []
        for intrs in ss:
            new_instrs.append(self.assign_homes_instr(intrs, home, func_name))
        return new_instrs

    def assign_homes_def(self, func_def):
        match func_def:
            case FunctionDef(func_name, params, body, None, ret_type, None):
                self.stack_bytes_by_function[func_name] = 0
                self.root_stack_bytes_by_function[func_name] = 0
                self.used_callee_registers_by_function[func_name] = []
                self.homes_by_function[func_name] = {}
                self.live_after_by_function[func_name] = {}
                self.live_variables_by_function[func_name] = []
                self.variable_types_by_function[func_name] = func_def.var_types
                body[func_name + 'conclusion'] = []
                live_blocks = self.uncover_live_blocks(body, func_name)
                rig = self.build_interference(body, live_blocks)
                home = self.color_graph(rig, ALLOCATABLE_REGISTERS, func_name)
                # main is entered from the C runtime, so it must preserve the
                # caller's r15 before repurposing that register as our root stack.
                if (
                    func_name == 'main'
                    and Reg('r15')
                    not in self.used_callee_registers_by_function[func_name]
                ):
                    self.used_callee_registers_by_function[func_name].append(
                        Reg('r15')
                    )
                new_body = {}
                for block_id, instrs in body.items():
                    new_body[block_id] = self.assign_homes_instrs(instrs, home, func_name)
                return FunctionDef(func_name, params, new_body, None, ret_type, None)
            case _:
                raise ValueError('invalid function during register allocation: ' + repr(func_def))

    def assign_homes(self, p: X86ProgramDefs) -> X86ProgramDefs:
        defs = []
        match p:
            case X86ProgramDefs(func_defs):
                for func_def in func_defs:
                    defs.append(self.assign_homes_def(func_def))
        return X86ProgramDefs(defs)

    def patch_instr(self, i: Instruction) -> list[Instruction]:
        match i:
            case Instr('leaq', [arg, Deref(ref, offset)]):
                leaq_instr = Instr('leaq', [arg, Reg('rax')])
                movq_instr = Instr('movq', [Reg('rax'), Deref(ref, offset)])
                return [leaq_instr, movq_instr]
            case TailJump(func_name, arity) if func_name != Reg('rax'):
                movq_instr = Instr('movq', [func_name, Reg('rax')])
                tailjmp = TailJump(Reg('rax'), arity)
                return [movq_instr, tailjmp]
            case _:
                return self._patch_basic_instruction(i)

    def patch_instrs(self, instrs: list[Instruction]) -> list[Instruction]:
        new_instrs = []
        for inst in instrs:
            new_instrs += self.patch_instr(inst)
        return new_instrs

    def patch_instructions_def(self, func_def):
        match func_def:
            case FunctionDef(func_name, params, body, None, ret_type, None):
                new_body = {}
                for block_id, instrs in body.items():
                    new_body[block_id] = self.patch_instrs(instrs)
                return FunctionDef(func_name, params, new_body, None, ret_type, None)
            case _:
                raise ValueError('invalid function during instruction patching: ' + repr(func_def))

    def patch_instructions(self, p: X86ProgramDefs) -> X86ProgramDefs:
        defs = []
        match p:
            case X86ProgramDefs(func_defs):
                for func_def in func_defs:
                    defs.append(self.patch_instructions_def(func_def))
        return X86ProgramDefs(defs)

    def translate_tailjmps(self, inst: Instruction, conclusion) -> list[Instruction]:
        match inst:
            case TailJump(func_name, _):
                return conclusion + [IndirectJump(func_name)]
            case _:
                return [inst]

    def prelude_and_conclusion_def(self, func_def):
        match func_def:
            case FunctionDef(func_name, params, body, None, ret_type, None):
                prelude = [Instr('pushq', [Reg('rbp')]), Instr('movq', [Reg('rsp'), Reg('rbp')])]
                for callee_saved_register in self.used_callee_registers_by_function[func_name]:
                    prelude.append(Instr('pushq', [callee_saved_register]))
                pushq_count = len(
                    self.used_callee_registers_by_function[func_name]
                )
                total_stack_size = (
                    pushq_count * 8 + self.stack_bytes_by_function[func_name]
                )
                tmp_stack_size = total_stack_size if total_stack_size % 16 == 0 else total_stack_size + 8
                tmp_stack_size -= pushq_count * 8
                if tmp_stack_size > 0:
                    prelude.append(Instr('subq', [Immediate(tmp_stack_size), Reg('rsp')]))
                if func_name == 'main':
                    prelude.append(Instr('movq', [Immediate(ROOT_STACK_BYTES), Reg('rdi')]))
                    prelude.append(Instr('movq', [Immediate(INITIAL_HEAP_BYTES), Reg('rsi')]))
                    prelude.append(Callq('initialize', 2))
                    prelude.append(Instr('movq', [Global('rootstack_begin'), Reg('r15')]))
                root_stack_bytes = self.root_stack_bytes_by_function[func_name]
                if root_stack_bytes > 0:
                    for i in range(0, root_stack_bytes, 8):
                        prelude.append(Instr('movq', [Immediate(0), Deref('r15', i)]))
                    prelude.append(
                        Instr('addq', [Immediate(root_stack_bytes), Reg('r15')])
                    )
                prelude.append(Jump(func_name + 'start'))
                conclusion = []
                if tmp_stack_size > 0:
                    conclusion.append(Instr('addq', [Immediate(tmp_stack_size), Reg('rsp')]))
                # Restore this frame's shadow-stack allocation while r15 still
                # contains the compiler root-stack pointer. In main, the later
                # pop restores the incoming C ABI value of r15.
                if root_stack_bytes > 0:
                    conclusion.append(
                        Instr(
                            'subq', [Immediate(root_stack_bytes), Reg('r15')]
                        )
                    )
                for callee_saved_register in reversed(
                    self.used_callee_registers_by_function[func_name]
                ):
                    conclusion.append(Instr('popq', [callee_saved_register]))
                conclusion.append(Instr('popq', [Reg('rbp')]))
                new_body = {}
                for block_id, instrs in body.items():
                    new_instrs = []
                    for inst in instrs:
                        new_instrs += self.translate_tailjmps(inst, conclusion)
                    new_body[block_id] = new_instrs
                conclusion.append(Instr('retq', []))
                new_blocks = new_body | {func_name: prelude, func_name + 'conclusion': conclusion}
                return new_blocks
            case _:
                raise ValueError(
                    'invalid function during prelude generation: ' + repr(func_def)
                )

    def prelude_and_conclusion(self, p: X86ProgramDefs) -> X86Program:
        program_blocks = {}
        match p:
            case X86ProgramDefs(func_defs):
                for func_def in func_defs:
                    program_blocks = program_blocks | self.prelude_and_conclusion_def(func_def)
        return X86Program(program_blocks)

    def compile(self, source: str, *, logging: bool = False) -> X86Program:
        """Compile source text into a printable GNU x86-64 program."""

        self._reset_state()
        reset_name_counter()
        try:
            current_program = ast.parse(source)
        except SyntaxError as error:
            location = f"line {error.lineno}, column {error.offset}"
            raise CompilerError(f"parsing failed at {location}: {error.msg}") from error

        compiler_passes = (
            ('shrink', self.shrink),
            ('reveal functions and type-check source', self.reveal_functions),
            ('limit function arguments', self.limit_functions),
            ('expose tuple allocation', self.expose_allocation),
            ('remove complex operands', self.remove_complex_operands),
            ('explicate control flow', self.explicate_control),
            ('select x86 instructions', self.select_instructions),
            ('allocate registers', self.assign_homes),
            ('patch x86 instructions', self.patch_instructions),
            ('add function preludes and conclusions', self.prelude_and_conclusion),
        )

        if logging:
            print('=== input source ===')
            print(source.rstrip())

        for pass_name, pass_function in compiler_passes:
            try:
                current_program = pass_function(current_program)
            except CompilerError:
                raise
            except Exception as error:
                raise CompilerError(f"{pass_name} failed: {error}") from error
            if logging:
                print(f"\n=== {pass_name} ===")
                if isinstance(current_program, ast.AST):
                    print(ast.dump(current_program, indent=2, include_attributes=False))
                else:
                    print(current_program)

        return current_program

    def _explicate_assign(self, rhs, lhs, cont, basic_blocks) -> list[stmt]:
        match rhs:
            case IfExp(test, body, orelse):
                cont_block = create_block(cont, basic_blocks)
                body_stmts = self.explicate_assign(body, lhs, cont_block, basic_blocks)
                orelse_stmts = self.explicate_assign(orelse, lhs, cont_block, basic_blocks)
                return self.explicate_pred(test, body_stmts, orelse_stmts, basic_blocks)
            case Begin(body, result):
                body_stmts = self.explicate_assign(result, lhs, cont, basic_blocks)
                for s in reversed(body):
                    body_stmts = self.explicate_stmt(s, body_stmts, basic_blocks)
                return body_stmts
            case _:
                return [Assign([lhs], rhs)] + cont

    def _explicate_effect(self, e, cont, basic_blocks) -> list[stmt]:
        match e:
            case IfExp(test, body, orelse):
                block_label = create_block(cont, basic_blocks)
                body_branch = self.explicate_effect(body, block_label, basic_blocks)
                orelse_branch = self.explicate_effect(orelse, block_label, basic_blocks)
                return self.explicate_pred(test, body_branch, orelse_branch, basic_blocks)
            case Call(_, _):
                return [Expr(e)] + cont
            case Begin(body, result):
                body_stmts = self.explicate_effect(result, cont, basic_blocks)
                for s in reversed(body):
                    body_stmts = self.explicate_stmt(s, body_stmts, basic_blocks)
                return body_stmts
            case _:
                return cont

    def _explicate_pred(self, cnd, thn, els, basic_blocks) -> list[stmt]:
        match cnd:
            case Compare(left, [op], [right]):
                goto_then = create_block(thn, basic_blocks)
                goto_else = create_block(els, basic_blocks)
                return [If(cnd, goto_then, goto_else)]
            case Constant(True):
                return thn
            case Constant(False):
                return els
            case UnaryOp(Not(), operand):
                return self.explicate_pred(operand, els, thn, basic_blocks)
            case IfExp(test, body, orelse):
                goto_then = create_block(thn, basic_blocks)
                goto_else = create_block(els, basic_blocks)
                body_branch = self.explicate_pred(body, goto_then, goto_else, basic_blocks)
                orelse_branch = self.explicate_pred(orelse, goto_then, goto_else, basic_blocks)
                return self.explicate_pred(test, body_branch, orelse_branch, basic_blocks)
            case Begin(body, result):
                body_stmts = self.explicate_pred(result, thn, els, basic_blocks)
                for s in reversed(body):
                    body_stmts = self.explicate_stmt(s, body_stmts, basic_blocks)
                return body_stmts
            case _:
                return [If(Compare(cnd, [Eq()], [Constant(False)]), create_block(els, basic_blocks), create_block(thn, basic_blocks))]

    def _explicate_stmt(self, s: stmt, cont, basic_blocks) -> list[stmt]:
        match s:
            case Assign([lhs], rhs):
                return self.explicate_assign(rhs, lhs, cont, basic_blocks)
            case Expr(e):
                return self.explicate_effect(e, cont, basic_blocks)
            case If(test, body, orelse):
                goto_label = create_block(cont, basic_blocks)
                body_branch = goto_label
                for s in reversed(body):
                    body_branch = self.explicate_stmt(s, body_branch, basic_blocks)
                orelse_branch = goto_label
                for s in reversed(orelse):
                    orelse_branch = self.explicate_stmt(s, orelse_branch, basic_blocks)
                return self.explicate_pred(test, body_branch, orelse_branch, basic_blocks)
            case While(test, body, []):
                goto_cont = create_block(cont, basic_blocks)
                label = generate_name('while')
                goto_loop = [Goto(label)]
                explicate_body = goto_loop
                for s in reversed(body):
                    explicate_body = self.explicate_stmt(s, explicate_body, basic_blocks)
                basic_blocks[label] = self.explicate_pred(test, explicate_body, goto_cont, basic_blocks)
                return goto_loop
            case Collect(n):
                return [Collect(n)] + cont
            case _:
                raise ValueError('unsupported statement during control lowering: ' + repr(s))

    def _expose_exp(self, e: expr) -> expr:
        match e:
            case Begin(body, result):
                return Begin(
                    [self.expose_stmt(statement) for statement in body],
                    self.expose_exp(result),
                )
            case Tuple(els, _):
                nels = [self.expose_exp(e) for e in els]
                init_list = []
                alloc_list = []
                length_els = len(els)
                n = 8 + length_els * 8
                alloc_var = Name(generate_name('alloc'))
                alloc_list.append(Assign([alloc_var], Allocate(length_els, e.has_type)))
                for index, el in enumerate(nels):
                    new_init = Name(generate_name('init'))
                    init_list.append(Assign([new_init], el))
                    alloc_list.append(Assign([Subscript(alloc_var, Constant(index), Store())], new_init))
                stmts = init_list + [If(Compare(BinOp(GlobalValue('free_ptr'), Add(), Constant(n)), [Lt()], [GlobalValue('fromspace_end')]), [Expr(Constant(0))], [Collect(n)])] + alloc_list
                return Begin(stmts, alloc_var)
            case BinOp(e1, op, e2):
                return BinOp(self.expose_exp(e1), op, self.expose_exp(e2))
            case BoolOp(op, [e1, e2]):
                return BoolOp(op, [self.expose_exp(e1), self.expose_exp(e2)])
            case UnaryOp(op, e):
                return UnaryOp(op, self.expose_exp(e))
            case Compare(e1, [op], [e2]):
                return Compare(self.expose_exp(e1), [op], [self.expose_exp(e2)])
            case IfExp(test, body, orelse):
                return IfExp(self.expose_exp(test), self.expose_exp(body), self.expose_exp(orelse))
            case _:
                return e

    def _expose_stmt(self, s: stmt) -> stmt:
        match s:
            case While(e, body, _):
                return While(self.expose_exp(e), [self.expose_stmt(s) for s in body], [])
            case Expr(Call(Name('print'), [e])):
                return Expr(Call(Name('print'), [self.expose_exp(e)]))
            case Expr(e):
                return Expr(self.expose_exp(e))
            case Assign([Subscript(value, index, ctx)], rhs):
                return Assign(
                    [Subscript(self.expose_exp(value), self.expose_exp(index), ctx)],
                    self.expose_exp(rhs),
                )
            case Assign([lhs], rhs):
                return Assign([lhs], self.expose_exp(rhs))
            case If(e, thn, els):
                return If(self.expose_exp(e), [self.expose_stmt(s) for s in thn], [self.expose_stmt(s) for s in els])
            case _:
                return s

    def _comparison_condition_code(self, op) -> str:
        match op:
            case Eq() | Is():
                return 'e'
            case NotEq():
                return 'ne'
            case Lt():
                return 'l'
            case LtE():
                return 'le'
            case Gt():
                return 'g'
            case GtE():
                return 'ge'
            case _:
                raise ValueError('unsupported comparison operator: ' + str(op))

    @staticmethod
    def _fits_signed_32(value: object) -> bool:
        return isinstance(value, int) and -(1 << 31) <= value < (1 << 31)

    @staticmethod
    def _is_memory_argument(argument: Argument) -> bool:
        return isinstance(argument, (Deref, Global))

    @staticmethod
    def _argument_uses_register(argument: Argument, register_name: str) -> bool:
        match argument:
            case Reg(name):
                aliases = {
                    'al': 'rax',
                    'eax': 'rax',
                    'r11b': 'r11',
                    'r11d': 'r11',
                }
                return aliases.get(name, name) == register_name
            case Deref(name, _):
                return name == register_name
            case _:
                return False

    def _patch_scratch(self, *arguments: Argument) -> Reg:
        for register_name in ('r11', 'rax'):
            if all(
                not self._argument_uses_register(argument, register_name)
                for argument in arguments
            ):
                return Reg(register_name)
        raise CompilerError(
            'instruction patching requires a scratch register, but both '
            '%r11 and %rax are operands'
        )

    def _load_immediate(self, value: int, destination: Reg) -> Instr:
        operation = 'movq' if self._fits_signed_32(value) else 'movabsq'
        return Instr(operation, [Immediate(value), destination])

    def _patch_basic_instruction(self, i: Instruction) -> list[Instruction]:
        match i:
            # x86 does not allow an immediate as cmpq's destination. When both
            # operands are immediates, a second scratch is also needed if the
            # source does not fit cmpq's sign-extended 32-bit immediate field.
            case Instr('cmpq', [source, Immediate(destination_value)]):
                destination_scratch = self._patch_scratch(source)
                patched = [
                    self._load_immediate(destination_value, destination_scratch)
                ]
                patched_source = source
                if (
                    isinstance(source, Immediate)
                    and not self._fits_signed_32(source.value)
                ):
                    source_scratch = self._patch_scratch(destination_scratch)
                    patched.append(
                        self._load_immediate(source.value, source_scratch)
                    )
                    patched_source = source_scratch
                patched.append(
                    Instr('cmpq', [patched_source, destination_scratch])
                )
                return patched
            # Arithmetic/logical immediate operands are encoded as sign-extended
            # imm32 values even for their qword forms.
            case Instr(
                ('addq' | 'subq' | 'cmpq' | 'andq' | 'xorq') as operation,
                [Immediate(value), destination],
            ) if not self._fits_signed_32(value):
                scratch = self._patch_scratch(destination)
                return [
                    self._load_immediate(value, scratch),
                    Instr(operation, [scratch, destination]),
                ]
            # movq accepts an imm64 only when its destination is a register.
            # Spell that form explicitly as movabsq, or route it through a
            # scratch register before storing to memory.
            case Instr('movq', [Immediate(value), destination]) if not self._fits_signed_32(value):
                if self._is_memory_argument(destination):
                    scratch = self._patch_scratch(destination)
                    return [
                        self._load_immediate(value, scratch),
                        Instr('movq', [scratch, destination]),
                    ]
                if isinstance(destination, Reg):
                    return [self._load_immediate(value, destination)]
            case Instr('movzbq', [arg, Deref(ref, offset)]):
                movzbq_instr = Instr('movzbq', [arg, Reg('rax')])
                movq_instr = Instr('movq', [Reg('rax'), Deref(ref, offset)])
                return [movzbq_instr, movq_instr]
            case Instr('movq', [source, destination]) if source == destination:
                return []
            case Instr(operation, [source, destination]) if (
                operation in {'movq', 'addq', 'subq', 'cmpq', 'andq', 'xorq'}
                and self._is_memory_argument(source)
                and self._is_memory_argument(destination)
            ):
                scratch = self._patch_scratch(source, destination)
                return [
                    Instr('movq', [source, scratch]),
                    Instr(operation, [scratch, destination]),
                ]
            case _:
                return [i]

    def _rco_exp(self, e: expr, need_atomic: bool) -> tuple[expr, Temporaries]:
        match e:
            case Constant(_) | Name(_):
                return (e, [])
            case Call(Name('input_int'), []) | Call(Name('print'), [_]) | Allocate(_, _) | GlobalValue(_):
                if need_atomic:
                    var_name = get_fresh_tmp()
                    tmp = (var_name, e)
                    return (Name(var_name), [tmp])
                return (e, [])
            case UnaryOp(op, exp):
                new_expr, tmps = self.rco_exp(exp, True)
                if need_atomic:
                    var_name = get_fresh_tmp()
                    tmp = (var_name, UnaryOp(op, new_expr))
                    tmps.append(tmp)
                    return (Name(var_name), tmps)
                return (UnaryOp(op, new_expr), tmps)
            case BinOp(left_expr, op, right_expr):
                new_left_expr, left_tmps = self.rco_exp(left_expr, True)
                new_right_expr, right_tmps = self.rco_exp(right_expr, True)
                tmps = left_tmps + right_tmps
                if need_atomic:
                    var_name = get_fresh_tmp()
                    tmp = (var_name, BinOp(new_left_expr, op, new_right_expr))
                    tmps.append(tmp)
                    return (Name(var_name), tmps)
                return (BinOp(new_left_expr, op, new_right_expr), tmps)
            case IfExp(test, body, orelse):
                atm_test, tmps_test = self.rco_exp(test, False)
                atm_body, tmps_body = self.rco_exp(body, False)
                atm_orelse, tmps_orelse = self.rco_exp(orelse, False)
                begin_test = self.tmps_into_stmts(tmps_test)
                begin_body = self.tmps_into_stmts(tmps_body)
                begin_orelse = self.tmps_into_stmts(tmps_orelse)
                if need_atomic:
                    var_name = get_fresh_tmp()
                    tmp = (var_name, IfExp(Begin(begin_test, atm_test), Begin(begin_body, atm_body), Begin(begin_orelse, atm_orelse)))
                    return (Name(var_name), [tmp])
                return (IfExp(Begin(begin_test, atm_test), Begin(begin_body, atm_body), Begin(begin_orelse, atm_orelse)), [])
            case Compare(left, [cmp], [right]):
                atm_left, tmps_left = self.rco_exp(left, True)
                atm_right, tmps_right = self.rco_exp(right, True)
                tmps = tmps_left + tmps_right
                if need_atomic:
                    var_name = get_fresh_tmp()
                    tmp = (var_name, Compare(atm_left, [cmp], [atm_right]))
                    tmps.append(tmp)
                    return (Name(var_name), tmps)
                return (Compare(atm_left, [cmp], [atm_right]), tmps)
            case Call(Name('len'), [args]):
                atm, tmps = self.rco_exp(args, True)
                if need_atomic:
                    var_name = get_fresh_tmp()
                    tmp = (var_name, Call(Name('len'), [atm]))
                    tmps.append(tmp)
                    return (Name(var_name), tmps)
                return (Call(Name('len'), [atm]), tmps)
            case Subscript(e1, e2, ctx):
                atm_e1, tmps_e1 = self.rco_exp(e1, True)
                atm_e2, tmps_e2 = self.rco_exp(e2, True)
                tmps = tmps_e1 + tmps_e2
                if need_atomic:
                    var_name = get_fresh_tmp()
                    tmp = (var_name, Subscript(atm_e1, atm_e2, ctx))
                    tmps.append(tmp)
                    return (Name(var_name), tmps)
                return (Subscript(atm_e1, atm_e2, ctx), tmps)
            case Begin(body, e1):
                exp_e1, tmps_e1 = self.rco_exp(e1, False)
                rco_body = []
                for s in body:
                    rco_body += self.rco_stmt(s)
                rco_body += self.tmps_into_stmts(tmps_e1)
                if need_atomic:
                    var_name = get_fresh_tmp()
                    tmp = (var_name, Begin(rco_body, exp_e1))
                    return (Name(var_name), [tmp])
                return (Begin(rco_body, exp_e1), [])
            case _:
                raise ValueError(f'unsupported expression during operand removal: {e}')

    def _rco_stmt(self, s: stmt) -> list[stmt]:
        new_stmts = []
        match s:
            case Expr(Call(Name('print'), [e])):
                new_expr, tmps = self.rco_exp(e, True)
                new_stmts = self.tmps_into_stmts(tmps) + [Expr(Call(Name('print'), [new_expr]))]
            case Expr(e):
                new_expr, tmps = self.rco_exp(e, False)
                new_stmts = self.tmps_into_stmts(tmps) + [Expr(new_expr)]
            case Assign([Name(var)], e):
                new_expr, tmps = self.rco_exp(e, False)
                new_stmts = self.tmps_into_stmts(tmps) + [Assign([Name(var)], new_expr)]
            case If(test, body, orelse):
                exp_test, tmps_test = self.rco_exp(test, False)
                rco_body = []
                for stmt in body:
                    rco_body += self.rco_stmt(stmt)
                rco_orelse = []
                for stmt in orelse:
                    rco_orelse += self.rco_stmt(stmt)
                tmps = self.tmps_into_stmts(tmps_test)
                return tmps + [If(exp_test, rco_body, rco_orelse)]
            case While(test, body, _):
                exp_test, tmps_test = self.rco_exp(test, False)
                rco_body = []
                for stmt in body:
                    rco_body += self.rco_stmt(stmt)
                if tmps_test:
                    exp_test = Begin(self.tmps_into_stmts(tmps_test), exp_test)
                return [While(exp_test, rco_body, [])]
            case Assign([Subscript(e1, e2, ctx)], e3):
                atm_e1, tmps_e1 = self.rco_exp(e1, True)
                atm_e2, tmps_e2 = self.rco_exp(e2, True)
                atm_e3, tmps_e3 = self.rco_exp(e3, True)
                # Python evaluates the right-hand side before the assignment
                # target.  Keep that order even when either side has effects.
                new_stmts = self.tmps_into_stmts(
                    tmps_e3 + tmps_e1 + tmps_e2
                ) + [Assign([Subscript(atm_e1, atm_e2, ctx)], atm_e3)]
            case Collect(n):
                new_stmts += [Collect(n)]
        return new_stmts

    def _read_variables(self, i: Instruction) -> set[Location]:
        match i:
            case Instr('andq', [s, d]) | Instr('sarq', [s, d]):
                return locations_in(s) | locations_in(d)
            case Instr('movzbq', [s, d]):
                return locations_in(s)
            case Instr('xorq', [s, d]) | Instr('cmpq', [s, d]):
                return locations_in(s) | locations_in(d)
            case Instr('pushq', [s]) | Instr('negq', [s]):
                return locations_in(s)
            case Instr('addq', [s, d]) | Instr('subq', [s, d]):
                return locations_in(s) | locations_in(d)
            case Callq(_, arity):
                ret_value = set()
                for i in range(arity):
                    ret_value.add(ARGUMENT_REGISTERS[i])
                return ret_value
            case Instr('movq', [s, _]):
                return locations_in(s)
            case _:
                return set()

    def _select_atom(self, e: expr) -> Argument:
        match e:
            case GlobalValue(var):
                return Global(var)
            case Constant(True):
                return Immediate(1)
            case Constant(False):
                return Immediate(0)
            case Constant(num):
                return Immediate(num)
            case Name(var):
                return Variable(var)
            case _:
                raise ValueError('expected an atomic instruction operand: ' + repr(e))

    def _select_statement(self, s: stmt, func_name) -> list[Instruction]:
        new_instrs = []
        match s:
            case If(Compare(lhs, [op], [rhs]), [Goto(then_label)], [Goto(else_label)]):
                cmpq = Instr('cmpq', [self.select_arg(rhs), self.select_arg(lhs)])
                jmp_body = JumpIf(self.operand_to_cc(op), then_label)
                jmp_else = Jump(else_label)
                return [cmpq, jmp_body, jmp_else]
            case Goto(label):
                return [Jump(label)]
            case Expr(Call(Name('print'), [e])):
                p_arg = self.select_arg(e)
                new_instrs.append(Instr('movq', [p_arg, Reg('rdi')]))
                new_instrs.append(Callq('print_int', 1))
            case Expr(Call(Name('input_int'), [])):
                new_instrs.append(Callq('read_int', 0))
            case Assign([Name(_)], _) | Assign([Subscript(_)], _):
                return self.select_assign(s)
            case Collect(size):
                movq_r15_into_rdi = Instr('movq', [Reg('r15'), Reg('rdi')])
                movq_size_into_rsi = Instr('movq', [Immediate(size), Reg('rsi')])
                call_collect = Callq('collect', 2)
                return [movq_r15_into_rdi, movq_size_into_rsi, call_collect]
        return new_instrs

    def _shrink_exp(self, e: expr) -> expr:
        match e:
            case Tuple(els, ctx):
                return Tuple([self.shrink_exp(e) for e in els], ctx)
            case Subscript(value, i, ctx):
                return Subscript(self.shrink_exp(value), i, ctx)
            case Call(Name('len'), [exp]):
                return Call(Name('len'), [self.shrink_exp(exp)])
            case Constant(_) | Name(_) | Reg(_):
                return e
            case BinOp(e1, op, e2):
                return BinOp(self.shrink_exp(e1), op, self.shrink_exp(e2))
            case UnaryOp(USub(), operand):
                new_operand = self.shrink_exp(operand)
                if (
                    isinstance(new_operand, Constant)
                    and isinstance(new_operand.value, int)
                    and not isinstance(new_operand.value, bool)
                ):
                    return Constant(-new_operand.value)
                return UnaryOp(USub(), new_operand)
            case UnaryOp(op, operand):
                return UnaryOp(op, self.shrink_exp(operand))
            case Compare(left, ops, [comparators]):
                return Compare(self.shrink_exp(left), ops, [self.shrink_exp(comparators)])
            case IfExp(test, body, orelse):
                return IfExp(self.shrink_exp(test), self.shrink_exp(body), self.shrink_exp(orelse))
            case _:
                raise ValueError('unsupported source expression: ' + str(e))

    def _shrink_stmt(
        self, s: stmt, inside_func: bool, procedure: bool = False
    ) -> stmt:
        match s:
            case Assign([Subscript(value, index, ctx)], rhs):
                return Assign(
                    [Subscript(self.shrink_exp(value), self.shrink_exp(index), ctx)],
                    self.shrink_exp(rhs),
                )
            case Assign(lhs, rhs):
                return Assign(lhs, self.shrink_exp(rhs))
            case Expr(Call(Name('print'), [arg])):
                return Expr(Call(Name('print'), [self.shrink_exp(arg)]))
            case Expr(value):
                return Expr(self.shrink_exp(value))
            case If(test, body, orelse):
                return If(
                    self.shrink_exp(test),
                    [
                        self.shrink_stmt(stmt, inside_func, procedure)
                        for stmt in body
                    ],
                    [
                        self.shrink_stmt(stmt, inside_func, procedure)
                        for stmt in orelse
                    ],
                )
            case While(test, body, []):
                return While(
                    self.shrink_exp(test),
                    [
                        self.shrink_stmt(stmt, inside_func, procedure)
                        for stmt in body
                    ],
                    [],
                )
            case While(_, _, _):
                raise ValueError("while-else is not supported")
            case _:
                raise ValueError('unsupported source statement: ' + str(s))

    def _written_variables(self, i: Instruction) -> set[Location]:
        match i:
            case Instr('movq', [_, d]):
                return locations_in(d)
            case Instr('andq', [_, d]) | Instr('sarq', [_, d]):
                return locations_in(d)
            case Instr('movzbq', [_, d]) | Instr('xorq', [_, d]):
                return locations_in(d)
            case Instr(op, [d]) if 'set' in op:
                return locations_in(d)
            case Instr('addq', [_, d]) | Instr('subq', [_, d]) | Instr('popq', [d]) | Instr('negq', [d]):
                return locations_in(d)
            case _:
                return set()
