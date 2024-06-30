from utils import *
from compiler_conditionals import Compiler

compiler = Compiler()


prog="""
a = 40
b = input_int()
print(a + b)
"""

ast = parse(prog)

ast = compiler.shrink(ast)
print("#############shrink#############")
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