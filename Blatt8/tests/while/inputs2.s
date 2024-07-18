	.align 16
block_185:
    movq %r13, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

	.align 16
block_187:
    movq %r13, %rcx
    addq %r12, %rcx
    addq %rbx, %rcx
    movq %rcx, %r13
    addq %r14, %r13
    jmp while_186

	.align 16
while_186:
    cmpq %rdx, %r13
    jl block_187
    jmp block_185

	.align 16
start:
    movq $1, %r12
    callq read_int
    movq %rax, %r13
    movq $1, %rbx
    movq $1, %r14
    callq read_int
    movq %rax, %rdx
    jmp while_186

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


