	.align 16
block_12:
    movq free_ptr(%rip), %r11
    addq $16, free_ptr(%rip)
    movq $131, 0(%r11)
    movq %r11, -8(%r15)
    movq -8(%r15), %r11
    movq -16(%r15), %rax
    movq %rax, 8(%r11)
    movq -8(%r15), %rax
    movq %rax, -24(%r15)
    movq -24(%r15), %r11
    movq 8(%r11), %rax
    movq %rax, -32(%r15)
    movq -32(%r15), %r11
    movq 16(%r11), %rcx
    movq %rcx, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

	.align 16
block_13:
    movq %r15, %rdi
    movq $16, %rsi
    callq collect
    jmp block_12

	.align 16
block_14:
    movq free_ptr(%rip), %r11
    addq $24, free_ptr(%rip)
    movq $133, 0(%r11)
    movq %r11, -40(%r15)
    movq -40(%r15), %r11
    movq -48(%r15), %rax
    movq %rax, 8(%r11)
    movq -40(%r15), %r11
    movq %rdx, 16(%r11)
    movq -40(%r15), %rax
    movq %rax, -56(%r15)
    movq -56(%r15), %rax
    movq %rax, -16(%r15)
    movq free_ptr(%rip), %rcx
    addq $16, %rcx
    cmpq fromspace_end(%rip), %rcx
    jl block_12
    jmp block_13

	.align 16
block_15:
    movq %r15, %rdi
    movq $24, %rsi
    callq collect
    jmp block_14

	.align 16
block_16:
    movq free_ptr(%rip), %r11
    addq $16, free_ptr(%rip)
    movq $3, 0(%r11)
    movq %r11, -64(%r15)
    movq -64(%r15), %r11
    movq %rdx, 8(%r11)
    movq -64(%r15), %rax
    movq %rax, -48(%r15)
    movq $42, %rdx
    movq free_ptr(%rip), %rcx
    addq $24, %rcx
    cmpq fromspace_end(%rip), %rcx
    jl block_14
    jmp block_15

	.align 16
block_17:
    movq %r15, %rdi
    movq $16, %rsi
    callq collect
    jmp block_16

	.align 16
start:
    movq $7, %rdx
    movq free_ptr(%rip), %rcx
    addq $16, %rcx
    cmpq fromspace_end(%rip), %rcx
    jl block_16
    jmp block_17

	.globl main
	.align 16
main:
    pushq %rbp
    movq %rsp, %rbp
    movq $16384, %rdi
    movq $16384, %rsi
    callq initialize
    movq rootstack_begin(%rip), %r15
    movq $0, 0(%r15)
    addq $8, %r15
    movq $0, 0(%r15)
    addq $8, %r15
    movq $0, 0(%r15)
    addq $8, %r15
    movq $0, 0(%r15)
    addq $8, %r15
    movq $0, 0(%r15)
    addq $8, %r15
    movq $0, 0(%r15)
    addq $8, %r15
    movq $0, 0(%r15)
    addq $8, %r15
    movq $0, 0(%r15)
    addq $8, %r15
    jmp start

	.align 16
conclusion:
    popq %rbp
    retq 


