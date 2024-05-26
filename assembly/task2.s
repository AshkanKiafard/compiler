    .globl main
main:
    pushq %rbp

    callq read_int
    movq %rax, %rbx

    callq read_int
    addq %rax, %rbx

    movq %rbx, %rdi

    callq print_int

    popq %rbp
    retq