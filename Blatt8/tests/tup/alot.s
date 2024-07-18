	.align 16
block_616:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -32(%r15)
    movq -32(%r15), %r11
    movq -120(%rbp), %rax
    movq %rax, 8(%r11)
    movq -32(%r15), %r11
    movq -128(%rbp), %rax
    movq %rax, 16(%r11)
    movq -32(%r15), %r11
    movq -136(%rbp), %rax
    movq %rax, 24(%r11)
    movq -32(%r15), %r11
    movq -144(%rbp), %rax
    movq %rax, 32(%r11)
    movq -32(%r15), %r11
    movq %r14, 40(%r11)
    movq -32(%r15), %r11
    movq -152(%rbp), %rax
    movq %rax, 48(%r11)
    movq -32(%r15), %r11
    movq %r13, 56(%r11)
    movq -32(%r15), %r11
    movq -160(%rbp), %rax
    movq %rax, 64(%r11)
    movq -32(%r15), %r11
    movq -168(%rbp), %rax
    movq %rax, 72(%r11)
    movq -32(%r15), %r11
    movq -176(%rbp), %rax
    movq %rax, 80(%r11)
    movq -32(%r15), %rdx
    movq %r12, %r11
    movq 8(%r11), %rcx
    movq %rbx, %r11
    movq 16(%r11), %rsi
    addq %rsi, %rcx
    movq %rbx, %r11
    movq 24(%r11), %rsi
    addq %rsi, %rcx
    movq %rbx, %r11
    movq 32(%r11), %rsi
    addq %rsi, %rcx
    movq %rbx, %r11
    movq 40(%r11), %rsi
    addq %rsi, %rcx
    movq %rbx, %r11
    movq 48(%r11), %rsi
    addq %rsi, %rcx
    movq %rbx, %r11
    movq 56(%r11), %rbx
    addq %rbx, %rcx
    movq %rdx, %r11
    movq 64(%r11), %rbx
    addq %rbx, %rcx
    movq %rcx, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

	.align 16
block_617:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_616

	.align 16
block_618:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -40(%r15)
    movq -40(%r15), %r11
    movq %r14, 8(%r11)
    movq -40(%r15), %r11
    movq -184(%rbp), %rax
    movq %rax, 16(%r11)
    movq -40(%r15), %r11
    movq -192(%rbp), %rax
    movq %rax, 24(%r11)
    movq -40(%r15), %r11
    movq -200(%rbp), %rax
    movq %rax, 32(%r11)
    movq -40(%r15), %r11
    movq %r13, 40(%r11)
    movq -40(%r15), %r11
    movq -208(%rbp), %rax
    movq %rax, 48(%r11)
    movq -40(%r15), %r11
    movq -216(%rbp), %rax
    movq %rax, 56(%r11)
    movq -40(%r15), %r11
    movq -224(%rbp), %rax
    movq %rax, 64(%r11)
    movq -40(%r15), %r11
    movq -232(%rbp), %rax
    movq %rax, 72(%r11)
    movq -40(%r15), %r11
    movq -240(%rbp), %rax
    movq %rax, 80(%r11)
    movq -40(%r15), %rcx
    movq $1, -120(%rbp)
    movq $2, -128(%rbp)
    movq $3, -136(%rbp)
    movq $4, -144(%rbp)
    movq $5, %r14
    movq $6, -152(%rbp)
    movq $7, %r13
    movq $8, -160(%rbp)
    movq $9, -168(%rbp)
    movq $10, -176(%rbp)
    movq free_ptr(%rip), %rcx
    addq $88, %rcx
    movq fromspace_end(%rip), %rdx
    cmpq %rdx, %rcx
    jl block_616
    jmp block_617

	.align 16
block_619:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_618

	.align 16
block_620:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $16405, 0(%r11)
    movq %r11, -48(%r15)
    movq -48(%r15), %r11
    movq -248(%rbp), %rax
    movq %rax, 8(%r11)
    movq -48(%r15), %r11
    movq -256(%rbp), %rax
    movq %rax, 16(%r11)
    movq -48(%r15), %r11
    movq -264(%rbp), %rax
    movq %rax, 24(%r11)
    movq -48(%r15), %r11
    movq %r14, 32(%r11)
    movq -48(%r15), %r11
    movq -272(%rbp), %rax
    movq %rax, 40(%r11)
    movq -48(%r15), %r11
    movq %r13, 48(%r11)
    movq -48(%r15), %r11
    movq -280(%rbp), %rax
    movq %rax, 56(%r11)
    movq -48(%r15), %r11
    movq -8(%r15), %rax
    movq %rax, 64(%r11)
    movq -48(%r15), %r11
    movq -288(%rbp), %rax
    movq %rax, 72(%r11)
    movq -48(%r15), %r11
    movq -296(%rbp), %rax
    movq %rax, 80(%r11)
    movq -48(%r15), %rcx
    movq $1, %r14
    movq $2, -184(%rbp)
    movq $3, -192(%rbp)
    movq $4, -200(%rbp)
    movq $5, %r13
    movq $6, -208(%rbp)
    movq $7, -216(%rbp)
    movq $8, -224(%rbp)
    movq $9, -232(%rbp)
    movq $10, -240(%rbp)
    movq free_ptr(%rip), %rcx
    addq $88, %rcx
    movq fromspace_end(%rip), %rdx
    cmpq %rdx, %rcx
    jl block_618
    jmp block_619

	.align 16
block_621:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_620

	.align 16
