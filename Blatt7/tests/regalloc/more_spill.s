	.align 16
start:
    callq read_int
    movq %rax, %r13
    movq $1, %r12
    movq $1, %rcx
    movq $1, %r14
    movq $1, %rcx
    movq $1, -8(%rbp)
    movq $1, -16(%rbp)
    movq $1, -24(%rbp)
    movq $1, -32(%rbp)
    callq read_int
    movq %rax, -40(%rbp)
    movq $1, -48(%rbp)
    movq $1, -56(%rbp)
    movq $1, -64(%rbp)
    movq $1, -72(%rbp)
    movq $1, -80(%rbp)
    movq $1, -88(%rbp)
    movq $1, -96(%rbp)
    movq $1, -104(%rbp)
    movq $1, -112(%rbp)
    movq $1, -120(%rbp)
    movq $1, -128(%rbp)
    movq $1, %rbx
    movq $1, %rcx
    movq $1, %rbx
    movq $1, %rdx
    callq read_int
    movq %rax, %rbx
    movq %r13, %rsi
    addq %r12, %rsi
    addq %rcx, %rsi
    movq %rsi, %rdi
    callq print_int
    movq %r13, %rsi
    addq %r12, %rsi
    addq %rcx, %rsi
    addq %r14, %rsi
    addq %rcx, %rsi
    addq -8(%rbp), %rsi
    addq -16(%rbp), %rsi
    addq -24(%rbp), %rsi
    addq -32(%rbp), %rsi
    addq -40(%rbp), %rsi
    addq -48(%rbp), %rsi
    addq -56(%rbp), %rsi
    addq -64(%rbp), %rsi
    addq -72(%rbp), %rsi
    addq -80(%rbp), %rsi
    addq -88(%rbp), %rsi
    addq -96(%rbp), %rsi
    addq -104(%rbp), %rsi
    addq -112(%rbp), %rsi
    addq -120(%rbp), %rsi
    addq -128(%rbp), %rsi
    addq %rbx, %rsi
    addq %rcx, %rsi
    movq %rsi, %rcx
    addq %rbx, %rcx
    addq %rdx, %rcx
    addq %rbx, %rcx
    movq %rcx, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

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


