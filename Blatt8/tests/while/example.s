	.align 16
block_169:
    movq %rcx, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

	.align 16
block_171:
    addq %rbx, %rcx
    subq $1, %rbx
    jmp while_170

	.align 16
while_170:
    cmpq $0, %rbx
    jg block_171
    jmp block_169

	.align 16
start:
    movq $0, %rcx
    movq $5, %rbx
    jmp while_170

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


