	.globl main
main:
    pushq %rbp
    movq %rsp, %rbp
    subq $16, %rsp
    movq $10, -8(%rbp)
    addq $10, -8(%rbp)
    movq -8(%rbp), %rax
    movq %rax, -16(%rbp)
    addq $10, -16(%rbp)
    addq $16, %rsp
    popq %rbp
    retq 

