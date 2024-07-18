	.align 16
block_10:
    movq %rcx, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

	.align 16
block_11:
    movq $42, %rcx
    jmp block_10

	.align 16
block_12:
    movq $0, %rcx
    jmp block_10

	.align 16
block_13:
    cmpq %rcx, %rsi
    sete %al
    movzbq %al, %rcx
    cmpq $0, %rcx
    je block_11
    jmp block_12

	.align 16
block_14:
    movq free_ptr(%rip), %r11
    addq $24, free_ptr(%rip)
    movq $5, 0(%r11)
    movq %r11, %r8
    movq %r8, %r11
    movq %rcx, 8(%r11)
    movq %r8, %r11
    movq %rdx, 16(%r11)
    movq %r8, %rcx
    cmpq %rsi, %rsi
    je block_13
    jmp block_12

	.align 16
block_15:
    movq %r15, %rdi
    movq $24, %rsi
    callq collect
    jmp block_14

	.align 16
block_16:
    movq free_ptr(%rip), %r11
    addq $24, free_ptr(%rip)
    movq $5, 0(%r11)
    movq %r11, %rsi
    movq %rsi, %r11
    movq %rcx, 8(%r11)
    movq %rsi, %r11
    movq %rdx, 16(%r11)
    movq $3, %rcx
    movq $7, %rdx
    movq free_ptr(%rip), %r8
    addq $24, %r8
    cmpq fromspace_end(%rip), %r8
    jl block_14
    jmp block_15

	.align 16
block_17:
    movq %r15, %rdi
    movq $24, %rsi
    callq collect
    jmp block_16

	.align 16
start:
    movq $3, %rcx
    movq $7, %rdx
    movq free_ptr(%rip), %rsi
    addq $24, %rsi
    cmpq fromspace_end(%rip), %rsi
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
    jmp start

	.align 16
conclusion:
    popq %rbp
    retq 


