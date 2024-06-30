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


