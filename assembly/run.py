#!/usr/bin/env python3

import sys
import subprocess

if len(sys.argv) < 2:
    print("Usage: run.py <filename>")
    sys.exit(1)

name = sys.argv[1]

subprocess.run(["gcc", "-g", "-c", "-m64", f"{name}.s"], check=True)
subprocess.run(["gcc", "-g", "runtime.o", f"{name}.o"], check=True)
result = subprocess.run(["./a.out"], capture_output=True, text=True)
print(f"printed: {result.stdout}")
print(f"returned: {result.returncode}")

