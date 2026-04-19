from ast import *
from x86_ast import *
import x86_ast
from graph import *
from utils import *
from dataflow_analysis import analyze_dataflow
import copy
import type_check_Ltup
import type_check_Ctup

Binding = tuple[Name, expr]
Temporaries = list[Binding]

get_fresh_tmp = lambda: generate_name('tmp')

label = lambda v: v.id if isinstance(v, Reg) else str(v)

caller_saved_registers = [
    Reg('rax'),
    Reg('rcx'),
    Reg('rdx'),
    Reg('rsi'),
    Reg('rdi'),
    Reg('r8'),
    Reg('r9'),
    Reg('r10'),
    Reg('r11'),
]

callee_saved_registers = [
    Reg('rsp'),
    Reg('rbp'),
    Reg('rbx'),
    Reg('r12'),
    Reg('r13'),
    Reg('r14'),
    Reg('r15')
]

registers_for_coloring = [
    Reg("rbx"),
    Reg("rcx"),
    Reg("rdx"),
    Reg("rsi"),
    Reg("r8"),
    Reg("r9"),
    Reg("r10"),
    Reg("r12"),
    Reg("r13"),
    Reg("r14"),
    Reg("rdi"),
]

argument_registers = [
    Reg("rdi"),
    Reg("rsi"),
    Reg("rdx"),
    Reg("rcx"),
    Reg("r8"),
    Reg("r9"),
]

def create_block(stmts, basic_blocks):
    match stmts:
        case [Goto(l)]:
            return stmts
        case _:
            label = label_name(generate_name('block'))
            basic_blocks[label] = stmts
            return [Goto(label)]


def get_loc_from_arg(a: arg) -> set[location]:
    match a:
        case Reg(_) | Variable(_) | ByteReg(_):
            return {a}
        case _:
            return set()


