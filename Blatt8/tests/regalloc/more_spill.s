	.align 16
start:
    callq read_int
    movq %rax, %r12
    movq $1, %rbx
    movq $1, %rbx
    movq $1, %rbx
    movq $1, %rbx
    movq $1, %r13
    movq $1, %r14
    movq $1, -8(%rbp)
    movq $1, -16(%rbp)
    callq read_int
    movq %rax, -24(%rbp)
    movq $1, -32(%rbp)
    movq $1, -40(%rbp)
    movq $1, -48(%rbp)
    movq $1, -56(%rbp)
    movq $1, -64(%rbp)
    movq $1, -72(%rbp)
    movq $1, -80(%rbp)
    movq $1, -88(%rbp)
    movq $1, -96(%rbp)
    movq $1, -104(%rbp)
    movq $1, -112(%rbp)
    movq $1, %rbx
    movq $1, %rbx
    movq $1, %rbx
    movq $1, %rbx
    callq read_int
    movq %rax, %rbx
    movq %r12, %rcx
    addq %rbx, %rcx
    addq %rbx, %rcx
    movq %rcx, %rdi
    callq print_int
    movq %r12, %rcx
    addq %rbx, %rcx
    addq %rbx, %rcx
    addq %rbx, %rcx
    addq %rbx, %rcx
    addq %r13, %rcx
    addq %r14, %rcx
    addq -8(%rbp), %rcx
    addq -16(%rbp), %rcx
    addq -24(%rbp), %rcx
    addq -32(%rbp), %rcx
    addq -40(%rbp), %rcx
    addq -48(%rbp), %rcx
    addq -56(%rbp), %rcx
    addq -64(%rbp), %rcx
    addq -72(%rbp), %rcx
    addq -80(%rbp), %rcx
    addq -88(%rbp), %rcx
    addq -96(%rbp), %rcx
    addq -104(%rbp), %rcx
    addq -112(%rbp), %rcx
    addq %rbx, %rcx
    addq %rbx, %rcx
    addq %rbx, %rcx
    addq %rbx, %rcx
    addq %rbx, %rcx
    movq %rcx, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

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


