	.align 16
mainstart:
    movq $1, %rbx
    movq $42, %rdx
    addq $7, %rbx
    movq %rbx, %rcx
    addq %rdx, %rbx
    negq %rcx
    addq %rcx, %rbx
    movq %rbx, %rdi
    callq print_int
    movq $0, %rax
    jmp mainconclusion

	.align 16
mainconclusion:
    addq $8, %rsp
    popq %rbx
    popq %rbp
    retq 

	.globl main
	.align 16
main:
    pushq %rbp
    movq %rsp, %rbp
    pushq %rbx
    subq $8, %rsp
    jmp mainstart


