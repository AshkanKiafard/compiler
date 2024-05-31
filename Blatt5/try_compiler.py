from ast import *
from utils import *
from compiler_var import Compiler

compiler = Compiler()

prog="""
x = 15
y = 10 + 5
z = 5 + 5 + 5
"""

ast = parse(prog)
print(type(ast))

ast = compiler.remove_complex_operands(ast)
print(ast)

ast = compiler.select_instructions(ast)
print(ast)

ast = compiler.assign_homes(ast)
print(ast)

ast = compiler.patch_instructions(ast)
print(ast)

ast = compiler.prelude_and_conclusion(ast)
print(ast)