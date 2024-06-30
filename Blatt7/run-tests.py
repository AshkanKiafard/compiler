import compiler_conditionals as compiler
import interp_Cif
import interp_Lwhile
import type_check_Lvar
import type_check_Cif
import type_check_Lwhile
from utils import run_tests, run_one_test, enable_tracing
from interp_x86.eval_x86 import interp_x86

# enable_tracing()

compiler = compiler.Compiler()

typecheck_Lwhile = type_check_Lwhile.TypeCheckLwhile().type_check
typecheck_Cif = type_check_Cif.TypeCheckCif().type_check

typecheck_dict = {
    'source': typecheck_Lwhile,
    'shrink': typecheck_Lwhile,
    'remove_complex_operands': typecheck_Lwhile,
    'explicate_control': typecheck_Cif,
}

interpLwhile = interp_Lwhile.InterpLwhile().interp
interpCif = interp_Cif.InterpCif().interp

interp_dict = {
    'shrink': interpLwhile,
    'remove_complex_operands': interpLwhile,
    'explicate_control': interpCif,
    'select_instructions': interp_x86,
    'assign_homes': interp_x86,
    'patch_instructions': interp_x86,
}

run_tests('var', compiler, 'while', typecheck_dict, interp_dict)
run_tests('regalloc', compiler, 'while', typecheck_dict, interp_dict)
run_tests('lif', compiler, 'while', typecheck_dict, interp_dict)
run_tests('while', compiler, 'while', typecheck_dict, interp_dict)