block_622:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -56(%r15)
    movq -56(%r15), %r11
    movq -304(%rbp), %rax
    movq %rax, 8(%r11)
    movq -56(%r15), %r11
    movq -312(%rbp), %rax
    movq %rax, 16(%r11)
    movq -56(%r15), %r11
    movq %r13, 24(%r11)
    movq -56(%r15), %r11
    movq -320(%rbp), %rax
    movq %rax, 32(%r11)
    movq -56(%r15), %r11
    movq -328(%rbp), %rax
    movq %rax, 40(%r11)
    movq -56(%r15), %r11
    movq -336(%rbp), %rax
    movq %rax, 48(%r11)
    movq -56(%r15), %r11
    movq -344(%rbp), %rax
    movq %rax, 56(%r11)
    movq -56(%r15), %r11
    movq -352(%rbp), %rax
    movq %rax, 64(%r11)
    movq -56(%r15), %r11
    movq -360(%rbp), %rax
    movq %rax, 72(%r11)
    movq -56(%r15), %r11
    movq %r14, 80(%r11)
    movq -56(%r15), %rcx
    movq $1, -248(%rbp)
    movq $2, -256(%rbp)
    movq $3, -264(%rbp)
    movq $4, %r14
    movq $5, -272(%rbp)
    movq $6, %r13
    movq $7, -280(%rbp)
    movq %rbx, -8(%r15)
    movq $9, -288(%rbp)
    movq $10, -296(%rbp)
    movq free_ptr(%rip), %rcx
    addq $88, %rcx
    movq fromspace_end(%rip), %rdx
    cmpq %rdx, %rcx
    jl block_620
    jmp block_621

	.align 16
block_623:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_622

	.align 16
block_624:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -64(%r15)
    movq -64(%r15), %r11
    movq -368(%rbp), %rax
    movq %rax, 8(%r11)
    movq -64(%r15), %r11
    movq -376(%rbp), %rax
    movq %rax, 16(%r11)
    movq -64(%r15), %r11
    movq -384(%rbp), %rax
    movq %rax, 24(%r11)
    movq -64(%r15), %r11
    movq -392(%rbp), %rax
    movq %rax, 32(%r11)
    movq -64(%r15), %r11
    movq -400(%rbp), %rax
    movq %rax, 40(%r11)
    movq -64(%r15), %r11
    movq %r13, 48(%r11)
    movq -64(%r15), %r11
    movq -408(%rbp), %rax
    movq %rax, 56(%r11)
    movq -64(%r15), %r11
    movq -416(%rbp), %rax
    movq %rax, 64(%r11)
    movq -64(%r15), %r11
    movq -424(%rbp), %rax
    movq %rax, 72(%r11)
    movq -64(%r15), %r11
    movq %r14, 80(%r11)
    movq -64(%r15), %rcx
    movq $1, -304(%rbp)
    movq $2, -312(%rbp)
    movq $3, %r13
    movq $4, -320(%rbp)
    movq $5, -328(%rbp)
    movq $6, -336(%rbp)
    movq $7, -344(%rbp)
    movq $8, -352(%rbp)
    movq $9, -360(%rbp)
    movq $10, %r14
    movq free_ptr(%rip), %rcx
    addq $88, %rcx
    movq fromspace_end(%rip), %rdx
    cmpq %rdx, %rcx
    jl block_622
    jmp block_623

	.align 16
block_625:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_624

	.align 16
block_626:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -72(%r15)
    movq -72(%r15), %r11
    movq %r14, 8(%r11)
    movq -72(%r15), %r11
    movq -432(%rbp), %rax
    movq %rax, 16(%r11)
    movq -72(%r15), %r11
    movq -440(%rbp), %rax
    movq %rax, 24(%r11)
    movq -72(%r15), %r11
    movq -448(%rbp), %rax
    movq %rax, 32(%r11)
    movq -72(%r15), %r11
    movq -456(%rbp), %rax
    movq %rax, 40(%r11)
    movq -72(%r15), %r11
    movq -464(%rbp), %rax
    movq %rax, 48(%r11)
    movq -72(%r15), %r11
    movq -472(%rbp), %rax
    movq %rax, 56(%r11)
    movq -72(%r15), %r11
    movq -480(%rbp), %rax
    movq %rax, 64(%r11)
    movq -72(%r15), %r11
    movq -488(%rbp), %rax
    movq %rax, 72(%r11)
    movq -72(%r15), %r11
    movq %r13, 80(%r11)
    movq -72(%r15), %rbx
    movq $1, -368(%rbp)
    movq $2, -376(%rbp)
    movq $3, -384(%rbp)
    movq $4, -392(%rbp)
    movq $5, -400(%rbp)
    movq $6, %r13
    movq $7, -408(%rbp)
    movq $8, -416(%rbp)
    movq $9, -424(%rbp)
    movq $10, %r14
    movq free_ptr(%rip), %rcx
    movq %rcx, %rdx
    addq $88, %rdx
    movq fromspace_end(%rip), %rcx
    cmpq %rcx, %rdx
    jl block_624
    jmp block_625

	.align 16
block_627:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_626

	.align 16
block_628:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -80(%r15)
    movq -80(%r15), %r11
    movq -496(%rbp), %rax
    movq %rax, 8(%r11)
    movq -80(%r15), %r11
    movq -504(%rbp), %rax
    movq %rax, 16(%r11)
    movq -80(%r15), %r11
    movq %r14, 24(%r11)
    movq -80(%r15), %r11
    movq -512(%rbp), %rax
    movq %rax, 32(%r11)
    movq -80(%r15), %r11
    movq -520(%rbp), %rax
    movq %rax, 40(%r11)
    movq -80(%r15), %r11
    movq %r13, 48(%r11)
    movq -80(%r15), %r11
    movq -528(%rbp), %rax
    movq %rax, 56(%r11)
    movq -80(%r15), %r11
    movq -536(%rbp), %rax
    movq %rax, 64(%r11)
    movq -80(%r15), %r11
    movq -544(%rbp), %rax
    movq %rax, 72(%r11)
    movq -80(%r15), %r11
    movq -552(%rbp), %rax
    movq %rax, 80(%r11)
    movq -80(%r15), %rcx
    movq $1, %r14
    movq $2, -432(%rbp)
    movq $3, -440(%rbp)
    movq $4, -448(%rbp)
    movq $5, -456(%rbp)
    movq $6, -464(%rbp)
    movq $7, -472(%rbp)
    movq $8, -480(%rbp)
    movq $9, -488(%rbp)
    movq $10, %r13
    movq free_ptr(%rip), %rcx
    movq %rcx, %rdx
    addq $88, %rdx
    movq fromspace_end(%rip), %rcx
    cmpq %rcx, %rdx
    jl block_626
    jmp block_627

	.align 16
