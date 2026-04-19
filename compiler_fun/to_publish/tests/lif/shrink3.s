	.align 16
block_154:
    movq $0, %rax
    jmp mainconclusion

	.align 16
block_155:
    movq $0, %rdi
    callq print_int
    jmp block_154

	.align 16
block_156:
    movq $1, %rdi
    callq print_int
    jmp block_154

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


