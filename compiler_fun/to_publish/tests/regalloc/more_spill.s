	.align 16
mainstart:
    callq read_int
    movq %rax, -8(%rbp)
    movq $1, -16(%rbp)
    movq $1, -24(%rbp)
    movq $1, -32(%rbp)
    movq $1, -40(%rbp)
    movq $1, -48(%rbp)
    movq $1, -56(%rbp)
    movq $1, -64(%rbp)
    movq $1, -72(%rbp)
    callq read_int
    movq %rax, -80(%rbp)
    movq $1, -88(%rbp)
    movq $1, -96(%rbp)
    movq $1, -104(%rbp)
    movq $1, -112(%rbp)
    movq $1, -120(%rbp)
    movq $1, -128(%rbp)
    movq $1, -136(%rbp)
    movq $1, -144(%rbp)
    movq $1, -152(%rbp)
    movq $1, -160(%rbp)
    movq $1, -168(%rbp)
    movq $1, -176(%rbp)
    movq $1, -184(%rbp)
    movq $1, %r14
    movq $1, %r13
    callq read_int
    movq %rax, %r12
    movq -8(%rbp), %rbx
    addq -16(%rbp), %rbx
    addq -24(%rbp), %rbx
    movq %rbx, %rdi
    callq print_int
    movq -8(%rbp), %rbx
    addq -16(%rbp), %rbx
    addq -24(%rbp), %rbx
    addq -32(%rbp), %rbx
    addq -40(%rbp), %rbx
    addq -48(%rbp), %rbx
    addq -56(%rbp), %rbx
    addq -64(%rbp), %rbx
    addq -72(%rbp), %rbx
    addq -80(%rbp), %rbx
    addq -88(%rbp), %rbx
    addq -96(%rbp), %rbx
    addq -104(%rbp), %rbx
    addq -112(%rbp), %rbx
    addq -120(%rbp), %rbx
    addq -128(%rbp), %rbx
    addq -136(%rbp), %rbx
    addq -144(%rbp), %rbx
    addq -152(%rbp), %rbx
    addq -160(%rbp), %rbx
    addq -168(%rbp), %rbx
    addq -176(%rbp), %rbx
    addq -184(%rbp), %rbx
    addq %r14, %rbx
    addq %r13, %rbx
    addq %r12, %rbx
    movq %rbx, %rdi
    callq print_int
    movq $0, %rax
    jmp mainconclusion

	.align 16
mainconclusion:
    addq $192, %rsp
    popq %r14
    popq %r13
    popq %r12
    popq %rbx
    popq %rbp
    retq 

	.globl main
	.align 16
main:
    pushq %rbp
    movq %rsp, %rbp
    pushq %rbx
    pushq %r12
    pushq %r13
    pushq %r14
    subq $192, %rsp
    jmp mainstart


