"""Type checking for the supported source and control-flow languages."""

from __future__ import annotations

import ast
import copy

from ir import (
    Allocate,
    Begin,
    BoolType,
    Bottom,
    Collect,
    CProgramDefs,
    FunctionType,
    FunRef,
    GlobalValue,
    Goto,
    IntType,
    MAX_TUPLE_ELEMENTS,
    TailCall,
    TupleType,
    Type,
    VoidType,
)


class TypeCheckError(ValueError):
    pass


RESERVED_IDENTIFIERS = frozenset({"input_int", "print", "len"})
MIN_INT64 = -(1 << 63)
MAX_INT64 = (1 << 63) - 1


def _node(node: object) -> str:
    if isinstance(node, ast.AST):
        return ast.dump(node, include_attributes=False)
    return repr(node)


class SourceTypeChecker:
    """Check and annotate the typed Python subset accepted by the compiler."""

    @staticmethod
    def reject_reserved_identifier(name: str, role: str) -> None:
        if name in RESERVED_IDENTIFIERS:
            raise TypeCheckError(
                f"{role} {name!r} is reserved for a compiler builtin"
            )

    def check_equal(self, expected: Type, actual: Type, node: object) -> None:
        if isinstance(expected, Bottom) or isinstance(actual, Bottom):
            return
        if isinstance(expected, TupleType) and isinstance(actual, TupleType):
            if len(expected.types) != len(actual.types):
                self.fail(expected, actual, node)
            for expected_item, actual_item in zip(expected.types, actual.types):
                self.check_equal(expected_item, actual_item, node)
            return
        if isinstance(expected, FunctionType) and isinstance(actual, FunctionType):
            if len(expected.parameter_types) != len(actual.parameter_types):
                self.fail(expected, actual, node)
            for expected_param, actual_param in zip(
                expected.parameter_types, actual.parameter_types
            ):
                self.check_equal(expected_param, actual_param, node)
            self.check_equal(expected.return_type, actual.return_type, node)
            return
        if expected != actual:
            self.fail(expected, actual, node)

    @staticmethod
    def fail(expected: Type, actual: Type, node: object) -> None:
        raise TypeCheckError(
            f"expected {expected}, got {actual} in {_node(node)}"
        )

    def parse_annotation(self, annotation: object) -> Type:
        if isinstance(annotation, Type):
            return annotation
        if annotation is int:
            return IntType()
        if annotation is bool:
            return BoolType()
        if annotation is type(None):
            return VoidType()
        if annotation is None:
            raise TypeCheckError("missing type annotation")
        match annotation:
            case ast.Name(id="int"):
                return IntType()
            case ast.Name(id="bool"):
                return BoolType()
            case ast.Name(id="None") | ast.Constant(value=None):
                return VoidType()
            case ast.Subscript(value=ast.Name(id="tuple"), slice=ast.Tuple(elts=items)):
                return TupleType([self.parse_annotation(item) for item in items])
            case ast.Subscript(value=ast.Name(id="tuple"), slice=item):
                return TupleType([self.parse_annotation(item)])
            case ast.Subscript(
                value=ast.Name(id="Callable"),
                slice=ast.Tuple(elts=[parameters, result]),
            ) if isinstance(parameters, (ast.List, ast.Tuple)):
                return FunctionType(
                    [self.parse_annotation(item) for item in parameters.elts],
                    self.parse_annotation(result),
                )
            case _:
                raise TypeCheckError(
                    "unsupported type annotation: " + _node(annotation)
                )

    def normalize_function_signature(
        self,
        name: str,
        parameters: ast.arguments | list[tuple[str, Type]],
        return_annotation: object,
    ) -> tuple[list[tuple[str, Type]], Type]:
        self.reject_reserved_identifier(name, "function name")
        if isinstance(parameters, ast.arguments):
            if (
                parameters.posonlyargs
                or parameters.kwonlyargs
                or parameters.vararg
                or parameters.kwarg
                or parameters.defaults
                or parameters.kw_defaults
            ):
                raise TypeCheckError(
                    f"function {name!r} uses unsupported parameters"
                )
            normalized_parameters = []
            for parameter in parameters.args:
                self.reject_reserved_identifier(
                    parameter.arg, "parameter name"
                )
                if parameter.annotation is None:
                    raise TypeCheckError(
                        f"parameter {parameter.arg!r} in function {name!r} "
                        "is missing a type annotation"
                    )
                normalized_parameters.append(
                    (parameter.arg, self.parse_annotation(parameter.annotation))
                )
        else:
            normalized_parameters = []
            for parameter_name, parameter_type in parameters:
                self.reject_reserved_identifier(
                    parameter_name, "parameter name"
                )
                normalized_parameters.append(
                    (parameter_name, self.parse_annotation(parameter_type))
                )

        if return_annotation is None:
            raise TypeCheckError(
                f"function {name!r} is missing a return annotation"
            )
        normalized_return = self.parse_annotation(return_annotation)

        parameter_names = [parameter_name for parameter_name, _ in normalized_parameters]
        if len(parameter_names) != len(set(parameter_names)):
            raise TypeCheckError(f"duplicate parameter in function {name!r}")
        return normalized_parameters, normalized_return

    def merge_branch_environments(
        self,
        env: dict[str, Type],
        body_env: dict[str, Type],
        other_env: dict[str, Type],
        node: ast.If,
    ) -> None:
        new_in_both = (body_env.keys() & other_env.keys()) - env.keys()
        for name in sorted(new_in_both):
            self.check_equal(body_env[name], other_env[name], node)
            env[name] = body_env[name]

    def check_expression(self, expression: ast.expr, env: dict[str, Type]) -> Type:
        match expression:
            case None | ast.Constant(value=None):
                raise TypeCheckError(
                    "None is only supported in function return annotations"
                )
            case FunRef(name, _):
                try:
                    return env[name]
                except KeyError as error:
                    raise TypeCheckError(f"unknown function {name!r}") from error
            case ast.Constant(value=value) if isinstance(value, bool):
                return BoolType()
            case ast.Constant(value=value) if isinstance(value, int):
                if not MIN_INT64 <= value <= MAX_INT64:
                    raise TypeCheckError(
                        f"integer literal {value} is outside signed 64-bit range"
                    )
                return IntType()
            case ast.Name(id=name):
                try:
                    return env[name]
                except KeyError as error:
                    raise TypeCheckError(f"undefined name {name!r}") from error
            case ast.BinOp(left=left, op=(ast.Add() | ast.Sub()), right=right):
                self.check_equal(IntType(), self.check_expression(left, env), left)
                self.check_equal(IntType(), self.check_expression(right, env), right)
                return IntType()
            case ast.UnaryOp(op=ast.USub(), operand=operand):
                self.check_equal(
                    IntType(), self.check_expression(operand, env), operand
                )
                return IntType()
            case ast.UnaryOp(op=ast.Not(), operand=operand):
                self.check_equal(
                    BoolType(), self.check_expression(operand, env), operand
                )
                return BoolType()
            case ast.BoolOp(values=values):
                if len(values) != 2:
                    raise TypeCheckError(
                        "and/or expressions must contain exactly two operands"
                    )
                for value in values:
                    self.check_equal(
                        BoolType(), self.check_expression(value, env), value
                    )
                return BoolType()
            case ast.Compare(left=left, ops=[operator], comparators=[right]):
                if not isinstance(
                    operator,
                    (
                        ast.Eq,
                        ast.NotEq,
                        ast.Is,
                        ast.Lt,
                        ast.LtE,
                        ast.Gt,
                        ast.GtE,
                    ),
                ):
                    raise TypeCheckError(
                        f"unsupported comparison operator {type(operator).__name__}"
                    )
                left_type = self.check_expression(left, env)
                right_type = self.check_expression(right, env)
                if isinstance(operator, (ast.Eq, ast.NotEq, ast.Is)):
                    self.check_equal(left_type, right_type, expression)
                else:
                    self.check_equal(IntType(), left_type, left)
                    self.check_equal(IntType(), right_type, right)
                return BoolType()
            case ast.Compare():
                raise TypeCheckError("chained comparisons are not supported")
            case ast.IfExp(test=test, body=body, orelse=otherwise):
                self.check_equal(BoolType(), self.check_expression(test, env), test)
                body_type = self.check_expression(body, env)
                other_type = self.check_expression(otherwise, env)
                self.check_equal(body_type, other_type, expression)
                return body_type
            case ast.Tuple(elts=items, ctx=ast.Load()):
                if len(items) > MAX_TUPLE_ELEMENTS:
                    raise TypeCheckError(
                        f"tuples may contain at most {MAX_TUPLE_ELEMENTS} items"
                    )
                tuple_type = TupleType(
                    [self.check_expression(item, env) for item in items]
                )
                expression.has_type = tuple_type
                return tuple_type
            case ast.Subscript(
                value=tuple_expression,
                slice=ast.Constant(value=index),
                ctx=ast.Load(),
            ) if (
                isinstance(index, int)
                and not isinstance(index, bool)
                and index >= 0
            ):
                tuple_type = self.check_expression(tuple_expression, env)
                if not isinstance(tuple_type, TupleType):
                    raise TypeCheckError(
                        f"subscript requires a tuple, got {tuple_type}"
                    )
                try:
                    return tuple_type.types[index]
                except IndexError as error:
                    raise TypeCheckError(
                        f"tuple index {index} is out of range"
                    ) from error
            case ast.Subscript():
                raise TypeCheckError("only constant tuple indexes are supported")
            case ast.Call(func=ast.Name(id="input_int"), args=[]):
                return IntType()
            case ast.Call(func=ast.Name(id="len"), args=[tuple_expression]):
                tuple_type = self.check_expression(tuple_expression, env)
                if isinstance(tuple_type, Bottom):
                    return tuple_type
                if not isinstance(tuple_type, TupleType):
                    raise TypeCheckError(f"len requires a tuple, got {tuple_type}")
                return IntType()
            case ast.Call(func=function, args=arguments, keywords=[]):
                function_type = self.check_expression(function, env)
                if not isinstance(function_type, FunctionType):
                    raise TypeCheckError(f"cannot call value of type {function_type}")
                if len(arguments) != len(function_type.parameter_types):
                    raise TypeCheckError(
                        f"call expects {len(function_type.parameter_types)} arguments, "
                        f"got {len(arguments)}"
                    )
                for argument, parameter_type in zip(
                    arguments, function_type.parameter_types
                ):
                    self.check_equal(
                        parameter_type,
                        self.check_expression(argument, env),
                        argument,
                    )
                return function_type.return_type
            case ast.Call():
                raise TypeCheckError("keyword arguments are not supported")
            case Begin(body=statements, result=result):
                self.check_statements(statements, env)
                return self.check_expression(result, env)
            case GlobalValue():
                return IntType()
            case Allocate(ty=tuple_type) if isinstance(tuple_type, TupleType):
                expression.has_type = tuple_type
                return tuple_type
            case Allocate(ty=other_type):
                raise TypeCheckError(
                    f"allocation requires a tuple type, got {other_type}"
                )
            case _:
                raise TypeCheckError(
                    "unsupported expression: " + _node(expression)
                )

    def check_statements(
        self,
        statements: list[ast.stmt],
        env: dict[str, Type],
        expected_return: Type | None = None,
    ) -> bool:
        """Check a statement sequence and report whether every path returns."""

        if not statements:
            return False

        statement, rest = statements[0], statements[1:]
        match statement:
            case ast.FunctionDef(
                name=name,
                args=parameters,
                body=body,
                returns=return_annotation,
            ):
                local_env = dict(env)
                normalized_parameters, normalized_return = (
                    self.normalize_function_signature(
                        name, parameters, return_annotation
                    )
                )
                if isinstance(parameters, ast.arguments):
                    statement.args = normalized_parameters
                    statement.returns = normalized_return
                local_env.update(normalized_parameters)
                definitely_returns = self.check_statements(
                    body, local_env, normalized_return
                )
                if not definitely_returns and not isinstance(
                    normalized_return, VoidType
                ):
                    raise TypeCheckError(
                        f"function {name!r} does not return on every path"
                    )
                return self.check_statements(rest, env, expected_return)
            case ast.Return(value=value):
                if expected_return is None:
                    raise TypeCheckError("return outside a function")
                if value is None or (
                    isinstance(value, ast.Constant) and value.value is None
                ):
                    actual_return = VoidType()
                else:
                    actual_return = self.check_expression(value, env)
                self.check_equal(expected_return, actual_return, statement)
                return True
            case Collect():
                return self.check_statements(rest, env, expected_return)
            case ast.Assign(
                targets=[
                    ast.Subscript(
                        value=tuple_expression,
                        slice=ast.Constant(value=index),
                        ctx=ast.Store(),
                    )
                ],
                value=value,
            ) if (
                isinstance(index, int)
                and not isinstance(index, bool)
                and index >= 0
            ):
                tuple_type = self.check_expression(tuple_expression, env)
                if not isinstance(tuple_type, (TupleType, Bottom)):
                    raise TypeCheckError(
                        f"subscript assignment requires a tuple, got {tuple_type}"
                    )
                if isinstance(tuple_type, TupleType):
                    try:
                        item_type = tuple_type.types[index]
                    except IndexError as error:
                        raise TypeCheckError(
                            f"tuple index {index} is out of range"
                        ) from error
                    self.check_equal(
                        item_type, self.check_expression(value, env), statement
                    )
                return self.check_statements(rest, env, expected_return)
            case ast.Assign(targets=[ast.Name(id=name)], value=value):
                self.reject_reserved_identifier(name, "assignment target")
                value_type = self.check_expression(value, env)
                if name in env:
                    self.check_equal(env[name], value_type, statement)
                else:
                    env[name] = value_type
                return self.check_statements(rest, env, expected_return)
            case ast.Expr(value=ast.Call(func=ast.Name(id="print"), args=[value])):
                self.check_equal(
                    IntType(), self.check_expression(value, env), statement
                )
                return self.check_statements(rest, env, expected_return)
            case ast.Expr(value=value):
                self.check_expression(value, env)
                return self.check_statements(rest, env, expected_return)
            case ast.If(test=test, body=body, orelse=otherwise):
                self.check_equal(BoolType(), self.check_expression(test, env), test)
                body_env = dict(env)
                other_env = dict(env)
                body_returns = self.check_statements(
                    body, body_env, expected_return
                )
                other_returns = self.check_statements(
                    otherwise, other_env, expected_return
                )
                if body_returns and other_returns:
                    return True
                if body_returns:
                    env.clear()
                    env.update(other_env)
                elif other_returns:
                    env.clear()
                    env.update(body_env)
                else:
                    self.merge_branch_environments(
                        env, body_env, other_env, statement
                    )
                return self.check_statements(rest, env, expected_return)
            case ast.While(orelse=otherwise) if otherwise:
                raise TypeCheckError("while-else statements are not supported")
            case ast.While(test=test, body=body, orelse=[]):
                self.check_equal(BoolType(), self.check_expression(test, env), test)
                self.check_statements(body, dict(env), expected_return)
                return self.check_statements(rest, env, expected_return)
            case _:
                raise TypeCheckError(
                    "unsupported statement: " + _node(statement)
                )

    def check(self, module: ast.Module) -> None:
        env: dict[str, Type] = {}
        for statement in module.body:
            if isinstance(statement, ast.FunctionDef):
                if statement.name in env:
                    raise TypeCheckError(
                        f"duplicate function name {statement.name!r}"
                    )
                parameters, return_type = self.normalize_function_signature(
                    statement.name, statement.args, statement.returns
                )
                env[statement.name] = FunctionType(
                    [parameter_type for _, parameter_type in parameters],
                    return_type,
                )
        self.check_statements(module.body, env)
        module.var_types = env