block_629:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_628

	.align 16
block_630:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -88(%r15)
    movq -88(%r15), %r11
    movq -560(%rbp), %rax
    movq %rax, 8(%r11)
    movq -88(%r15), %r11
    movq -568(%rbp), %rax
    movq %rax, 16(%r11)
    movq -88(%r15), %r11
    movq %r14, 24(%r11)
    movq -88(%r15), %r11
    movq -576(%rbp), %rax
    movq %rax, 32(%r11)
    movq -88(%r15), %r11
    movq -584(%rbp), %rax
    movq %rax, 40(%r11)
    movq -88(%r15), %r11
    movq -592(%rbp), %rax
    movq %rax, 48(%r11)
    movq -88(%r15), %r11
    movq -600(%rbp), %rax
    movq %rax, 56(%r11)
    movq -88(%r15), %r11
    movq -608(%rbp), %rax
    movq %rax, 64(%r11)
    movq -88(%r15), %r11
    movq -616(%rbp), %rax
    movq %rax, 72(%r11)
    movq -88(%r15), %r11
    movq %r13, 80(%r11)
    movq -88(%r15), %rcx
    movq $1, -496(%rbp)
    movq $2, -504(%rbp)
    movq $3, %r14
    movq $4, -512(%rbp)
    movq $5, -520(%rbp)
    movq $6, %r13
    movq $7, -528(%rbp)
    movq $8, -536(%rbp)
    movq $9, -544(%rbp)
    movq $10, -552(%rbp)
    movq free_ptr(%rip), %rcx
    addq $88, %rcx
    movq fromspace_end(%rip), %rdx
    cmpq %rdx, %rcx
    jl block_628
    jmp block_629

	.align 16
block_631:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_630

	.align 16
block_632:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -96(%r15)
    movq -96(%r15), %r11
    movq -624(%rbp), %rax
    movq %rax, 8(%r11)
    movq -96(%r15), %r11
    movq -632(%rbp), %rax
    movq %rax, 16(%r11)
    movq -96(%r15), %r11
    movq %r14, 24(%r11)
    movq -96(%r15), %r11
    movq -640(%rbp), %rax
    movq %rax, 32(%r11)
    movq -96(%r15), %r11
    movq %r13, 40(%r11)
    movq -96(%r15), %r11
    movq -648(%rbp), %rax
    movq %rax, 48(%r11)
    movq -96(%r15), %r11
    movq -656(%rbp), %rax
    movq %rax, 56(%r11)
    movq -96(%r15), %r11
    movq -664(%rbp), %rax
    movq %rax, 64(%r11)
    movq -96(%r15), %r11
    movq -672(%rbp), %rax
    movq %rax, 72(%r11)
    movq -96(%r15), %r11
    movq -680(%rbp), %rax
    movq %rax, 80(%r11)
    movq -96(%r15), %rbx
    movq $1, -560(%rbp)
    movq $2, -568(%rbp)
    movq $3, %r14
    movq $4, -576(%rbp)
    movq $5, -584(%rbp)
    movq $6, -592(%rbp)
    movq $7, -600(%rbp)
    movq $8, -608(%rbp)
    movq $9, -616(%rbp)
    movq $10, %r13
    movq free_ptr(%rip), %rcx
    movq %rcx, %rdx
    addq $88, %rdx
    movq fromspace_end(%rip), %rcx
    cmpq %rcx, %rdx
    jl block_630
    jmp block_631

	.align 16
block_633:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_632

	.align 16
block_634:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -104(%r15)
    movq -104(%r15), %r11
    movq -688(%rbp), %rax
    movq %rax, 8(%r11)
    movq -104(%r15), %r11
    movq %r14, 16(%r11)
    movq -104(%r15), %r11
    movq -696(%rbp), %rax
    movq %rax, 24(%r11)
    movq -104(%r15), %r11
    movq -704(%rbp), %rax
    movq %rax, 32(%r11)
    movq -104(%r15), %r11
    movq -712(%rbp), %rax
    movq %rax, 40(%r11)
    movq -104(%r15), %r11
    movq -720(%rbp), %rax
    movq %rax, 48(%r11)
    movq -104(%r15), %r11
    movq -728(%rbp), %rax
    movq %rax, 56(%r11)
    movq -104(%r15), %r11
    movq -736(%rbp), %rax
    movq %rax, 64(%r11)
    movq -104(%r15), %r11
    movq -744(%rbp), %rax
    movq %rax, 72(%r11)
    movq -104(%r15), %r11
    movq %r13, 80(%r11)
    movq -104(%r15), %rcx
    movq $1, -624(%rbp)
    movq $2, -632(%rbp)
    movq $3, %r14
    movq $4, -640(%rbp)
    movq $5, %r13
    movq $6, -648(%rbp)
    movq $7, -656(%rbp)
    movq $8, -664(%rbp)
    movq $9, -672(%rbp)
    movq $10, -680(%rbp)
    movq free_ptr(%rip), %rcx
    addq $88, %rcx
    movq fromspace_end(%rip), %rdx
    cmpq %rdx, %rcx
    jl block_632
    jmp block_633

	.align 16
block_635:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_634

	.align 16
