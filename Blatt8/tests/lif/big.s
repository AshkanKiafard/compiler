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
    addq %rbx, %rcx
    addq %r13, %rcx
    addq %rdi, %rcx
    addq %rbx, %rcx
    movq %rcx, %rbx
    addq %rdx, %rbx
    addq %rsi, %rbx
    addq %r8, %rbx
    addq %r9, %rbx
    addq %r10, %rbx
    addq %r14, %rbx
    movq %rbx, %rdi
    callq print_int
    jmp block_103

	.align 16
block_107:
    movq $10, %r14
    negq %r14
    jmp block_106

	.align 16
block_108:
    movq $10, %r14
    jmp block_106

	.align 16
block_109:
    cmpq $1, %rbx
    je block_104
    jmp block_105

	.align 16
block_110:
    movq $1, %rcx
    movq $1, %rbx
    movq $1, %r13
    movq $1, %rdi
    movq $1, %rbx
    movq $1, %rdx
    movq $1, %rsi
    movq $1, %r8
    movq $1, %r9
    movq $1, %r10
    cmpq $1, %r12
    je block_107
    jmp block_108

	.align 16
start:
    callq read_int
    movq %rax, %r12
    callq read_int
    movq %rax, %rbx
    cmpq $0, %r12
    je block_109
    jmp block_110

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


