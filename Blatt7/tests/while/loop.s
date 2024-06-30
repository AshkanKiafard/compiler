	.align 16
block_188:
    movq %rbx, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

	.align 16
block_190:
    movq %r12, %rbx
    addq %rbx, %r12
    addq $1, %r13
    jmp while_189

	.align 16
while_189:
    cmpq %rcx, %r13
    jl block_190
    jmp block_188

	.align 16
start:
    movq $0, %rbx
    movq $1, %r12
    movq $0, %r13
    callq read_int
    movq %rax, %rcx
    jmp while_189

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


