	.align 16
block_27:
    movq $0, %rax
    jmp conclusion

	.align 16
block_28:
    movq %rsi, %rdi
    callq print_int
    jmp block_27

	.align 16
block_30:
    movq %r8, %r11
    movq 8(%r11), %r9
    addq %r9, %rsi
    addq $1, %rdx
    jmp loop_29

	.align 16
loop_29:
    cmpq %rcx, %rdx
    jl block_30
    jmp block_28

	.align 16
block_31:
    movq $0, %rdx
    movq %r8, %rax
    movq 0(%rax), %rax
    andq $126, %rax
    sarq $1, %rax
    movq %rax, %rcx
    subq -8(%rbp), %rcx
    jmp loop_29

	.align 16
block_32:
    movq $1, %rdi
    callq print_int
    jmp block_27

	.align 16
block_33:
    movq free_ptr(%rip), %r11
    addq $168, free_ptr(%rip)
    movq $41, 0(%r11)
    movq %r11, -8(%r15)
    movq -8(%r15), %r11
    movq %r8, 8(%r11)
    movq -8(%r15), %r11
    movq %r11, 16(%r11)
    movq -8(%r15), %r11
    movq %rdx, 24(%r11)
    movq -8(%r15), %r11
    movq -16(%rbp), %rax
    movq %rax, 32(%r11)
    movq -8(%r15), %r11
    movq -24(%rbp), %rax
    movq %rax, 40(%r11)
    movq -8(%r15), %r11
    movq -32(%rbp), %rax
    movq %rax, 48(%r11)
    movq -8(%r15), %r11
    movq %rcx, 56(%r11)
    movq -8(%r15), %r11
    movq -40(%rbp), %rax
    movq %rax, 64(%r11)
    movq -8(%r15), %r11
    movq -48(%rbp), %rax
    movq %rax, 72(%r11)
    movq -8(%r15), %r11
    movq -56(%rbp), %rax
    movq %rax, 80(%r11)
    movq -8(%r15), %r11
    movq -64(%rbp), %rax
    movq %rax, 88(%r11)
    movq -8(%r15), %r11
    movq -72(%rbp), %rax
    movq %rax, 96(%r11)
    movq -8(%r15), %r11
    movq -80(%rbp), %rax
    movq %rax, 104(%r11)
    movq -8(%r15), %r11
    movq %r10, 112(%r11)
    movq -8(%r15), %r11
    movq %rsi, 120(%r11)
    movq -8(%r15), %r11
    movq -88(%rbp), %rax
    movq %rax, 128(%r11)
    movq -8(%r15), %r11
    movq -96(%rbp), %rax
    movq %rax, 136(%r11)
    movq -8(%r15), %r11
    movq -104(%rbp), %rax
    movq %rax, 144(%r11)
    movq -8(%r15), %r11
    movq %r9, 152(%r11)
    movq -8(%r15), %r11
    movq -112(%rbp), %rax
    movq %rax, 160(%r11)
    movq -8(%r15), %r8
    movq $0, %rsi
    cmpq $0, -8(%rbp)
    je block_31
    jmp block_32

	.align 16
block_34:
    movq %r15, %rdi
    movq $168, %rsi
    callq collect
    jmp block_33

	.align 16
start:
    callq read_int
    movq %rax, -8(%rbp)
    movq $1, %r8
    movq $2, %r11
    movq $3, %rdx
    movq $4, -16(%rbp)
    movq $5, -24(%rbp)
    movq $6, -32(%rbp)
    movq $7, %rcx
    movq $8, -40(%rbp)
    movq $9, -48(%rbp)
    movq $10, -56(%rbp)
    movq $11, -64(%rbp)
    movq $12, -72(%rbp)
    movq $13, -80(%rbp)
    movq $14, %r10
    movq $15, %rsi
    movq $16, -88(%rbp)
    movq $17, -96(%rbp)
    movq $18, -104(%rbp)
    movq $19, %r9
    movq $20, -112(%rbp)
    movq free_ptr(%rip), %rax
    movq %rax, -120(%rbp)
    movq -120(%rbp), %rax
    movq %rax, -128(%rbp)
    addq $168, -128(%rbp)
    movq fromspace_end(%rip), %rax
    movq %rax, -136(%rbp)
    movq -136(%rbp), %rax
    cmpq %rax, -128(%rbp)
    jl block_33
    jmp block_34

	.globl main
	.align 16
main:
    pushq %rbp
    movq %rsp, %rbp
    subq $144, %rsp
    movq $16384, %rdi
    movq $16384, %rsi
    callq initialize
    movq rootstack_begin(%rip), %r15
    movq $0, 0(%r15)
    addq $8, %r15
    jmp start

	.align 16
conclusion:
    addq $144, %rsp
    popq %rbp
    retq 


