	.align 16
block_174:
    addq %rcx, %rbx
    movq %rbx, %rdi
    callq print_int
    movq $0, %rax
    jmp mainconclusion

	.align 16
block_175:
    movq $2, %rcx
    jmp block_174

	.align 16
mainstart:
    movq $4, %rbx
    jmp block_175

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


