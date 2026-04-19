	.align 16
mainstart:
    movq $1, %rbx
    movq $0, %r12
    movq %rbx, %rdi
    callq print_int
    movq %r12, %rdi
    callq print_int
    movq $2, %rcx
    addq %rcx, %rbx
    movq %rbx, %rdi
    callq print_int
    movq $0, %rax
    jmp mainconclusion

	.align 16
mainconclusion:
    popq %r12
    popq %rbx
    popq %rbp
    retq 

	.globl main
	.align 16
main:
    pushq %rbp
    movq %rsp, %rbp
    pushq %rbx
    pushq %r12
    jmp mainstart


