	.align 16
block_149:
    movq %rbx, %rdi
    callq print_int
    movq $0, %rax
    jmp mainconclusion

	.align 16
block_150:
    movq $1, %rbx
    addq $2, %rbx
    addq $3, %rbx
    jmp block_149

	.align 16
block_151:
    movq $1, %rbx
    negq %rbx
    movq $2, %rcx
    negq %rcx
    addq %rcx, %rbx
    movq $3, %rcx
    negq %rcx
    addq %rcx, %rbx
    jmp block_149

	.align 16
mainstart:
    movq $4, %rbx
    addq $2, %rbx
    cmpq $0, %rbx
    jg block_150
    jmp block_151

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


