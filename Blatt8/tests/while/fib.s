	.align 16
block_172:
    movq $0, %rax
    jmp conclusion

	.align 16
block_174:
    movq %r13, %rdi
    callq print_int
    movq %r13, %rcx
    addq %r14, %rcx
    movq %r14, %r13
    movq %rcx, %r14
    addq $1, %r12
    jmp while_173

	.align 16
while_173:
    cmpq %rbx, %r12
    jl block_174
    jmp block_172

	.align 16
start:
    callq read_int
    movq %rax, %rbx
    movq $0, %r13
    movq $1, %r14
    movq $0, %r12
    jmp while_173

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