block_636:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -112(%r15)
    movq -112(%r15), %r11
    movq -752(%rbp), %rax
    movq %rax, 8(%r11)
    movq -112(%r15), %r11
    movq -760(%rbp), %rax
    movq %rax, 16(%r11)
    movq -112(%r15), %r11
    movq %r14, 24(%r11)
    movq -112(%r15), %r11
    movq -768(%rbp), %rax
    movq %rax, 32(%r11)
    movq -112(%r15), %r11
    movq %r13, 40(%r11)
    movq -112(%r15), %r11
    movq -776(%rbp), %rax
    movq %rax, 48(%r11)
    movq -112(%r15), %r11
    movq -784(%rbp), %rax
    movq %rax, 56(%r11)
    movq -112(%r15), %r11
    movq -792(%rbp), %rax
    movq %rax, 64(%r11)
    movq -112(%r15), %r11
    movq -800(%rbp), %rax
    movq %rax, 72(%r11)
    movq -112(%r15), %r11
    movq -808(%rbp), %rax
    movq %rax, 80(%r11)
    movq -112(%r15), %rcx
    movq $1, -688(%rbp)
    movq $2, %r14
    movq $3, -696(%rbp)
    movq $4, -704(%rbp)
    movq $5, -712(%rbp)
    movq $6, -720(%rbp)
    movq $7, -728(%rbp)
    movq $8, -736(%rbp)
    movq $9, -744(%rbp)
    movq $10, %r13
    movq free_ptr(%rip), %rcx
    addq $88, %rcx
    movq fromspace_end(%rip), %rdx
    cmpq %rdx, %rcx
    jl block_634
    jmp block_635

	.align 16
block_637:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_636

	.align 16
block_638:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $16405, 0(%r11)
    movq %r11, -120(%r15)
    movq -120(%r15), %r11
    movq -816(%rbp), %rax
    movq %rax, 8(%r11)
    movq -120(%r15), %r11
    movq -824(%rbp), %rax
    movq %rax, 16(%r11)
    movq -120(%r15), %r11
    movq -832(%rbp), %rax
    movq %rax, 24(%r11)
    movq -120(%r15), %r11
    movq %r14, 32(%r11)
    movq -120(%r15), %r11
    movq -840(%rbp), %rax
    movq %rax, 40(%r11)
    movq -120(%r15), %r11
    movq -848(%rbp), %rax
    movq %rax, 48(%r11)
    movq -120(%r15), %r11
    movq -856(%rbp), %rax
    movq %rax, 56(%r11)
    movq -120(%r15), %r11
    movq -16(%r15), %rax
    movq %rax, 64(%r11)
    movq -120(%r15), %r11
    movq -864(%rbp), %rax
    movq %rax, 72(%r11)
    movq -120(%r15), %r11
    movq %r13, 80(%r11)
    movq -120(%r15), %rbx
    movq $1, -752(%rbp)
    movq $2, -760(%rbp)
    movq $3, %r14
    movq $4, -768(%rbp)
    movq $5, %r13
    movq $6, -776(%rbp)
    movq $7, -784(%rbp)
    movq $8, -792(%rbp)
    movq $9, -800(%rbp)
    movq $10, -808(%rbp)
    movq free_ptr(%rip), %rcx
    movq %rcx, %rdx
    addq $88, %rdx
    movq fromspace_end(%rip), %rcx
    cmpq %rcx, %rdx
    jl block_636
    jmp block_637

	.align 16
block_639:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_638

	.align 16
block_640:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -128(%r15)
    movq -128(%r15), %r11
    movq -872(%rbp), %rax
    movq %rax, 8(%r11)
    movq -128(%r15), %r11
    movq %r13, 16(%r11)
    movq -128(%r15), %r11
    movq -880(%rbp), %rax
    movq %rax, 24(%r11)
    movq -128(%r15), %r11
    movq -888(%rbp), %rax
    movq %rax, 32(%r11)
    movq -128(%r15), %r11
    movq -896(%rbp), %rax
    movq %rax, 40(%r11)
    movq -128(%r15), %r11
    movq %r14, 48(%r11)
    movq -128(%r15), %r11
    movq -904(%rbp), %rax
    movq %rax, 56(%r11)
    movq -128(%r15), %r11
    movq -912(%rbp), %rax
    movq %rax, 64(%r11)
    movq -128(%r15), %r11
    movq -920(%rbp), %rax
    movq %rax, 72(%r11)
    movq -128(%r15), %r11
    movq -928(%rbp), %rax
    movq %rax, 80(%r11)
    movq -128(%r15), %rdx
    movq $1, -816(%rbp)
    movq $2, -824(%rbp)
    movq $3, -832(%rbp)
    movq $4, %r14
    movq $5, -840(%rbp)
    movq $6, -848(%rbp)
    movq $7, -856(%rbp)
    movq %rcx, -16(%r15)
    movq $9, -864(%rbp)
    movq $10, %r13
    movq free_ptr(%rip), %rcx
    movq %rcx, %rdx
    addq $88, %rdx
    movq fromspace_end(%rip), %rcx
    cmpq %rcx, %rdx
    jl block_638
    jmp block_639

	.align 16
block_641:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_640

	.align 16
