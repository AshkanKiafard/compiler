	.align 16
block_119:
    movq $0, %rax
    jmp conclusion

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
    movq %rax, %rbx
    movq $42, %rcx
    addq %rbx, %rcx
    movq %rcx, %rdi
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
    movq %rax, %rbx
    callq read_int
    movq %rax, %rcx
    cmpq %rcx, %rbx
    jge block_123
    jmp block_124

	.align 16
start:
    callq read_int
    movq %rax, %r12
    callq read_int
    movq %rax, %rbx
    cmpq %rbx, %r12
    je block_125
    jmp block_124

	.globl main
	.align 16
main:
    pushq %rbp
    movq %rsp, %rbp
    subq $144, %rsp
    movq %r13, -120(%rbp)
    movq %r12, -128(%rbp)
    movq %rbx, -136(%rbp)
    movq %r14, -144(%rbp)
    jmp start

	.align 16
conclusion:
    movq -120(%rbp), %r13
    movq -128(%rbp), %r12
    movq -136(%rbp), %rbx
    movq -144(%rbp), %r14
    addq $144, %rsp
    popq %rbp
    retq 


