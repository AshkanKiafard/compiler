	.globl main
main:
    pushq %rbp
    movq %rsp, %rbp
    movq $2, %rcx
    movq $48, %rdx
    subq %rcx, %rdx
    movq %rdx, %rcx
    subq $4, %rcx
    movq %rcx, %rdi
    callq print_int
    popq %rbp
    retq 

