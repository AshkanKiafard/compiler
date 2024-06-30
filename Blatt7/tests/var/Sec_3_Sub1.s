	.align 16
start:
    movq $2, %rbx
    movq $48, %rcx
    subq %rbx, %rcx
    movq %rcx, %rbx
    subq $4, %rbx
    movq %rbx, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

	.align 16
conclusion:
    movq -8(%rbp), %rbx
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
    jmp start


