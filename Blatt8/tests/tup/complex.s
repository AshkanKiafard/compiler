	.align 16
block_695:
    movq $0, %rax
    jmp conclusion

	.align 16
block_696:
    movq %rbx, %rdi
    callq print_int
    jmp block_695

	.align 16
block_698:
    movq %r8, %r11
    movq 8(%r11), %rcx
    addq %rcx, %rbx
    addq $1, %rdx
    jmp while_697

	.align 16
while_697:
    cmpq %rsi, %rdx
    jl block_698
    jmp block_696

	.align 16
block_699:
    movq $0, %rdx
    movq %r8, %r11
    andq $63, 0(%r11)
    sarq $1, 0(%r11)
    movq 0(%r11), %rsi
    subq %rcx, %rsi
    jmp while_697

	.align 16
block_700:
    movq $1, %rdi
    callq print_int
    jmp block_695

	.align 16
block_701:
    movq free_ptr(%rip), %r11
    addq $168, free_ptr(%rip)
    movq $41, 0(%r11)
    movq %r11, -240(%r15)
    movq -240(%r15), %r11
    movq -1752(%rbp), %rax
    movq %rax, 8(%r11)
    movq -240(%r15), %r11
    movq %r14, 16(%r11)
    movq -240(%r15), %r11
    movq -1760(%rbp), %rax
    movq %rax, 24(%r11)
    movq -240(%r15), %r11
    movq -1768(%rbp), %rax
    movq %rax, 32(%r11)
    movq -240(%r15), %r11
    movq -1776(%rbp), %rax
    movq %rax, 40(%r11)
    movq -240(%r15), %r11
    movq -1784(%rbp), %rax
    movq %rax, 48(%r11)
    movq -240(%r15), %r11
    movq -1792(%rbp), %rax
    movq %rax, 56(%r11)
    movq -240(%r15), %r11
    movq %rbx, 64(%r11)
    movq -240(%r15), %r11
    movq -1800(%rbp), %rax
    movq %rax, 72(%r11)
    movq -240(%r15), %r11
    movq -1808(%rbp), %rax
    movq %rax, 80(%r11)
    movq -240(%r15), %r11
    movq -1816(%rbp), %rax
    movq %rax, 88(%r11)
    movq -240(%r15), %r11
    movq %r12, 96(%r11)
    movq -240(%r15), %r11
    movq -1824(%rbp), %rax
    movq %rax, 104(%r11)
    movq -240(%r15), %r11
    movq -1832(%rbp), %rax
    movq %rax, 112(%r11)
    movq -240(%r15), %r11
    movq %r13, 120(%r11)
    movq -240(%r15), %r11
    movq -1840(%rbp), %rax
    movq %rax, 128(%r11)
    movq -240(%r15), %r11
    movq -1848(%rbp), %rax
    movq %rax, 136(%r11)
    movq -240(%r15), %r11
    movq -1856(%rbp), %rax
    movq %rax, 144(%r11)
    movq -240(%r15), %r11
    movq -1864(%rbp), %rax
    movq %rax, 152(%r11)
    movq -240(%r15), %r11
    movq -1872(%rbp), %rax
    movq %rax, 160(%r11)
    movq -240(%r15), %r8
    movq $0, %rbx
    cmpq $0, %rcx
    je block_699
    jmp block_700

	.align 16
block_702:
    movq %r15, %rdi
    movq $168, %rsi
    callq collect
    jmp block_701

	.align 16
start:
    callq read_int
    movq %rax, %rcx
    movq $1, -1752(%rbp)
    movq $2, %r14
    movq $3, -1760(%rbp)
    movq $4, -1768(%rbp)
    movq $5, -1776(%rbp)
    movq $6, -1784(%rbp)
    movq $7, -1792(%rbp)
    movq $8, %rbx
    movq $9, -1800(%rbp)
    movq $10, -1808(%rbp)
    movq $11, -1816(%rbp)
    movq $12, %r12
    movq $13, -1824(%rbp)
    movq $14, -1832(%rbp)
    movq $15, %r13
    movq $16, -1840(%rbp)
    movq $17, -1848(%rbp)
    movq $18, -1856(%rbp)
    movq $19, -1864(%rbp)
    movq $20, -1872(%rbp)
    movq free_ptr(%rip), %rdx
    movq %rdx, %rsi
    addq $168, %rsi
    movq fromspace_end(%rip), %rdx
    cmpq %rdx, %rsi
    jl block_701
    jmp block_702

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
    addq $240, %r15
    jmp start

	.align 16
conclusion:
    movq -1880(%rbp), %r12
    movq -1888(%rbp), %r14
    movq -1896(%rbp), %rbx
    movq -1904(%rbp), %r13
    addq $1904, %rsp
    subq $240, %r15
    popq %rbp
    retq 


