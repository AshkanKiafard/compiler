	.align 16
block_185:
    movq %r12, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

	.align 16
block_187:
    movq %r12, %rdx
    addq %rbx, %rdx
    addq %r14, %rdx
    movq %rdx, %r12
    addq %r13, %r12
    jmp while_186

	.align 16
while_186:
    cmpq %rcx, %r12
    jl block_187
    jmp block_185

	.align 16
start:
    movq $1, %rbx
    callq read_int
    movq %rax, %r12
    movq $1, %r14
    movq $1, %r13
    callq read_int
    movq %rax, %rcx
    jmp while_186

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


