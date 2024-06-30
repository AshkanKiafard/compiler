	.align 16
block_175:
    movq %rbx, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

	.align 16
block_177:
    subq %rcx, %rbx
    jmp while_176

	.align 16
block_178:
    subq %rbx, %rcx
    jmp while_176

	.align 16
block_179:
    cmpq %rcx, %rbx
    jg block_177
    jmp block_178

	.align 16
while_176:
    cmpq $0, %rcx
    jne block_179
    jmp block_175

	.align 16
start:
    callq read_int
    movq %rax, %rbx
    callq read_int
    movq %rax, %rcx
    jmp while_176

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


