	.align 16
block_188:
    movq %r12, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

	.align 16
block_190:
    movq %r13, %r12
    addq %r12, %r13
    addq $1, %r14
    jmp while_189

	.align 16
while_189:
    cmpq %rbx, %r14
    jl block_190
    jmp block_188

	.align 16
start:
    movq $0, %r12
    movq $1, %r13
    movq $0, %r14
    callq read_int
    movq %rax, %rbx
    jmp while_189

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


