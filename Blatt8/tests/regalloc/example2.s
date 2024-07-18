	.align 16
start:
    movq $1, %rbx
    movq $42, %rcx
    addq $7, %rbx
    movq %rbx, %rdx
    addq %rcx, %rbx
    movq %rdx, %rcx
    negq %rcx
    addq %rcx, %rbx
    movq %rbx, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

	.globl main
	.align 16
main:
    pushq %rbp
    movq %rsp, %rbp
    subq $16, %rsp
    movq %r12, -8(%rbp)
    movq %rbx, -16(%rbp)
    jmp start

	.align 16
conclusion:
    movq -8(%rbp), %r12
    movq -16(%rbp), %rbx
    addq $16, %rsp
    popq %rbp
    retq 


