	.globl main
main:
    pushq %rbp
    movq %rsp, %rbp
    subq $32, %rsp
    movq $15, -8(%rbp)
    movq $10, -16(%rbp)
    addq $5, -16(%rbp)
    movq $5, -24(%rbp)
    addq $5, -24(%rbp)
    movq -24(%rbp), %rax
    movq %rax, -32(%rbp)
    addq $5, -32(%rbp)
    addq $32, %rsp
    popq %rbp
    retq 

