	.align 16
block_18:
    movq free_ptr(%rip), %r11
    addq $32, free_ptr(%rip)
    movq $775, 0(%r11)
    movq %r11, %r8
    movq %r8, %r11
    movq %rcx, 8(%r11)
    movq %r8, %r11
    movq %rsi, 16(%r11)
    movq %r8, %r11
    movq %rdx, 24(%r11)
    movq %r8, %rcx
    movq %rcx, %rax
    movq 0(%rax), %rax
    andq $126, %rax
    sarq $1, %rax
    movq %rax, %rcx
    movq %rcx, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

	.align 16
block_19:
    movq %r15, %rdi
    movq $32, %rsi
    callq collect
    jmp block_18

	.align 16
block_20:
    movq free_ptr(%rip), %r11
    addq $24, free_ptr(%rip)
    movq $261, 0(%r11)
    movq %r11, %rsi
    movq %rsi, %r11
    movq %rcx, 8(%r11)
    movq %rsi, %r11
    movq %rdx, 16(%r11)
    movq %rsi, %r8
    movq $1, %rcx
    movq %rdx, %rsi
    movq %r8, %rdx
    movq free_ptr(%rip), %r8
    addq $32, %r8
    movq fromspace_end(%rip), %r9
    cmpq %r9, %r8
    jl block_18
    jmp block_19

	.align 16
block_21:
    movq %r15, %rdi
    movq $24, %rsi
    callq collect
    jmp block_20

	.align 16
block_22:
    movq free_ptr(%rip), %r11
    addq $8, free_ptr(%rip)
    movq $1, 0(%r11)
    movq %r11, %rcx
    movq %rcx, %rdx
    movq $1, %rcx
    movq free_ptr(%rip), %rsi
    addq $24, %rsi
    movq fromspace_end(%rip), %r8
    cmpq %r8, %rsi
    jl block_20
    jmp block_21

	.align 16
block_23:
    movq %r15, %rdi
    movq $8, %rsi
    callq collect
    jmp block_22

	.align 16
start:
    movq free_ptr(%rip), %rcx
    addq $8, %rcx
    movq fromspace_end(%rip), %rdx
    cmpq %rdx, %rcx
    jl block_22
    jmp block_23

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


