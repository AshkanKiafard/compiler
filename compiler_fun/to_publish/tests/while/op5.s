	.align 16
block_213:
    movq %rbx, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

	.align 16
block_215:
    subq $1, %rbx
    jmp while_214

	.align 16
while_214:
    cmpq $0, %rbx
    jne block_215
    jmp block_213

	.align 16
start:
    movq $10, %rbx
    jmp while_214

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


