	.globl main
main:
    pushq %rbp
    movq %rsp, %rbp
    subq $112, %rsp
    movq $1, -8(%rbp)
    movq $1, -16(%rbp)
    movq $1, -24(%rbp)
    movq -8(%rbp), %rax
    movq %rax, -32(%rbp)
    movq -16(%rbp), %rax
    addq %rax, -32(%rbp)
    movq -32(%rbp), %rax
    movq %rax, -40(%rbp)
    movq -24(%rbp), %rax
    addq %rax, -40(%rbp)
    movq -40(%rbp), %rax
    movq %rax, -48(%rbp)
    movq -8(%rbp), %rax
    addq %rax, -48(%rbp)
    movq -48(%rbp), %rax
    movq %rax, -56(%rbp)
    movq -16(%rbp), %rax
    addq %rax, -56(%rbp)
    movq -56(%rbp), %rax
    movq %rax, -64(%rbp)
    movq -24(%rbp), %rax
    addq %rax, -64(%rbp)
    movq -64(%rbp), %rax
    movq %rax, -72(%rbp)
    movq -8(%rbp), %rax
    addq %rax, -72(%rbp)
    movq -72(%rbp), %rax
    movq %rax, -80(%rbp)
    movq -16(%rbp), %rax
    addq %rax, -80(%rbp)
    movq -80(%rbp), %rax
    movq %rax, -88(%rbp)
    movq -24(%rbp), %rax
    addq %rax, -88(%rbp)
    movq -88(%rbp), %rax
    movq %rax, -96(%rbp)
    movq -8(%rbp), %rax
    addq %rax, -96(%rbp)
    movq -96(%rbp), %rax
    movq %rax, -104(%rbp)
    movq -16(%rbp), %rax
    addq %rax, -104(%rbp)
    movq -104(%rbp), %rax
    movq %rax, -112(%rbp)
    movq -24(%rbp), %rax
    addq %rax, -112(%rbp)
    movq -112(%rbp), %rdi
    callq print_int
    addq $112, %rsp
    popq %rbp
    retq 

