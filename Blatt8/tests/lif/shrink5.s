	.align 16
block_166:
    addq %rcx, %rbx
    movq %rbx, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

	.align 16
block_167:
    movq $0, %rcx
    jmp block_166

	.align 16
block_168:
    movq $2, %rcx
    jmp block_166

	.align 16
start:
    movq $4, %rbx
    jmp block_168

	.globl main
	.align 16
main:
    pushq %rbp
    movq %rsp, %rbp
    subq $144, %rsp
    movq %r12, -120(%rbp)
    movq %r14, -128(%rbp)
    movq %rbx, -136(%rbp)
    movq %r13, -144(%rbp)
    jmp start

	.align 16
conclusion:
    movq -120(%rbp), %r12
    movq -128(%rbp), %r14
    movq -136(%rbp), %rbx
    movq -144(%rbp), %r13
    addq $144, %rsp
    popq %rbp
    retq 


