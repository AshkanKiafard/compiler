    .globl main
main:
    pushq %rbp
    movq %rsp, %rbp
    subq $16, %rsp
    movq $40, -8(%rbp)
    addq $2, -8(%rbp)

    movq $3, -16(%rbp)
    negq -16(%rbp)
    subq $2, -16(%rbp)

    movq -16(%rbp), %rbx
    addq %rbx, -8(%rbp)
    movq -8(%rbp), %rdi


    callq print_int
    addq $16, %rsp
    popq %rbp
    retq