	.align 16
block_149:
    movq %rbx, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

	.align 16
block_150:
    movq $1, %rbx
    addq $2, %rbx
    addq $3, %rbx
    jmp block_149

	.align 16
block_151:
    movq $1, %rbx
    negq %rbx
    movq $2, %rcx
    negq %rcx
    addq %rcx, %rbx
    movq $3, %rcx
    negq %rcx
    addq %rcx, %rbx
    jmp block_149

	.align 16
start:
    movq $4, %rbx
    addq $2, %rbx
    cmpq $0, %rbx
    jg block_150
    jmp block_151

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


