	.align 16
block_175:
    movq %r12, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

	.align 16
block_177:
    subq %rbx, %r12
    jmp while_176

	.align 16
block_178:
    subq %r12, %rbx
    jmp while_176

	.align 16
block_179:
    cmpq %rbx, %r12
    jg block_177
    jmp block_178

	.align 16
while_176:
    cmpq $0, %rbx
    jne block_179
    jmp block_175

	.align 16
start:
    callq read_int
    movq %rax, %r12
    callq read_int
    movq %rax, %rbx
    jmp while_176

	.globl main
	.align 16
main:
    pushq %rbp
    movq %rsp, %rbp
    subq $144, %rsp
    movq %r12, -120(%rbp)
    movq %r13, -128(%rbp)
    movq %rbx, -136(%rbp)
    movq %r14, -144(%rbp)
    jmp start

	.align 16
conclusion:
    movq -120(%rbp), %r12
    movq -128(%rbp), %r13
    movq -136(%rbp), %rbx
    movq -144(%rbp), %r14
    addq $144, %rsp
    popq %rbp
    retq 