class ControlTypeChecker:
    """Check the explicit-control IR and attach allocator environments."""

    def check_equal(self, expected: Type, actual: Type, node: object) -> None:
        SourceTypeChecker().check_equal(expected, actual, node)

    @staticmethod
    def combine(first: Type, second: Type) -> Type:
        if isinstance(first, Bottom):
            return second
        if isinstance(second, Bottom):
            return first
        return first

    def check_atom(self, expression: ast.expr, env: dict[str, Type]) -> Type:
        match expression:
            case ast.Name(id=name):
                result = env.get(name, Bottom())
                env[name] = result
                return result
            case ast.Constant(value=value) if isinstance(value, bool):
                return BoolType()
            case ast.Constant(value=value) if isinstance(value, int):
                return IntType()
            case GlobalValue():
                return IntType()
            case _:
                raise TypeCheckError("expected an atomic value: " + _node(expression))

    def check_expression(self, expression: ast.expr, env: dict[str, Type]) -> Type:
        match expression:
            case ast.Name() | ast.Constant(value=int() | bool()) | GlobalValue():
                return self.check_atom(expression, env)
            case ast.BinOp(left=left, op=(ast.Add() | ast.Sub()), right=right):
                self.check_equal(IntType(), self.check_atom(left, env), left)
                self.check_equal(IntType(), self.check_atom(right, env), right)
                return IntType()
            case ast.UnaryOp(op=ast.USub(), operand=operand):
                self.check_equal(IntType(), self.check_atom(operand, env), operand)
                return IntType()
            case ast.UnaryOp(op=ast.Not(), operand=operand):
                self.check_equal(
                    BoolType(), self.check_expression(operand, env), operand
                )
                return BoolType()
            case ast.Compare(left=left, ops=[operator], comparators=[right]):
                left_type = self.check_expression(left, env)
                right_type = self.check_expression(right, env)
                if isinstance(operator, (ast.Eq, ast.NotEq, ast.Is)):
                    self.check_equal(left_type, right_type, expression)
                else:
                    self.check_equal(IntType(), left_type, left)
                    self.check_equal(IntType(), right_type, right)
                return BoolType()
            case ast.Call(func=ast.Name(id="input_int"), args=[]):
                return IntType()
            case ast.Call(func=ast.Name(id="len"), args=[tuple_expression]):
                tuple_type = self.check_atom(tuple_expression, env)
                if isinstance(tuple_type, Bottom):
                    return tuple_type
                if not isinstance(tuple_type, TupleType):
                    raise TypeCheckError(f"len requires a tuple, got {tuple_type}")
                return IntType()
            case ast.Call(func=function, args=arguments):
                function_type = self.check_expression(function, env)
                if isinstance(function_type, Bottom):
                    return function_type
                if not isinstance(function_type, FunctionType):
                    raise TypeCheckError(f"cannot call value of type {function_type}")
                if len(arguments) != len(function_type.parameter_types):
                    raise TypeCheckError(
                        f"call expects {len(function_type.parameter_types)} arguments, "
                        f"got {len(arguments)}"
                    )
                for argument, parameter_type in zip(
                    arguments, function_type.parameter_types
                ):
                    self.check_equal(
                        parameter_type,
                        self.check_expression(argument, env),
                        argument,
                    )
                return function_type.return_type
            case Begin(body=statements, result=result):
                self.check_statements(statements, env)
                return self.check_expression(result, env)
            case Allocate(ty=ty):
                return ty
            case ast.Subscript(
                value=tuple_expression,
                slice=ast.Constant(value=index),
                ctx=ast.Load(),
            ) if (
                isinstance(index, int)
                and not isinstance(index, bool)
                and index >= 0
            ):
                tuple_type = self.check_atom(tuple_expression, env)
                if isinstance(tuple_type, Bottom):
                    return tuple_type
                if not isinstance(tuple_type, TupleType):
                    raise TypeCheckError(f"subscript requires a tuple, got {tuple_type}")
                try:
                    return tuple_type.types[index]
                except IndexError as error:
                    raise TypeCheckError(
                        f"tuple index {index} is out of range"
                    ) from error
            case FunRef(name, _):
                return env[name]
            case _:
                raise TypeCheckError(
                    "unsupported control expression: " + _node(expression)
                )

    def check_statement(self, statement: ast.stmt, env: dict[str, Type]) -> None:
        match statement:
            case Collect():
                return
            case ast.Assign(
                targets=[
                    ast.Subscript(
                        value=tuple_expression,
                        slice=ast.Constant(value=index),
                        ctx=ast.Store(),
                    )
                ],
                value=value,
            ) if (
                isinstance(index, int)
                and not isinstance(index, bool)
                and index >= 0
            ):
                tuple_type = self.check_expression(tuple_expression, env)
                value_type = self.check_expression(value, env)
                if isinstance(tuple_type, Bottom):
                    return
                if not isinstance(tuple_type, TupleType):
                    raise TypeCheckError(
                        f"subscript assignment requires a tuple, got {tuple_type}"
                    )
                self.check_equal(tuple_type.types[index], value_type, statement)
            case ast.Assign(targets=[ast.Name(id=name)], value=value):
                value_type = self.check_expression(value, env)
                old_type = env.get(name, Bottom())
                self.check_equal(old_type, value_type, statement)
                env[name] = self.combine(value_type, old_type)
            case ast.Expr(value=ast.Call(func=ast.Name(id="print"), args=[value])):
                self.check_equal(
                    IntType(), self.check_expression(value, env), statement
                )
            case ast.Expr(value=value):
                self.check_expression(value, env)
            case _:
                raise TypeCheckError(
                    "unsupported control statement: " + _node(statement)
                )

    def check_statements(
        self, statements: list[ast.stmt], env: dict[str, Type]
    ) -> None:
        for statement in statements:
            self.check_statement(statement, env)

    def check_tail(self, tail: ast.stmt, env: dict[str, Type]) -> Type | None:
        match tail:
            case ast.If(
                test=ast.Compare(left=left, ops=[_], comparators=[right]),
                body=[Goto()],
                orelse=[Goto()],
            ):
                self.check_equal(
                    self.check_expression(left, env),
                    self.check_expression(right, env),
                    tail,
                )
                return None
            case Goto():
                return None
            case ast.Return(value=value):
                return self.check_expression(value, env)
            case TailCall(function, arguments):
                return self.check_expression(
                    ast.Call(func=function, args=arguments, keywords=[]), env
                )
            case _:
                raise TypeCheckError("unsupported control tail: " + _node(tail))

    def check_definition(
        self, definition: ast.FunctionDef, global_env: dict[str, Type]
    ) -> None:
        local_env = dict(global_env)
        local_env.update(definition.args)
        while True:
            previous = copy.deepcopy(local_env)
            for statements in definition.body.values():
                if not statements:
                    continue
                self.check_statements(statements[:-1], local_env)
                return_type = self.check_tail(statements[-1], local_env)
                if return_type is not None:
                    self.check_equal(definition.returns, return_type, statements[-1])
            if local_env == previous:
                break
        definition.var_types = local_env

    def check(self, program: CProgramDefs) -> None:
        global_env: dict[str, Type] = {}
        for definition in program.definitions:
            global_env[definition.name] = FunctionType(
                [ty for _, ty in definition.args], definition.returns
            )
        for definition in program.definitions:
            self.check_definition(definition, global_env)
