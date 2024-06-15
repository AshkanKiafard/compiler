	.globl main
main:
    pushq %rbp
    movq %rsp, %rbp
    movq $4, %rcx
    addq $4, %rcx
    movq $40, %rdx
    addq %rcx, %rdx
    movq %rdx, %rcx
    addq $2, %rcx
    movq %rcx, %rdi
    callq print_int
    popq %rbp
    retq 

