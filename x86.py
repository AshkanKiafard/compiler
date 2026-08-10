"""Typed x86-64 assembly nodes and GNU/AT&T syntax rendering."""

from __future__ import annotations

import ast
from dataclasses import dataclass
from typing import Iterable

class Instruction:
    pass


class Argument:
    pass


class Location(Argument):
    pass


@dataclass
class X86Program:
    blocks: dict[str, list[Instruction]]

    def __str__(self) -> str:
        lines = ["\t.text"]
        for label, instructions in self.blocks.items():
            if label == "main":
                lines.append(f"\t.globl {label}")
            lines.extend(("\t.align 16", f"{label}:"))
            lines.extend(str(instruction) for instruction in instructions)
            lines.append("")
        lines.append('\t.section .note.GNU-stack,"",@progbits')
        return "\n".join(lines) + "\n"


@dataclass
class X86ProgramDefs:
    definitions: list[ast.FunctionDef]


@dataclass(frozen=True, eq=False)
class Instr(Instruction):
    name: str
    arguments: tuple[Argument, ...]

    def __init__(self, name: str, arguments: Iterable[Argument]):
        object.__setattr__(self, "name", name)
        object.__setattr__(self, "arguments", tuple(arguments))

    def __str__(self) -> str:
        operands = ", ".join(map(str, self.arguments))
        return f"    {self.name}{(' ' + operands) if operands else ''}"


@dataclass(frozen=True, eq=False)
class Callq(Instruction):
    function: str
    arity: int

    def __str__(self) -> str:
        return f"    callq {self.function}"


@dataclass(frozen=True, eq=False)
class IndirectCallq(Instruction):
    function: Argument
    arity: int

    def __str__(self) -> str:
        return f"    callq *{self.function}"


@dataclass(frozen=True, eq=False)
class JumpIf(Instruction):
    condition_code: str
    label: str

    def __str__(self) -> str:
        return f"    j{self.condition_code} {self.label}"


@dataclass(frozen=True, eq=False)
class Jump(Instruction):
    label: str

    def __str__(self) -> str:
        return f"    jmp {self.label}"


@dataclass(frozen=True, eq=False)
class IndirectJump(Instruction):
    target: Location

    def __str__(self) -> str:
        return f"    jmp *{self.target}"


@dataclass(frozen=True, eq=False)
class TailJump(Instruction):
    function: Argument
    arity: int

    def __str__(self) -> str:
        return f"    tailjmp {self.function}"


@dataclass(frozen=True)
class Variable(Location):
    name: str

    def __str__(self) -> str:
        return self.name


@dataclass(frozen=True)
class Immediate(Argument):
    value: int

    def __str__(self) -> str:
        return f"${self.value}"


@dataclass(frozen=True)
class Reg(Location):
    name: str

    def __str__(self) -> str:
        return f"%{self.name}"


@dataclass(frozen=True)
class ByteReg(Reg):
    pass


@dataclass(frozen=True)
class Deref(Argument):
    register: str
    offset: int

    def __str__(self) -> str:
        return f"{self.offset}(%{self.register})"


@dataclass(frozen=True)
class Global(Argument):
    name: str

    def __str__(self) -> str:
        return f"{self.name}(%rip)"
