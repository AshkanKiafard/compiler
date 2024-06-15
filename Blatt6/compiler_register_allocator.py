import compiler_var as compiler
from graph import UndirectedAdjList
from ast import *
from x86_ast import *
import copy

caller_saved_registers: set[location] = set(
    [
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
)

callee_saved_registers: set[location] = set(
    [Reg('rsp'), Reg('rbp'), Reg('rbx'), Reg('r12'), Reg('r13'), Reg('r14'), Reg('r15')]
)

registers_for_coloring: set[location] = set([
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
)


def get_loc_from_arg(a: arg) -> set[location]:
    match a:
        case Reg(_):
            return set([a])
        case Variable(_):
            return set([a])
        case ByteReg(_):
            return set([a])
        case _:
            return set([])


class Compiler(compiler.Compiler):
    def __init__(self):
        self.stack_size = 0
        self.used_callees = set()
        self.coloring = {}

    ###########################################################################
    # Uncover Live
    ###########################################################################

    def read_vars(self, i: instr) -> set[location]:
        match i:
            case Instr("pushq", [s]) | Instr("neq", [s]):
                # lesen jeweils s
                return get_loc_from_arg(s)
            case Instr("addq", [s, d]) | Instr("subq", [s, d]):
                # wir lesen s und auch d
                return get_loc_from_arg(s) | get_loc_from_arg(d)
            # TODO paamter list for bigger arity
            case Callq(_, arity):
                ret_value = set()
                if arity == 1:
                    # wir lesen nur bei einem callq wenn wir auch einen parameter haben
                    ret_value = {Reg('rdi')}
                return ret_value
            case Instr("movq", [s, _]):
                # wir lesen nur s, d ist schreibend also nicht in R(k)
                return get_loc_from_arg(s)
            case _:
                # alle anderen Instruktionen lesen nichts
                return set()

        # W(k), um liveness analysis zu machen

    def write_vars(self, i: instr) -> set[location]:
        match i:
            case Callq(_, arity):
                # in jedem fall schreiben wir in rax (syscall number/return value)
                return {Reg('rax')}
            case Instr("addq", [_, d]) | Instr("subq", [_, d]) | Instr("popq", [d]) | Instr("movq", [_, d]) | Instr("negq", [d]):
                # schreiben in d
                return get_loc_from_arg(d)
            case _:
                # ansonsten leere menge
                return set()

    def uncover_live(self, p: X86Program) -> dict[instr, set[location]]:
        result = {}

        l_after = set()

        for i in reversed(p.body):
            result[i] = l_after

            l_before = (l_after - self.write_vars(i)) | self.read_vars(i)
            # l_after(i+1) = l_before(i)
            l_after = l_before

        return result
        

    ############################################################################
    # Build Interference
    ############################################################################

    def build_interference(self, p: X86Program, live_after: dict[instr, set[location]]) -> UndirectedAdjList:
        label = lambda v: v.id if isinstance(v, Reg) else str(v)
        graph = UndirectedAdjList(vertex_label=label)

        for (_, vs) in live_after.items():
            for v in vs:
                graph.add_vertex(v)

        ######

        for i in p.body:
            locations = live_after[i]
            match i:
                case Instr("movq", [s, d]):
                    for v in locations:
                        if v != s and v != d and not graph.has_edge(d, v):
                            graph.add_edge(d, v)
                case Callq(_, _):
                    for v in locations:
                        for reg in caller_saved_registers:
                            if v != reg and not graph.has_edge(v, reg):
                                graph.add_edge(v, reg)
                case _:
                    for v in self.write_vars(i):
                        for d in locations:
                            if v != d and not graph.has_edge(v, d):
                                graph.add_edge(v, d)
        return graph
    ############################################################################
    # Allocate Registers
    ############################################################################

    def find_spiller(self, graph: UndirectedAdjList):
        max = None
        for v in graph.vertices():
            if max is None:
                max = v
                continue
            #max ist nicht none

            k_max = len(graph.adjacent(max))
            k_v = len(graph.adjacent(v))

            if k_v > k_max:
                max = v

        return max

    def get_possible_color(self, graph: UndirectedAdjList, v: location, colors: set[location]):
        #Mengen differenz zwischen allen Farben und farben der nachbarn
        neighbour_colors = set()
        for adjacent in graph.adjacent(v):
            neighbor_color = self.coloring.get(adjacent)
            if neighbor_color is not None:
                neighbour_colors.add(neighbor_color)
        
        difference = colors.difference(neighbour_colors)
        return difference.pop() if len(difference) > 0 else None


    def color_vertices(self,  graph: UndirectedAdjList, stack: list[location], colors: set[location]):
        while len(stack) > 0:
            v = stack.pop()
            if type(v) == Reg:
                continue

            possible_color = self.get_possible_color(graph, v, colors)
            if possible_color is None:
                continue

            if possible_color in callee_saved_registers and possible_color not in self.used_callees:
                #track callee saved registers um inhalt wiederherzustellen bevor wir retq machen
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
        #input
        k = len(colors)
        stack = [] #iterativ anstatt rekursiv
        copy_graph = copy.deepcopy(graph)

        while len(graph.vertices()) > 0:
            #wähle knoten mit weniger als k nachbarn
            v = self.get_vertice_less_than_k_adjacent(graph, k)

            if v is not None:
                #entferne v aus rig und füge es zu stack hinzu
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

    def assign_homes(self, p: X86Program) -> X86Program:
        self.stack_size = 0  # reset stack size für jedes programm
        global_dict = self.color_graph( self.build_interference(p, self.uncover_live(p)), registers_for_coloring)

        return X86Program(self.assign_homes_instrs(p.body, global_dict))
    
    ############################################################################
    # Select Statement
    ############################################################################

    def select_stmt(self, s: stmt) -> list[instr]:
        new_instrs = []

        match s:
            #print_int
            case Expr(Call(Name('print'), [e])):
                p_arg = self.select_arg(e)
                new_instrs.append(Instr('movq', [Reg("rdi"), Reg("rax")]))
                new_instrs.append(Instr('movq', [p_arg, Reg("rdi")]))
                new_instrs.append(Callq('print_int', 1)) #1 stellig
                new_instrs.append(Instr('movq', [Reg("rax"), Reg("rdi")]))

            #input_int
            case Expr(Call(Name('input_int'), [])):
                new_instrs.append(Callq('input_int', 0)) #0 stellig
            #exp
            case Assign([Name(_)], _):
                return self.select_assign(s) #selbst eine liste

        return new_instrs

    ############################################################################
    # Prelude & Conclusion
    ############################################################################
    

    def prelude_and_conclusion(self, p: X86Program) -> X86Program:
        new_instrs = []

        # prelude
        new_instrs.append(Instr('pushq', [Reg('rbp')]))
        new_instrs.append(Instr('movq', [Reg('rsp'), Reg('rbp')]))

        size_needed_to_save_callees = 8 * len(self.used_callees)

        # stack muss immer durch 16 teilbar sein
        total_stack_size = size_needed_to_save_callees + self.stack_size

        tmp_stack_size = 0
        if total_stack_size % 16 != 0:
            tmp_stack_size = total_stack_size + 8
        else:
            tmp_stack_size = total_stack_size


        # vergrößer stack
        if tmp_stack_size > 0:
            new_instrs.append(Instr('subq', [Immediate(tmp_stack_size), Reg('rsp')]))

        #callee saved sichern
        if len(self.used_callees) > 0:
            for i, reg in enumerate(self.used_callees):
                new_instrs.append(Instr('movq', [reg, Deref('rbp', -(self.stack_size + (i + 1) * 8))]))

        # füge alle instruktionen hinzu
        new_instrs += p.body

        #callee saved wiederherstellen
        if len(self.used_callees) > 0:
            for i, reg in enumerate(self.used_callees):
                new_instrs.append(Instr('movq', [Deref('rbp', -(self.stack_size + (i + 1) * 8)), reg]))

        # verkleiner stack um genau die größe die wir ihn vergrößert haben
        if tmp_stack_size > 0:
            new_instrs.append(Instr('addq', [Immediate(tmp_stack_size), Reg('rsp')]))

        new_instrs.append(Instr('popq', [Reg('rbp')]))
        new_instrs.append(Instr('retq', []))

        return X86Program(new_instrs)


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
