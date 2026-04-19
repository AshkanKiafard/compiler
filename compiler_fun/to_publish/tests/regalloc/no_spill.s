	.align 16
mainstart:
    movq $1, %r14
    movq $1, %r13
    movq $1, %r12
    movq %r14, %rbx
    addq %r13, %rbx
    movq %rbx, %rdi
    callq print_int
    movq %r14, %rbx
    addq %r13, %rbx
    addq %r12, %rbx
    movq %rbx, %rdi
    callq print_int
    movq $0, %rax
    jmp mainconclusion

	.align 16
mainconclusion:
    popq %r14
    popq %r13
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
    pushq %r13
    pushq %r14
    jmp mainstart