block_642:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -136(%r15)
    movq -136(%r15), %r11
    movq -936(%rbp), %rax
    movq %rax, 8(%r11)
    movq -136(%r15), %r11
    movq -944(%rbp), %rax
    movq %rax, 16(%r11)
    movq -136(%r15), %r11
    movq %r13, 24(%r11)
    movq -136(%r15), %r11
    movq -952(%rbp), %rax
    movq %rax, 32(%r11)
    movq -136(%r15), %r11
    movq -960(%rbp), %rax
    movq %rax, 40(%r11)
    movq -136(%r15), %r11
    movq -968(%rbp), %rax
    movq %rax, 48(%r11)
    movq -136(%r15), %r11
    movq -976(%rbp), %rax
    movq %rax, 56(%r11)
    movq -136(%r15), %r11
    movq -984(%rbp), %rax
    movq %rax, 64(%r11)
    movq -136(%r15), %r11
    movq -992(%rbp), %rax
    movq %rax, 72(%r11)
    movq -136(%r15), %r11
    movq %r14, 80(%r11)
    movq -136(%r15), %rdx
    movq $1, -872(%rbp)
    movq $2, %r13
    movq $3, -880(%rbp)
    movq $4, -888(%rbp)
    movq $5, -896(%rbp)
    movq $6, %r14
    movq $7, -904(%rbp)
    movq $8, -912(%rbp)
    movq $9, -920(%rbp)
    movq $10, -928(%rbp)
    movq free_ptr(%rip), %rdx
    addq $88, %rdx
    movq fromspace_end(%rip), %rsi
    cmpq %rsi, %rdx
    jl block_640
    jmp block_641

	.align 16
block_643:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_642

	.align 16
block_644:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -144(%r15)
    movq -144(%r15), %r11
    movq -1000(%rbp), %rax
    movq %rax, 8(%r11)
    movq -144(%r15), %r11
    movq -1008(%rbp), %rax
    movq %rax, 16(%r11)
    movq -144(%r15), %r11
    movq -1016(%rbp), %rax
    movq %rax, 24(%r11)
    movq -144(%r15), %r11
    movq -1024(%rbp), %rax
    movq %rax, 32(%r11)
    movq -144(%r15), %r11
    movq -1032(%rbp), %rax
    movq %rax, 40(%r11)
    movq -144(%r15), %r11
    movq %r14, 48(%r11)
    movq -144(%r15), %r11
    movq -1040(%rbp), %rax
    movq %rax, 56(%r11)
    movq -144(%r15), %r11
    movq -1048(%rbp), %rax
    movq %rax, 64(%r11)
    movq -144(%r15), %r11
    movq -1056(%rbp), %rax
    movq %rax, 72(%r11)
    movq -144(%r15), %r11
    movq %r13, 80(%r11)
    movq -144(%r15), %rdx
    movq $1, -936(%rbp)
    movq $2, -944(%rbp)
    movq $3, %r13
    movq $4, -952(%rbp)
    movq $5, -960(%rbp)
    movq $6, -968(%rbp)
    movq $7, -976(%rbp)
    movq $8, -984(%rbp)
    movq $9, -992(%rbp)
    movq $10, %r14
    movq free_ptr(%rip), %rdx
    movq %rdx, %rsi
    addq $88, %rsi
    movq fromspace_end(%rip), %rdx
    cmpq %rdx, %rsi
    jl block_642
    jmp block_643

	.align 16
block_645:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_644

	.align 16
block_646:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -152(%r15)
    movq -152(%r15), %r11
    movq -1064(%rbp), %rax
    movq %rax, 8(%r11)
    movq -152(%r15), %r11
    movq %r14, 16(%r11)
    movq -152(%r15), %r11
    movq -1072(%rbp), %rax
    movq %rax, 24(%r11)
    movq -152(%r15), %r11
    movq -1080(%rbp), %rax
    movq %rax, 32(%r11)
    movq -152(%r15), %r11
    movq -1088(%rbp), %rax
    movq %rax, 40(%r11)
    movq -152(%r15), %r11
    movq %r13, 48(%r11)
    movq -152(%r15), %r11
    movq -1096(%rbp), %rax
    movq %rax, 56(%r11)
    movq -152(%r15), %r11
    movq -1104(%rbp), %rax
    movq %rax, 64(%r11)
    movq -152(%r15), %r11
    movq -1112(%rbp), %rax
    movq %rax, 72(%r11)
    movq -152(%r15), %r11
    movq -1120(%rbp), %rax
    movq %rax, 80(%r11)
    movq -152(%r15), %rbx
    movq $1, -1000(%rbp)
    movq $2, -1008(%rbp)
    movq $3, -1016(%rbp)
    movq $4, -1024(%rbp)
    movq $5, -1032(%rbp)
    movq $6, %r14
    movq $7, -1040(%rbp)
    movq $8, -1048(%rbp)
    movq $9, -1056(%rbp)
    movq $10, %r13
    movq free_ptr(%rip), %rdx
    addq $88, %rdx
    movq fromspace_end(%rip), %rsi
    cmpq %rsi, %rdx
    jl block_644
    jmp block_645

	.align 16
block_647:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_646

	.align 16
block_648:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -160(%r15)
    movq -160(%r15), %r11
    movq -1128(%rbp), %rax
    movq %rax, 8(%r11)
    movq -160(%r15), %r11
    movq -1136(%rbp), %rax
    movq %rax, 16(%r11)
    movq -160(%r15), %r11
    movq -1144(%rbp), %rax
    movq %rax, 24(%r11)
    movq -160(%r15), %r11
    movq -1152(%rbp), %rax
    movq %rax, 32(%r11)
    movq -160(%r15), %r11
    movq -1160(%rbp), %rax
    movq %rax, 40(%r11)
    movq -160(%r15), %r11
    movq -1168(%rbp), %rax
    movq %rax, 48(%r11)
    movq -160(%r15), %r11
    movq %r13, 56(%r11)
    movq -160(%r15), %r11
    movq %r14, 64(%r11)
    movq -160(%r15), %r11
    movq -1176(%rbp), %rax
    movq %rax, 72(%r11)
    movq -160(%r15), %r11
    movq -1184(%rbp), %rax
    movq %rax, 80(%r11)
    movq -160(%r15), %rdx
    movq $1, -1064(%rbp)
    movq $2, %r14
    movq $3, -1072(%rbp)
    movq $4, -1080(%rbp)
    movq $5, -1088(%rbp)
    movq $6, %r13
    movq $7, -1096(%rbp)
    movq $8, -1104(%rbp)
    movq $9, -1112(%rbp)
    movq $10, -1120(%rbp)
    movq free_ptr(%rip), %rdx
    addq $88, %rdx
    movq fromspace_end(%rip), %rsi
    cmpq %rsi, %rdx
    jl block_646
    jmp block_647

	.align 16
