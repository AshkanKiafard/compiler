	.align 16
block_103:
    movq $0, %rax
    jmp mainconclusion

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
    addq %r14, %rbx
    addq %rdx, %rbx
    addq %rcx, %rbx
    addq %r8, %rbx
    addq %rsi, %rbx
    addq %r9, %rbx
    addq %rdi, %rbx
    addq %r13, %rbx
    addq %r10, %rbx
    addq %r12, %rbx
    movq %rbx, %rdi
    callq print_int
    jmp block_103

	.align 16
block_107:
    movq $10, %r12
    negq %r12
    jmp block_106

	.align 16
block_108:
    movq $10, %r12
    jmp block_106

	.align 16
block_109:
    cmpq $1, %rbx
    je block_104
    jmp block_105

	.align 16
block_110:
    movq $1, %rbx
    movq $1, %r14
    movq $1, %rdx
    movq $1, %rcx
    movq $1, %r8
    movq $1, %rsi
    movq $1, %r9
    movq $1, %rdi
    movq $1, %r13
    movq $1, %r10
    cmpq $1, %r12
    je block_107
    jmp block_108

	.align 16
mainstart:
    callq read_int
    movq %rax, %r12
    callq read_int
    movq %rax, %rbx
    cmpq $0, %r12
    je block_109
    jmp block_110

	.align 16
mainconclusion:
    popq %r14
    popq %r13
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
    pushq %r13
    pushq %r14
    jmp mainstart


