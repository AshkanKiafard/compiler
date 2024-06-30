	.align 16
start:
    callq read_int
    movq %rax, %r12
    callq read_int
    movq %rax, %rbx
    movq %r12, %rcx
    addq %rbx, %rcx
    movq %rcx, %rbx
    addq $42, %rbx
    movq %rbx, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

	.align 16
conclusion:
    movq -8(%rbp), %rbx
    movq -16(%rbp), %r12
    addq $16, %rsp
    popq %rbp
    retq 

	.globl main
	.align 16
main:
    pushq %rbp
    movq %rsp, %rbp
    subq $16, %rsp
    movq %rbx, -8(%rbp)
    movq %r12, -16(%rbp)
    jmp start