block_649:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_648

	.align 16
block_650:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -168(%r15)
    movq -168(%r15), %r11
    movq -1192(%rbp), %rax
    movq %rax, 8(%r11)
    movq -168(%r15), %r11
    movq -1200(%rbp), %rax
    movq %rax, 16(%r11)
    movq -168(%r15), %r11
    movq -1208(%rbp), %rax
    movq %rax, 24(%r11)
    movq -168(%r15), %r11
    movq %r14, 32(%r11)
    movq -168(%r15), %r11
    movq -1216(%rbp), %rax
    movq %rax, 40(%r11)
    movq -168(%r15), %r11
    movq -1224(%rbp), %rax
    movq %rax, 48(%r11)
    movq -168(%r15), %r11
    movq -1232(%rbp), %rax
    movq %rax, 56(%r11)
    movq -168(%r15), %r11
    movq -1240(%rbp), %rax
    movq %rax, 64(%r11)
    movq -168(%r15), %r11
    movq -1248(%rbp), %rax
    movq %rax, 72(%r11)
    movq -168(%r15), %r11
    movq %r13, 80(%r11)
    movq -168(%r15), %rdx
    movq $1, -1128(%rbp)
    movq $2, -1136(%rbp)
    movq $3, -1144(%rbp)
    movq $4, -1152(%rbp)
    movq $5, -1160(%rbp)
    movq $6, -1168(%rbp)
    movq $7, %r13
    movq $8, %r14
    movq $9, -1176(%rbp)
    movq $10, -1184(%rbp)
    movq free_ptr(%rip), %rdx
    addq $88, %rdx
    movq fromspace_end(%rip), %rsi
    cmpq %rsi, %rdx
    jl block_648
    jmp block_649

	.align 16
block_651:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_650

	.align 16
block_652:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -176(%r15)
    movq -176(%r15), %r11
    movq -1256(%rbp), %rax
    movq %rax, 8(%r11)
    movq -176(%r15), %r11
    movq -1264(%rbp), %rax
    movq %rax, 16(%r11)
    movq -176(%r15), %r11
    movq -1272(%rbp), %rax
    movq %rax, 24(%r11)
    movq -176(%r15), %r11
    movq -1280(%rbp), %rax
    movq %rax, 32(%r11)
    movq -176(%r15), %r11
    movq %r14, 40(%r11)
    movq -176(%r15), %r11
    movq -1288(%rbp), %rax
    movq %rax, 48(%r11)
    movq -176(%r15), %r11
    movq %r13, 56(%r11)
    movq -176(%r15), %r11
    movq -1296(%rbp), %rax
    movq %rax, 64(%r11)
    movq -176(%r15), %r11
    movq -1304(%rbp), %rax
    movq %rax, 72(%r11)
    movq -176(%r15), %r11
    movq -1312(%rbp), %rax
    movq %rax, 80(%r11)
    movq -176(%r15), %rdx
    movq $1, -1192(%rbp)
    movq $2, -1200(%rbp)
    movq $3, -1208(%rbp)
    movq $4, %r14
    movq $5, -1216(%rbp)
    movq $6, -1224(%rbp)
    movq $7, -1232(%rbp)
    movq $8, -1240(%rbp)
    movq $9, -1248(%rbp)
    movq $10, %r13
    movq free_ptr(%rip), %rdx
    addq $88, %rdx
    movq fromspace_end(%rip), %rsi
    cmpq %rsi, %rdx
    jl block_650
    jmp block_651

	.align 16
block_653:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_652

	.align 16
block_654:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -184(%r15)
    movq -184(%r15), %r11
    movq %r13, 8(%r11)
    movq -184(%r15), %r11
    movq -1320(%rbp), %rax
    movq %rax, 16(%r11)
    movq -184(%r15), %r11
    movq %r14, 24(%r11)
    movq -184(%r15), %r11
    movq -1328(%rbp), %rax
    movq %rax, 32(%r11)
    movq -184(%r15), %r11
    movq -1336(%rbp), %rax
    movq %rax, 40(%r11)
    movq -184(%r15), %r11
    movq -1344(%rbp), %rax
    movq %rax, 48(%r11)
    movq -184(%r15), %r11
    movq -1352(%rbp), %rax
    movq %rax, 56(%r11)
    movq -184(%r15), %r11
    movq -1360(%rbp), %rax
    movq %rax, 64(%r11)
    movq -184(%r15), %r11
    movq -1368(%rbp), %rax
    movq %rax, 72(%r11)
    movq -184(%r15), %r11
    movq -1376(%rbp), %rax
    movq %rax, 80(%r11)
    movq -184(%r15), %rbx
    movq $1, -1256(%rbp)
    movq $2, -1264(%rbp)
    movq $3, -1272(%rbp)
    movq $4, -1280(%rbp)
    movq $5, %r14
    movq $6, -1288(%rbp)
    movq $7, %r13
    movq $8, -1296(%rbp)
    movq $9, -1304(%rbp)
    movq $10, -1312(%rbp)
    movq free_ptr(%rip), %rdx
    movq %rdx, %rsi
    addq $88, %rsi
    movq fromspace_end(%rip), %rdx
    cmpq %rdx, %rsi
    jl block_652
    jmp block_653

	.align 16
block_655:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_654

	.align 16
