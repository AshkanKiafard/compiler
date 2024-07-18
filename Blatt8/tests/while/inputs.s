	.align 16
block_180:
    movq %r12, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

	.align 16
block_182:
    addq %r13, %r12
    jmp while_181

	.align 16
while_181:
    cmpq %rbx, %r12
    jl block_182
    jmp block_180

	.align 16
start:
    callq read_int
    movq %rax, %r12
    movq $1, %r13
    callq read_int
    movq %rax, %rbx
    jmp while_181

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


