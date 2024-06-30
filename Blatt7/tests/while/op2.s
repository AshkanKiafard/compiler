	.align 16
block_204:
    movq %rbx, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

	.align 16
block_206:
    addq $1, %rbx
    jmp while_205

	.align 16
while_205:
    cmpq $10, %rbx
    jle block_206
    jmp block_204

	.align 16
start:
    movq $0, %rbx
    jmp while_205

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


