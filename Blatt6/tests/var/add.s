	.globl main
main:
    pushq %rbp
    movq %rsp, %rbp
    movq $40, %rcx
    addq $2, %rcx
    movq %rcx, %rdi
    callq print_int
    popq %rbp
    retq 

