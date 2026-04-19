	.align 16
mainstart:
    movq $6, %rbx
    subq $2, %rbx
    movq $2, %rcx
    negq %rcx
    addq %rcx, %rbx
    subq $2, %rbx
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


