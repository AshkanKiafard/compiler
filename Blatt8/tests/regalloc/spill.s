	.align 16
start:
    movq $1, %r12
    movq $1, %rbx
    movq $1, %r13
    movq $1, %rbx
    movq $1, %rbx
    movq $1, %r14
    movq $1, %rbx
    movq $1, %rbx
    movq $1, %rbx
    movq $1, %rbx
    movq $1, %rbx
    movq $1, %rbx
    movq $1, %rbx
    movq $1, %rbx
    movq $1, %rbx
    movq $1, %rbx
    movq $1, %rbx
    movq $1, %rbx
    movq $1, %rbx
    movq $1, %rbx
    movq $1, %rbx
    movq $1, %rbx
    movq $1, %rbx
    movq $1, %rbx
    movq $1, %rbx
    movq $1, %rbx
    movq %r12, %rcx
    addq %rbx, %rcx
    addq %r13, %rcx
    movq %rcx, %rdi
    callq print_int
    movq %r12, %rcx
    addq %rbx, %rcx
    addq %r13, %rcx
    addq %rbx, %rcx
    addq %rbx, %rcx
    addq %r14, %rcx
    addq %rbx, %rcx
    addq %rbx, %rcx
    addq %rbx, %rcx
    addq %rbx, %rcx
    addq %rbx, %rcx
    addq %rbx, %rcx
    addq %rbx, %rcx
    addq %rbx, %rcx
    addq %rbx, %rcx
    addq %rbx, %rcx
    addq %rbx, %rcx
    addq %rbx, %rcx
    addq %rbx, %rcx
    addq %rbx, %rcx
    addq %rbx, %rcx
    addq %rbx, %rcx
    addq %rbx, %rcx
    addq %rbx, %rcx
    addq %rbx, %rcx
    addq %rbx, %rcx
    movq %rcx, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

	.globl main
	.align 16
main:
    pushq %rbp
    movq %rsp, %rbp
    subq $144, %rsp
    movq %r12, -120(%rbp)
    movq %r14, -128(%rbp)
    movq %rbx, -136(%rbp)
    movq %r13, -144(%rbp)
    jmp start

	.align 16
conclusion:
    movq -120(%rbp), %r12
    movq -128(%rbp), %r14
    movq -136(%rbp), %rbx
    movq -144(%rbp), %r13
    addq $144, %rsp
    popq %rbp
    retq 


