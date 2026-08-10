from __future__ import annotations

import tempfile
import textwrap
import unittest
from pathlib import Path

from compiler import Compiler, ROOT_STACK_BYTES
from main import LinuxToolchain, WorkflowError, run_stage
from x86 import Callq, Deref, Immediate, Instr, Reg


ROOT = Path(__file__).resolve().parents[1]


def source(program: str) -> str:
    return textwrap.dedent(program).strip() + "\n"


class BackendRegressionTests(unittest.TestCase):
    def run_native(self, program: str, program_input: str = "") -> str:
        try:
            toolchain = LinuxToolchain.detect()
        except WorkflowError as error:
            self.skipTest(str(error))

        assembly = str(Compiler().compile(program))
        with tempfile.TemporaryDirectory(prefix="compiler-backend-test-") as directory:
            build = Path(directory)
            assembly_file = build / "program.s"
            runtime_object = build / "runtime.o"
            program_object = build / "program.o"
            executable = build / "program"
            assembly_file.write_text(assembly, encoding="utf-8", newline="\n")

            run_stage(
                "runtime compilation",
                toolchain.command(
                    "gcc",
                    "-std=c11",
                    "-O2",
                    "-m64",
                    "-c",
                    toolchain.path(ROOT / "runtime.c"),
                    "-o",
                    toolchain.path(runtime_object),
                ),
            )
            run_stage(
                "assembly",
                toolchain.command(
                    "gcc",
                    "-m64",
                    "-c",
                    toolchain.path(assembly_file),
                    "-o",
                    toolchain.path(program_object),
                ),
            )
            run_stage(
                "linking",
                toolchain.command(
                    "gcc",
                    "-m64",
                    toolchain.path(program_object),
                    toolchain.path(runtime_object),
                    "-o",
                    toolchain.path(executable),
                ),
            )
            result = run_stage(
                "program execution",
                toolchain.command(toolchain.path(executable)),
                program_input=program_input,
                timeout=10,
            )
            return result.stdout

    def test_spills_do_not_overlap_saved_callee_registers(self) -> None:
        program = source(
            """
            def f(a: int, b: int, c: int, d: int, e: int) -> int:
                x = input_int()
                return a + b + c + d + e + x

            k1 = 100
            k2 = 200
            k3 = 300
            k4 = 400
            k5 = 500
            k6 = 600
            f(1, 2, 3, 4, 5)
            print(k1)
            print(k2)
            print(k3)
            print(k4)
            print(k5)
            print(k6)
            """
        )
        self.assertEqual(
            "100200300400500600",
            self.run_native(program, "0\n"),
        )

    def test_main_preserves_r15_and_keeps_calls_aligned(self) -> None:
        program = Compiler().compile("value = (42,)\nprint(value[0])\n")
        prelude = program.blocks["main"]
        conclusion = program.blocks["mainconclusion"]

        self.assertIn("    pushq %r15", map(str, prelude))
        self.assertIn("    popq %r15", map(str, conclusion))
        root_restore = next(
            index
            for index, instruction in enumerate(conclusion)
            if str(instruction).endswith(", %r15")
        )
        r15_pop = next(
            index
            for index, instruction in enumerate(conclusion)
            if str(instruction) == "    popq %r15"
        )
        self.assertLess(root_restore, r15_pop)

        stack_mod_16 = 8
        for instruction in prelude:
            if isinstance(instruction, Callq):
                self.assertEqual(0, stack_mod_16)
                if instruction.function == "initialize":
                    break
            elif isinstance(instruction, Instr):
                if instruction.name == "pushq":
                    stack_mod_16 = (stack_mod_16 - 8) % 16
                elif instruction.name == "subq" and instruction.arguments[-1] == Reg("rsp"):
                    stack_mod_16 = (
                        stack_mod_16 - instruction.arguments[0].value
                    ) % 16
        self.assertIn(
            f"    movq ${ROOT_STACK_BYTES}, %rdi",
            map(str, prelude),
        )

    def test_patch_materializes_full_width_immediates(self) -> None:
        compiler = Compiler()
        value = 1 << 40

        for operation in ("addq", "subq", "cmpq", "andq", "xorq"):
            with self.subTest(operation=operation):
                patched = compiler.patch_instr(
                    Instr(operation, [Immediate(value), Reg("rbx")])
                )
                self.assertEqual("movabsq", patched[0].name)
                self.assertEqual(Reg("r11"), patched[0].arguments[-1])
                self.assertEqual(operation, patched[1].name)
                self.assertEqual(Reg("r11"), patched[1].arguments[0])

        memory_store = compiler.patch_instr(
            Instr("movq", [Immediate(value), Deref("r11", 0)])
        )
        self.assertEqual("movabsq", memory_store[0].name)
        self.assertEqual(Reg("rax"), memory_store[0].arguments[-1])
        self.assertEqual(Deref("r11", 0), memory_store[1].arguments[-1])

        destination_immediate = compiler.patch_instr(
            Instr("cmpq", [Reg("r11"), Immediate(value)])
        )
        self.assertEqual("movabsq", destination_immediate[0].name)
        self.assertEqual(Reg("rax"), destination_immediate[0].arguments[-1])
        self.assertEqual(
            (Reg("r11"), Reg("rax")),
            destination_immediate[1].arguments,
        )

    def test_full_width_arithmetic_comparison_and_tuple_tag_run(self) -> None:
        fields = ", ".join(["0"] * 56 + ["(42,)"])
        program = (
            "print(1 + 4294967296)\n"
            f"value = ({fields})\n"
            "print(value[56][0])\n"
            "print(1 if 1 < 4294967296 else 0)\n"
        )
        self.assertEqual("4294967297421", self.run_native(program))


if __name__ == "__main__":
    unittest.main()
