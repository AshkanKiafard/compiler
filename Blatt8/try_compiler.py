from utils import *
from compiler_tup import Compiler

compiler = Compiler()

prog="""
t = (3,4,5,6,6,6,6,6,6,6,6,6,6,6,)
x = len(t)

print(x)

print(len(t))

x = len(t)

print(x)

print(len(t))
"""

ast = parse(prog)

ast = compiler.shrink(ast)
print("#############shrink#############")
print(ast)

ast = compiler.expose_allocation(ast)
print("#############expose_allocation#############")
print(ast)

ast = compiler.remove_complex_operands(ast)
print("#############remove_complex_operands#############")
print(ast)

ast = compiler.explicate_control(ast)
print("#############explicate_control#############")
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





