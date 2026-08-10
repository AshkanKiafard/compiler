from __future__ import annotations

import ast
import textwrap
import unittest

from compiler import Compiler, CompilerError
from type_checker import SourceTypeChecker, TypeCheckError


def source(program: str) -> str:
    return textwrap.dedent(program).strip() + "\n"


class FunctionAnnotationTests(unittest.TestCase):
    def test_builtin_names_cannot_be_function_names(self) -> None:
        for name in ("input_int", "print", "len"):
            with self.subTest(name=name), self.assertRaisesRegex(
                CompilerError,
                f"function name '{name}' is reserved for a compiler builtin",
            ):
                Compiler().compile(
                    source(
                        f"""
                        def {name}() -> int:
                            return 42

                        print(0)
                        """
                    )
                )

    def test_builtin_names_cannot_be_parameter_names(self) -> None:
        for name in ("input_int", "print", "len"):
            with self.subTest(name=name), self.assertRaisesRegex(
                CompilerError,
                f"parameter name '{name}' is reserved for a compiler builtin",
            ):
                Compiler().compile(
                    source(
                        f"""
                        def identity({name}: int) -> int:
                            return {name}

                        print(0)
                        """
                    )
                )

    def test_builtin_names_cannot_be_assignment_targets(self) -> None:
        for name in ("input_int", "print", "len"):
            with self.subTest(name=name), self.assertRaisesRegex(
                CompilerError,
                f"assignment target '{name}' is reserved for a compiler builtin",
            ):
                Compiler().compile(f"{name} = 42\nprint(0)\n")

    def test_missing_parameter_annotation_is_rejected(self) -> None:
        with self.assertRaisesRegex(
            CompilerError,
            "parameter 'value' in function 'identity' is missing a type annotation",
        ):
            Compiler().compile(
                source(
                    """
                    def identity(value) -> int:
                        return value

                    print(42)
                    """
                )
            )

    def test_missing_return_annotation_is_rejected(self) -> None:
        with self.assertRaisesRegex(
            CompilerError,
            "function 'identity' is missing a return annotation",
        ):
            Compiler().compile(
                source(
                    """
                    def identity(value: int):
                        return value

                    print(42)
                    """
                )
            )

    def test_explicit_none_return_annotation_is_accepted(self) -> None:
        program = source(
            """
            def announce() -> None:
                print(42)

            announce()
            """
        )
        SourceTypeChecker().check(ast.parse(program))
        self.assertIn(".globl main", str(Compiler().compile(program)))

    def test_non_void_function_must_return_on_every_path(self) -> None:
        with self.assertRaisesRegex(
            CompilerError, "does not return on every path"
        ):
            Compiler().compile(
                source(
                    """
                    def incomplete(value: int) -> int:
                        if value > 0:
                            return value

                    print(0)
                    """
                )
            )

    def test_early_return_can_fall_through_to_a_later_return(self) -> None:
        program = source(
            """
            def absolute(value: int) -> int:
                if value < 0:
                    return -value
                return value

            print(absolute(-42))
            """
        )
        self.assertIn(".globl main", str(Compiler().compile(program)))

    def test_none_is_not_a_runtime_expression(self) -> None:
        with self.assertRaisesRegex(
            TypeCheckError,
            "None is only supported in function return annotations",
        ):
            SourceTypeChecker().check(ast.parse("value = None\n"))


class DefiniteAssignmentTests(unittest.TestCase):
    def test_if_exposes_name_assigned_in_both_branches(self) -> None:
        program = source(
            """
            flag = True
            if flag:
                chosen = 40
            else:
                chosen = 41
            print(chosen + 2)
            """
        )
        self.assertIn(".globl main", str(Compiler().compile(program)))

    def test_if_does_not_expose_name_assigned_in_one_branch(self) -> None:
        with self.assertRaisesRegex(CompilerError, "undefined name 'chosen'"):
            Compiler().compile(
                source(
                    """
                    flag = True
                    if flag:
                        chosen = 42
                    else:
                        print(0)
                    print(chosen)
                    """
                )
            )

    def test_if_branches_are_checked_independently(self) -> None:
        with self.assertRaisesRegex(CompilerError, "undefined name 'chosen'"):
            Compiler().compile(
                source(
                    """
                    flag = True
                    if flag:
                        chosen = 42
                    else:
                        print(chosen)
                    """
                )
            )

    def test_if_requires_matching_types_for_new_shared_name(self) -> None:
        with self.assertRaisesRegex(CompilerError, "expected int, got bool"):
            Compiler().compile(
                source(
                    """
                    flag = True
                    if flag:
                        chosen = 42
                    else:
                        chosen = False
                    print(0)
                    """
                )
            )

    def test_while_does_not_make_body_only_assignment_definite(self) -> None:
        with self.assertRaisesRegex(CompilerError, "undefined name 'chosen'"):
            Compiler().compile(
                source(
                    """
                    keep_going = False
                    while keep_going:
                        chosen = 42
                    print(chosen)
                    """
                )
            )

    def test_while_can_update_an_existing_name(self) -> None:
        program = source(
            """
            value = 0
            while value < 5:
                value = value + 1
            print(value)
            """
        )
        self.assertIn(".globl main", str(Compiler().compile(program)))

    def test_source_checker_rejects_while_else(self) -> None:
        program = ast.parse(
            source(
                """
                while False:
                    print(0)
                else:
                    print(1)
                """
            )
        )
        with self.assertRaisesRegex(
            TypeCheckError, "while-else statements are not supported"
        ):
            SourceTypeChecker().check(program)


if __name__ == "__main__":
    unittest.main()
