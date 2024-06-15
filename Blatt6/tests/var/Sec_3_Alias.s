	.globl main
main:
    pushq %rbp
    movq %rsp, %rbp
    movq $42, %rcx
    movq $0, %rdx
    addq %rdx, %rcx
    addq %rdx, %rcx
    addq %rdx, %rcx
    movq %rcx, %rdi
    callq print_int
    popq %rbp
    retq 

