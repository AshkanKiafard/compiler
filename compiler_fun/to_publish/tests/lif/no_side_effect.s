	.align 16
mainstart:
    movq $1, %rbx
    addq $2, %rbx
    addq $3, %rbx
    movq $0, %rdi
    callq print_int
    movq $5, %rbx
    addq $6, %rbx
    addq $7, %rbx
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


