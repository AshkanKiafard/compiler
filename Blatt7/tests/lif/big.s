	.align 16
block_103:
    movq $0, %rax
    jmp conclusion

	.align 16
block_104:
    movq $1, %rbx
    addq $2, %rbx
    addq $3, %rbx
    subq $4, %rbx
    movq %rbx, %rdi
    callq print_int
    jmp block_103

	.align 16
block_105:
    movq $1, %rbx
    subq $2, %rbx
    subq $3, %rbx
    movq %rbx, %rdi
    callq print_int
    jmp block_103

	.align 16
block_106:
    addq %r12, %rbx
    addq %r9, %rbx
    addq %r10, %rbx
    addq %rcx, %rbx
    addq %rdi, %rbx
    addq %r13, %rbx
    addq %r14, %rbx
    addq %rsi, %rbx
    addq %r8, %rbx
    addq %rdx, %rbx
    movq %rbx, %rdi
    callq print_int
    jmp block_103

	.align 16
block_107:
    movq $10, %rdx
    negq %rdx
    jmp block_106

	.align 16
block_108:
    movq $10, %rdx
    jmp block_106

	.align 16
block_109:
    cmpq $1, %rcx
    je block_104
    jmp block_105

	.align 16
block_110:
    movq $1, %rbx
    movq $1, %r12
    movq $1, %r9
    movq $1, %r10
    movq $1, %rcx
    movq $1, %rdi
    movq $1, %r13
    movq $1, %r14
    movq $1, %rsi
    movq $1, %r8
    cmpq $1, %rbx
    je block_107
    jmp block_108

	.align 16
start:
    callq read_int
    movq %rax, %rbx
    callq read_int
    movq %rax, %rcx
    cmpq $0, %rbx
    je block_109
    jmp block_110

	.align 16
conclusion:
    movq -136(%rbp), %rbx
    movq -144(%rbp), %r13
    movq -152(%rbp), %r12
    movq -160(%rbp), %r14
    addq $160, %rsp
    popq %rbp
    retq 

	.globl main
	.align 16
main:
    pushq %rbp
    movq %rsp, %rbp
    subq $160, %rsp
    movq %rbx, -136(%rbp)
    movq %r13, -144(%rbp)
    movq %r12, -152(%rbp)
    movq %r14, -160(%rbp)
    jmp start


