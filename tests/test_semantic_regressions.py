from __future__ import annotations

import textwrap
import unittest

from compiler import Compiler, CompilerError
from main import LinuxToolchain, WorkflowError, build_and_run


def source(program: str) -> str:
    return textwrap.dedent(program).strip() + "\n"


class NativeSemanticRegressions(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        try:
            LinuxToolchain.detect()
        except WorkflowError as error:
            raise unittest.SkipTest(str(error)) from error

    def run_source(self, program: str, program_input: str = "") -> str:
        assembly = str(Compiler().compile(source(program)))
        return build_and_run(assembly, program_input)

    def test_high_arity_calls_and_function_values(self) -> None:
        output = self.run_source(
            """
            def first(a: int, b: int, c: int, d: int, e: int,
                      f: int, g: int) -> int:
                return a

            def sum_seven(a: int, b: int, c: int, d: int, e: int,
                          f: int, g: int) -> int:
                return a + b + c + d + e + f + g

            def invoke(fn: Callable[[int, int, int, int, int, int, int], int],
                       a: int, b: int, c: int, d: int, e: int,
                       f: int, g: int) -> int:
                return fn(a, b, c, d, e, f, g)

            def add_one(value: int) -> int:
                return value + 1

            def add_two(value: int) -> int:
                return value + 2

            def apply(add_one: Callable[[int], int], value: int) -> int:
                return add_one(value)

            def announce(value: int) -> None:
                print(value)

            def invoke_action(
                action: Callable[[int], None], value: int
            ) -> None:
                action(value)

            chosen = add_one
            chosen = add_two
            print(first(input_int(), input_int(), input_int(), input_int(),
                        input_int(), input_int(), input_int()))
            print(invoke(sum_seven, 1, 2, 3, 4, 5, 6, 7))
            print(apply(add_two, 40))
            print(chosen(40))
            announce(8)
            invoke_action(announce, 8)
            """,
            "1\n2\n3\n4\n5\n6\n7\n",
        )
        self.assertEqual("128424288", output)

    def test_effect_order_loop_tests_builtins_and_name_hygiene(self) -> None:
        output = self.run_source(
            """
            def read() -> int:
                return input_int()

            def size(value: tuple[int, int]) -> int:
                return len(value)

            tmp_0 = 41
            left = (input_int() == 1) and False
            print(input_int())
            right = (input_int() == 0) or True
            print(input_int())

            count = 0
            while count < input_int():
                count = count + 1
            print(count)

            print(read())
            value = (0,)
            value[0] = input_int()
            print(value[0])
            print(tmp_0 + input_int())
            print(size((1, 2)))
            print(1 if True and (True and False) else 0)
            """,
            "1\n42\n0\n43\n2\n0\n44\n45\n1\n",
        )
        self.assertEqual("4243144454220", output)

    def test_large_values_headers_and_internal_labels(self) -> None:
        zeros = ", ".join("0" for _ in range(25))
        output = self.run_source(
            f"""
            def choose(flag: bool) -> int:
                if flag:
                    return 1
                return 0

            def choosestart() -> int:
                return 41

            def initialize() -> int:
                return 7

            inner = (42,)
            wide = ({zeros}, inner)
            print(wide[25][0])
            print(1 + 4294967296)
            print(choose(True) + choosestart())
            print(initialize())
            """
        )
        self.assertEqual("424294967297427", output)

    def test_deep_recursion_keeps_tuple_roots_valid(self) -> None:
        output = self.run_source(
            """
            def recurse(depth: int) -> int:
                current = (depth,)
                if depth == 0:
                    return current[0]
                else:
                    return recurse(depth - 1) + current[0] - depth

            print(recurse(2050))
            """
        )
        self.assertEqual("0", output)


class SourceErrorRegressions(unittest.TestCase):
    def test_rejects_runtime_none_and_while_else(self) -> None:
        with self.assertRaisesRegex(CompilerError, "None is only supported"):
            Compiler().compile("value = None\n")
        with self.assertRaisesRegex(CompilerError, "while-else is not supported"):
            Compiler().compile(
                "count = 0\nwhile count < 1:\n count = count + 1\nelse:\n print(1)\n"
            )

    def test_rejects_out_of_range_integer_literal(self) -> None:
        with self.assertRaisesRegex(CompilerError, "outside signed 64-bit range"):
            Compiler().compile(f"print({1 << 63})\n")


if __name__ == "__main__":
    unittest.main()
