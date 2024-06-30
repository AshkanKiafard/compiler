	.align 16
block_195:
    movq %rbx, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

	.align 16
block_197:
    subq $1, %rbx
    jmp while_196

	.align 16
block_199:
    subq $1, %rcx
    jmp while_198

	.align 16
while_198:
    cmpq $0, %rcx
    jne block_199
    jmp block_197

	.align 16
block_200:
    movq $2, %rcx
    jmp while_198

	.align 16
while_196:
    cmpq $0, %rbx
    jg block_200
    jmp block_195

	.align 16
start:
    movq $20, %rbx
    jmp while_196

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


