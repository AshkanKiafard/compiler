	.align 16
block_33:
    movq free_ptr(%rip), %r11
    addq $72, free_ptr(%rip)
    movq $17, 0(%r11)
    movq %r11, -8(%r15)
    movq -8(%r15), %r11
    movq %r10, 8(%r11)
    movq -8(%r15), %r11
    movq %r9, 16(%r11)
    movq -8(%r15), %r11
    movq %rdx, 24(%r11)
    movq -8(%r15), %r11
    movq -8(%rbp), %rax
    movq %rax, 32(%r11)
    movq -8(%r15), %r11
    movq %rsi, 40(%r11)
    movq -8(%r15), %r11
    movq -16(%rbp), %rax
    movq %rax, 48(%r11)
    movq -8(%r15), %r11
    movq %rcx, 56(%r11)
    movq -8(%r15), %r11
    movq %r8, 64(%r11)
    movq -8(%r15), %rsi
    movq $0, %r8
    movq 8(%r11), %rcx
    movq 16(%r11), %rdx
    addq %rdx, %rcx
    movq 24(%r11), %rdx
    addq %rdx, %rcx
    movq 32(%r11), %rdx
    movq %rcx, %r8
    addq %rdx, %r8
    movq %rsi, %r11
    movq 8(%r11), %rcx
    movq %r8, %rdx
    addq %rcx, %rdx
    movq %rsi, %r11
    movq 16(%r11), %rcx
    addq %rcx, %rdx
    movq %rsi, %r11
    movq 24(%r11), %rcx
    addq %rcx, %rdx
    movq %rsi, %r11
    movq 32(%r11), %rcx
    movq %rdx, %r8
    addq %rcx, %r8
    movq %r8, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

	.align 16
block_34:
    movq %r15, %rdi
    movq $72, %rsi
    callq collect
    jmp block_33

	.align 16
block_35:
    movq free_ptr(%rip), %r11
    addq $40, free_ptr(%rip)
    movq $9, 0(%r11)
    movq %r11, %rcx
    movq %rcx, %r11
    movq %r8, 8(%r11)
    movq %rcx, %r11
    movq %r9, 16(%r11)
    movq %rcx, %r11
    movq %rsi, 24(%r11)
    movq %rcx, %r11
    movq %rdx, 32(%r11)
    movq %rcx, %r11
    movq $1, %r10
    movq $1, %r9
    movq $1, %rdx
    movq $1, -8(%rbp)
    movq $1, %rsi
    movq $1, -16(%rbp)
    movq $1, %rcx
    movq $1, %r8
    movq free_ptr(%rip), %rax
    movq %rax, -24(%rbp)
    movq -24(%rbp), %rax
    movq %rax, -32(%rbp)
    addq $72, -32(%rbp)
    movq fromspace_end(%rip), %rax
    movq %rax, -40(%rbp)
    movq -40(%rbp), %rax
    cmpq %rax, -32(%rbp)
    jl block_33
    jmp block_34

	.align 16
block_36:
    movq %r15, %rdi
    movq $40, %rsi
    callq collect
    jmp block_35

	.align 16
start:
    movq $1, %r8
    movq $1, %r9
    movq $1, %rsi
    movq $1, %rdx
    movq free_ptr(%rip), %rcx
    movq %rcx, %r10
    addq $40, %r10
    movq fromspace_end(%rip), %rcx
    cmpq %rcx, %r10
    jl block_35
    jmp block_36

	.globl main
	.align 16
main:
    pushq %rbp
    movq %rsp, %rbp
    subq $48, %rsp
    movq $16384, %rdi
    movq $16384, %rsi
    callq initialize
    movq rootstack_begin(%rip), %r15
    movq $0, 0(%r15)
    addq $8, %r15
    jmp start

	.align 16
conclusion:
    addq $48, %rsp
    popq %rbp
    retq 


