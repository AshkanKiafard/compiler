	.globl main
main:
    pushq %rbp
    movq %rsp, %rbp
    subq $32, %rsp
    movq $5, -8(%rbp)
    subq $3, -8(%rbp)
    movq -8(%rbp), %rax
    movq %rax, -16(%rbp)
    subq $2, -16(%rbp)
    movq -16(%rbp), %rax
    movq %rax, -24(%rbp)
    movq -8(%rbp), %rax
    subq %rax, -24(%rbp)
    movq $5, -32(%rbp)
    movq -24(%rbp), %rax
    subq %rax, -32(%rbp)
    movq -8(%rbp), %rdi
    callq print_int
    movq -16(%rbp), %rdi
    callq print_int
    movq -24(%rbp), %rdi
    callq print_int
    movq -32(%rbp), %rdi
    callq print_int
    addq $32, %rsp
    popq %rbp
    retq 

