	.align 16
block_234:
    movq %r12, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

	.align 16
block_236:
    movq $5, %r12
    addq %rbx, %r12
    addq $1, %rcx
    jmp while_235

	.align 16
while_235:
    cmpq $2, %rcx
    jl block_236
    jmp block_234

	.align 16
start:
    movq $0, %r12
    callq read_int
    movq %rax, %rbx
    movq $0, %rcx
    jmp while_235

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


