import type_check_Cfun
import type_check_Lfun
from compiler_tup import Compiler as TupCompiler
from compiler_tup import *

get_fresh_fun = lambda: generate_name('fun')

get_fresh_tup = lambda: generate_name('tup')


def create_func_blocks(stmts, basic_blocks, func_name):
    match stmts:
        case [Goto(_)]:
            return stmts
        case _:
            if stmts is not None and len(stmts) > 0:
                block_label = label_name(func_name + "start")
                basic_blocks[block_label] = stmts
                return [Goto(block_label)]

class Compiler(TupCompiler):

    def __init__(self):
        self.func_defs_ended = False
        self.Lfun_var_types = {}

        self.funcs_block_to_lafter = {}
        self.funcs_instr_to_lafter = {}
        self.funcs_stack_size = {}
        self.funcs_root_stack_size = {}
        self.funcs_used_callees = {}
        self.funcs_coloring = {}
        self.funcs_was_live = {}
        self.funcs_var_types = {}

        super().__init__()

    ###########################################################################
    # Shrink
    # - short circuit semantik
    # - übersetzen von and und or in if expressions
    # e1 and e2 → if e1 then e2 else false
    # e1 or e2 → if e1 then true else e
    # expressions können auch verschachtelt sein → daher rekursiv aufrufen (inline if)
    ###########################################################################

    def is_false(self, e: expr):
        match e:
            case Constant(False):
                return True
            case _:
                return False

    def is_true(self, e: expr):
        match e:
            case Constant(True):
                return True
            case _:
                return False

    def shrink_exp(self, e: expr) -> expr:
        match e:
            case Call(exp, exps):
                return Call(exp, [self.shrink_exp(e) for e in exps])
            # short circuit semantik
            case BoolOp(And(), [left, right]):
                if self.is_false(left) or self.is_false(right):
                    return Constant(False)
                if self.is_true(left):
                    return right
                elif self.is_true(right):
                    return left
                return IfExp(self.shrink_exp(left), self.shrink_exp(right), Constant(False))
            case BoolOp(Or(), [left, right]):
                if self.is_true(left) or self.is_true(right):
                    return Constant(True)
                if self.is_false(left):
                    return right
                elif self.is_false(right):
                    return left
                return IfExp(self.shrink_exp(left), Constant(True), self.shrink_exp(right))
            case _:
                return super().shrink_exp(e)

    def shrink_stmt(self, s: stmt, inside_func) -> stmt:
        match s:
            case FunctionDef(var, params, stmts, _, ret_type, _):
                if self.func_defs_ended:
                    raise Exception("Function cannot be defined after main!")
                func_stmts = [self.shrink_stmt(s, True) for s in stmts]
                match ret_type:
                    case Constant(None):
                        ret_type = IntType()
                        func_stmts.append(Return(Constant(0)))
                return FunctionDef(var, params, func_stmts, None, ret_type, None)
            case Return(exp):
                if not inside_func:
                    self.func_defs_ended = True
                return Return(self.shrink_exp(exp))
            case _:
                if not inside_func:
                    self.func_defs_ended = True
                return super().shrink_stmt(s, inside_func)

    def shrink(self, p: Module) -> Module:
        func_defs = []
        main_stmts = []

        for statement in p.body:
            shrinked_statement = self.shrink_stmt(statement, False)
            if self.func_defs_ended:
                main_stmts.append(shrinked_statement)
            else:
                func_defs.append(shrinked_statement)

        main_stmts.append(Return(Constant(0)))

        return Module(func_defs + [FunctionDef("main", [], main_stmts, None, IntType(), None)])

    ###########################################################################
    # Reveal Functions
    ###########################################################################

    def reveal_exp(self, e: expr) -> expr:
        match e:
            case Name(var):
                if var in self.Lfun_var_types:
                    match self.Lfun_var_types[var]:
                        case FunctionType(inputs, _):
                            return FunRef(var, len(inputs))
                return e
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
                return FunctionDef(var, params, [self.reveal_stmt(s) for s in stmts], None, ret_type, None)
            case Return(exp):
                return Return(self.reveal_exp(exp))
            case Expr(Call(func_name, [e])):
                return Expr(Call(func_name, [self.reveal_exp(e)]))
            case Expr(e):
                return Expr(self.reveal_exp(e))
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
        type_check_Lfun.TypeCheckLfun().type_check(p)
        self.Lfun_var_types = p.var_types
        return Module([self.reveal_stmt(s) for s in p.body])

    ###########################################################################
    # Limit Functions
    ###########################################################################

    def limit_exp(self, e: expr, tuple_params, tuple_name) -> tuple[expr, Temporaries]:
        match e:
            case Name(var):
               if var in tuple_params:
                   # changes n'th paramter to tup[n-6]
                   return Subscript(Name(tuple_name), Constant(tuple_params.index(var)), Load()), []
               else:
                   return e, []
            case FunRef(func_name, arity):
                    # change arity to 6 and let Call(_, _) handle the rest
                   return FunRef(func_name, min(arity, 6)), []
            case Call(exp, exps):
                new_exps = []
                new_tmps = []
                for expression in exps:
                    _exp, _tmps = self.limit_exp(expression, tuple_params, tuple_name)
                    new_exps.append(_exp)
                    new_tmps += _tmps
                new_exp, tmps = self.limit_exp(exp, tuple_params, tuple_name)
                new_tmps += tmps
                if len(new_exps) > 6:
                    tup_name = get_fresh_tup()
                    # assign the extra paramters to a tuple before calling the function
                    tuple_tmp = (tup_name, Tuple(new_exps[5:], Load()))
                    new_tmps.append(tuple_tmp)
                    new_exps = new_exps[:5] + [Name(tup_name)]
                return Call(new_exp, new_exps), new_tmps
            case BinOp(e1, op, e2):
                new_e1, tmps1 = self.limit_exp(e1, tuple_params, tuple_name)
                new_e2, tmps2 = self.limit_exp(e2, tuple_params, tuple_name)
                return BinOp(new_e1, op, new_e2), tmps1 + tmps2
            case BoolOp(op, [e1, e2]):
                new_e1, tmps1 = self.limit_exp(e1, tuple_params, tuple_name)
                new_e2, tmps2 = self.limit_exp(e2, tuple_params, tuple_name)
                return BoolOp(op, [new_e1, new_e2]), tmps1 + tmps2
            case UnaryOp(op, e):
                new_e, tmps = self.limit_exp(e, tuple_params, tuple_name)
                return UnaryOp(op, new_e), tmps
            case Compare(e1, [op], [e2]):
                new_e1, tmps1 = self.limit_exp(e1, tuple_params, tuple_name)
                new_e2, tmps2 = self.limit_exp(e2, tuple_params, tuple_name)
                return Compare(new_e1, [op], [new_e2]), tmps1 + tmps2
            case IfExp(test, body, orelse):
                new_test, tmps1 = self.limit_exp(test, tuple_params, tuple_name)
                new_body, tmps2 = self.limit_exp(body, tuple_params, tuple_name)
                new_orelse, tmps3 = self.limit_exp(orelse, tuple_params, tuple_name)
                return IfExp(new_test, new_body, new_orelse), tmps1 + tmps2 + tmps3
            case Subscript(e1, e2, ctx):
                new_e1, tmps1 = self.limit_exp(e1, tuple_params, tuple_name)
                new_e2, tmps2 = self.limit_exp(e2, tuple_params, tuple_name)
                return Subscript(new_e1, new_e2, ctx), tmps1 + tmps2
            case Begin(body, exp):
                new_exp, tmps = self.limit_exp(exp, tuple_params, tuple_name)
                return Begin([self.limit_stmt(s, tuple_params, tuple_name) for s in body], new_exp), tmps
            case _:
                return e, []

    def limit_stmt(self, s: stmt, tuple_params, tuple_name) -> list[stmt]:
        match s:
            case Return(exp):
                new_exp, tmps = self.limit_exp(exp, tuple_params, tuple_name)
                return super().tmps_into_stmts(tmps) + [Return(new_exp)]
            case Expr(Call(func_name, [exp])):
                new_exp, tmps = self.limit_exp(exp, tuple_params, tuple_name)
                return super().tmps_into_stmts(tmps) + [Expr(Call(func_name, [new_exp]))]
            case Expr(exp):
                new_exp, tmps = self.limit_exp(exp, tuple_params, tuple_name)
                return super().tmps_into_stmts(tmps) + [Expr(new_exp)]
            case Assign([lhs], rhs):
                new_rhs, tmps = self.limit_exp(rhs, tuple_params, tuple_name)
                return super().tmps_into_stmts(tmps) + [Assign([lhs], new_rhs)]
            case If(exp, thn, els):
                new_exp, tmps = self.limit_exp(exp, tuple_params, tuple_name)
                new_thn = []
                for s in thn:
                    new_thn += self.limit_stmt(s, tuple_params, tuple_name)
                new_els = []
                for s in els:
                    new_els += self.limit_stmt(s, tuple_params, tuple_name)
                return super().tmps_into_stmts(tmps) + [If(new_exp, new_thn, new_els)]
            case While(exp, body, els):
                new_exp, tmps = self.limit_exp(exp, tuple_params, tuple_name)
                new_body = []
                for s in body:
                    new_body += self.limit_stmt(s, tuple_params, tuple_name)
                new_els = []
                for s in els:
                    new_els += self.limit_stmt(s, tuple_params, tuple_name)
                return super().tmps_into_stmts(tmps) + [While(new_exp, new_body, new_els)]
            case While(exp, body):
                new_exp, tmps = self.limit_exp(exp, tuple_params, tuple_name)
                new_body = []
                for s in body:
                    new_body += self.limit_stmt(s, tuple_params, tuple_name)
                return super().tmps_into_stmts(tmps) + [While(new_exp, new_body)]
            case _:
                return [s]

    def limit_func_defs(self, s: stmt) -> stmt:
        match s:
            case FunctionDef(var, params, body, _, ret_type, _):
                if len(params) > 6:
                    last_param_name = get_fresh_tup()
                    tuple_params = params[5:]
                    last_param = (last_param_name, TupleType([par[1] for par in tuple_params]))
                    new_params = params[:5] + [last_param]
                    new_body = []
                    for s in body:
                        # pass the name of the tuple and it's paramaters to limit_stmt
                        new_body += self.limit_stmt(s, [t[0] for t in tuple_params], last_param_name)
                else:
                    new_params = params
                    new_body = []
                    for s in body:
                        new_body += self.limit_stmt(s, [], "")
                return FunctionDef(var, new_params, new_body, None, ret_type, None)
            case _:
               return s

    # optional
    def limit_functions(self, p: Module) -> Module:
        return Module([self.limit_func_defs(s) for s in p.body])

    ###########################################################################
    # Expose Allocation
    # Tuple in if else construkt übersetzen,
    # falls genug platz → anlegen (allocate)
    # falls nicht → garbage collection aufrufen,
    #
    # wozu Tuple Type notwendig? → wenn tuple in tuple ist, um zu unterscheiden
    # → ob value integer oder pointer zu dem anderen Tuple ist (garbage collector, graph erreichbarkeit)
    ###########################################################################

    def expose_exp(self, e: expr) -> expr:
        match e:
            case Call(exp, exps):
                return Call(self.expose_exp(exp), [self.expose_exp(e) for e in exps])
            case Subscript(e1, e2, op):
                return Subscript(self.expose_exp(e1), self.expose_exp(e2), op)
            case _: # also handles FunRef
                return super().expose_exp(e)

    def expose_stmt(self, s: stmt) -> stmt:
        match s:
            case FunctionDef(var, params, stmts, _, ret_type, _):
                return FunctionDef(var, params, [self.expose_stmt(s) for s in stmts], None, ret_type, None)
            case Return(exp):
                return Return(self.expose_exp(exp))
            case _:
                return super().expose_stmt(s)

    def expose_allocation(self, p: Module) -> Module:
        type_check_Lfun.TypeCheckLfun().type_check(p)
        return Module([self.expose_stmt(s) for s in p.body])

    ############################################################################
    # Remove Complex Operands
    ############################################################################

    def rco_exp(self, e: expr, need_atomic: bool) -> tuple[expr, Temporaries]:
        match e:
            case FunRef(_, _):
                if need_atomic:
                    var_name = get_fresh_fun()
                    tmp = (var_name, e)
                    return Name(var_name), [tmp]
                return e, []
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
                    return Name(var_name), tmps
                return Call(new_exp, new_exps), tmps
            case Tuple(_):
                return e, []
            case _:
                return super().rco_exp(e, need_atomic)

    def rco_stmt(self, s: stmt) -> list[stmt]:
        match s:
            case FunctionDef(var, params, stmts, None, ret_type, None):
                new_stmts = []
                for s in stmts:
                    new_stmts += self.rco_stmt(s)
                return [FunctionDef(var, params, new_stmts, None, ret_type, None)]
            case Return(exp):
                new_exp, tmps = self.rco_exp(exp, False)
                return super().tmps_into_stmts(tmps) + [Return(new_exp)]
            case Assign([var], Call(exp, exps)):
                new_call, tmps = self.rco_exp(Call(exp, exps), False)
                return super().tmps_into_stmts(tmps) + [Assign([var], new_call)]
            case _:
                return super().rco_stmt(s)

    def remove_complex_operands(self, p: Module) -> Module:
        match p:
            case Module(body):
                new_ast = []
                for statement in body:
                    new_ast += self.rco_stmt(statement)
                return Module(new_ast)

    ############################################################################
    # Explicate Control
    # von syntax baum struktur zu graphen
    # jumps sind edges, blöcke sind nodes
    ############################################################################

    ############################################################################
    # Explicate Control
    # - übersetzt von Lif in Cif
    # - weg von syntax baum und gehen zu graphen, damit wir code nicht verdoppeln bei verzweigungen
    # - Jumps sind Edges, Blöcke sind nodes
    #
    # explite assign → generiert code für expression auf der rechten seite des assigns
    # explicate_pred → generiert code für if expressions oder statements durch Analysieren der condition expression
    # explicate_stmt → generiert code für statements
    ############################################################################

    def explicate_tail(self, e: expr, basic_blocks) -> list[stmt]:
        match e:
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

    # seiten effecte angucken
    def explicate_effect(self, e, cont, basic_blocks) -> list[stmt]:
        match e:
            case _:
                return super().explicate_effect(e, cont, basic_blocks)

    def explicate_assign(self, rhs, lhs, cont, basic_blocks) -> list[stmt]:
        # lhs (linke seite des assigns)
        # rhs (rechte seite des assigns)
        match rhs:
            case _:
                return super().explicate_assign(rhs, lhs, cont, basic_blocks)

    #  generates code for an if expression or statement by analyzing the condixtion expression.
    def explicate_pred(self, cnd, thn, els, basic_blocks) -> list[stmt]:
        # cnd (condition expression)
        # thn (then branch)
        # els (else branch)
        # basic_blocks (dictionary of basic blocks)
        match cnd:
            case Call(exp, exps):
                var_name = get_fresh_tmp()
                return self.tmps_into_stmts([(var_name, Call(exp, exps))]) + self.explicate_pred(Name(var_name), thn, els, basic_blocks)
            case _:
                return super().explicate_pred(cnd, thn, els, basic_blocks)

    def explicate_def(self, func_name, stmts, func_blocks) -> dict:
        new_stmts = []

        for statement in reversed(stmts):
            new_stmts = self.explicate_stmt(statement, new_stmts, func_blocks)

        create_func_blocks(new_stmts, func_blocks, func_name)
        return func_blocks

    # generates code for statements.
    def explicate_stmt(self, s: stmt, cont, basic_blocks) -> list[stmt]:
        match s:
            case FunctionDef(var, params, stmts, None, ret_type, None):
                return [FunctionDef(var, params, self.explicate_def(var, stmts, {}), None, ret_type, None)] + cont
            case Return(exp):
                return self.explicate_tail(exp, basic_blocks)
            case _:
                return super().explicate_stmt(s, cont, basic_blocks)

    def explicate_control(self, p: Module):
        match p:
            case Module(body):
                new_body = []
                for s in reversed(body):
                    new_body = self.explicate_stmt(s, new_body, {})
                return CProgramDefs(new_body)

    ############################################################################
    # Select Instructions
    ############################################################################

    def operand_to_cc(self, op) -> str:
        match op:
            case _:
                return super().operand_to_cc(op)

    def select_call(self, call) -> list[instr]:
        new_instrs = []
        match call:
            case Call(Name('len'), [tup]):
                arg_tup = self.select_arg(tup)
                new_instrs.append(Instr('movq', [arg_tup, Reg("r11")]))
                new_instrs.append(Instr('sarq', [Immediate(1), Deref("r11", 0)]))
                new_instrs.append(Instr('andq', [Immediate(63), Deref("r11", 0)]))
                new_instrs.append(Instr('movq', [Deref("r11", 0), Reg("rax")]))
                # shift back r11 to the left (as it was originally)
                new_instrs.append(Instr('salq', [Immediate(1), Deref("r11", 0)]))
            case Call(Name(f_name), args):
                direct_call = False
                if f_name in ["print", "input_int"]:
                    direct_call = True
                for i in range(len(args)):
                    new_instrs.append(Instr("movq", [self.select_arg(args[i]), argument_registers[i]]))
                if direct_call:
                    f_label = {"print": "print_int", "input_int": "read_int"}[f_name]
                    new_instrs.append(Callq(f_label, len(args)))
                else:
                    new_instrs.append(IndirectCallq(Variable(f_name), len(args)))
            case TailCall(Name(f_name), args):
                for i in range(len(args)):
                    new_instrs.append(Instr("movq", [self.select_arg(args[i]), argument_registers[i]]))
                new_instrs.append(TailJump(Variable(f_name), len(args)))
        return new_instrs

    def select_arg(self, e: expr) -> arg:
        match e:
            case Reg(var):
                return Reg(var)
            case _:
                return super().select_arg(e)

    def select_assign(self, s: stmt) -> list[instr]:
        new_instrs = []
        match s:
            case Assign([assignee], Call(Name(f_name), args)):
                arg_assignee = self.select_arg(assignee)
                new_instrs = self.select_call(Call(Name(f_name), args))
                new_instrs.append(Instr("movq", [Reg("rax"), arg_assignee]))
            case Assign([assignee], FunRef(func_name, _)):
                arg_assignee = self.select_arg(assignee)
                return [Instr("leaq", [x86_ast.Global(func_name), arg_assignee])]
            case Assign([assignee], Compare(lhs, [op], [rhs])):
                arg_assignee = self.select_arg(assignee)
                arg_left = self.select_arg(lhs)
                arg_right = self.select_arg(rhs)

                cmpq = Instr('cmpq', [arg_right, arg_left])
                set_instr = Instr('set' + self.operand_to_cc(op), [ByteReg('al')])
                movzbq = Instr('movzbq', [ByteReg('al'), arg_assignee])

                return [cmpq, set_instr, movzbq]
            case Assign([assignee], UnaryOp(Not(), rhs)):
                arg_assignee = self.select_arg(assignee)                # not mithilfe von xorq umschreiben
                arg = self.select_arg(rhs)

                if arg_assignee == arg:
                    # var = not var
                    return [Instr('xorq', [Immediate(1), arg_assignee])]

                # var = not atm
                return [Instr('movq', [arg, arg_assignee]), Instr('xorq', [Immediate(1), arg_assignee])]
            # var = left + right
            case Assign([assignee], BinOp(left, Add(), right)):
                arg_assignee = self.select_arg(assignee)
                left_arg = self.select_arg(left)
                right_arg = self.select_arg(right)

                # 3 cases
                # var = var + atm (addq auf var) (+=)
                # var = atm + var (addq auf var) (+=)
                # var = atm1 + atm2 (move atm1 auf var und dann addq auf var)

                if left_arg == arg_assignee:
                    # case 1 also var = var + atm
                    new_instrs.append(Instr('addq', [right_arg, arg_assignee]))  # addq s, d -> d += s
                elif right_arg == arg_assignee:
                    # case 2 also var = atm + var
                    new_instrs.append(Instr('addq', [left_arg, arg_assignee]))
                else:
                    # muss case 3 sein also var = atm1 + atm2
                    new_instrs.append(Instr('movq', [left_arg, arg_assignee]))  # setz var auf wert von left
                    new_instrs.append(Instr('addq', [right_arg, arg_assignee]))  # addiere auf wert von left der nun in var ist den wert von right
            # var = left - right
            case Assign([assignee], BinOp(left, Sub(), right)):
                # Analoges vorgehen wie bei Add() case
                arg_assignee = self.select_arg(assignee)
                left_arg = self.select_arg(left)
                right_arg = self.select_arg(right)

                # 3 cases
                # var = var - atm (subq auf var) (-=)
                # var = atm - var (subq auf var wäre var - atm, also -> var negq dann addq)
                # var = atm1 - atm2 (move atm1 auf var und dann subq auf var)

                if left_arg == arg_assignee:
                    # case 1 also var = var - atm
                    new_instrs.append(Instr('subq', [right_arg, arg_assignee]))
                elif right_arg == arg_assignee:
                    # case 2 also var = atm - var
                    new_instrs.append(Instr('negq', [arg_assignee]))
                    new_instrs.append(Instr('addq', [left_arg, arg_assignee]))
                else:
                    # muss case 3 sein also var = atm1 - atm2
                    new_instrs.append(Instr('movq', [left_arg, arg_assignee]))
                    new_instrs.append(Instr('subq', [right_arg, arg_assignee]))
            # var = -atm
            case Assign([assignee], UnaryOp(USub(), atm)):
                arg_assignee = self.select_arg(assignee)
                arg = self.select_arg(atm)
                if assignee == arg:
                    new_instrs.append(Instr('negq', [arg_assignee]))
                else:
                    # movq atm in var, dann negq auf var
                    new_instrs.append(Instr('movq', [arg, arg_assignee]))
                    new_instrs.append(Instr('negq', [arg_assignee]))
            # lhs = tup[n]
            case Assign([assignee], Subscript(tup, Constant(n), _)):
                arg_assignee = self.select_arg(assignee)
                arg_tup = self.select_arg(tup)
                new_instrs.append(Instr('movq', [arg_tup, Reg("r11")]))
                new_instrs.append(Instr('movq', [Deref("r11", 8 * (n + 1)), arg_assignee]))
            # tup[n] = rhs
            case Assign([Subscript(tup, Constant(n), _)], rhs):
                arg_tup = self.select_arg(tup)
                arg_rhs = self.select_arg(rhs)
                new_instrs.append(Instr('movq', [arg_tup, Reg("r11")]))
                new_instrs.append(Instr('movq', [arg_rhs, Deref("r11", 8 * (n + 1))]))
            # lhs = Allocate (len , TupleType ([type , . . .]))
            case Assign([assignee], Allocate(length, TupleType(types))):
                arg_assignee = self.select_arg(assignee)
                free_ptr = x86_ast.Global("free_ptr")

                pointer_mask = [int(type(t) is TupleType) * 2 ** i for i, t in enumerate(types)]
                pointer_mask.reverse()
                tag = 1 + (length << 1) + (sum(pointer_mask) << 7)

                new_instrs.append(Instr('movq', [free_ptr, Reg("r11")]))
                new_instrs.append(Instr('addq', [Immediate(8 * (length + 1)), free_ptr]))
                new_instrs.append(Instr('movq', [Immediate(tag), Deref("r11", 0)]))
                new_instrs.append(Instr('movq', [Reg("r11"), arg_assignee]))
            case Assign([assignee], atm):
                arg_assignee = self.select_arg(assignee)
                # entweder var = var oder var = constant, beides aber ein case, da select_arg das übernimmt
                # movq atm in var
                arg = self.select_arg(atm)
                new_instrs.append(Instr('movq', [arg, arg_assignee]))
        return new_instrs

    def select_stmt(self, s: stmt, func_name) -> list[instr]:
        match s:
            case Return(exp):
                assign_instrs = self.select_assign(Assign([Reg("rax")], exp))
                return assign_instrs + [Jump(f"{func_name}conclusion")]
            case TailCall(_, _):
                return self.select_call(s)
            case Expr(Call(name, args)):
                return self.select_call(Call(name, args))
            case _:
               return super().select_stmt(s, func_name)

    def select_def(self, func_def):
        match func_def:
            case FunctionDef(var, params, stmts, None, ret_type, None):
                new_body = {}
                for block_id, statements in stmts.items():
                    new_body[block_id] = []
                    if block_id == var + "start":
                        for i, param in enumerate(params):
                            new_body[block_id].append(Instr('movq', [argument_registers[i], Variable(param[0])]))
                    for statement in statements:
                        new_body[block_id] += self.select_stmt(statement, var)
                ret = FunctionDef(var, [], new_body, None, ret_type, None)
                ret.var_types = func_def.var_types
                return ret
            case _:
                raise Exception("error in select_def: " + func_def)

    def select_instructions(self, p: Module) -> X86ProgramDefs:
        type_check_Cfun.TypeCheckCfun().type_check(p)

        defs = []
        match p:
            case CProgramDefs(func_defs):
                for func_def in func_defs:
                    defs.append(self.select_def(func_def))

        return X86ProgramDefs(defs)

    ###########################################################################
    # Uncover Live
    ###########################################################################

    def read_vars(self, i: instr) -> set[location]:
        match i:
            case TailJump(func_name, arity) | IndirectCallq(func_name, arity):
                ret_value = set()
                for i in range(arity):
                    ret_value.add(argument_registers[i])
                ret_value.add(func_name)
                return ret_value
            case Instr("leaq", [s, _]):
                return get_loc_from_arg(s)
            case Instr('salq', [s, d]):
                return get_loc_from_arg(s) | get_loc_from_arg(d)
            case _:
                return super().read_vars(i)

    def write_vars(self, i: instr) -> set[location]:
        match i:
            case Instr("leaq", [_, d]):
                return get_loc_from_arg(d)
            case Instr('salq', [_, d]):
                return get_loc_from_arg(d)
            case _:
                return super().write_vars(i)

    def control_flow_graph(self, basic_blocks: dict[str, list[instr]]) -> DirectedAdjList:
        cfg = DirectedAdjList()

        for block_id, block_items in basic_blocks.items():
            cfg.add_vertex(block_id)
            for i in block_items:
                match i:
                    case Jump(block_label) | JumpIf(_, block_label):
                        cfg.add_edge(block_id, block_label)
        return cfg

    def transfer(self, basic_blocks, block_id, l_after: set[location], func_name):
        if 'conclusion' in block_id:
            l_before = {Reg('rax'), Reg('rsp')}
        else:
            l_before = set()

        for inst in reversed(basic_blocks[block_id]):
            self.funcs_instr_to_lafter[func_name][inst] = l_after
            l_before = (l_after - self.write_vars(inst)) | self.read_vars(inst)
            l_after = l_before
        return l_before

    def uncover_live_blocks(self, basic_blocks, func_name) -> dict[instr, set[location]]:
        cfg = self.control_flow_graph(basic_blocks)

        analyze_dataflow(
            transpose(cfg),
            lambda block_label, l_after: self.transfer(basic_blocks, block_label, l_after, func_name),
            set(),
            lambda a, b: a.union(b),
        )

        return self.funcs_instr_to_lafter[func_name]

    ############################################################################
    # Build Interference
    ############################################################################

    def build_interference(self, body: Dict, live_blocks) -> UndirectedAdjList:
        graph = UndirectedAdjList(vertex_label=label)

        for (_, vs) in live_blocks.items():
            for v in vs:
                graph.add_vertex(v)

        for _, instrs in body.items():
            for inst in instrs:
                l_after = live_blocks[inst]

                match inst:
                    case Instr('movq', [s, d]) | Instr('movzbq', [s, d]):
                        for v in l_after:
                            if v != s and v != d and not graph.has_edge(v, d):
                                graph.add_edge(v, d)
                    case Callq(_, _) | IndirectCallq(_, _):
                        for v in l_after:
                            for v2 in caller_saved_registers:
                                if v != v2 and not graph.has_edge(v, v2):
                                    graph.add_edge(v, v2)
                    case _:
                        for v in l_after:
                            for d in self.write_vars(inst):
                                if v != d and not graph.has_edge(v, d):
                                    graph.add_edge(v, d)
        return graph

    def find_spiller(self, graph: UndirectedAdjList):
        max_spiller = None
        for v in graph.vertices():
            if max_spiller is None:
                max_spiller = v
                continue
            # max ist nicht none

            k_max = len(graph.adjacent(max_spiller))
            k_v = len(graph.adjacent(v))

            if k_v > k_max:
                max_spiller = v

        return max_spiller

    def get_possible_color(self, graph: UndirectedAdjList, v: location, colors: set[location], func_name):
        possible_colors = colors.copy()
        for adjacent in graph.adjacent(v):
            neighbor_color = self.funcs_coloring[func_name].get(adjacent)
            if neighbor_color is not None and neighbor_color in possible_colors:
                possible_colors.remove(neighbor_color)
            elif type(adjacent) == Reg and adjacent in possible_colors:
                possible_colors.remove(adjacent)

        return possible_colors[0] if len(possible_colors) else None

    def is_allocated_tuple(self, vertex, func_name):
        for k, v in self.funcs_var_types[func_name].items():
            if k == str(vertex):
                match v:
                    case TupleType(_):
                        return True
        return False

    def color_vertices(self, graph: UndirectedAdjList, stack: list[location], colors: set[location], func_name):
        while len(stack) > 0:
            # Color from bottom to up, cause spilled variables are at top!
            v = stack.pop(0)

            if type(v) != Variable:
                continue

            if self.is_allocated_tuple(v, func_name):
                if v not in self.funcs_coloring[func_name]:
                    self.funcs_root_stack_size[func_name] += 8
                    self.funcs_coloring[func_name][v] = Deref("r15", -self.funcs_root_stack_size[func_name])
                    continue

            # mark variable as "was live"
            # The variables that are never live will get assigned to a register, so that they do not land in stack
            self.funcs_was_live[func_name].append(v)

            possible_color = self.get_possible_color(graph, v, colors, func_name)
            if possible_color is None:
                continue

            if possible_color in callee_saved_registers and possible_color not in self.funcs_used_callees[func_name]:
                # track callee saved registers um inhalt wiederherzustellen bevor wir retq machen
                self.funcs_used_callees[func_name].append(possible_color)

            self.funcs_coloring[func_name][v] = possible_color

        return self.funcs_coloring[func_name]

    def get_vertice_less_than_k_adjacent(self, graph: UndirectedAdjList, k):
        for v in graph.vertices():
            if len(graph.adjacent(v)) >= k:
                continue
            return v

        return None

    def color_graph(self, graph: UndirectedAdjList, colors: set[location], func_name):
        # input
        k = len(colors)
        stack = []  # iterativ anstatt rekursiv
        copy_graph = copy.deepcopy(graph)

        while len(graph.vertices()) > 0:
            # wähle knoten mit weniger als k nachbarn
            v = self.get_vertice_less_than_k_adjacent(graph, k)

            if v is not None:
                # entferne v aus rig und füge es zum stack hinzu
                stack.append(v)
                graph.remove_vertex(v)
                continue

            # es gibt keinen knoten mit weniger als k nachbarn
            # markiere einen als possibly_spilled und lege ihn auf stack
            possibly_spilled = self.find_spiller(graph)
            stack.append(possibly_spilled)
            graph.remove_vertex(possibly_spilled)

        return self.color_vertices(copy_graph, stack, colors, func_name)

    ############################################################################
    # Assign Homes
    ############################################################################
    # register allocater muss sicherstellen, dass
    # root stack für spilling tuple variablen benutzt wird
    # wenn tuple live während call gespilled wird, damit alive bleibt -> kanten ziehen zu callee saved registers

    def assign_homes_arg(self, a: arg, home: dict[Variable, arg], func_name) -> arg:
        match a:
            case Variable(_):
                if a not in home:
                    # The variables that are never live will get assigned to a register, so that they do not land in stack
                    if a not in self.funcs_was_live[func_name]:
                        return registers_for_coloring[0]
                    if not self.is_allocated_tuple(a, func_name):
                        self.funcs_stack_size[func_name] += 8  # 8 bytes stack erweitern
                        home[a] = Deref("rbp", -self.funcs_stack_size[func_name])  # neue variable auf stack, -8 , -16, -24, ...
                return home[a]
            case _:
                # nur variablen brauchen home assigned, rest kann direkt zurückgegeben werden
                return a

    def assign_homes_instr(self, i: instr, home: dict[Variable, arg], func_name) -> instr:
        match i:
            case TailJump(tail_func, arity):
                return TailJump(self.assign_homes_arg(tail_func, home, func_name), arity)
            case IndirectCallq(indirect_func, arity):
                return IndirectCallq(self.assign_homes_arg(indirect_func, home, func_name), arity)
            case Instr(op, [arg1, arg2]):  # z.B movq
                return Instr(op, [self.assign_homes_arg(arg1, home, func_name), self.assign_homes_arg(arg2, home, func_name)])
            case Instr(op, [arg1]):  # z.B usub
                return Instr(op, [self.assign_homes_arg(arg1, home, func_name)])
            case _:
                # restlichen instructions müssen nicht assigned werden
                return i

    def assign_homes_instrs(self, ss: list[instr], home: dict[Variable, arg], func_name) -> list[instr]:
        new_instrs = []
        # iteriere durch instruktions und assign homes
        for intrs in ss:
            new_instrs.append(self.assign_homes_instr(intrs, home, func_name))
        return new_instrs

    def assign_homes_def(self, func_def):
        match func_def:
            case FunctionDef(func_name, params, body, None, ret_type, None):
                self.funcs_stack_size[func_name] = 0
                self.funcs_root_stack_size[func_name] = 0
                self.funcs_used_callees[func_name] = []
                self.funcs_coloring[func_name] = {}
                self.funcs_block_to_lafter[func_name] = {}
                self.funcs_instr_to_lafter[func_name] = {}
                self.funcs_was_live[func_name] = []
                self.funcs_var_types[func_name] = func_def.var_types

                body[func_name+'conclusion'] = []

                live_blocks = self.uncover_live_blocks(body, func_name)
                rig = self.build_interference(body, live_blocks)
                home = self.color_graph(rig, registers_for_coloring, func_name)

                new_body = {}
                for block_id, instrs in body.items():
                    new_body[block_id] = self.assign_homes_instrs(instrs, home, func_name)

                return FunctionDef(func_name, params, new_body, None, ret_type, None)
            case _:
                raise Exception("error in assign_homes_def: " + func_def)

    def assign_homes(self, p: X86ProgramDefs) -> X86ProgramDefs:
        defs = []

        match p:
            case X86ProgramDefs(func_defs):
                for func_def in func_defs:
                    defs.append(self.assign_homes_def(func_def))

        return X86ProgramDefs(defs)

    ###########################################################################
    # Patch Instructions
    ###########################################################################

    def patch_instr(self, i: instr) -> list[instr]:
        match i:
            # destination argument of leaq must be a register
            case Instr("leaq", [arg, Deref(ref, offset)]):
                leaq_instr = Instr("leaq", [arg, Reg("rax")])
                movq_instr = Instr("movq", [Reg("rax"), Deref(ref, offset)])
                return [leaq_instr, movq_instr]
            case TailJump(func_name, arity) if func_name != Reg('rax'):
                movq_instr = Instr("movq", [func_name, Reg("rax")])
                tailjmp = TailJump(Reg("rax"), arity)
                return [movq_instr, tailjmp]
            case _:
                return super().patch_instr(i)

    def patch_instrs(self, instrs: list[instr]) -> list[instr]:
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
                raise Exception("error in patch_instructions_def: " + func_def)

    def patch_instructions(self, p: X86ProgramDefs) -> X86ProgramDefs:
        defs = []

        match p:
            case X86ProgramDefs(func_defs):
                for func_def in func_defs:
                    defs.append(self.patch_instructions_def(func_def))

        return X86ProgramDefs(defs)

    ###########################################################################
    # Prelude & Conclusion
    #################################################################
    def translate_tailjmps(self, inst: instr, conclusion) -> list[instr]:
        match inst:
            case TailJump(func_name, _):
                return conclusion + [IndirectJump(func_name)]
            case _:
                return [inst]

    def prelude_and_conclusion_def(self, func_def):
        match func_def:
            case FunctionDef(func_name, params, body, None, ret_type, None):
                # Push rbp to the stack and set rbp to current stack pointer
                prelude = [Instr('pushq', [Reg('rbp')]), Instr('movq', [Reg('rsp'), Reg('rbp')])]

                # push used callee saved registers in stack
                for callee_saved_register in self.funcs_used_callees[func_name]:
                    prelude.append(Instr('pushq', [callee_saved_register]))

                pushq_count = len(self.funcs_used_callees[func_name])
                total_stack_size = pushq_count*8  + self.funcs_stack_size[func_name]
                tmp_stack_size = total_stack_size if total_stack_size % 16 == 0 else total_stack_size + 8
                # pushq already makes -8
                tmp_stack_size -= pushq_count*8

                # Move the stack pointer rsp down
                if tmp_stack_size > 0:
                    prelude.append(Instr('subq', [Immediate(tmp_stack_size), Reg('rsp')]))

                if func_name == "main":
                    total_root_stack_used = sum([v for k, v in self.funcs_root_stack_size.items()])

                    if total_root_stack_used > 0:
                        # init garbage collector
                        prelude.append(Instr('movq', [Immediate(16384), Reg('rdi')]))
                        prelude.append(Instr('movq', [Immediate(16384), Reg('rsi')]))
                        prelude.append(Callq('initialize', 2))
                        prelude.append(Instr('movq', [x86_ast.Global('rootstack_begin'), Reg('r15')]))

                if self.funcs_root_stack_size[func_name] > 0:
                    # Initialize all entries in the root-stack frame to zero
                    for i in range(0, self.funcs_root_stack_size[func_name], 8):
                        prelude.append(Instr('movq', [Immediate(0), Deref("r15", i)]))

                    # Move the root stack pointer r15 up
                    prelude.append(Instr("addq", [Immediate(self.funcs_root_stack_size[func_name]), Reg("r15")]))

                # Jump to the start block
                prelude.append(Jump(func_name+'start'))

                conclusion = []

                # Move the stack pointer back up
                if tmp_stack_size > 0:
                    conclusion.append(Instr('addq', [Immediate(tmp_stack_size), Reg('rsp')]))

                # Restore the callee-saved registers by popping them from the stack
                for callee_saved_register in reversed(self.funcs_used_callees[func_name]):
                    conclusion.append(Instr('popq', [callee_saved_register]))

                # Move the root stack pointer back down
                if self.funcs_root_stack_size[func_name] > 0:
                    conclusion.append(Instr("subq", [Immediate(self.funcs_root_stack_size[func_name]), Reg("r15")]))

                # Restore rbp by popping it from the stack
                conclusion.append(Instr('popq', [Reg('rbp')]))

                # translate TailJmp
                new_body = {}
                for block_id, instrs in body.items():
                    new_instrs = []

                    for inst in instrs:
                        new_instrs += self.translate_tailjmps(inst, conclusion)

                    new_body[block_id] = new_instrs

                # Return to the caller with the retq
                conclusion.append(Instr('retq', []))

                new_blocks = new_body | {
                    func_name: prelude,
                    func_name+"conclusion": conclusion
                }

                return new_blocks
            case _:
                raise Exception("error in prelude_and_conclusion_def: " + func_def)

    def prelude_and_conclusion(self, p: X86ProgramDefs) -> X86Program:
        program_blocks = {}

        match p:
            case X86ProgramDefs(func_defs):
                for func_def in func_defs:
                    program_blocks = program_blocks | self.prelude_and_conclusion_def(func_def)

        return X86Program(program_blocks)

    ##################################################
    # Compiler
    ##################################################

    def compile(self, s: str, logging=False) -> X86Program:
        compiler_passes = {
            'shrink': self.shrink,
            'reveal_functions': self.reveal_functions,
            'limit_functions': self.limit_functions,
            'expose allocation': self.expose_allocation,
            'remove complex operands': self.remove_complex_operands,
            'explicate control': self.explicate_control,
            'select instructions': self.select_instructions,
            'assign homes': self.assign_homes,
            'patch instructions': self.patch_instructions,
            'prelude & conclusion': self.prelude_and_conclusion,
        }

        current_program = parse(s)

        if logging:
            print()
            print('==================================================')
            print(' Input program')
            print('==================================================')
            print()
            print(s)

        for pass_name, pass_fn in compiler_passes.items():
            current_program = pass_fn(current_program)

            if logging:
                print()
                print('==================================================')
                print(f' Output of pass: {pass_name}')
                print('==================================================')
                print()
                print(current_program)

        return current_program


##################################################
# Execute
##################################################

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python compiler.py <source filename>')
    else:
        file_name = sys.argv[1]
        with open(file_name) as f:
            print(f'Compiling program {file_name}...')

            try:
                program = f.read()
                compiler = Compiler()
                x86_program = compiler.compile(program, logging=True)

                with open(file_name + '.s', 'w') as output_file:
                    output_file.write(str(x86_program))

            except:
                print(
                    'Error during compilation! **************************************************'
                )
                import traceback

                traceback.print_exception(*sys.exc_info())
