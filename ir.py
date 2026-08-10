"""Small intermediate-representation nodes used by the compiler passes."""

from __future__ import annotations

import ast
from dataclasses import dataclass


# A 64-bit tuple header reserves bits 7-63 for field pointer flags.
MAX_TUPLE_ELEMENTS = 57


class Type:
    """Base class for source-language types."""


@dataclass(frozen=True)
class IntType(Type):
    def __str__(self) -> str:
        return "int"


@dataclass(frozen=True)
class BoolType(Type):
    def __str__(self) -> str:
        return "bool"


@dataclass(frozen=True)
class VoidType(Type):
    def __str__(self) -> str:
        return "None"


@dataclass(frozen=True)
class Bottom(Type):
    """Unknown type used while solving control-flow environments."""

    def __str__(self) -> str:
        return "unknown"


@dataclass(frozen=True)
class TupleType(Type):
    types: tuple[Type, ...]

    def __init__(self, types: list[Type] | tuple[Type, ...]):
        object.__setattr__(self, "types", tuple(types))

    def __str__(self) -> str:
        return "tuple[" + ", ".join(map(str, self.types)) + "]"


@dataclass(frozen=True)
class FunctionType(Type):
    parameter_types: tuple[Type, ...]
    return_type: Type

    def __init__(
        self,
        parameter_types: list[Type] | tuple[Type, ...],
        return_type: Type,
    ):
        object.__setattr__(self, "parameter_types", tuple(parameter_types))
        object.__setattr__(self, "return_type", return_type)

    def __str__(self) -> str:
        parameters = ", ".join(map(str, self.parameter_types))
        return f"Callable[[{parameters}], {self.return_type}]"


@dataclass
class CProgramDefs:
    definitions: list[ast.FunctionDef]


@dataclass
class Goto(ast.stmt):
    label: str


@dataclass
class Allocate(ast.expr):
    length: int
    ty: Type


@dataclass
class Collect(ast.stmt):
    size: int


@dataclass
class Begin(ast.expr):
    body: list[ast.stmt]
    result: ast.expr


@dataclass
class GlobalValue(ast.expr):
    name: str


@dataclass
class FunRef(ast.expr):
    name: str
    arity: int


@dataclass
class TailCall(ast.stmt):
    function: ast.expr
    arguments: list[ast.expr]


_name_id = 0


def generate_name(prefix: str) -> str:
    """Return a process-local name that cannot occur in parsed source."""

    global _name_id
    # A dot cannot occur in a Python identifier.  Using it here keeps compiler
    # temporaries and labels disjoint from every source-level name.
    name = f".{prefix.split('_', 1)[0]}_{_name_id}"
    _name_id += 1
    return name


def reset_name_counter() -> None:
    """Make repeated compilations deterministic."""

    global _name_id
    _name_id = 0
