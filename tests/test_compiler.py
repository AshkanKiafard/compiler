from __future__ import annotations

import textwrap
import unittest

from compiler import Compiler, CompilerError
from main import LinuxToolchain, WorkflowError, build_and_run


def source(program: str) -> str:
    return textwrap.dedent(program).strip() + "\n"


class CompilerTests(unittest.TestCase):
    def test_representative_language_features_compile(self) -> None:
        programs = [
            source(
                """
                x = 0
                while x < 5:
                    x = x + 1
                print(x if x == 5 else 0)
                """
            ),
            source(
                """
                inner = (20, 22)
                outer = (inner, 7)
                outer[0][1] = 23
                print(outer[0][0] + outer[0][1] - 1)
                print(len(outer))
                """
            ),
            source(
                """
                def fibonacci(n: int) -> int:
                    if n <= 1:
                        return n
                    else:
                        return fibonacci(n - 1) + fibonacci(n - 2)

                print(fibonacci(10))
                """
            ),
            source(
                """
                def apply(f: Callable[[int], int], value: int) -> int:
                    return f(value)

                def increment(value: int) -> int:
                    return value + 1

                print(apply(increment, 41))
                """
            ),
            source(
                """
                def sum_ten(a: int, b: int, c: int, d: int, e: int,
                            f: int, g: int, h: int, i: int, j: int) -> int:
                    return a + b + c + d + e + f + g + h + i + j

                print(sum_ten(1, 2, 3, 4, 5, 6, 7, 8, 9, 10))
                """
            ),
        ]

        for program in programs:
            with self.subTest(program=program):
                assembly = str(Compiler().compile(program))
                self.assertIn(".globl main", assembly)
                self.assertIn("callq initialize", assembly)

    def test_compiler_instance_can_be_reused(self) -> None:
        compiler = Compiler()
        first = compiler.compile(
            source(
                """
                def identity(value: int) -> int:
                    return value
                print(identity(42))
                """
            )
        )
        second = compiler.compile(
            source(
                """
                def increment(value: int) -> int:
                    return value + 1
                print(increment(41))
                """
            )
        )
        self.assertIn(".L.compiler.function.0:", str(first))
        self.assertIn(".L.compiler.function.0:", str(second))
        self.assertNotEqual(str(first), str(second))

    def test_invalid_call_arity_has_a_useful_error(self) -> None:
        with self.assertRaisesRegex(CompilerError, "expects 1 arguments, got 2"):
            Compiler().compile(
                source(
                    """
                    def identity(value: int) -> int:
                        return value
                    print(identity(1, 2))
                    """
                )
            )

    def test_tuple_len_does_not_modify_the_gc_header(self) -> None:
        assembly = str(Compiler().compile("value = (1, 2)\nprint(len(value))\n"))
        self.assertIn("sarq $1, %rax", assembly)
        self.assertNotIn("sarq $1, 0(%r11)", assembly)
        self.assertNotIn("salq $1, 0(%r11)", assembly)


class EndToEndTests(unittest.TestCase):
    def test_compile_link_execute_and_collect(self) -> None:
        try:
            LinuxToolchain.detect()
        except WorkflowError as error:
            self.skipTest(str(error))

        program = source(
            """
            index = 0
            pair = (0, 1)
            while index < 2000:
                pair = (index, index + 1)
                index = index + 1
            print(pair[1])
            """
        )
        output = build_and_run(str(Compiler().compile(program)))
        self.assertEqual("2000", output)

    def test_runtime_errors_identify_the_failed_stage(self) -> None:
        try:
            LinuxToolchain.detect()
        except WorkflowError as error:
            self.skipTest(str(error))

        assembly = str(Compiler().compile("print(input_int())\n"))
        with self.assertRaisesRegex(
            WorkflowError,
            r"(?s)program execution failed.*expected a signed 64-bit integer",
        ):
            build_and_run(assembly, "not-an-integer\n")


if __name__ == "__main__":
    unittest.main()
