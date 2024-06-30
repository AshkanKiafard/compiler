	.align 16
block_172:
    movq $0, %rax
    jmp conclusion

	.align 16
block_174:
    movq %r14, %rdi
    callq print_int
    movq %r14, %rcx
    addq %r13, %rcx
    movq %r13, %r14
    movq %rcx, %r13
    addq $1, %rbx
    jmp while_173

	.align 16
while_173:
    cmpq %r12, %rbx
    jl block_174
    jmp block_172

	.align 16
start:
    callq read_int
    movq %rax, %r12
    movq $0, %r14
    movq $1, %r13
    movq $0, %rbx
    jmp while_173

	.align 16
conclusion:
    movq -136(%rbp), %rbx
    movq -144(%rbp), %r13
    movq -152(%rbp), %r12
    movq -160(%rbp), %r14
    addq $160, %rsp
    popq %rbp
    retq 

	.globl main
	.align 16
main:
    pushq %rbp
    movq %rsp, %rbp
    subq $160, %rsp
    movq %rbx, -136(%rbp)
    movq %r13, -144(%rbp)
    movq %r12, -152(%rbp)
    movq %r14, -160(%rbp)
    jmp start


