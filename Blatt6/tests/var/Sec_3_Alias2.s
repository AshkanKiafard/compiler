	.globl main
main:
    pushq %rbp
    movq %rsp, %rbp
    movq $1, %rcx
    movq %rcx, %rdi
    callq print_int
    popq %rbp
    retq 