block_656:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $16405, 0(%r11)
    movq %r11, -192(%r15)
    movq -192(%r15), %r11
    movq -1384(%rbp), %rax
    movq %rax, 8(%r11)
    movq -192(%r15), %r11
    movq -1392(%rbp), %rax
    movq %rax, 16(%r11)
    movq -192(%r15), %r11
    movq %r14, 24(%r11)
    movq -192(%r15), %r11
    movq -1400(%rbp), %rax
    movq %rax, 32(%r11)
    movq -192(%r15), %r11
    movq -1408(%rbp), %rax
    movq %rax, 40(%r11)
    movq -192(%r15), %r11
    movq -1416(%rbp), %rax
    movq %rax, 48(%r11)
    movq -192(%r15), %r11
    movq %r13, 56(%r11)
    movq -192(%r15), %r11
    movq -24(%r15), %rax
    movq %rax, 64(%r11)
    movq -192(%r15), %r11
    movq -1424(%rbp), %rax
    movq %rax, 72(%r11)
    movq -192(%r15), %r11
    movq -1432(%rbp), %rax
    movq %rax, 80(%r11)
    movq -192(%r15), %rdx
    movq $1, %r13
    movq $2, -1320(%rbp)
    movq $3, %r14
    movq $4, -1328(%rbp)
    movq $5, -1336(%rbp)
    movq $6, -1344(%rbp)
    movq $7, -1352(%rbp)
    movq $8, -1360(%rbp)
    movq $9, -1368(%rbp)
    movq $10, -1376(%rbp)
    movq free_ptr(%rip), %rdx
    movq %rdx, %rsi
    addq $88, %rsi
    movq fromspace_end(%rip), %rdx
    cmpq %rdx, %rsi
    jl block_654
    jmp block_655

	.align 16
block_657:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_656

	.align 16
block_658:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -200(%r15)
    movq -200(%r15), %r11
    movq -1440(%rbp), %rax
    movq %rax, 8(%r11)
    movq -200(%r15), %r11
    movq -1448(%rbp), %rax
    movq %rax, 16(%r11)
    movq -200(%r15), %r11
    movq -1456(%rbp), %rax
    movq %rax, 24(%r11)
    movq -200(%r15), %r11
    movq -1464(%rbp), %rax
    movq %rax, 32(%r11)
    movq -200(%r15), %r11
    movq -1472(%rbp), %rax
    movq %rax, 40(%r11)
    movq -200(%r15), %r11
    movq -1480(%rbp), %rax
    movq %rax, 48(%r11)
    movq -200(%r15), %r11
    movq -1488(%rbp), %rax
    movq %rax, 56(%r11)
    movq -200(%r15), %r11
    movq %r14, 64(%r11)
    movq -200(%r15), %r11
    movq -1496(%rbp), %rax
    movq %rax, 72(%r11)
    movq -200(%r15), %r11
    movq %r13, 80(%r11)
    movq -200(%r15), %rdx
    movq $1, -1384(%rbp)
    movq $2, -1392(%rbp)
    movq $3, %r14
    movq $4, -1400(%rbp)
    movq $5, -1408(%rbp)
    movq $6, -1416(%rbp)
    movq $7, %r13
    movq %r12, -24(%r15)
    movq $9, -1424(%rbp)
    movq $10, -1432(%rbp)
    movq free_ptr(%rip), %rdx
    addq $88, %rdx
    movq fromspace_end(%rip), %rsi
    cmpq %rsi, %rdx
    jl block_656
    jmp block_657

	.align 16
block_659:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_658

	.align 16
block_660:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -208(%r15)
    movq -208(%r15), %r11
    movq -1504(%rbp), %rax
    movq %rax, 8(%r11)
    movq -208(%r15), %r11
    movq -1512(%rbp), %rax
    movq %rax, 16(%r11)
    movq -208(%r15), %r11
    movq -1520(%rbp), %rax
    movq %rax, 24(%r11)
    movq -208(%r15), %r11
    movq -1528(%rbp), %rax
    movq %rax, 32(%r11)
    movq -208(%r15), %r11
    movq -1536(%rbp), %rax
    movq %rax, 40(%r11)
    movq -208(%r15), %r11
    movq -1544(%rbp), %rax
    movq %rax, 48(%r11)
    movq -208(%r15), %r11
    movq -1552(%rbp), %rax
    movq %rax, 56(%r11)
    movq -208(%r15), %r11
    movq -1560(%rbp), %rax
    movq %rax, 64(%r11)
    movq -208(%r15), %r11
    movq %r14, 72(%r11)
    movq -208(%r15), %r11
    movq %r13, 80(%r11)
    movq -208(%r15), %rbx
    movq $1, -1440(%rbp)
    movq $2, -1448(%rbp)
    movq $3, -1456(%rbp)
    movq $4, -1464(%rbp)
    movq $5, -1472(%rbp)
    movq $6, -1480(%rbp)
    movq $7, -1488(%rbp)
    movq $8, %r14
    movq $9, -1496(%rbp)
    movq $10, %r13
    movq free_ptr(%rip), %rdx
    movq %rdx, %rsi
    addq $88, %rsi
    movq fromspace_end(%rip), %rdx
    cmpq %rdx, %rsi
    jl block_658
    jmp block_659

	.align 16
block_661:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_660

	.align 16
