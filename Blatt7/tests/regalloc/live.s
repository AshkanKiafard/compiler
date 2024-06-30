	.align 16
start:
    movq $1, %rbx
    movq $0, %r12
    movq %rbx, %rdi
    callq print_int
    movq %r12, %rdi
    callq print_int
    movq $2, %rcx
    addq %rcx, %rbx
    movq %rbx, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

	.align 16
conclusion:
    movq -8(%rbp), %rbx
    movq -16(%rbp), %r13
    movq -24(%rbp), %r12
    movq -32(%rbp), %r14
    addq $32, %rsp
    popq %rbp
    retq 

	.globl main
	.align 16
main:
    pushq %rbp
    movq %rsp, %rbp
    subq $32, %rsp
    movq %rbx, -8(%rbp)
    movq %r13, -16(%rbp)
    movq %r12, -24(%rbp)
    movq %r14, -32(%rbp)
    jmp start


