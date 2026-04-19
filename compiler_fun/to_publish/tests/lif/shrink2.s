	.align 16
block_153:
    movq $0, %rax
    jmp mainconclusion

	.align 16
mainstart:
    movq $1, %rdi
    callq print_int
    jmp block_153

	.align 16
mainconclusion:
    popq %rbp
    retq 

	.globl main
	.align 16
main:
    pushq %rbp
    movq %rsp, %rbp
    jmp mainstart