class Compiler:

    ###########################################################################
    # Shrink
    # übersetzen von and und or in if-else
    ###########################################################################

    def __init__(self):
        self.block_to_lafter = {}
        self.instr_to_lafter = {}
        self.stack_size = 0
        self.used_callees = set()
        self.coloring = {}
        self.type_environment = {}
        self.root_stack_size = 0

        ###########################################################################
        # Shrink
        # - short circuit semantik
        # - übersetzen von and und or in if expressions
        # e1 and e2 -> if e1 then e2 else false
        # e1 or e2 -> if e1 then true else e
        # expressions können auch verschachtelt sein -> daher rekursiv aufrufen (inline if)
        ###########################################################################

    def shrink_exp(self, e: expr) -> expr:
        match e:
            case Tuple(els, ctx):  # Tuple(exp+, Load())
                return Tuple([self.shrink_exp(e) for e in els], ctx)
            case Subscript(value, i, ctx):  # Subscript(exp,Constant(int),Load())
                return Subscript(self.shrink_exp(value), i, ctx)
            case Call(Name("len"), [exp]):  # Call(Name('len'),[exp])
                return Call(Name("len"), [self.shrink_exp(exp)])
            case Constant(_) | Name(_) | Reg(_) | Call(_, []):
                return e
            # short circuit semantik
            case BoolOp(And(), [left, right]):
                return IfExp(self.shrink_exp(left), self.shrink_exp(right), Constant(False))
            case BoolOp(Or(), [left, right]):
                return IfExp(self.shrink_exp(left), Constant(True), self.shrink_exp(right))
            case BinOp(e1, op, e2):
                return BinOp(self.shrink_exp(e1), op, self.shrink_exp(e2))
            case UnaryOp(op, operand):
                return UnaryOp(op, self.shrink_exp(operand))
            case Compare(left, ops, [comparators]):
                return Compare(self.shrink_exp(left), ops, [self.shrink_exp(comparators)])
            case IfExp(test, body, orelse):
                return IfExp(self.shrink_exp(test), self.shrink_exp(body), self.shrink_exp(orelse))
            case _:
                raise Exception('shrink_exp not implemented: ' + str(e))

    def shrink_stmt(self, s: stmt) -> stmt:
        # gibt nichts neues
        match s:
            case Assign(lhs, rhs):
                return Assign(lhs, self.shrink_exp(rhs))
            case Expr(Call(Name('print'), [arg])):
                return Expr(Call(Name('print'), [self.shrink_exp(arg)]))
            case Expr(value):
                return Expr(self.shrink_exp(value))
            case If(test, body, orelse):
                return If(self.shrink_exp(test), [self.shrink_stmt(stmt) for stmt in body],
                          [self.shrink_stmt(stmt) for stmt in orelse])
            case While(test, body, _):
                return While(self.shrink_exp(test), [self.shrink_stmt(stmt) for stmt in body], [])
            case _:
                raise Exception('shrink_stmt not implemented: ' + str(s))

    def shrink(self, p: Module) -> Module:
        return Module([self.shrink_stmt(s) for s in p.body])

    ###########################################################################
    # Expose Allocation
    # Tuple in if else construkt übersetzen
    # falls genug platz -> anlegen (allocate)
    # falls nicht -> garbage collection aufrufen
    #
    # Wozu Tuple Type notwendig? -> wenn tuple in tuple ist, um zu unterscheiden
    # -> ob value integer oder pointer zu dem anderen Tuple ist (garbage collector, graph erreichbarkeit)
    ###########################################################################

    def expose_exp(self, e: expr) -> expr:
        match e:
            case Tuple(els, _):
                nels = [self.expose_exp(e) for e in els]
                init_list = []
                alloc_list = []
                length_els = len(els)
                n = 8 + length_els * 8

                alloc_var = Name(generate_name('alloc'))
                alloc_list.append(Assign([alloc_var], Allocate(length_els, e.has_type)))

                for index, el in enumerate(nels):
                    new_init = Name(generate_name('init'))
                    init_list.append(Assign([new_init], el))
                    alloc_list.append(Assign([Subscript(alloc_var, Constant(index), Store())], new_init))

                stmts = (
                        init_list +
                        [If(Compare(BinOp(GlobalValue("free_ptr"), Add(), Constant(n)), [Lt()],  #test
                                    [GlobalValue("fromspace_end")]),
                            [Expr(Constant(0))],  # body
                            [Collect(n)]  # else
                            )] +
                        alloc_list
                )
                return Begin(stmts, alloc_var)
            case BinOp(e1, op, e2):
                return BinOp(self.expose_exp(e1), op, self.expose_exp(e2))
            case BoolOp(op, [e1, e2]):
                return BoolOp(op, [self.expose_exp(e1), self.expose_exp(e2)])
            case UnaryOp(op, e):
                return UnaryOp(op, self.expose_exp(e))
            case Compare(e1, [op], [e2]):
                return Compare(self.expose_exp(e1), [op], [self.expose_exp(e2)])
            case IfExp(test, body, orelse):
                return IfExp(self.expose_exp(test), self.expose_exp(body), self.expose_exp(orelse))
            case _:
                return e

    def expose_stmt(self, s: stmt) -> stmt:
        match s:
            case While(e, body, _):
                return While(self.expose_exp(e), [self.expose_stmt(s) for s in body], [])
            case Expr(Call(Name("print"), [e])):
                return Expr(Call(Name("print"), [self.expose_exp(e)]))
            case Expr(e):
                return Expr(self.expose_exp(e))
            case Assign([lhs], rhs):
                return Assign([lhs], self.expose_exp(rhs))
            case If(e, thn, els):
                return If(self.expose_exp(e), [self.expose_stmt(s) for s in thn], [self.expose_stmt(s) for s in els])
            case While(e, body):
                return While(self.expose_exp(e), [self.expose_stmt(s) for s in body])
            case _:
                return s

    def expose_allocation(self, p: Module) -> Module:
        type_check_Ltup.TypeCheckLtup().type_check(p)
        return Module([self.expose_stmt(s) for s in p.body])

    ############################################################################
    # Remove Complex Operands
    ############################################################################

    def tmps_into_stmts(self, tmps: Temporaries):
        stmts = []
        for tmp in tmps:
            new_statment = Assign([Name(tmp[0])], tmp[1])
            stmts.append(new_statment)
        return stmts

    def rco_exp(self, e: expr, need_atomic: bool) -> tuple[expr, Temporaries]:
        match e:
            case Constant(_) | Name(_):
                return e, []

            case Call(Name('input_int'), []) | Call(Name('print'), [_]) | Allocate(_, _) | Collect(_) | GlobalValue(_):
                if need_atomic:
                    var_name = get_fresh_tmp()
                    tmp = (var_name, e)
                    return Name(var_name), [tmp]
                return e, []

            case UnaryOp(op, exp):
                new_expr, tmps = self.rco_exp(exp, True)
                if need_atomic:
                    var_name = get_fresh_tmp()
                    tmp = (var_name, UnaryOp(op, new_expr))
                    tmps.append(tmp)
                    return Name(var_name), tmps
                return UnaryOp(op, new_expr), tmps

            case BinOp(left_expr, op, right_expr):
                new_left_expr, left_tmps = self.rco_exp(left_expr, True)
                new_right_expr, right_tmps = self.rco_exp(right_expr, True)
                tmps = left_tmps + right_tmps
                if need_atomic:
                    var_name = get_fresh_tmp()
                    tmp = (var_name, BinOp(new_left_expr, op, new_right_expr))
                    tmps.append(tmp)
                    return Name(var_name), tmps
                return BinOp(new_left_expr, op, new_right_expr), tmps

            case IfExp(test, body, orelse):
                atm_test, tmps_test = self.rco_exp(test, False)
                atm_body, tmps_body = self.rco_exp(body, False)
                atm_orelse, tmps_orelse = self.rco_exp(orelse, False)

                begin_test = self.tmps_into_stmts(tmps_test)
                begin_body = self.tmps_into_stmts(tmps_body)
                begin_orelse = self.tmps_into_stmts(tmps_orelse)

                if need_atomic:
                    var_name = get_fresh_tmp()
                    tmp = (var_name, IfExp(
                        Begin(begin_test, atm_test),
                        Begin(begin_body, atm_body),
                        Begin(begin_orelse, atm_orelse)
                    ))
                    return Name(var_name), [tmp]
                # ohne atomic -> leere tmps
                return IfExp(Begin(begin_test, atm_test), Begin(begin_body, atm_body),
                             Begin(begin_orelse, atm_orelse)), []

            case Compare(left, [cmp], [right]):
                atm_left, tmps_left = self.rco_exp(left, True)
                atm_right, tmps_right = self.rco_exp(right, True)

                tmps = tmps_left + tmps_right
                if need_atomic:
                    var_name = get_fresh_tmp()
                    tmp = [var_name, Compare(atm_left, [cmp], [atm_right])]
                    tmps.append(tmp)
                    return Name(var_name), tmps

                return Compare(atm_left, [cmp], [atm_right]), tmps

            case Call(Name("len"), [args]):
                atm, tmps = self.rco_exp(args, True)

                if need_atomic:  # call selbst soll atomic sein
                    var_name = get_fresh_tmp()
                    tmp = (var_name, Call(Name("len"), [atm]))
                    tmps.append(tmp)
                    return Name(var_name), tmps

                #  call selbst soll nicht atomic sein -> nur args
                return Call(Name("len"), [atm]), tmps

            case Subscript(e1, e2, ctx):
                atm_e1, tmps_e1 = self.rco_exp(e1, True)
                atm_e2, tmps_e2 = self.rco_exp(e2, True)

                tmps = tmps_e1 + tmps_e2
                if need_atomic:
                    var_name = get_fresh_tmp()
                    tmp = (var_name, Subscript(atm_e1, atm_e2, ctx))
                    tmps.append(tmp)
                    return Name(var_name), tmps

                return Subscript(atm_e1, atm_e2, ctx), tmps

            # Begin ist aufgrund der anpassung der reihenfolge der passes nun auch in rco vorhanden
            case Begin(body, e1):
                exp_e1, tmps_e1 = self.rco_exp(e1, False)

                rco_body = []

                for s in body:
                    rco_body += self.rco_stmt(s)

                tmps = tmps_e1

                if need_atomic:
                    var_name = get_fresh_tmp()
                    tmp = (var_name, Begin(rco_body, exp_e1))
                    tmps.append(tmp)
                    return Name(var_name), tmps

                return Begin(rco_body, exp_e1), tmps

            case _:
                raise Exception(f"haha {e}")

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
            case If(test, body, orelse):
                exp_test, tmps_test = self.rco_exp(test, False)

                rco_body = []
                for stmt in body:
                    rco_body += self.rco_stmt(stmt)

                rco_orelse = []
                for stmt in orelse:
                    rco_orelse += self.rco_stmt(stmt)

                tmps = self.tmps_into_stmts(tmps_test)
                return tmps + [If(exp_test, rco_body, rco_orelse)]

            case While(test, body, _):
                exp_test, tmps_test = self.rco_exp(test, False)
                rco_body = []

                for stmt in body:
                    rco_body += self.rco_stmt(stmt)

                tmps = self.tmps_into_stmts(tmps_test)
                return tmps + [While(exp_test, rco_body, [])]
            # nur assign und collect neue stmts
            case Assign([Subscript(e1, e2, ctx)], e3):
                # alle drei expression müssen atomar sein
                atm_e1, tmps_e1 = self.rco_exp(e1, True)
                atm_e2, tmps_e2 = self.rco_exp(e2, True)
                atm_e3, tmps_e3 = self.rco_exp(e3, True)

                new_stmts = self.tmps_into_stmts(tmps_e1 + tmps_e2 + tmps_e3) + [
                    Assign([Subscript(atm_e1, atm_e2, ctx)], atm_e3)]
            case Collect(n):
                new_stmts += [Collect(n)]

        return new_stmts

    def remove_complex_operands(self, p: Module) -> Module:
        match p:
            case Module(body):
                new_ast = []
                for stmt in body:
                    new_ast += self.rco_stmt(stmt)
                return Module(new_ast)

    ############################################################################
    # Explicate Control
    # von syntax baum struktur zu graphen
    # jumps sind edges, blöcke sind nodes
    ############################################################################

    ############################################################################
    # Explicate Control
    # - übersetzt von Lif in Cif
    # - weg von syntax baum und gehen zu graphen, damit wir code nicht verdoppeln bei verzweigungen
    # - Jumps sind Edges, Blöcke sind nodes
    #
    # explite assign -> generiert code für expression auf der rechten seite des assigns
    # explicate_pred -> generiert code für if expressions oder statements durch analysieren der condition expression
    # explicate_stmt -> generiert code für statements
    ############################################################################

    # seiten effecte angucken
    def explicate_effect(self, e, cont, basic_blocks) -> list[stmt]:
        match e:
            case IfExp(test, body, orelse):
                # übersetz beide zweige mit explicate_effect
                # übersetz condition mit explicate_pred
                block_label = create_block(cont, basic_blocks)

                body_branch = self.explicate_effect(body, block_label, basic_blocks)
                orelse_branch = self.explicate_effect(orelse, block_label, basic_blocks)

                return self.explicate_pred(test, body_branch, orelse_branch, basic_blocks)
            case Call(_, _):
                # side effects -> statements aufheben
                return [Expr(e)] + cont

            case Begin(body, result):
                body_stmts = self.explicate_effect(result, cont, basic_blocks) + [cont]
                for s in reversed(body):
                    body_stmts = self.explicate_stmt(s, body_stmts, basic_blocks)
                return body_stmts
            case _:
                return cont

    def explicate_assign(self, rhs, lhs, cont, basic_blocks) -> list[stmt]:
        # lhs (linke seite des assigns)
        # rhs (rechte seite des assigns)
        match rhs:
            case IfExp(test, body, orelse):
                cont_block = create_block(cont, basic_blocks)

                # übersetze beide Zweige mit explicate_assign
                # übersetze condition mit explicate_pred

                body_stmts = self.explicate_assign(body, lhs, cont_block, basic_blocks)
                orelse_stmts = self.explicate_assign(orelse, lhs, cont_block, basic_blocks)

                return self.explicate_pred(test, body_stmts, orelse_stmts, basic_blocks)
            case Begin(body, result):
                body_stmts = self.explicate_assign(result, lhs, cont, basic_blocks)
                for s in reversed(body):
                    body_stmts = self.explicate_stmt(s, body_stmts, basic_blocks)

                return body_stmts

            case _:
                return [Assign([lhs], rhs)] + cont

    #  generates code for an if expression or statement by analyzing the condixtion expression.
    def explicate_pred(self, cnd, thn, els, basic_blocks) -> list[stmt]:
        # cnd (condition expression)
        # thn (then branch)
        # els (else branch)
        # basic_blocks (dictionary of basic blocks)

        match cnd:
            case Compare(left, [op], [right]):
                goto_then = create_block(thn, basic_blocks)
                goto_else = create_block(els, basic_blocks)
                return [If(cnd, goto_then, goto_else)]
            case Constant(True):
                return thn
            case Constant(False):
                return els
            case UnaryOp(Not(), operand):
                return self.explicate_pred(operand, els, thn, basic_blocks)
            case IfExp(test, body, orelse):
                # code verdopplung vermeiden
                goto_then = create_block(thn, basic_blocks)
                goto_else = create_block(els, basic_blocks)

                body_branch = self.explicate_pred(body, goto_then, goto_else, basic_blocks)
                orelse_branch = self.explicate_pred(orelse, goto_then, goto_else, basic_blocks)

                return self.explicate_pred(test, body_branch, orelse_branch, basic_blocks)
            case Begin(body, result):
                body_stmts = self.explicate_pred(result, thn, els, basic_blocks)
                for s in reversed(body):
                    body_stmts = self.explicate_stmt(s, body_stmts, basic_blocks)

                return body_stmts
            case _:
                return [
                    If(
                        Compare(cnd, [Eq()], [Constant(False)]),
                        create_block(els, basic_blocks),
                        create_block(thn, basic_blocks),
                    )
                ]

    # generates code for statements.
    def explicate_stmt(self, s: stmt, cont, basic_blocks) -> list[stmt]:
        match s:
            case Assign([lhs], rhs):
                return self.explicate_assign(rhs, lhs, cont, basic_blocks)

            case Expr(e):
                return self.explicate_effect(e, cont, basic_blocks)

            case If(test, body, orelse):
                # alle Anweisungen die in `cont` geschrieben sind, müssen dazu zunächst zu einem Block umgesetzt werden, der nach dem if angesprungen werden kann
                goto_label = create_block(cont, basic_blocks)

                # das Label dieses Blocks muss dann den jeweiligen Sprungzweigen hinzugefügt werden
                body_branch = goto_label
                for s in reversed(body):
                    body_branch = self.explicate_stmt(s, body_branch, basic_blocks)

                orelse_branch = goto_label
                for s in reversed(orelse):
                    orelse_branch = self.explicate_stmt(s, orelse_branch, basic_blocks)

                return self.explicate_pred(test, body_branch, orelse_branch, basic_blocks)

            case While(test, body, []):
                goto_cont = create_block(cont, basic_blocks)

                label = label_name(generate_name('while'))
                goto_loop = [Goto(label)]

                explicate_body = goto_loop
                for s in reversed(body):
                    explicate_body = self.explicate_stmt(s, explicate_body, basic_blocks)

                basic_blocks[label] = self.explicate_pred(
                    test, explicate_body, goto_cont, basic_blocks
                )
                return goto_loop
            case Collect(n):
                return [Collect(n)] + cont

            case _:
                raise Exception('unexpected case in explicate_stmt: ' + repr(s))

    def explicate_control(self, p: Module):
        match p:
            case Module(body):
                new_body = [Return(Constant(0))]
                basic_blocks = {}
                for s in reversed(body):
                    new_body = self.explicate_stmt(s, new_body, basic_blocks)
                basic_blocks[label_name('start')] = new_body
                return CProgram(basic_blocks)

    ############################################################################
    # Select Instructions
    ############################################################################

    def operand_to_cc(self, op) -> str:
        match op:
            case Eq() | Is():
                return 'e'
            case NotEq():
                return 'ne'
            case Lt():
                return 'l'
            case LtE():
                return 'le'
            case Gt():
                return 'g'
            case GtE():
                return 'ge'
            case _:
                raise Exception('operand_to_cc not implemented: ' + str(op))

    def calculate_tag(self, length, typ):
        mask = 0
        # für jedes tuple in unser tuple (also pointer) 1 schreiben in pointer mask
        for index, typ in enumerate(typ.types):
            if not isinstance(typ, TupleType):
                # bleibt 0
                continue
            # 1, da pointer
            mask |= 1 << index

        # unused | mask | length | forwarding
        return (mask << 7) | (length << 1) | 1

    def select_arg(self, e: expr) -> arg:
        match e:
            case GlobalValue(var):
                return x86_ast.Global(var)
            case Constant(True):
                return Immediate(1)

            case Constant(False):
                return Immediate(0)

            case Constant(num):
                return Immediate(num)

            case Name(var):
                return Variable(var)
            case _:

                raise Exception('select_arg not implemented: ' + repr(e))

    def select_assign(self, s: stmt) -> list[instr]:
        new_instrs = []

        match s:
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
                new_instrs.append(Callq(label_name("read_int"), 0))  #0 stellig, erwartet keine parameter
                new_instrs.append(Instr('movq', [Reg("rax"), assignee]))

            case Assign([lhs], Subscript(e1, Constant(n), _)):  # lhs = tup[n]
                lhs = self.select_arg(lhs)  # lhs'
                tup = self.select_arg(e1)  # tup'

                # warum nicht rax als temp register benutzen?
                # -> falls rhs' stack location ist, wird dann in patch instructions
                # movq tup', %rax
                # movq rhs', %rax
                # movq %rax, 8(n+1)(%rax)
                # -> tup' wird überschrieben

                tup_into_r11 = Instr('movq', [tup, Reg('r11')])
                mov_into_lhs = Instr('movq', [Deref("r11", 8 * (n + 1)), lhs])
                return [tup_into_r11, mov_into_lhs]
            case Assign([Subscript(e1, Constant(n), _)], e2):  # tup[n] = rhs
                tup = self.select_arg(e1)  # tup'
                rhs = self.select_arg(e2)  # rhs'

                tup_into_r11 = Instr('movq', [tup, Reg('r11')])
                mov_into_lhs = Instr('movq', [rhs, Deref('r11', 8 * (n + 1))])

                return [tup_into_r11, mov_into_lhs]
            case Assign([lhs], Call(Name('len'), [atm])):
                # tag lesen
                # extrahieren 6 bits (index 1 bis 6 (inklusive)) -> masking

                # mask = ((1 << (end - start + 1)) - 1) << start
                mask = 63

                tup = self.select_arg(atm)

                # kopieren von tup in r11, damit wir nicht überschreiben
                copy_to_r11 = Instr('movq', [tup, Reg('r11')])
                andq = Instr('andq', [Immediate(mask), Deref('r11', 0)])
                sarq = Instr('sarq', [Immediate(1), Deref('r11', 0)])  # right shift damit ergebnis an lsb ist

                # ergebnis liegt nun in r11 -> in lhs schreiben
                movq = Instr('movq', [Deref('r11', 0), self.select_arg(lhs)])
                return [copy_to_r11, andq, sarq, movq]

            case Assign([lhs], Allocate(length, typ)):
                # 0 -> forwarding (länge 1)
                # 1 - 6 -> tuple length (länge 6)
                # 7 -> 56 pointer mask (länge 50)
                # 57 -> 63 unused (länge 7)

                lhs_strich = self.select_arg(lhs)
                tag = self.calculate_tag(length, typ)

                movq_free_ptr_into_r11 = Instr('movq', [x86_ast.Global('free_ptr'), Reg('r11')])
                increase_free_ptr = Instr('addq', [Immediate(8 * (length + 1)), x86_ast.Global('free_ptr')])
                movq_tag_into_r11 = Instr('movq', [Immediate(tag), Deref('r11', 0)])
                movq_r11_into_lhs = Instr('movq', [Reg('r11'), lhs_strich])

                return [movq_free_ptr_into_r11, increase_free_ptr, movq_tag_into_r11, movq_r11_into_lhs]
            case Assign([Name(var)], Compare(lhs, [op], [rhs])):
                arg_left = self.select_arg(lhs)
                arg_right = self.select_arg(rhs)

                cmpq = Instr('cmpq', [arg_right, arg_left])
                set_instr = Instr('set' + self.operand_to_cc(op), [ByteReg('al')])
                movzbq = Instr('movzbq', [ByteReg('al'), Variable(var)])

                return [cmpq, set_instr, movzbq]

            case Assign([Name(var)], UnaryOp(Not(), rhs)):  # not mithilfe von xorq umschreiben
                arg = self.select_arg(rhs)
                var = Variable(var)

                if var == arg:
                    # var = not var
                    return [Instr('xorq', [Immediate(1), var])]

                # var = not atm
                return [Instr('movq', [arg, var]), Instr('xorq', [Immediate(1), var])]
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
            case Assign([Name(var)], atm):
                # entweder var = var oder var = constant, beides aber ein case, da select_arg das übernimmt
                # movq atm in var
                assignee = Variable(var)
                arg = self.select_arg(atm)
                new_instrs.append(Instr('movq', [arg, assignee]))

        return new_instrs

    def select_stmt(self, s: stmt) -> list[instr]:
        new_instrs = []

        match s:
            case If(Compare(lhs, [op], [rhs]), [Goto(then_label)], [Goto(else_label)]):
                cmpq = Instr('cmpq', [self.select_arg(rhs), self.select_arg(lhs)])
                jmp_body = JumpIf(self.operand_to_cc(op), then_label)
                jmp_else = Jump(else_label)
                return [cmpq, jmp_body, jmp_else]

            case Goto(label):
                return [Jump(label)]

            case Return(value):
                return [Instr('movq', [self.select_arg(value), Reg('rax')]),
                    Jump(label_name('conclusion'))]

            case If(Compare(lhs, [op], [rhs]), [Goto(then_label)], [Goto(else_label)]):
                cmpq = Instr('cmpq', [self.select_arg(rhs[0]), self.select_arg(lhs)])
                jmp_body = JumpIf(self.operand_to_cc(op), then_label)
                jmp_else = Jump(else_label)
                return [cmpq, jmp_body, jmp_else]

            case Goto(label):
                return [Jump(label)]

            case Return(value):
                return [Instr('movq', [self.select_arg(value), Reg('rax')]),
                        Jump('conclusion')]

            # print_int
            case Expr(Call(Name('print'), [e])):
                p_arg = self.select_arg(e)
                new_instrs.append(Instr('movq', [p_arg, Reg("rdi")]))
                new_instrs.append(Callq(label_name('print_int'), 1))  # 1 stellig

            # input_int
            case Expr(Call(Name('input_int'), [])):
                new_instrs.append(Callq(label_name('read_int'), 0))  # 0 stellig
            # exp
            case Assign([Name(_)], _) | Assign([Subscript(_)], _):
                return self.select_assign(s)  # selbst eine liste
            case Collect(size):
                # collect liest rdi, rsi
                # r15 pointer auf root_stack
                movq_r15_into_rdi = Instr('movq', [Reg('r15'), Reg('rdi')])
                movq_size_into_rsi = Instr('movq', [Immediate(size), Reg('rsi')])
                call_collect = Callq('collect', 2)  # 2 args -> rootstack_pr, bytes_requested

                return [movq_r15_into_rdi, movq_size_into_rsi, call_collect]


        return new_instrs

    def select_instructions(self, p: Module) -> X86Program:
        type_check_Ctup.TypeCheckCtup().type_check(p)
        self.type_environment = p.var_types

        new_body = {}
        for block_id, stmts in p.body.items():
            instrs = []
            for s in stmts:
                s = self.select_stmt(s)
                instrs += s
            new_body[block_id] = instrs

        prelude = []
        prelude.append(Instr('movq', [Immediate(16384), Reg('rdi')]))
        prelude.append(Instr('movq', [Immediate(16384), Reg('rsi')]))
        prelude.append(Callq('initialize', 2))
        prelude.append(Instr('movq', [x86_ast.Global('rootstack_begin'), Reg('r15')]))
        prelude.append(Instr('movq', [Immediate(0), Deref('r15', 0)]))
        prelude.append(Jump('start'))
        new_body['main'] = prelude

        return X86Program(new_body)

    ###########################################################################
    # Uncover Live
    ###########################################################################

    def read_vars(self, i: instr) -> set[location]:
        match i:
            case Callq(Name('collect'), _):
                return {Reg("rdi"), Reg("rsi")}
            case Instr('andq', [s, d]) | Instr('sarq', [s, d]):
                return get_loc_from_arg(s) | get_loc_from_arg(d)
            case Instr("movzbq", [s, d]):
                return get_loc_from_arg(s)
            case Instr("xorq", [s, d]) | Instr("cmpq", [s, d]):
                return get_loc_from_arg(s) | get_loc_from_arg(d)
            case Instr("pushq", [s]) | Instr("negq", [s]):
                # lesen jeweils s
                return get_loc_from_arg(s)
            case Instr("addq", [s, d]) | Instr("subq", [s, d]):
                # wir lesen s und auch d
                return get_loc_from_arg(s) | get_loc_from_arg(d)
            case Callq(_, arity):
                ret_value = set()
                for i in range(arity):
                    ret_value.add(argument_registers[i])
                return ret_value
            case Instr("movq", [s, _]):
                # wir lesen nur s, d ist schreibend also nicht in R(k)
                return get_loc_from_arg(s)
            case _:
                # alle anderen Instruktionen lesen nichts
                return set()

    def write_vars(self, i: instr) -> set[location]:
        match i:
            case Instr("movq", [_, d]):
                return get_loc_from_arg(d)
            case Instr('andq', [s, d]) | Instr('sarq', [s, d]):
                return get_loc_from_arg(d)
            case Instr("movzbq", [_, d]) | Instr("xorq", [_, d]):
                return get_loc_from_arg(d)
            case Instr(op, [d]) if 'set' in op:
                return get_loc_from_arg(d)
            case Callq(_, arity):
                # in jedem fall schreiben wir in rax (syscall number/return value)
                return {Reg('rax')}
            case Instr("addq", [_, d]) | Instr("subq", [_, d]) | Instr("popq", [d]) | Instr("movq", [_, d]) | Instr(
                "negq", [d]):
                # schreiben in d
                return get_loc_from_arg(d)
            case _:
                # ansonsten leere menge
                return set()

    def control_flow_graph(
            self, basic_blocks: dict[str, list[instr]]
    ) -> DirectedAdjList:
        cfg = DirectedAdjList()

        for block_id, block_items in basic_blocks.items():
            for i in block_items:
                match i:
                    case Jump(label):
                        cfg.add_edge(block_id, label)
                    case JumpIf(_, label):
                        cfg.add_edge(block_id, label)

        return cfg

    def transfer(self, basic_blocks, block_id, l_after: set[location]):
        if block_id == 'conclusion':
            l_before = set([Reg('rax'), Reg('rsp')])
        else:
            l_before = set()

        for instr in reversed(basic_blocks[block_id]):
            self.instr_to_lafter[instr] = l_after
            l_before = (l_after - self.write_vars(instr)) | self.read_vars(instr)
            l_after = l_before

        self.block_to_lafter[block_id] = l_after
        return l_before

    def uncover_live_blocks(self, basic_blocks) -> dict[instr, set[location]]:
        cfg = self.control_flow_graph(basic_blocks)

        analyze_dataflow(
            transpose(cfg),
            lambda label, l_after: self.transfer(basic_blocks, label, l_after),
            set(),
            lambda a, b: a.union(b),
        )

        return self.instr_to_lafter

    ############################################################################
    # Build Interference
    ############################################################################

    def build_interference(
            self, p: X86Program, live_blocks
    ) -> UndirectedAdjList:
        graph = UndirectedAdjList(vertex_label=label)

        for (_, vs) in live_blocks.items():
            for v in vs:
                graph.add_vertex(v)

        for _, instrs in p.body.items():
            for instr in instrs:
                l_after = live_blocks[instr]

                match instr:
                    case Instr('movq', [s, d]) | Instr('movzbq', [s, d]):
                        for v in l_after:
                            if v != s and v != d and not graph.has_edge(v, d):
                                graph.add_edge(v, d)

                    case Callq(_, _):
                        for v in l_after:
                            for v2 in caller_saved_registers:
                                if v != v2 and not graph.has_edge(v, v2):
                                    graph.add_edge(v, v2)
                    case _:
                        for v in l_after:
                            for d in self.write_vars(instr):
                                if v != d and not graph.has_edge(v, d):
                                    graph.add_edge(v, d)
        return graph

    def find_spiller(self, graph: UndirectedAdjList):
        max = None
        for v in graph.vertices():
            if max is None:
                max = v
                continue
            # max ist nicht none

            k_max = len(graph.adjacent(max))
            k_v = len(graph.adjacent(v))

            if k_v > k_max:
                max = v

        return max

    def get_possible_color(self, graph: UndirectedAdjList, v: location, colors: set[location]):
        possible_colors = colors.copy()
        for adjacent in graph.adjacent(v):
            neighbor_color = self.coloring.get(adjacent)
            if neighbor_color is not None and neighbor_color in possible_colors:
                possible_colors.remove(neighbor_color)
            elif type(adjacent) == Reg and adjacent in possible_colors:
                possible_colors.remove(adjacent)

        return possible_colors[0] if len(possible_colors) else None

    def is_allocated_tuple(self, vertex):
        for k, v in self.type_environment.items():
            if k == str(vertex):
                match v:
                    case TupleType(_):
                        return True
        return False

    def color_vertices(self, graph: UndirectedAdjList, stack: list[location], colors: set[location]):
        while len(stack) > 0:
            v = stack.pop()

            if type(v) != Variable:
                continue

            if self.is_allocated_tuple(v):
                if v not in self.coloring:
                    self.root_stack_size += 8
                    self.coloring[v] = Deref("r15", -self.root_stack_size)
                    continue

            possible_color = self.get_possible_color(graph, v, colors)
            if possible_color is None:
                continue

            if possible_color in callee_saved_registers and possible_color not in self.used_callees:
                # track callee saved registers um inhalt wiederherzustellen bevor wir retq machen
                self.used_callees.add(possible_color)

            self.coloring[v] = possible_color

        return self.coloring

    def get_vertice_less_than_k_adjacent(self, graph: UndirectedAdjList, k):
        for v in graph.vertices():
            if len(graph.adjacent(v)) >= k:
                continue
            return v

        return None

    def color_graph(self, graph: UndirectedAdjList, colors: set[location]):
        # input
        k = len(colors)
        stack = []  # iterativ anstatt rekursiv
        copy_graph = copy.deepcopy(graph)

        while len(graph.vertices()) > 0:
            # wähle knoten mit weniger als k nachbarn
            v = self.get_vertice_less_than_k_adjacent(graph, k)

            if v is not None:
                # entferne v aus rig und füge es zum stack hinzu
                stack.append(v)
                graph.remove_vertex(v)
                continue

            # es gibt keinen knoten mit weniger als k nachbarn
            # markiere einen als possibly_spilled und lege ihn auf stack
            possibly_spilled = self.find_spiller(graph)
            stack.append(possibly_spilled)
            graph.remove_vertex(possibly_spilled)

        return self.color_vertices(copy_graph, stack, colors)

    ############################################################################
    # Assign Homes
    ############################################################################
    # register allocater muss sicher stellen, dass
    # root stack für spilling tuple variablen benutzt wird
    # wenn tuple live während call gespilled wird, damit alive bleibt -> kanten ziehen zu callee saved registers

    def assign_homes_arg(self, a: arg, home: dict[Variable, arg]) -> arg:
        match a:
            case Variable(_):
                if a not in home and not self.is_allocated_tuple(a):
                    self.stack_size += 8  # 8 bytes stack erweitern
                    home[a] = Deref("rbp", -self.stack_size)  # neue variable auf stack, -8 , -16, -24, ...
                return home[a]

            case _:
                # nur variablen brauchen home assigned, rest kann direkt zurückgegeben werden
                return a

    def assign_homes_instr(self, i: instr, home: dict[Variable, arg]) -> instr:
        match i:
            case Instr(op, [arg1, arg2]):  # z.B movq
                return Instr(op, [self.assign_homes_arg(arg1, home), self.assign_homes_arg(arg2, home)])

            case Instr(op, [arg1]):  # z.B usub
                return Instr(op, [self.assign_homes_arg(arg1, home)])

            case _:
                # restlichen instructions müssen nicht assigned werden
                return i

    def assign_homes_instrs(self, ss: list[instr], home: dict[Variable, arg]) -> list[instr]:
        new_instrs = []
        # iteriere durch instruktions und assign homes
        for intrs in ss:
            new_instrs.append(self.assign_homes_instr(intrs, home))
        return new_instrs

    def assign_homes(self, p: X86Program) -> X86Program:
        p.body['conclusion'] = []

        live_blocks = self.uncover_live_blocks(p.body)
        rig = self.build_interference(p, live_blocks)
        home = self.color_graph(rig, registers_for_coloring)

        new_body = {}
        for block_id, instrs in p.body.items():
            new_body[block_id] = self.assign_homes_instrs(instrs, home)

        return X86Program(new_body)

    ###########################################################################
    # Patch Instructions
    ###########################################################################

    def patch_instr(self, i: instr) -> list[instr]:
        new_instrs = []

        match i:
            # cmpq darf als zweites argument kein immediate haben
            case Instr("cmpq", [arg, Immediate(x)]):
                # rax als temp register
                movq_instr = Instr("movq", [Immediate(x), Reg('rax')])
                cmpq_instr = Instr("cmpq", [arg, Reg("rax")])
                return [movq_instr, cmpq_instr]
            # movzbq muss als zweites argument ein register haben
            case Instr("movzbq", [arg, Deref(ref, offset)]):
                movzbq_instr = Instr("movzbq", [arg, Reg("rax")])
                movq_instr = Instr("movq", [Reg("rax"), Deref(ref, offset)])
                return [movq_instr, movzbq_instr]
            # benutze rax als temp register bei zwei stack argumenten
            case Instr(op, [Deref(reg1, left_offset), Deref(reg2, right_offset)]):

                # op -8(%rbp), -16(%rbp)
                # wird zu
                # movq -8(%rbp), %rax
                # op %rax, -16(%rbp)

                if left_offset != right_offset:  # um movq x x zu eliminieren
                    new_instrs.append(Instr('movq', [Deref(reg1, left_offset), Reg('rax')]))
                    new_instrs.append(Instr(op, [Reg('rax'), Deref(reg2, right_offset)]))
            case Instr("movq", [left, right]):
                if left != right:
                    new_instrs.append(i)
                # wenn left == right, dann mach nichts, movq x x eliminieren
            case _:
                # ansonsten einfach instruktion zurückgeben
                new_instrs.append(i)

        return new_instrs

    def patch_instrs(self, instrs: list[instr]) -> list[instr]:
        new_instrs = []
        for instr in instrs:
            new_instrs += self.patch_instr(instr)
        return new_instrs

    def patch_instructions(self, p: X86Program) -> X86Program:
        new_body = {}

        for block_id, block_items in p.body.items():
            new_body[block_id] = self.patch_instrs(block_items)

        return X86Program(new_body)

    ###########################################################################
    # Prelude & Conclusion
    #################################################################

    def prelude_and_conclusion(self, p: X86Program) -> X86Program:
        # noinspection PyListCreation
        new_instrs = []

        # prelude
        new_instrs.append(Instr('pushq', [Reg('rbp')]))
        new_instrs.append(Instr('movq', [Reg('rsp'), Reg('rbp')]))

        size_needed_to_save_callees = 8 * len(self.used_callees)

        # stack muss immer durch 16 teilbar sein
        total_stack_size = size_needed_to_save_callees + self.stack_size

        if total_stack_size % 16 != 0:
            tmp_stack_size = total_stack_size + 8
        else:
            tmp_stack_size = total_stack_size

        # vergrößer stack
        if tmp_stack_size > 0:
            new_instrs.append(Instr('subq', [Immediate(tmp_stack_size), Reg('rsp')]))



        # callee saved sichern
        if len(self.used_callees) > 0:
            for i, reg in enumerate(self.used_callees):
                new_instrs.append(Instr('movq', [reg, Deref('rbp', -(self.stack_size + (i + 1) * 8))]))

        if self.root_stack_size > 0:
            new_instrs.append(Instr('movq', [Immediate(16384), Reg('rdi')]))
            new_instrs.append(Instr('movq', [Immediate(16384), Reg('rsi')]))
            new_instrs.append(Callq('initialize', 2))
            new_instrs.append(Instr('movq', [x86_ast.Global('rootstack_begin'), Reg('r15')]))

        root_stack_counter = 0
        while root_stack_counter < self.root_stack_size:
            new_instrs.append(Instr('movq', [Immediate(0), Deref('r15', root_stack_counter)]))
            root_stack_counter += 8

        if self.root_stack_size > 0:
            new_instrs.append(Instr("addq", [Immediate(self.root_stack_size), Reg("r15")]))

        p.body['main'] = new_instrs + [Jump('start')]

        # conclusion
        conclusion = []

        # callee saved wiederherstellen
        if len(self.used_callees) > 0:
            for i, reg in enumerate(self.used_callees):
                conclusion.append(Instr('movq', [Deref('rbp', -(self.stack_size + (i + 1) * 8)), reg]))

        # verkleiner stack um genau die größe die wir ihn vergrößert haben
        if tmp_stack_size > 0:
            conclusion.append(Instr('addq', [Immediate(tmp_stack_size), Reg('rsp')]))

        if self.root_stack_size > 0:
            conclusion.append(Instr("subq", [Immediate(self.root_stack_size), Reg("r15")]))

        conclusion.append(Instr('popq', [Reg('rbp')]))
        conclusion.append(Instr('retq', []))

        p.body['conclusion'] = conclusion
        return X86Program(p.body)

    ##################################################
    # Compiler
    ##################################################

    def compile(self, s: str, logging=False) -> X86Program:
        compiler_passes = {
            'shrink': self.shrink,
            'reveal_functions': self.reveal_functions,
            'limit_functions': self.limit_functions,
            'expose allocation': self.expose_allocation,
            'remove complex operands': self.remove_complex_operands,
            'explicate control': self.explicate_control,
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