block_662:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -216(%r15)
    movq -216(%r15), %r11
    movq -1568(%rbp), %rax
    movq %rax, 8(%r11)
    movq -216(%r15), %r11
    movq -1576(%rbp), %rax
    movq %rax, 16(%r11)
    movq -216(%r15), %r11
    movq -1584(%rbp), %rax
    movq %rax, 24(%r11)
    movq -216(%r15), %r11
    movq -1592(%rbp), %rax
    movq %rax, 32(%r11)
    movq -216(%r15), %r11
    movq %r14, 40(%r11)
    movq -216(%r15), %r11
    movq -1600(%rbp), %rax
    movq %rax, 48(%r11)
    movq -216(%r15), %r11
    movq -1608(%rbp), %rax
    movq %rax, 56(%r11)
    movq -216(%r15), %r11
    movq %r13, 64(%r11)
    movq -216(%r15), %r11
    movq -1616(%rbp), %rax
    movq %rax, 72(%r11)
    movq -216(%r15), %r11
    movq -1624(%rbp), %rax
    movq %rax, 80(%r11)
    movq -216(%r15), %rbx
    movq $1, -1504(%rbp)
    movq $2, -1512(%rbp)
    movq $3, -1520(%rbp)
    movq $4, -1528(%rbp)
    movq $5, -1536(%rbp)
    movq $6, -1544(%rbp)
    movq $7, -1552(%rbp)
    movq $8, -1560(%rbp)
    movq $9, %r14
    movq $10, %r13
    movq free_ptr(%rip), %rdx
    movq %rdx, %rsi
    addq $88, %rsi
    movq fromspace_end(%rip), %rdx
    cmpq %rdx, %rsi
    jl block_660
    jmp block_661

	.align 16
block_663:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_662

	.align 16
block_664:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -224(%r15)
    movq -224(%r15), %r11
    movq -1632(%rbp), %rax
    movq %rax, 8(%r11)
    movq -224(%r15), %r11
    movq %r14, 16(%r11)
    movq -224(%r15), %r11
    movq -1640(%rbp), %rax
    movq %rax, 24(%r11)
    movq -224(%r15), %r11
    movq -1648(%rbp), %rax
    movq %rax, 32(%r11)
    movq -224(%r15), %r11
    movq %r13, 40(%r11)
    movq -224(%r15), %r11
    movq -1656(%rbp), %rax
    movq %rax, 48(%r11)
    movq -224(%r15), %r11
    movq -1664(%rbp), %rax
    movq %rax, 56(%r11)
    movq -224(%r15), %r11
    movq -1672(%rbp), %rax
    movq %rax, 64(%r11)
    movq -224(%r15), %r11
    movq -1680(%rbp), %rax
    movq %rax, 72(%r11)
    movq -224(%r15), %r11
    movq -1688(%rbp), %rax
    movq %rax, 80(%r11)
    movq -224(%r15), %rcx
    movq $1, -1568(%rbp)
    movq $2, -1576(%rbp)
    movq $3, -1584(%rbp)
    movq $4, -1592(%rbp)
    movq $5, %r14
    movq $6, -1600(%rbp)
    movq $7, -1608(%rbp)
    movq $8, %r13
    movq $9, -1616(%rbp)
    movq $10, -1624(%rbp)
    movq free_ptr(%rip), %rbx
    movq %rbx, %rdx
    addq $88, %rdx
    movq fromspace_end(%rip), %rbx
    cmpq %rbx, %rdx
    jl block_662
    jmp block_663

	.align 16
block_665:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_664

	.align 16
block_666:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -232(%r15)
    movq -232(%r15), %r11
    movq -1696(%rbp), %rax
    movq %rax, 8(%r11)
    movq -232(%r15), %r11
    movq -1704(%rbp), %rax
    movq %rax, 16(%r11)
    movq -232(%r15), %r11
    movq -1712(%rbp), %rax
    movq %rax, 24(%r11)
    movq -232(%r15), %r11
    movq -1720(%rbp), %rax
    movq %rax, 32(%r11)
    movq -232(%r15), %r11
    movq -1728(%rbp), %rax
    movq %rax, 40(%r11)
    movq -232(%r15), %r11
    movq %r12, 48(%r11)
    movq -232(%r15), %r11
    movq %r14, 56(%r11)
    movq -232(%r15), %r11
    movq -1736(%rbp), %rax
    movq %rax, 64(%r11)
    movq -232(%r15), %r11
    movq %r13, 72(%r11)
    movq -232(%r15), %r11
    movq -1744(%rbp), %rax
    movq %rax, 80(%r11)
    movq -232(%r15), %r12
    movq $1, -1632(%rbp)
    movq $2, %r14
    movq $3, -1640(%rbp)
    movq $4, -1648(%rbp)
    movq $5, %r13
    movq $6, -1656(%rbp)
    movq $7, -1664(%rbp)
    movq $8, -1672(%rbp)
    movq $9, -1680(%rbp)
    movq $10, -1688(%rbp)
    movq free_ptr(%rip), %rbx
    addq $88, %rbx
    movq fromspace_end(%rip), %rcx
    cmpq %rcx, %rbx
    jl block_664
    jmp block_665

	.align 16
block_667:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_666

	.align 16
start:
    movq $1, -1696(%rbp)
    movq $2, -1704(%rbp)
    movq $3, -1712(%rbp)
    movq $4, -1720(%rbp)
    movq $5, -1728(%rbp)
    movq $6, %r12
    movq $7, %r14
    movq $8, -1736(%rbp)
    movq $9, %r13
    movq $10, -1744(%rbp)
    movq free_ptr(%rip), %rbx
    movq %rbx, %rcx
    addq $88, %rcx
    movq fromspace_end(%rip), %rbx
    cmpq %rbx, %rcx
    jl block_666
    jmp block_667

	.globl main
	.align 16
main:
    pushq %rbp
    movq %rsp, %rbp
    subq $1776, %rsp
    movq %r13, -1752(%rbp)
    movq %r12, -1760(%rbp)
    movq %rbx, -1768(%rbp)
    movq %r14, -1776(%rbp)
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
    addq $232, %r15
    jmp start

	.align 16
conclusion:
    movq -1752(%rbp), %r13
    movq -1760(%rbp), %r12
    movq -1768(%rbp), %rbx
    movq -1776(%rbp), %r14
    addq $1776, %rsp
    subq $232, %r15
    popq %rbp
    retq 


