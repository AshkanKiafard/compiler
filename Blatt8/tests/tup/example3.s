	.align 16
block_745:
    movq free_ptr(%rip), %r11
    addq $16, free_ptr(%rip)
    movq $131, 0(%r11)
    movq %r11, -296(%r15)
    movq -296(%r15), %r11
    movq -336(%r15), %rax
    movq %rax, 8(%r11)
    movq -296(%r15), %rax
    movq %rax, -304(%r15)
    movq -304(%r15), %r11
    movq 8(%r11), %rax
    movq %rax, -312(%r15)
    movq -312(%r15), %r11
    movq 8(%r11), %rbx
    movq %rbx, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

	.align 16
block_746:
    movq %r15, %rdi
    movq $16, %rsi
    callq collect
    jmp block_745

	.align 16
block_747:
    movq free_ptr(%rip), %r11
    addq $16, free_ptr(%rip)
    movq $3, 0(%r11)
    movq %r11, -320(%r15)
    movq -320(%r15), %r11
    movq %r12, 8(%r11)
    movq -320(%r15), %rax
    movq %rax, -328(%r15)
    movq -328(%r15), %rax
    movq %rax, -336(%r15)
    movq free_ptr(%rip), %rbx
    movq %rbx, %rcx
    addq $16, %rcx
    movq fromspace_end(%rip), %rbx
    cmpq %rbx, %rcx
    jl block_745
    jmp block_746

	.align 16
block_748:
    movq %r15, %rdi
    movq $16, %rsi
    callq collect
    jmp block_747

	.align 16
start:
    movq $42, %r12
    movq free_ptr(%rip), %rbx
    addq $16, %rbx
    movq fromspace_end(%rip), %rcx
    cmpq %rcx, %rbx
    jl block_747
    jmp block_748

	.globl main
	.align 16
main:
    pushq %rbp
    movq %rsp, %rbp
    subq $1904, %rsp
    movq %r12, -1880(%rbp)
    movq %r14, -1888(%rbp)
    movq %rbx, -1896(%rbp)
    movq %r13, -1904(%rbp)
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
    movq $0, 288(%r15)
    movq $0, 296(%r15)
    movq $0, 304(%r15)
    movq $0, 312(%r15)
    movq $0, 320(%r15)
    movq $0, 328(%r15)
    addq $336, %r15
    jmp start

	.align 16
conclusion:
    movq -1880(%rbp), %r12
    movq -1888(%rbp), %r14
    movq -1896(%rbp), %rbx
    movq -1904(%rbp), %r13
    addq $1904, %rsp
    subq $336, %r15
    popq %rbp
    retq 


