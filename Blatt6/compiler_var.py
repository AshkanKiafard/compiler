import ast
from ast import *
from utils import *
from x86_ast import *
import os

Binding = tuple[Name, expr]
Temporaries = list[Binding]

get_fresh_tmp = lambda: generate_name('tmp')


class Compiler:
    def __init__(self):
        self.stack_size = 0

    ############################################################################
    # Remove Complex Operands
    ############################################################################

    def tmps_into_stmts(self, tmps: Temporaries):
        stmts = []
        for tmp in tmps:
            new_statment = Assign([Name(tmp[0])], tmp[1])
            stmts.append(new_statment)
        return stmts

    def rco_exp(self, e: expr, needs_to_be_atomic: bool) -> tuple[expr, Temporaries]:
        match e:
            case Constant(_) | Name(_):
                return e, []

            case Call(Name('input_int'), []):
                if needs_to_be_atomic:
                    var_name = get_fresh_tmp()
                    tmp = (var_name, Call(Name('input_int'), []))
                    return Name(var_name), [tmp]
                return e, []

            case UnaryOp(op, exp):
                new_expr, tmps = self.rco_exp(exp, True)
                if needs_to_be_atomic:
                    var_name = get_fresh_tmp()
                    tmp = (var_name, UnaryOp(op, new_expr))
                    tmps.append(tmp)
                    return Name(var_name), tmps
                return UnaryOp(op, new_expr), tmps

            case BinOp(left_expr, op, right_expr):
                new_left_expr, left_tmps = self.rco_exp(left_expr, True)
                new_right_expr, right_tmps = self.rco_exp(right_expr, True)
                tmps = left_tmps + right_tmps
                if needs_to_be_atomic:
                    var_name = get_fresh_tmp()
                    tmp = (var_name, BinOp(new_left_expr, op, new_right_expr))
                    tmps.append(tmp)
                    return Name(var_name), tmps
                return BinOp(new_left_expr, op, new_right_expr), tmps

    def rco_stmt(self, s: stmt) -> list[stmt]:
        new_stmts = []
        match s:
            case Expr(Call(Name('print'), [e])):
                new_expr, tmps = self.rco_exp(e, True)
                new_stmts = self.tmps_into_stmts(tmps) + [Expr(Call(Name('print'), [new_expr]))]
            case Expr(e):
                new_expr, tmps = self.rco_exp(e, False)
                new_stmts = self.tmps_into_stmts(tmps) + [Expr(new_expr)]
            case Assign([Name(var)], e):
                new_expr, tmps = self.rco_exp(e, False)
                new_stmts = self.tmps_into_stmts(tmps) + [Assign([Name(var)], new_expr)]
        return new_stmts


    def remove_complex_operands(self, p: Module) -> Module:
        match p:
            case Module(body):
                new_ast = []
                for stmt in body:
                    new_ast += self.rco_stmt(stmt)
                return Module(new_ast)

    ############################################################################
    # Select Instructions
    ############################################################################

    def select_arg(self, e: expr) -> arg:
        match e:
            case Constant(num):
                return Immediate(num)

            case Name(var):
                return Variable(var)

    def select_assign(self, s: stmt) -> list[instr]:
        new_instrs = []

        match s:
            case Assign([Name(var)], BinOp(left, Add(), right)):
                #var = left + right

                left_arg = self.select_arg(left)
                right_arg = self.select_arg(right)
                assignee = Variable(var)

                #3 cases
                #var = var + atm (addq auf var) (+=)
                #var = atm + var (addq auf var) (+=)
                #var = atm1 + atm2 (move atm1 auf var und dann addq auf var)

                if left_arg == assignee:
                    #case 1 also var = var + atm
                    new_instrs.append(Instr('addq', [right_arg, assignee])) # addq s, d -> d += s
                elif right_arg == assignee:
                    #case 2 also var = atm + var
                    new_instrs.append(Instr('addq', [left_arg, assignee]))
                else:
                    #muss case 3 sein also var = atm1 + atm2
                    new_instrs.append(Instr('movq', [left_arg, assignee])) # setz var auf wert von left
                    new_instrs.append(Instr('addq', [right_arg, assignee])) # addiere auf wert von left der nun in var ist den wert von right
            case Assign([Name(var)], BinOp(left, Sub(), right)):
                #Analoges vorgehen wie bei Add() case
                #var = left - right

                left_arg = self.select_arg(left)
                right_arg = self.select_arg(right)
                assignee = Variable(var)

                #3 cases
                #var = var - atm (subq auf var) (-=)
                #var = atm - var (subq auf var wäre var - atm, also -> var negq dann addq)
                #var = atm1 - atm2 (move atm1 auf var und dann subq auf var)

                if left_arg == assignee:
                    #case 1 also var = var - atm
                    new_instrs.append(Instr('subq', [right_arg, assignee]))
                elif right_arg == assignee:
                    #case 2 also var = atm - var
                    new_instrs.append(Instr('negq', [assignee]))
                    new_instrs.append(Instr('addq', [left_arg, assignee]))
                else:
                    #muss case 3 sein also var = atm1 - atm2
                    new_instrs.append(Instr('movq', [left_arg, assignee]))
                    new_instrs.append(Instr('subq', [right_arg, assignee]))
            case Assign([Name(var)], UnaryOp(USub(), atm)):
                #var = -atm, movq atm in var dann negq auf var
                assignee = Variable(var)
                arg = self.select_arg(atm)
                new_instrs.append(Instr('movq', [arg, assignee]))
                new_instrs.append(Instr('negq', [assignee]))
            case Assign([Name(var)], Call(Name('input_int'), [])):
                #call read_int, move ergebnis von rax in var
                assignee = Variable(var)
                new_instrs.append(Callq("read_int", 0)) #0 stellig, erwartet keine parameter
                new_instrs.append(Instr('movq', [Reg("rax"), assignee]))
            case Assign([Name(var)], atm):
                #entweder var = var oder var = constant, beides aber ein case, da select_arg das übernimmt
                # movq atm in var
                assignee = Variable(var)
                arg = self.select_arg(atm)
                new_instrs.append(Instr('movq', [arg, assignee]))

        return new_instrs


    def select_stmt(self, s: stmt) -> list[instr]:
        new_instrs = []

        match s:
            #print_int
            case Expr(Call(Name('print'), [e])):
                p_arg = self.select_arg(e)
                new_instrs.append(Instr('movq', [p_arg, Reg("rdi")]))
                new_instrs.append(Callq('print_int', 1)) #1 stellig
            #input_int
            case Expr(Call(Name('input_int'), [])):
                new_instrs.append(Callq('input_int', 0)) #0 stellig
            #exp
            case Assign([Name(_)], _):
                return self.select_assign(s) #selbst eine liste

        return new_instrs

    def select_instructions(self, p: Module) -> X86Program:
        match p:
            case Module(body):
                new_instrs = []
                for stmt in body:
                    new_instrs += self.select_stmt(stmt)
                return X86Program(new_instrs)

    ############################################################################
    # Assign Homes
    ############################################################################

    def assign_homes_arg(self, a: arg, home: dict[Variable, arg]) -> arg:
        match a:
            case Variable(var):
                if a not in home:
                    self.stack_size += 8 #8 bytes stack erweitern
                    home[a] = Deref("rbp", -self.stack_size) #neue variable auf stack, -8 , -16, -24, ...
                #falls bereits home hat, einfach arg returnen
                return home[a]
            case _:
                #nur variablen brauchen home assigned, rest kann direkt zurückgegeben werden
                return a
            
    def assign_homes_instr(self, i: instr, home: dict[Variable, arg]) -> instr:
        match i:
            case Instr(op, [arg1, arg2]): #z.B movq
                return Instr(op, [self.assign_homes_arg(arg1, home), self.assign_homes_arg(arg2, home)])
            case Instr(op, [arg1]): #z.B usub
                return Instr(op, [self.assign_homes_arg(arg1, home)])
            case _:
                #restlichen instructions müssen nicht assigned werden
                return i


    def assign_homes_instrs(self, ss: list[instr], home: dict[Variable, arg]) -> list[instr]:
        new_instrs = []
        #iteriere durch instruktions und assign homes
        for intrs in ss:
            new_instrs.append(self.assign_homes_instr(intrs, home))
        return new_instrs

    def assign_homes(self, p: X86Program) -> X86Program:
        self.stack_size = 0 #reset stack size für jedes programm
        global_dict = {} 
        return X86Program(self.assign_homes_instrs(p.body, global_dict))

    ############################################################################
    # Patch Instructions
    ############################################################################

    def patch_instr(self, i: instr) -> list[instr]:
        new_instrs = []

        #benutze rax als temp register bei zwei stack argumenten
        match i:
            case Instr(op, [Deref('rbp', left_offset), Deref('rbp', right_offset)]):

                #op -8(%rbp), -16(%rbp)
                #wird zu
                #movq -8(%rbp), %rax
                #op %rax, -16(%rbp)

                if left_offset != right_offset: #um movq x x zu eliminieren
                    new_instrs.append(Instr('movq', [Deref('rbp', left_offset), Reg('rax')]))
                    new_instrs.append(Instr(op, [Reg('rax'), Deref('rbp', right_offset)]))
            case Instr("movq", [left, right]):
                if left != right:
                    new_instrs.append(i)
                #wenn left == right, dann mach nichts, movq x x eliminieren
            case _:
                #ansonsten einfach instruktion zurückgeben
                new_instrs.append(i)
                
        return new_instrs


    def patch_instrs(self, instrs: list[instr]) -> list[instr]:
        new_instrs = []
        for instr in instrs:
            new_instrs += self.patch_instr(instr)
        return new_instrs

    def patch_instructions(self, p: X86Program) -> X86Program:
        return X86Program(self.patch_instrs(p.body))

    ############################################################################
    # Prelude & Conclusion
    ############################################################################

    def prelude_and_conclusion(self, p: X86Program) -> X86Program:
        new_instrs = []

        #stack muss immer durch 16 teilbar sein
        tmp_stack_size = 0

        if self.stack_size % 16 != 0:
            tmp_stack_size = self.stack_size + 8
        else:
            tmp_stack_size = self.stack_size

        #prelude    
        new_instrs.append(Instr('pushq', [Reg('rbp')]))
        new_instrs.append(Instr('movq', [Reg('rsp'), Reg('rbp')]))

        #vergrößer stack
        if tmp_stack_size > 0: 
            new_instrs.append(Instr('subq', [Immediate(tmp_stack_size), Reg('rsp')]))
        
        #füge alle instruktionen hinzu
        new_instrs += p.body

        #conclusion

        #verkleiner stack um genau die größe die wir ihn vergrößert haben
        if tmp_stack_size > 0:
            new_instrs.append(Instr('addq', [Immediate(tmp_stack_size), Reg('rsp')]))
        
        new_instrs.append(Instr('popq', [Reg('rbp')]))
        new_instrs.append(Instr('retq', []))

        return X86Program(new_instrs)

    ##################################################
    # Compiler
    ##################################################

    def compile(self, s: str, logging=False) -> X86Program:
        compiler_passes = {
            'remove complex operands': self.remove_complex_operands,
            'select instructions': self.select_instructions,
            'assign homes': self.assign_homes,
            'patch instructions': self.patch_instructions,
            'prelude & conclusion': self.prelude_and_conclusion,
        }

        current_program = parse(s)

        if logging == True:
            print()
            print('==================================================')
            print(' Input program')
            print('==================================================')
            print()
            print(s)

        for pass_name, pass_fn in compiler_passes.items():
            current_program = pass_fn(current_program)

            if logging == True:
                print()
                print('==================================================')
                print(f' Output of pass: {pass_name}')
                print('==================================================')
                print()
                print(current_program)

        return current_program


##################################################
# Execute
##################################################

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python compiler.py <source filename>')
    else:
        file_name = sys.argv[1]
        with open(file_name) as f:
            print(f'Compiling program {file_name}...')

            try:
                program = f.read()
                compiler = Compiler()
                x86_program = compiler.compile(program, logging=True)

                with open(file_name + '.s', 'w') as output_file:
                    output_file.write(str(x86_program))

            except:
                print(
                    'Error during compilation! **************************************************'
                )
                import traceback

                traceback.print_exception(*sys.exc_info())
