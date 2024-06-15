from ast import *
from utils import *
from compiler_register_allocator import Compiler

compiler = Compiler()


prog="""
x = 1
y = x + x
y = y + 1
y = 1 + y
print(x + y)
"""

ast = parse(prog)
print(type(ast))

ast = compiler.remove_complex_operands(ast)
print("#############remove_complex_operands#############")
print(ast)

ast = compiler.select_instructions(ast)
print("#############select_instructions#############")
print(ast)

ast = compiler.assign_homes(ast)
print("#############assign_homes#############")
print(ast)

ast = compiler.patch_instructions(ast)
print("#############patch_instructions#############")
print(ast)

ast = compiler.prelude_and_conclusion(ast)
print("#############prelude_and_conclusion#############")
print(ast)