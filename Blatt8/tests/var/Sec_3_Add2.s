	.align 16
start:
    movq $1, %rcx
    movq %rcx, %rbx
    addq %rcx, %rbx
    addq $1, %rbx
    addq $1, %rbx
    addq %rbx, %rcx
    movq %rcx, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

	.globl main
	.align 16
main:
    pushq %rbp
    movq %rsp, %rbp
    subq $16, %rsp
    movq %rbx, -8(%rbp)
    jmp start

	.align 16
conclusion:
    movq -8(%rbp), %rbx
    addq $16, %rsp
    popq %rbp
    retq 


