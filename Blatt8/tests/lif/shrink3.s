	.align 16
block_158:
    movq $0, %rax
    jmp conclusion

	.align 16
block_159:
    movq $0, %rdi
    callq print_int
    jmp block_158

	.align 16
block_160:
    movq $1, %rdi
    callq print_int
    jmp block_158

	.align 16
start:
    jmp block_160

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


