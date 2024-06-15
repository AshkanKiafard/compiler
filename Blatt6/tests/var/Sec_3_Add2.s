	.globl main
main:
    pushq %rbp
    movq %rsp, %rbp
    movq $1, %rcx
    movq %rcx, %rdx
    addq %rcx, %rdx
    addq $1, %rdx
    addq $1, %rdx
    addq %rdx, %rcx
    movq %rcx, %rdi
    callq print_int
    popq %rbp
    retq 

