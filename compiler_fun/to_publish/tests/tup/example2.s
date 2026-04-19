	.align 16
block_725:
    movq %rbx, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

	.align 16
block_726:
    movq $42, %rbx
    jmp block_725

	.align 16
block_727:
    movq $0, %rbx
    jmp block_725

	.align 16
block_728:
    movq -280(%r15), %rax
    cmpq %rax, -256(%r15)
    sete %al
    movzbq %al, %rbx
    cmpq $0, %rbx
    je block_726
    jmp block_727

	.align 16
block_729:
    movq free_ptr(%rip), %r11
    addq $24, free_ptr(%rip)
    movq $5, 0(%r11)
    movq %r11, -272(%r15)
    movq -272(%r15), %r11
    movq %r12, 8(%r11)
    movq -272(%r15), %r11
    movq %rbx, 16(%r11)
    movq -272(%r15), %rax
    movq %rax, -280(%r15)
    movq -264(%r15), %rax
    cmpq %rax, -256(%r15)
    je block_728
    jmp block_727

	.align 16
block_730:
    movq %r15, %rdi
    movq $24, %rsi
    callq collect
    jmp block_729

	.align 16
block_731:
    movq free_ptr(%rip), %r11
    addq $24, free_ptr(%rip)
    movq $5, 0(%r11)
    movq %r11, -288(%r15)
    movq -288(%r15), %r11
    movq %r12, 8(%r11)
    movq -288(%r15), %r11
    movq %rbx, 16(%r11)
    movq -288(%r15), %rax
    movq %rax, -256(%r15)
    movq -256(%r15), %rax
    movq %rax, -264(%r15)
    movq $3, %r12
    movq $7, %rbx
    movq free_ptr(%rip), %rcx
    addq $24, %rcx
    movq fromspace_end(%rip), %rdx
    cmpq %rdx, %rcx
    jl block_729
    jmp block_730

	.align 16
block_732:
    movq %r15, %rdi
    movq $24, %rsi
    callq collect
    jmp block_731

	.align 16
start:
    movq $3, %r12
    movq $7, %rbx
    movq free_ptr(%rip), %rcx
    movq %rcx, %rdx
    addq $24, %rdx
    movq fromspace_end(%rip), %rcx
    cmpq %rcx, %rdx
    jl block_731
    jmp block_732

	.globl main
	.align 16
main:
    pushq %rbp
    movq %rsp, %rbp
    subq $1904, %rsp
    movq %r12, -1880(%rbp)
    movq %r13, -1888(%rbp)
    movq %rbx, -1896(%rbp)
    movq %r14, -1904(%rbp)
    movq $16384, %rdi
    movq $16384, %rsi
    callq initialize
    movq rootstack_begin(%rip), %r15
    movq $0, 0(%r15)
    movq $0, 8(%r15)
    movq $0, 16(%r15)
    movq $0, 24(%r15)
    movq $0, 32(%r15)
    movq $0, 40(%r15)
    movq $0, 48(%r15)
    movq $0, 56(%r15)
    movq $0, 64(%r15)
    movq $0, 72(%r15)
    movq $0, 80(%r15)
    movq $0, 88(%r15)
    movq $0, 96(%r15)
    movq $0, 104(%r15)
    movq $0, 112(%r15)
    movq $0, 120(%r15)
    movq $0, 128(%r15)
    movq $0, 136(%r15)
    movq $0, 144(%r15)
    movq $0, 152(%r15)
    movq $0, 160(%r15)
    movq $0, 168(%r15)
    movq $0, 176(%r15)
    movq $0, 184(%r15)
    movq $0, 192(%r15)
    movq $0, 200(%r15)
    movq $0, 208(%r15)
    movq $0, 216(%r15)
    movq $0, 224(%r15)
    movq $0, 232(%r15)
    movq $0, 240(%r15)
    movq $0, 248(%r15)
    movq $0, 256(%r15)
    movq $0, 264(%r15)
    movq $0, 272(%r15)
    movq $0, 280(%r15)
    addq $288, %r15
    jmp start

	.align 16
conclusion:
    movq -1880(%rbp), %r12
    movq -1888(%rbp), %r13
    movq -1896(%rbp), %rbx
    movq -1904(%rbp), %r14
    addq $1904, %rsp
    subq $288, %r15
    popq %rbp
    retq 


