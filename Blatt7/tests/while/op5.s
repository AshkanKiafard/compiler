	.align 16
block_213:
    movq %rbx, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

	.align 16
block_215:
    subq $1, %rbx
    jmp while_214

	.align 16
while_214:
    cmpq $0, %rbx
    jne block_215
    jmp block_213

	.align 16
start:
    movq $10, %rbx
    jmp while_214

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


