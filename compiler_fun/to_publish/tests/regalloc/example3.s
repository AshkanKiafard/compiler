	.align 16
mainstart:
    callq read_int
    movq %rax, -8(%rbp)
    movq $1, %r14
    movq -8(%rbp), %rbx
    addq %r14, %rbx
    movq %rbx, %rdi
    callq print_int
    callq read_int
    movq %rax, %r13
    movq $1, %r12
    movq -8(%rbp), %rbx
    addq %r13, %rbx
    addq %r12, %rbx
    movq %rbx, %rdi
    callq print_int
    callq read_int
    movq %rax, %rcx
    movq -8(%rbp), %rbx
    addq %r14, %rbx
    addq %r13, %rbx
    addq %r12, %rbx
    addq %rcx, %rbx
    movq %rbx, %rdi
    callq print_int
    movq $0, %rax
    jmp mainconclusion

	.align 16
mainconclusion:
    addq $16, %rsp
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
    subq $16, %rsp
    jmp mainstart


