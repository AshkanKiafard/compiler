	.align 16
start:
    callq read_int
    movq %rax, %r13
    movq $1, %r14
    movq %r13, %rbx
    addq %r14, %rbx
    movq %rbx, %rdi
    callq print_int
    callq read_int
    movq %rax, %rbx
    movq $1, %r12
    movq %r13, %rcx
    addq %rbx, %rcx
    addq %r12, %rcx
    movq %rcx, %rdi
    callq print_int
    callq read_int
    movq %rax, %rdx
    movq %r13, %rcx
    addq %r14, %rcx
    addq %rbx, %rcx
    movq %rcx, %rbx
    addq %r12, %rbx
    addq %rdx, %rbx
    movq %rbx, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

	.globl main
	.align 16
main:
    pushq %rbp
    movq %rsp, %rbp
    subq $32, %rsp
    movq %r12, -8(%rbp)
    movq %r14, -16(%rbp)
    movq %rbx, -24(%rbp)
    movq %r13, -32(%rbp)
    jmp start

	.align 16
conclusion:
    movq -8(%rbp), %r12
    movq -16(%rbp), %r14
    movq -24(%rbp), %rbx
    movq -32(%rbp), %r13
    addq $32, %rsp
    popq %rbp
    retq 


