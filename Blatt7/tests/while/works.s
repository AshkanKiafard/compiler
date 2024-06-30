	.align 16
block_234:
    movq %rbx, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

	.align 16
block_236:
    movq $5, %rbx
    addq %rdx, %rbx
    addq $1, %rcx
    jmp while_235

	.align 16
while_235:
    cmpq $2, %rcx
    jl block_236
    jmp block_234

	.align 16
start:
    movq $0, %rbx
    callq read_int
    movq %rax, %rdx
    movq $0, %rcx
    jmp while_235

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


