	.align 16
block_191:
    movq $1, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

	.align 16
block_193:
    movq $0, %rdi
    callq print_int
    jmp while_192

	.align 16
while_192:
    movq $1, %rax
    cmpq $2, %rax
    je block_193
    jmp block_191

	.align 16
while_194:
    jmp while_192

	.align 16
start:
    jmp while_194

	.globl main
	.align 16
main:
    pushq %rbp
    movq %rsp, %rbp
    subq $144, %rsp
    movq %r12, -120(%rbp)
    movq %r13, -128(%rbp)
    movq %rbx, -136(%rbp)
    movq %r14, -144(%rbp)
    jmp start

	.align 16
conclusion:
    movq -120(%rbp), %r12
    movq -128(%rbp), %r13
    movq -136(%rbp), %rbx
    movq -144(%rbp), %r14
    addq $144, %rsp
    popq %rbp
    retq 


