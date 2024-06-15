	.globl main
main:
    pushq %rbp
    movq %rsp, %rbp
    movq $2, %rcx
    movq $2, %rdx
    addq %rdx, %rcx
    movq %rcx, %rdi
    callq print_int
    popq %rbp
    retq 

