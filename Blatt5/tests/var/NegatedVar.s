	.globl main
main:
    pushq %rbp
    movq %rsp, %rbp
    subq $48, %rsp
    movq $10, -8(%rbp)
    movq -8(%rbp), %rax
    movq %rax, -16(%rbp)
    negq -16(%rbp)
    movq -16(%rbp), %rax
    movq %rax, -24(%rbp)
    negq -24(%rbp)
    callq read_int
    movq %rax, -32(%rbp)
    movq -24(%rbp), %rax
    movq %rax, -40(%rbp)
    movq -32(%rbp), %rax
    subq %rax, -40(%rbp)
    movq -40(%rbp), %rdi
    callq print_int
    addq $48, %rsp
    popq %rbp
    retq 

