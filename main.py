"""Edit SOURCE below, then run `python main.py`."""

from __future__ import annotations

import os
import platform
import shlex
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

from compiler import Compiler, CompilerError


SOURCE = """
def apply(f: Callable[[int, int], int], left: int, right: int) -> int:
    return f(left, right)

def mult(left: int, right: int) -> int:
    result = 0
    count = 0
    while count < right:
        result = result + left
        count = count + 1
    return result

values = (6, 7)
print(apply(mult, values[0], values[1]))
"""

# Text supplied to input_int(), if the source program calls it.
PROGRAM_INPUT = ""


ROOT = Path(__file__).resolve().parent
BUILD_DIR = ROOT / "build"
ASSEMBLY_FILE = BUILD_DIR / "program.s"
RUNTIME_OBJECT = BUILD_DIR / "runtime.o"
PROGRAM_OBJECT = BUILD_DIR / "program.o"
EXECUTABLE = BUILD_DIR / "program"


class WorkflowError(RuntimeError):
    pass


@dataclass(frozen=True)
class LinuxToolchain:
    """Run the ELF/SysV toolchain directly or through WSL on Windows."""

    wsl_distribution: str | None = None

    @classmethod
    def detect(cls) -> "LinuxToolchain":
        if os.name == "nt":
            if shutil.which("wsl.exe") is None:
                raise WorkflowError(
                    "This compiler emits Linux/System V x86-64 assembly. "
                    "Install WSL2 with Ubuntu and GCC (build-essential)."
                )
            distribution = os.environ.get("COMPILER_WSL_DISTRO", "Ubuntu")
            try:
                probe = subprocess.run(
                    [
                        "wsl.exe",
                        "-d",
                        distribution,
                        "--",
                        "sh",
                        "-lc",
                        'test "$(uname -m)" = x86_64 '
                        '&& command -v gcc >/dev/null',
                    ],
                    text=True,
                    capture_output=True,
                    check=False,
                    timeout=10,
                )
            except (OSError, subprocess.TimeoutExpired) as error:
                raise WorkflowError(
                    f"Could not inspect WSL distribution {distribution!r}: {error}"
                ) from error
            if probe.returncode != 0:
                details = probe.stderr.strip() or probe.stdout.strip()
                suffix = f" ({details})" if details else ""
                raise WorkflowError(
                    f"WSL distribution {distribution!r} needs an x86-64 Linux "
                    f"environment and GCC (install build-essential){suffix}."
                )
            return cls(distribution)

        if platform.system() != "Linux":
            raise WorkflowError(
                "Generated assembly targets Linux x86-64. Run this project "
                "on Linux or in WSL2."
            )
        if platform.machine().lower() not in {"x86_64", "amd64"}:
            raise WorkflowError(
                f"Generated assembly requires x86-64, not {platform.machine()}."
            )
        if shutil.which("gcc") is None:
            raise WorkflowError(
                "GCC is required. On Debian/Ubuntu, install build-essential."
            )
        return cls()

    def path(self, path: Path) -> str:
        resolved = path.resolve()
        if self.wsl_distribution is None:
            return str(resolved)
        drive = resolved.drive.rstrip(":").lower()
        if len(drive) != 1:
            raise WorkflowError(f"Cannot map {resolved} into WSL.")
        tail = resolved.as_posix().split(":", 1)[1]
        return f"/mnt/{drive}{tail}"

    def command(self, executable: str, *arguments: str) -> list[str]:
        command = [executable, *arguments]
        if self.wsl_distribution is None:
            return command
        return [
            "wsl.exe",
            "-d",
            self.wsl_distribution,
            "--",
            *command,
        ]


def run_stage(
    stage: str,
    command: list[str],
    *,
    program_input: str | None = None,
    timeout: float = 30,
) -> subprocess.CompletedProcess[str]:
    try:
        result = subprocess.run(
            command,
            input=program_input,
            text=True,
            capture_output=True,
            check=False,
            timeout=timeout,
        )
    except subprocess.TimeoutExpired as error:
        raise WorkflowError(
            f"{stage} timed out after {timeout:g} seconds.\n"
            "Command: " + shlex.join(command)
        ) from error
    except OSError as error:
        raise WorkflowError(
            f"{stage} could not start {command[0]!r}: {error}"
        ) from error

    if result.returncode != 0:
        details = [
            f"{stage} failed with exit code {result.returncode}.",
            "Command: " + shlex.join(command),
        ]
        if result.stdout:
            details.append("stdout:\n" + result.stdout.rstrip())
        if result.stderr:
            details.append("stderr:\n" + result.stderr.rstrip())
        raise WorkflowError("\n".join(details))
    return result


def build_and_run(assembly: str, program_input: str | None = None) -> str:
    try:
        BUILD_DIR.mkdir(exist_ok=True)
        ASSEMBLY_FILE.write_text(assembly, encoding="utf-8", newline="\n")
    except OSError as error:
        raise WorkflowError(
            f"Could not save generated assembly to {ASSEMBLY_FILE}: {error}"
        ) from error
    toolchain = LinuxToolchain.detect()

    run_stage(
        "runtime compilation",
        toolchain.command(
            "gcc",
            "-std=c11",
            "-O2",
            "-Wall",
            "-Wextra",
            "-Wpedantic",
            "-m64",
            "-c",
            toolchain.path(ROOT / "runtime.c"),
            "-o",
            toolchain.path(RUNTIME_OBJECT),
        ),
    )
    run_stage(
        "assembly",
        toolchain.command(
            "gcc",
            "-m64",
            "-c",
            toolchain.path(ASSEMBLY_FILE),
            "-o",
            toolchain.path(PROGRAM_OBJECT),
        ),
    )
    run_stage(
        "linking",
        toolchain.command(
            "gcc",
            "-m64",
            toolchain.path(PROGRAM_OBJECT),
            toolchain.path(RUNTIME_OBJECT),
            "-o",
            toolchain.path(EXECUTABLE),
        ),
    )
    result = run_stage(
        "program execution",
        toolchain.command(toolchain.path(EXECUTABLE)),
        program_input=PROGRAM_INPUT if program_input is None else program_input,
        timeout=10,
    )
    if result.stderr:
        print("=== program stderr ===", file=sys.stderr)
        print(result.stderr, file=sys.stderr, end="")
    return result.stdout


def main() -> int:
    try:
        assembly = str(Compiler().compile(SOURCE))
        print("=== generated assembly ===")
        print(assembly, end="")
        output = build_and_run(assembly)
        print("\n=== program output ===")
        print(output, end="")
        if output and not output.endswith("\n"):
            print()
        print(f"\nArtifacts: {BUILD_DIR}")
        return 0
    except (CompilerError, WorkflowError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
