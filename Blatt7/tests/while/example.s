	.align 16
block_169:
    movq %rbx, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

	.align 16
block_171:
    addq %rcx, %rbx
    subq $1, %rcx
    jmp while_170

	.align 16
while_170:
    cmpq $0, %rcx
    jg block_171
    jmp block_169

	.align 16
start:
    movq $0, %rbx
    movq $5, %rcx
    jmp while_170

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


