	.align 16
block_119:
    movq $0, %rax
    jmp mainconclusion

	.align 16
block_120:
    movq %rbx, %rdi
    callq print_int
    jmp block_119

	.align 16
block_121:
    movq $1, %rbx
    jmp block_120

	.align 16
block_122:
    movq $42, %rbx
    jmp block_120

	.align 16
block_123:
    callq read_int
    movq %rax, %rcx
    movq $42, %rbx
    addq %rcx, %rbx
    movq %rbx, %rdi
    callq print_int
    jmp block_119

	.align 16
block_124:
    callq read_int
    movq %rax, %rbx
    cmpq $0, %rbx
    je block_121
    jmp block_122

	.align 16
block_125:
    callq read_int
    movq %rax, %r12
    callq read_int
    movq %rax, %rbx
    cmpq %rbx, %r12
    jge block_123
    jmp block_124

	.align 16
mainstart:
    callq read_int
    movq %rax, %r12
    callq read_int
    movq %rax, %rbx
    cmpq %rbx, %r12
    je block_125
    jmp block_124

	.align 16
mainconclusion:
    popq %r12
    popq %rbx
    popq %rbp
    retq 

	.globl main
	.align 16
main:
    pushq %rbp
    movq %rsp, %rbp
    pushq %rbx
    pushq %r12
    jmp mainstart


