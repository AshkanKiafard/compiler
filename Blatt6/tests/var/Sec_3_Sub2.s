	.globl main
main:
    pushq %rbp
    movq %rsp, %rbp
    movq $6, %rcx
    movq %rcx, %rdx
    subq $2, %rdx
    movq $2, %rcx
    negq %rcx
    addq %rcx, %rdx
    movq %rdx, %rcx
    subq $2, %rcx
    movq %rcx, %rdi
    callq print_int
    popq %rbp
    retq 

