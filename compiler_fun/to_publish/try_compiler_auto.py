from utils import *
from compiler_fun import Compiler
import subprocess

progs = {}

# output = 46
prog1 = """
def maps(f : Callable[[int], int,], v : int, g: Callable[[int], int,], y: int) -> int:
    return f(v) + g(y)
def inc(x : int) -> int:
    return (x + 1)
def dec(x : int) -> int:
    return (x - 1)
t = (4, 5, 3, 41)
x = maps(inc, t[3], dec, t[1])
print(x if (True if maps(dec, t[2], dec, t[3]) > 41 else False) else 111)
"""
progs[prog1] = 46

# output = 55
prog2 = """
def rec(x: int) -> int:
    return x + rec(x-1) if x > 0 else 0
print(rec(10))
"""
progs[prog2] = 55

# output = 55
prog3 = """
def tup_adder(x1: int, x2: int,x3: int,x4: int,x5: int,x6: int,x7: int,x8: int,x9: int,x10:int) -> int:
    return x1 + x2 + x3 + x4 + x5 + x6 + x7 + x8 + x9 + x10
print(tup_adder(1,2,3,4,5,6,7,8,9,10))
"""
progs[prog3] = 55

# output = 42
prog4 = """
def maps2(f : Callable[[int], int,], v : int, g: Callable[[int], int,], y: int) -> bool:
    return True if f(v) > 0 else False

def inc(x : int) -> int:
    return (x + 1)

def dec(x : int) -> int:
    return (x - 1)

if maps2(inc, -1, dec, 43):
    print(0)
else:
    print(42)
"""
progs[prog4] = 42

# output = 44
prog5 = """
def maps(f : Callable[[int], int,], v : int) -> int:
    return f(v)
def inc(x : int) -> int:
    return (x + 1)
print(maps(inc, maps(inc, maps(inc, 41))))
"""
progs[prog5] = 44

# output = 2322...109
prog6 = """
def true() -> bool:
    return True

def false() -> bool:
    return False

def check(v : int, t: int) -> bool:
    return true() if v > t else false() 

x = 23
y = 9
while check(x, y):
    x = x - 1
    print(x)
"""
progs[prog6] = 222120191817161514131211109

# output = 42
prog7 = """
def map(f : Callable[[int], int], v : tuple[int,int]) -> tuple[int,int]:
    return f(v[0]), f(v[1])
def inc(x : int) -> int:
    return x + 1
print(map(inc, (0, 41))[1])
"""
progs[prog7] = 42

# output = 34
prog8 = """
def fibonacci(n: int) -> int:
    a = 0
    b = 1
    if n == 0:
        return a
    else:
        if n == 1:
            return b
        else:
            i = 2
            while i <= n:
                c = a + b
                a = b
                b = c
                i = i + 1
            return b

print(fibonacci(9))
"""
progs[prog8] = 34

# output = 144
prog9 = """
def fibonacci(n: int) -> int:
    if n <= 1:
        return n
    else:
        return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(12))
"""
progs[prog9] = 144

# output = 42
prog10 = """
def tail_sum(n : int, r : int) -> int:
    if n == 0:
        return r
    else:
        return tail_sum(n - 1, n + r)
print(tail_sum(3, 0) + 36)
"""
progs[prog10] = 42

# output = 10
prog11 = """
def tail_sum(n : int, r : int) -> int:
    if n == 0:
        return r
    else:
        return tail_sum(n - 1, n + r)

f = tail_sum
print(f(4, 0))
"""
progs[prog11] = 10

# output = 1545
prog12 = """
def get_func(n : int) ->  Callable[[int], int]:
    funcs = (func_0, func_1,)
    if n == 0:
        return funcs[0]
    else:
        return funcs[1]

def func_0(n : int) -> int:
    return n + n + n

def func_1(n : int) -> int:
    return n + n + n + n + n

print(get_func(0)(5))
print(get_func(1)(9))
"""
progs[prog12] = 1545

# output = 4
prog13 = """
def reverse(b : bool, t: tuple[int,int,int,int,]) ->  tuple[int,int,int,int,]:
    if b:
        return reverse(False, (t[3], t[2], t[1], t[0]))
    else:
        return t
        
def get_first(t: tuple[int,int,int,int,]) ->  int:
    return t[0]

x = 5
b = True if x > 3 else False
print(get_first(reverse(b, (1, 2, 3, 4))))
"""
progs[prog13] = 4

# output = 4
prog14 = """
def reverse(b : bool, t: tuple[int,int,int,int,]) ->  tuple[int,int,int,int,]:
    if b:
        return reverse(False, (t[3], t[2], t[1], t[0]))
    else:
        return t

def get_first(t: tuple[int,int,int,int,]) ->  int:
    return t[0]

x = 1
print(get_first(reverse(True if x > 3 else False, (1, 2, 3, 4))))
"""
progs[prog14] = 1

# output = 4
prog15 = """
def get_tup() ->  tuple[int,int,int,int,]:
    return 3, 2, 1, 0

x = get_tup()
print(len(x))
"""
progs[prog15] = 4

# output = 42
prog15 = """
def print_42() ->  None:
    print(42)

print_42()
"""
progs[prog15] = 42

file_name = "auto_test"
passed = 0
failed = 0
for i, (programm, output) in enumerate(progs.items()):
    compiler = Compiler()

    try:
        ast = parse(programm)
        ast = compiler.shrink(ast)
        ast = compiler.reveal_functions(ast)
        ast = compiler.limit_functions(ast)
        ast = compiler.expose_allocation(ast)
        ast = compiler.remove_complex_operands(ast)
        ast = compiler.explicate_control(ast)
        ast = compiler.select_instructions(ast)
        ast = compiler.assign_homes(ast)
        ast = compiler.patch_instructions(ast)
        ast = compiler.prelude_and_conclusion(ast)
    except Exception as e:
        print(f"programm #{i + 1} failed with an exception:\n{e}")
        failed += 1
        continue

    with open(f"{file_name}.s", "w") as f:
        f.write(ast.__str__())
    subprocess.run(["gcc", "-g", "-c", "-m64", f"{file_name}.s"], check=True)
    subprocess.run(["gcc", "-g", "runtime.o", f"{file_name}.o"], check=True)
    result = subprocess.run(["./a.out"], capture_output=True, text=True)
    if str(output)==result.stdout:
        print(f"programm #{i+1} passed :)")
        passed += 1
    else:
        print(f"programm #{i+1} failed :(")
        print(f"Expected: {output}")
        print(f"Recieved: {result.stdout}")
        failed += 1

print(f"passes: {passed}/{len(progs)}")
print(f"fails: {failed}/{len(progs)}")

