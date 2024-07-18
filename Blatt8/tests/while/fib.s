	.align 16
block_172:
    movq $0, %rax
    jmp conclusion

	.align 16
block_174:
    movq %rbx, %rdi
    callq print_int
    movq %rbx, %rcx
    addq %r12, %rcx
    movq %r12, %rbx
    movq %rcx, %r12
    addq $1, %r13
    jmp while_173

	.align 16
while_173:
    cmpq %r14, %r13
    jl block_174
    jmp block_172

	.align 16
start:
    callq read_int
    movq %rax, %r14
    movq $0, %rbx
    movq $1, %r12
    movq $0, %r13
    jmp while_173

	.globl main
	.align 16
main:
    pushq %rbp
    movq %rsp, %rbp
    subq $144, %rsp
    movq %r13, -120(%rbp)
    movq %r12, -128(%rbp)
    movq %rbx, -136(%rbp)
    movq %r14, -144(%rbp)
    jmp start

	.align 16
conclusion:
    movq -120(%rbp), %r13
    movq -128(%rbp), %r12
    movq -136(%rbp), %rbx
    movq -144(%rbp), %r14
    addq $144, %rsp
    popq %rbp
    retq 


