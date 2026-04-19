	.align 16
block_327:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -8(%r15)
    movq -8(%r15), %r11
    movq %rdx, 8(%r11)
    movq -8(%r15), %r11
    movq -8(%rbp), %rax
    movq %rax, 16(%r11)
    movq -8(%r15), %r11
    movq %rsi, 24(%r11)
    movq -8(%r15), %r11
    movq %r8, 32(%r11)
    movq -8(%r15), %r11
    movq %r10, 40(%r11)
    movq -8(%r15), %r11
    movq -16(%rbp), %rax
    movq %rax, 48(%r11)
    movq -8(%r15), %r11
    movq %r9, 56(%r11)
    movq -8(%r15), %r11
    movq -24(%rbp), %rax
    movq %rax, 64(%r11)
    movq -8(%r15), %r11
    movq -32(%rbp), %rax
    movq %rax, 72(%r11)
    movq -8(%r15), %r11
    movq %rcx, 80(%r11)
    movq -8(%r15), %rcx
    movq -16(%r15), %r11
    movq 8(%r11), %rdx
    movq -24(%r15), %r11
    movq 16(%r11), %rsi
    addq %rsi, %rdx
    movq -32(%r15), %r11
    movq 24(%r11), %rsi
    addq %rsi, %rdx
    movq -40(%r15), %r11
    movq 32(%r11), %rsi
    addq %rsi, %rdx
    movq -48(%r15), %r11
    movq 40(%r11), %rsi
    addq %rsi, %rdx
    movq -56(%r15), %r11
    movq 48(%r11), %rsi
    addq %rsi, %rdx
    movq 56(%r11), %rsi
    addq %rsi, %rdx
    movq %rcx, %r11
    movq 64(%r11), %rcx
    addq %rcx, %rdx
    movq %rdx, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

	.align 16
block_328:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_327

	.align 16
block_329:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -64(%r15)
    movq -64(%r15), %r11
    movq %rdx, 8(%r11)
    movq -64(%r15), %r11
    movq %rcx, 16(%r11)
    movq -64(%r15), %r11
    movq %r9, 24(%r11)
    movq -64(%r15), %r11
    movq -40(%rbp), %rax
    movq %rax, 32(%r11)
    movq -64(%r15), %r11
    movq %r10, 40(%r11)
    movq -64(%r15), %r11
    movq %r8, 48(%r11)
    movq -64(%r15), %r11
    movq -48(%rbp), %rax
    movq %rax, 56(%r11)
    movq -64(%r15), %r11
    movq %rsi, 64(%r11)
    movq -64(%r15), %r11
    movq -56(%rbp), %rax
    movq %rax, 72(%r11)
    movq -64(%r15), %r11
    movq -64(%rbp), %rax
    movq %rax, 80(%r11)
    movq -64(%r15), %rcx
    movq $1, %rdx
    movq $2, -8(%rbp)
    movq $3, %rsi
    movq $4, %r8
    movq $5, %r10
    movq $6, -16(%rbp)
    movq $7, %r9
    movq $8, -24(%rbp)
    movq $9, -32(%rbp)
    movq $10, %rcx
    movq free_ptr(%rip), %rax
    movq %rax, -72(%rbp)
    addq $88, -72(%rbp)
    movq fromspace_end(%rip), %rax
    cmpq %rax, -72(%rbp)
    jl block_327
    jmp block_328

	.align 16
block_330:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_329

	.align 16
block_331:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $16405, 0(%r11)
    movq %r11, -72(%r15)
    movq -72(%r15), %r11
    movq %r8, 8(%r11)
    movq -72(%r15), %r11
    movq -80(%rbp), %rax
    movq %rax, 16(%r11)
    movq -72(%r15), %r11
    movq %r10, 24(%r11)
    movq -72(%r15), %r11
    movq -88(%rbp), %rax
    movq %rax, 32(%r11)
    movq -72(%r15), %r11
    movq -96(%rbp), %rax
    movq %rax, 40(%r11)
    movq -72(%r15), %r11
    movq %r9, 48(%r11)
    movq -72(%r15), %r11
    movq %rsi, 56(%r11)
    movq -72(%r15), %r11
    movq %rcx, 64(%r11)
    movq -72(%r15), %r11
    movq %rdx, 72(%r11)
    movq -72(%r15), %r11
    movq -104(%rbp), %rax
    movq %rax, 80(%r11)
    movq -72(%r15), %rcx
    movq $1, %rdx
    movq $2, %rcx
    movq $3, %r9
    movq $4, -40(%rbp)
    movq $5, %r10
    movq $6, %r8
    movq $7, -48(%rbp)
    movq $8, %rsi
    movq $9, -56(%rbp)
    movq $10, -64(%rbp)
    movq free_ptr(%rip), %rax
    movq %rax, -112(%rbp)
    addq $88, -112(%rbp)
    movq fromspace_end(%rip), %rax
    cmpq %rax, -112(%rbp)
    jl block_329
    jmp block_330

	.align 16
block_332:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_331

	.align 16
block_333:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -80(%r15)
    movq -80(%r15), %r11
    movq %r9, 8(%r11)
    movq -80(%r15), %r11
    movq %r10, 16(%r11)
    movq -80(%r15), %r11
    movq %rsi, 24(%r11)
    movq -80(%r15), %r11
    movq %rdx, 32(%r11)
    movq -80(%r15), %r11
    movq -120(%rbp), %rax
    movq %rax, 40(%r11)
    movq -80(%r15), %r11
    movq %r8, 48(%r11)
    movq -80(%r15), %r11
    movq -128(%rbp), %rax
    movq %rax, 56(%r11)
    movq -80(%r15), %r11
    movq %rcx, 64(%r11)
    movq -80(%r15), %r11
    movq -136(%rbp), %rax
    movq %rax, 72(%r11)
    movq -80(%r15), %r11
    movq -144(%rbp), %rax
    movq %rax, 80(%r11)
    movq -80(%r15), %rcx
    movq $1, %r8
    movq $2, -80(%rbp)
    movq $3, %r10
    movq $4, -88(%rbp)
    movq $5, -96(%rbp)
    movq $6, %r9
    movq $7, %rsi
    movq -88(%r15), %rcx
    movq $9, %rdx
    movq $10, -104(%rbp)
    movq free_ptr(%rip), %rax
    movq %rax, -152(%rbp)
    addq $88, -152(%rbp)
    movq fromspace_end(%rip), %rax
    cmpq %rax, -152(%rbp)
    jl block_331
    jmp block_332

	.align 16
block_334:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_333

	.align 16
block_335:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -96(%r15)
    movq -96(%r15), %r11
    movq -160(%rbp), %rax
    movq %rax, 8(%r11)
    movq -96(%r15), %r11
    movq -168(%rbp), %rax
    movq %rax, 16(%r11)
    movq -96(%r15), %r11
    movq %rsi, 24(%r11)
    movq -96(%r15), %r11
    movq %rcx, 32(%r11)
    movq -96(%r15), %r11
    movq %r8, 40(%r11)
    movq -96(%r15), %r11
    movq %r10, 48(%r11)
    movq -96(%r15), %r11
    movq -176(%rbp), %rax
    movq %rax, 56(%r11)
    movq -96(%r15), %r11
    movq %rdx, 64(%r11)
    movq -96(%r15), %r11
    movq %r9, 72(%r11)
    movq -96(%r15), %r11
    movq -184(%rbp), %rax
    movq %rax, 80(%r11)
    movq -96(%r15), %rcx
    movq $1, %r9
    movq $2, %r10
    movq $3, %rsi
    movq $4, %rdx
    movq $5, -120(%rbp)
    movq $6, %r8
    movq $7, -128(%rbp)
    movq $8, %rcx
    movq $9, -136(%rbp)
    movq $10, -144(%rbp)
    movq free_ptr(%rip), %rax
    movq %rax, -192(%rbp)
    addq $88, -192(%rbp)
    movq fromspace_end(%rip), %rax
    cmpq %rax, -192(%rbp)
    jl block_333
    jmp block_334

	.align 16
block_336:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_335

	.align 16
block_337:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -104(%r15)
    movq -104(%r15), %r11
    movq -200(%rbp), %rax
    movq %rax, 8(%r11)
    movq -104(%r15), %r11
    movq %r11, 16(%r11)
    movq -104(%r15), %r11
    movq %rsi, 24(%r11)
    movq -104(%r15), %r11
    movq %r8, 32(%r11)
    movq -104(%r15), %r11
    movq %r10, 40(%r11)
    movq -104(%r15), %r11
    movq %rcx, 48(%r11)
    movq -104(%r15), %r11
    movq -208(%rbp), %rax
    movq %rax, 56(%r11)
    movq -104(%r15), %r11
    movq %rdx, 64(%r11)
    movq -104(%r15), %r11
    movq -216(%rbp), %rax
    movq %rax, 72(%r11)
    movq -104(%r15), %r11
    movq %r9, 80(%r11)
    movq -104(%r15), %r11
    movq $1, -160(%rbp)
    movq $2, -168(%rbp)
    movq $3, %rsi
    movq $4, %rcx
    movq $5, %r8
    movq $6, %r10
    movq $7, -176(%rbp)
    movq $8, %rdx
    movq $9, %r9
    movq $10, -184(%rbp)
    movq free_ptr(%rip), %rax
    movq %rax, -224(%rbp)
    addq $88, -224(%rbp)
    movq fromspace_end(%rip), %rax
    cmpq %rax, -224(%rbp)
    jl block_335
    jmp block_336

	.align 16
block_338:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_337

	.align 16
block_339:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -112(%r15)
    movq -112(%r15), %r11
    movq -232(%rbp), %rax
    movq %rax, 8(%r11)
    movq -112(%r15), %r11
    movq %rdx, 16(%r11)
    movq -112(%r15), %r11
    movq %rcx, 24(%r11)
    movq -112(%r15), %r11
    movq %rsi, 32(%r11)
    movq -112(%r15), %r11
    movq %r8, 40(%r11)
    movq -112(%r15), %r11
    movq %r10, 48(%r11)
    movq -112(%r15), %r11
    movq -240(%rbp), %rax
    movq %rax, 56(%r11)
    movq -112(%r15), %r11
    movq -248(%rbp), %rax
    movq %rax, 64(%r11)
    movq -112(%r15), %r11
    movq %r11, 72(%r11)
    movq -112(%r15), %r11
    movq %r9, 80(%r11)
    movq -112(%r15), %rcx
    movq $1, -200(%rbp)
    movq $2, %r11
    movq $3, %rsi
    movq $4, %r8
    movq $5, %r10
    movq $6, %rcx
    movq $7, -208(%rbp)
    movq $8, %rdx
    movq $9, -216(%rbp)
    movq $10, %r9
    movq free_ptr(%rip), %rax
    movq %rax, -256(%rbp)
    addq $88, -256(%rbp)
    movq fromspace_end(%rip), %rax
    cmpq %rax, -256(%rbp)
    jl block_337
    jmp block_338

	.align 16
block_340:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_339

	.align 16
block_341:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -120(%r15)
    movq -120(%r15), %r11
    movq %r8, 8(%r11)
    movq -120(%r15), %r11
    movq -264(%rbp), %rax
    movq %rax, 16(%r11)
    movq -120(%r15), %r11
    movq %rdx, 24(%r11)
    movq -120(%r15), %r11
    movq -272(%rbp), %rax
    movq %rax, 32(%r11)
    movq -120(%r15), %r11
    movq %r11, 40(%r11)
    movq -120(%r15), %r11
    movq %r10, 48(%r11)
    movq -120(%r15), %r11
    movq %r9, 56(%r11)
    movq -120(%r15), %r11
    movq -280(%rbp), %rax
    movq %rax, 64(%r11)
    movq -120(%r15), %r11
    movq %rcx, 72(%r11)
    movq -120(%r15), %r11
    movq %rsi, 80(%r11)
    movq -120(%r15), %rcx
    movq $1, -232(%rbp)
    movq $2, %rdx
    movq $3, %rcx
    movq $4, %rsi
    movq $5, %r8
    movq $6, %r10
    movq $7, -240(%rbp)
    movq $8, -248(%rbp)
    movq $9, %r11
    movq $10, %r9
    movq free_ptr(%rip), %rax
    movq %rax, -288(%rbp)
    addq $88, -288(%rbp)
    movq fromspace_end(%rip), %rax
    cmpq %rax, -288(%rbp)
    jl block_339
    jmp block_340

	.align 16
block_342:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_341

	.align 16
block_343:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -128(%r15)
    movq -128(%r15), %r11
    movq -296(%rbp), %rax
    movq %rax, 8(%r11)
    movq -128(%r15), %r11
    movq %rdx, 16(%r11)
    movq -128(%r15), %r11
    movq %rcx, 24(%r11)
    movq -128(%r15), %r11
    movq %r10, 32(%r11)
    movq -128(%r15), %r11
    movq %rsi, 40(%r11)
    movq -128(%r15), %r11
    movq -304(%rbp), %rax
    movq %rax, 48(%r11)
    movq -128(%r15), %r11
    movq %r8, 56(%r11)
    movq -128(%r15), %r11
    movq %r9, 64(%r11)
    movq -128(%r15), %r11
    movq -312(%rbp), %rax
    movq %rax, 72(%r11)
    movq -128(%r15), %r11
    movq %r11, 80(%r11)
    movq -128(%r15), %rax
    movq %rax, -56(%r15)
    movq $1, %r8
    movq $2, -264(%rbp)
    movq $3, %rdx
    movq $4, -272(%rbp)
    movq $5, %r11
    movq $6, %r10
    movq $7, %r9
    movq $8, -280(%rbp)
    movq $9, %rcx
    movq $10, %rsi
    movq free_ptr(%rip), %rax
    movq %rax, -320(%rbp)
    addq $88, -320(%rbp)
    movq fromspace_end(%rip), %rax
    cmpq %rax, -320(%rbp)
    jl block_341
    jmp block_342

	.align 16
block_344:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_343

	.align 16
block_345:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -136(%r15)
    movq -136(%r15), %r11
    movq %rdx, 8(%r11)
    movq -136(%r15), %r11
    movq %rsi, 16(%r11)
    movq -136(%r15), %r11
    movq %r10, 24(%r11)
    movq -136(%r15), %r11
    movq %r8, 32(%r11)
    movq -136(%r15), %r11
    movq -328(%rbp), %rax
    movq %rax, 40(%r11)
    movq -136(%r15), %r11
    movq -336(%rbp), %rax
    movq %rax, 48(%r11)
    movq -136(%r15), %r11
    movq %r9, 56(%r11)
    movq -136(%r15), %r11
    movq -344(%rbp), %rax
    movq %rax, 64(%r11)
    movq -136(%r15), %r11
    movq %r11, 72(%r11)
    movq -136(%r15), %r11
    movq %rcx, 80(%r11)
    movq -136(%r15), %rcx
    movq $1, -296(%rbp)
    movq $2, %rdx
    movq $3, %rcx
    movq $4, %r10
    movq $5, %rsi
    movq $6, -304(%rbp)
    movq $7, %r8
    movq $8, %r9
    movq $9, -312(%rbp)
    movq $10, %r11
    movq free_ptr(%rip), %rax
    movq %rax, -352(%rbp)
    addq $88, -352(%rbp)
    movq fromspace_end(%rip), %rax
    cmpq %rax, -352(%rbp)
    jl block_343
    jmp block_344

	.align 16
block_346:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_345

	.align 16
block_347:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -144(%r15)
    movq -144(%r15), %r11
    movq %r9, 8(%r11)
    movq -144(%r15), %r11
    movq -360(%rbp), %rax
    movq %rax, 16(%r11)
    movq -144(%r15), %r11
    movq %r10, 24(%r11)
    movq -144(%r15), %r11
    movq %r8, 32(%r11)
    movq -144(%r15), %r11
    movq %r11, 40(%r11)
    movq -144(%r15), %r11
    movq -368(%rbp), %rax
    movq %rax, 48(%r11)
    movq -144(%r15), %r11
    movq %rdx, 56(%r11)
    movq -144(%r15), %r11
    movq -376(%rbp), %rax
    movq %rax, 64(%r11)
    movq -144(%r15), %r11
    movq %rcx, 72(%r11)
    movq -144(%r15), %r11
    movq %rsi, 80(%r11)
    movq -144(%r15), %rcx
    movq $1, %rdx
    movq $2, %rsi
    movq $3, %r10
    movq $4, %r8
    movq $5, -328(%rbp)
    movq $6, -336(%rbp)
    movq $7, %r9
    movq $8, -344(%rbp)
    movq $9, %r11
    movq $10, %rcx
    movq free_ptr(%rip), %rax
    movq %rax, -384(%rbp)
    addq $88, -384(%rbp)
    movq fromspace_end(%rip), %rax
    cmpq %rax, -384(%rbp)
    jl block_345
    jmp block_346

	.align 16
block_348:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_347

	.align 16
block_349:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $16405, 0(%r11)
    movq %r11, -152(%r15)
    movq -152(%r15), %r11
    movq %r9, 8(%r11)
    movq -152(%r15), %r11
    movq -392(%rbp), %rax
    movq %rax, 16(%r11)
    movq -152(%r15), %r11
    movq %r10, 24(%r11)
    movq -152(%r15), %r11
    movq -400(%rbp), %rax
    movq %rax, 32(%r11)
    movq -152(%r15), %r11
    movq %rcx, 40(%r11)
    movq -152(%r15), %r11
    movq %r8, 48(%r11)
    movq -152(%r15), %r11
    movq %rsi, 56(%r11)
    movq -152(%r15), %r11
    movq -160(%r15), %rax
    movq %rax, 64(%r11)
    movq -152(%r15), %r11
    movq %r11, 72(%r11)
    movq -152(%r15), %r11
    movq %rdx, 80(%r11)
    movq -152(%r15), %rax
    movq %rax, -48(%r15)
    movq $1, %r9
    movq $2, -360(%rbp)
    movq $3, %r10
    movq $4, %r8
    movq $5, %r11
    movq $6, -368(%rbp)
    movq $7, %rdx
    movq $8, -376(%rbp)
    movq $9, %rcx
    movq $10, %rsi
    movq free_ptr(%rip), %rax
    movq %rax, -408(%rbp)
    addq $88, -408(%rbp)
    movq fromspace_end(%rip), %rax
    cmpq %rax, -408(%rbp)
    jl block_347
    jmp block_348

	.align 16
block_350:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_349

	.align 16
block_351:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -168(%r15)
    movq -168(%r15), %r11
    movq -416(%rbp), %rax
    movq %rax, 8(%r11)
    movq -168(%r15), %r11
    movq -424(%rbp), %rax
    movq %rax, 16(%r11)
    movq -168(%r15), %r11
    movq %rsi, 24(%r11)
    movq -168(%r15), %r11
    movq %r8, 32(%r11)
    movq -168(%r15), %r11
    movq %rdx, 40(%r11)
    movq -168(%r15), %r11
    movq -432(%rbp), %rax
    movq %rax, 48(%r11)
    movq -168(%r15), %r11
    movq %rcx, 56(%r11)
    movq -168(%r15), %r11
    movq %r10, 64(%r11)
    movq -168(%r15), %r11
    movq -440(%rbp), %rax
    movq %rax, 72(%r11)
    movq -168(%r15), %r11
    movq %r9, 80(%r11)
    movq -168(%r15), %rcx
    movq $1, %r9
    movq $2, -392(%rbp)
    movq $3, %r10
    movq $4, -400(%rbp)
    movq $5, %rcx
    movq $6, %r8
    movq $7, %rsi
    movq %r11, -160(%r15)
    movq $9, %r11
    movq $10, %rdx
    movq free_ptr(%rip), %rax
    movq %rax, -448(%rbp)
    addq $88, -448(%rbp)
    movq fromspace_end(%rip), %rax
    cmpq %rax, -448(%rbp)
    jl block_349
    jmp block_350

	.align 16
block_352:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_351

	.align 16
block_353:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -176(%r15)
    movq -176(%r15), %r11
    movq -456(%rbp), %rax
    movq %rax, 8(%r11)
    movq -176(%r15), %r11
    movq -464(%rbp), %rax
    movq %rax, 16(%r11)
    movq -176(%r15), %r11
    movq -472(%rbp), %rax
    movq %rax, 24(%r11)
    movq -176(%r15), %r11
    movq %rdx, 32(%r11)
    movq -176(%r15), %r11
    movq %r10, 40(%r11)
    movq -176(%r15), %r11
    movq -480(%rbp), %rax
    movq %rax, 48(%r11)
    movq -176(%r15), %r11
    movq %r8, 56(%r11)
    movq -176(%r15), %r11
    movq %rcx, 64(%r11)
    movq -176(%r15), %r11
    movq %r9, 72(%r11)
    movq -176(%r15), %r11
    movq %rsi, 80(%r11)
    movq -176(%r15), %rcx
    movq $1, -416(%rbp)
    movq $2, -424(%rbp)
    movq $3, %rsi
    movq $4, %r8
    movq $5, %rdx
    movq $6, -432(%rbp)
    movq $7, %rcx
    movq $8, %r10
    movq $9, -440(%rbp)
    movq $10, %r9
    movq free_ptr(%rip), %rax
    movq %rax, -488(%rbp)
    addq $88, -488(%rbp)
    movq fromspace_end(%rip), %rax
    cmpq %rax, -488(%rbp)
    jl block_351
    jmp block_352

	.align 16
block_354:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_353

	.align 16
block_355:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -184(%r15)
    movq -184(%r15), %r11
    movq %r9, 8(%r11)
    movq -184(%r15), %r11
    movq %rsi, 16(%r11)
    movq -184(%r15), %r11
    movq -496(%rbp), %rax
    movq %rax, 24(%r11)
    movq -184(%r15), %r11
    movq -504(%rbp), %rax
    movq %rax, 32(%r11)
    movq -184(%r15), %r11
    movq -512(%rbp), %rax
    movq %rax, 40(%r11)
    movq -184(%r15), %r11
    movq %r8, 48(%r11)
    movq -184(%r15), %r11
    movq %rdx, 56(%r11)
    movq -184(%r15), %r11
    movq %r10, 64(%r11)
    movq -184(%r15), %r11
    movq -520(%rbp), %rax
    movq %rax, 72(%r11)
    movq -184(%r15), %r11
    movq %rcx, 80(%r11)
    movq -184(%r15), %rcx
    movq $1, -456(%rbp)
    movq $2, -464(%rbp)
    movq $3, -472(%rbp)
    movq $4, %rdx
    movq $5, %r10
    movq $6, -480(%rbp)
    movq $7, %r8
    movq $8, %rcx
    movq $9, %r9
    movq $10, %rsi
    movq free_ptr(%rip), %rax
    movq %rax, -528(%rbp)
    addq $88, -528(%rbp)
    movq fromspace_end(%rip), %rax
    cmpq %rax, -528(%rbp)
    jl block_353
    jmp block_354

	.align 16
block_356:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_355

	.align 16
block_357:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -192(%r15)
    movq -192(%r15), %r11
    movq %rsi, 8(%r11)
    movq -192(%r15), %r11
    movq %r9, 16(%r11)
    movq -192(%r15), %r11
    movq -536(%rbp), %rax
    movq %rax, 24(%r11)
    movq -192(%r15), %r11
    movq %r8, 32(%r11)
    movq -192(%r15), %r11
    movq -544(%rbp), %rax
    movq %rax, 40(%r11)
    movq -192(%r15), %r11
    movq %rcx, 48(%r11)
    movq -192(%r15), %r11
    movq -552(%rbp), %rax
    movq %rax, 56(%r11)
    movq -192(%r15), %r11
    movq %r10, 64(%r11)
    movq -192(%r15), %r11
    movq %rdx, 72(%r11)
    movq -192(%r15), %r11
    movq -560(%rbp), %rax
    movq %rax, 80(%r11)
    movq -192(%r15), %rax
    movq %rax, -40(%r15)
    movq $1, %r9
    movq $2, %rsi
    movq $3, -496(%rbp)
    movq $4, -504(%rbp)
    movq $5, -512(%rbp)
    movq $6, %r8
    movq $7, %rdx
    movq $8, %r10
    movq $9, -520(%rbp)
    movq $10, %rcx
    movq free_ptr(%rip), %rax
    movq %rax, -568(%rbp)
    addq $88, -568(%rbp)
    movq fromspace_end(%rip), %rax
    cmpq %rax, -568(%rbp)
    jl block_355
    jmp block_356

	.align 16
block_358:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_357

	.align 16
block_359:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -200(%r15)
    movq -200(%r15), %r11
    movq -576(%rbp), %rax
    movq %rax, 8(%r11)
    movq -200(%r15), %r11
    movq -584(%rbp), %rax
    movq %rax, 16(%r11)
    movq -200(%r15), %r11
    movq %rdx, 24(%r11)
    movq -200(%r15), %r11
    movq %r8, 32(%r11)
    movq -200(%r15), %r11
    movq -592(%rbp), %rax
    movq %rax, 40(%r11)
    movq -200(%r15), %r11
    movq %r9, 48(%r11)
    movq -200(%r15), %r11
    movq %r10, 56(%r11)
    movq -200(%r15), %r11
    movq %rcx, 64(%r11)
    movq -200(%r15), %r11
    movq -600(%rbp), %rax
    movq %rax, 72(%r11)
    movq -200(%r15), %r11
    movq %rsi, 80(%r11)
    movq -200(%r15), %rcx
    movq $1, %rsi
    movq $2, %r9
    movq $3, -536(%rbp)
    movq $4, %r8
    movq $5, -544(%rbp)
    movq $6, %rcx
    movq $7, -552(%rbp)
    movq $8, %r10
    movq $9, %rdx
    movq $10, -560(%rbp)
    movq free_ptr(%rip), %rax
    movq %rax, -608(%rbp)
    addq $88, -608(%rbp)
    movq fromspace_end(%rip), %rax
    cmpq %rax, -608(%rbp)
    jl block_357
    jmp block_358

	.align 16
block_360:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_359

	.align 16
block_361:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -208(%r15)
    movq -208(%r15), %r11
    movq %r9, 8(%r11)
    movq -208(%r15), %r11
    movq -616(%rbp), %rax
    movq %rax, 16(%r11)
    movq -208(%r15), %r11
    movq %r8, 24(%r11)
    movq -208(%r15), %r11
    movq -624(%rbp), %rax
    movq %rax, 32(%r11)
    movq -208(%r15), %r11
    movq -632(%rbp), %rax
    movq %rax, 40(%r11)
    movq -208(%r15), %r11
    movq %rdx, 48(%r11)
    movq -208(%r15), %r11
    movq %rsi, 56(%r11)
    movq -208(%r15), %r11
    movq %r10, 64(%r11)
    movq -208(%r15), %r11
    movq -640(%rbp), %rax
    movq %rax, 72(%r11)
    movq -208(%r15), %r11
    movq %rcx, 80(%r11)
    movq -208(%r15), %rcx
    movq $1, -576(%rbp)
    movq $2, -584(%rbp)
    movq $3, %rdx
    movq $4, %r8
    movq $5, -592(%rbp)
    movq $6, %r9
    movq $7, %r10
    movq $8, %rcx
    movq $9, -600(%rbp)
    movq $10, %rsi
    movq free_ptr(%rip), %rax
    movq %rax, -648(%rbp)
    addq $88, -648(%rbp)
    movq fromspace_end(%rip), %rax
    cmpq %rax, -648(%rbp)
    jl block_359
    jmp block_360

	.align 16
block_362:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_361

	.align 16
block_363:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -216(%r15)
    movq -216(%r15), %r11
    movq %rcx, 8(%r11)
    movq -216(%r15), %r11
    movq %rsi, 16(%r11)
    movq -216(%r15), %r11
    movq %rdx, 24(%r11)
    movq -216(%r15), %r11
    movq %r9, 32(%r11)
    movq -216(%r15), %r11
    movq -656(%rbp), %rax
    movq %rax, 40(%r11)
    movq -216(%r15), %r11
    movq -664(%rbp), %rax
    movq %rax, 48(%r11)
    movq -216(%r15), %r11
    movq -672(%rbp), %rax
    movq %rax, 56(%r11)
    movq -216(%r15), %r11
    movq %r8, 64(%r11)
    movq -216(%r15), %r11
    movq -680(%rbp), %rax
    movq %rax, 72(%r11)
    movq -216(%r15), %r11
    movq %r10, 80(%r11)
    movq -216(%r15), %rcx
    movq $1, %r9
    movq $2, -616(%rbp)
    movq $3, %r8
    movq $4, -624(%rbp)
    movq $5, -632(%rbp)
    movq $6, %rdx
    movq $7, %rsi
    movq $8, %r10
    movq $9, -640(%rbp)
    movq $10, %rcx
    movq free_ptr(%rip), %rax
    movq %rax, -688(%rbp)
    addq $88, -688(%rbp)
    movq fromspace_end(%rip), %rax
    cmpq %rax, -688(%rbp)
    jl block_361
    jmp block_362

	.align 16
block_364:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_363

	.align 16
block_365:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -224(%r15)
    movq -224(%r15), %r11
    movq %r10, 8(%r11)
    movq -224(%r15), %r11
    movq -696(%rbp), %rax
    movq %rax, 16(%r11)
    movq -224(%r15), %r11
    movq %rcx, 24(%r11)
    movq -224(%r15), %r11
    movq -704(%rbp), %rax
    movq %rax, 32(%r11)
    movq -224(%r15), %r11
    movq -712(%rbp), %rax
    movq %rax, 40(%r11)
    movq -224(%r15), %r11
    movq %r9, 48(%r11)
    movq -224(%r15), %r11
    movq %rsi, 56(%r11)
    movq -224(%r15), %r11
    movq -720(%rbp), %rax
    movq %rax, 64(%r11)
    movq -224(%r15), %r11
    movq %r8, 72(%r11)
    movq -224(%r15), %r11
    movq %rdx, 80(%r11)
    movq -224(%r15), %rax
    movq %rax, -32(%r15)
    movq $1, %rcx
    movq $2, %rsi
    movq $3, %rdx
    movq $4, %r9
    movq $5, -656(%rbp)
    movq $6, -664(%rbp)
    movq $7, -672(%rbp)
    movq $8, %r8
    movq $9, -680(%rbp)
    movq $10, %r10
    movq free_ptr(%rip), %rax
    movq %rax, -728(%rbp)
    addq $88, -728(%rbp)
    movq fromspace_end(%rip), %rax
    cmpq %rax, -728(%rbp)
    jl block_363
    jmp block_364

	.align 16
block_366:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_365

	.align 16
block_367:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $16405, 0(%r11)
    movq %r11, -232(%r15)
    movq -232(%r15), %r11
    movq -736(%rbp), %rax
    movq %rax, 8(%r11)
    movq -232(%r15), %r11
    movq -744(%rbp), %rax
    movq %rax, 16(%r11)
    movq -232(%r15), %r11
    movq %rdx, 24(%r11)
    movq -232(%r15), %r11
    movq -752(%rbp), %rax
    movq %rax, 32(%r11)
    movq -232(%r15), %r11
    movq %rcx, 40(%r11)
    movq -232(%r15), %r11
    movq %r9, 48(%r11)
    movq -232(%r15), %r11
    movq %r8, 56(%r11)
    movq -232(%r15), %r11
    movq %rsi, 64(%r11)
    movq -232(%r15), %r11
    movq %r10, 72(%r11)
    movq -232(%r15), %r11
    movq -760(%rbp), %rax
    movq %rax, 80(%r11)
    movq -232(%r15), %rcx
    movq $1, %r10
    movq $2, -696(%rbp)
    movq $3, %rcx
    movq $4, -704(%rbp)
    movq $5, -712(%rbp)
    movq $6, %r9
    movq $7, %rsi
    movq $8, -720(%rbp)
    movq $9, %r8
    movq $10, %rdx
    movq free_ptr(%rip), %rax
    movq %rax, -768(%rbp)
    addq $88, -768(%rbp)
    movq fromspace_end(%rip), %rax
    cmpq %rax, -768(%rbp)
    jl block_365
    jmp block_366

	.align 16
block_368:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_367

	.align 16
block_369:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -240(%r15)
    movq -240(%r15), %r11
    movq %r8, 8(%r11)
    movq -240(%r15), %r11
    movq -776(%rbp), %rax
    movq %rax, 16(%r11)
    movq -240(%r15), %r11
    movq -784(%rbp), %rax
    movq %rax, 24(%r11)
    movq -240(%r15), %r11
    movq -792(%rbp), %rax
    movq %rax, 32(%r11)
    movq -240(%r15), %r11
    movq -800(%rbp), %rax
    movq %rax, 40(%r11)
    movq -240(%r15), %r11
    movq %rcx, 48(%r11)
    movq -240(%r15), %r11
    movq %r10, 56(%r11)
    movq -240(%r15), %r11
    movq %rdx, 64(%r11)
    movq -240(%r15), %r11
    movq %rsi, 72(%r11)
    movq -240(%r15), %r11
    movq %r9, 80(%r11)
    movq -240(%r15), %rcx
    movq $1, -736(%rbp)
    movq $2, -744(%rbp)
    movq $3, %rdx
    movq $4, -752(%rbp)
    movq $5, %rcx
    movq $6, %r9
    movq $7, %r8
    movq -16(%r15), %rsi
    movq $9, %r10
    movq $10, -760(%rbp)
    movq free_ptr(%rip), %rax
    movq %rax, -808(%rbp)
    addq $88, -808(%rbp)
    movq fromspace_end(%rip), %rax
    cmpq %rax, -808(%rbp)
    jl block_367
    jmp block_368

	.align 16
block_370:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_369

	.align 16
block_371:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -248(%r15)
    movq -248(%r15), %r11
    movq %rcx, 8(%r11)
    movq -248(%r15), %r11
    movq %rdx, 16(%r11)
    movq -248(%r15), %r11
    movq -816(%rbp), %rax
    movq %rax, 24(%r11)
    movq -248(%r15), %r11
    movq -824(%rbp), %rax
    movq %rax, 32(%r11)
    movq -248(%r15), %r11
    movq %r9, 40(%r11)
    movq -248(%r15), %r11
    movq -832(%rbp), %rax
    movq %rax, 48(%r11)
    movq -248(%r15), %r11
    movq %rsi, 56(%r11)
    movq -248(%r15), %r11
    movq %r8, 64(%r11)
    movq -248(%r15), %r11
    movq %r10, 72(%r11)
    movq -248(%r15), %r11
    movq -840(%rbp), %rax
    movq %rax, 80(%r11)
    movq -248(%r15), %rax
    movq %rax, -24(%r15)
    movq $1, %r8
    movq $2, -776(%rbp)
    movq $3, -784(%rbp)
    movq $4, -792(%rbp)
    movq $5, -800(%rbp)
    movq $6, %rcx
    movq $7, %r10
    movq $8, %rdx
    movq $9, %rsi
    movq $10, %r9
    movq free_ptr(%rip), %rax
    movq %rax, -848(%rbp)
    addq $88, -848(%rbp)
    movq fromspace_end(%rip), %rax
    cmpq %rax, -848(%rbp)
    jl block_369
    jmp block_370

	.align 16
block_372:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_371

	.align 16
block_373:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -256(%r15)
    movq -256(%r15), %r11
    movq -856(%rbp), %rax
    movq %rax, 8(%r11)
    movq -256(%r15), %r11
    movq -864(%rbp), %rax
    movq %rax, 16(%r11)
    movq -256(%r15), %r11
    movq -872(%rbp), %rax
    movq %rax, 24(%r11)
    movq -256(%r15), %r11
    movq %r10, 32(%r11)
    movq -256(%r15), %r11
    movq %rcx, 40(%r11)
    movq -256(%r15), %r11
    movq %rdx, 48(%r11)
    movq -256(%r15), %r11
    movq %r8, 56(%r11)
    movq -256(%r15), %r11
    movq %r9, 64(%r11)
    movq -256(%r15), %r11
    movq %rsi, 72(%r11)
    movq -256(%r15), %r11
    movq -880(%rbp), %rax
    movq %rax, 80(%r11)
    movq -256(%r15), %rax
    movq %rax, -88(%r15)
    movq $1, %rcx
    movq $2, %rdx
    movq $3, -816(%rbp)
    movq $4, -824(%rbp)
    movq $5, %r9
    movq $6, -832(%rbp)
    movq $7, %rsi
    movq $8, %r8
    movq $9, %r10
    movq $10, -840(%rbp)
    movq free_ptr(%rip), %rax
    movq %rax, -888(%rbp)
    addq $88, -888(%rbp)
    movq fromspace_end(%rip), %rax
    cmpq %rax, -888(%rbp)
    jl block_371
    jmp block_372

	.align 16
block_374:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_373

	.align 16
block_375:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -264(%r15)
    movq -264(%r15), %r11
    movq -896(%rbp), %rax
    movq %rax, 8(%r11)
    movq -264(%r15), %r11
    movq %r11, 16(%r11)
    movq -264(%r15), %r11
    movq -904(%rbp), %rax
    movq %rax, 24(%r11)
    movq -264(%r15), %r11
    movq %rdx, 32(%r11)
    movq -264(%r15), %r11
    movq -912(%rbp), %rax
    movq %rax, 40(%r11)
    movq -264(%r15), %r11
    movq %r10, 48(%r11)
    movq -264(%r15), %r11
    movq %r9, 56(%r11)
    movq -264(%r15), %r11
    movq %r8, 64(%r11)
    movq -264(%r15), %r11
    movq %rcx, 72(%r11)
    movq -264(%r15), %r11
    movq %rsi, 80(%r11)
    movq -264(%r15), %r11
    movq $1, -856(%rbp)
    movq $2, -864(%rbp)
    movq $3, -872(%rbp)
    movq $4, %r10
    movq $5, %rcx
    movq $6, %rdx
    movq $7, %r8
    movq $8, %r9
    movq $9, %rsi
    movq $10, -880(%rbp)
    movq free_ptr(%rip), %rax
    movq %rax, -920(%rbp)
    addq $88, -920(%rbp)
    movq fromspace_end(%rip), %rax
    cmpq %rax, -920(%rbp)
    jl block_373
    jmp block_374

	.align 16
block_376:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_375

	.align 16
block_377:
    movq free_ptr(%rip), %r11
    addq $88, free_ptr(%rip)
    movq $21, 0(%r11)
    movq %r11, -272(%r15)
    movq -272(%r15), %r11
    movq %r9, 8(%r11)
    movq -272(%r15), %r11
    movq %rcx, 16(%r11)
    movq -272(%r15), %r11
    movq %r8, 24(%r11)
    movq -272(%r15), %r11
    movq -928(%rbp), %rax
    movq %rax, 32(%r11)
    movq -272(%r15), %r11
    movq -936(%rbp), %rax
    movq %rax, 40(%r11)
    movq -272(%r15), %r11
    movq %r11, 48(%r11)
    movq -272(%r15), %r11
    movq %rsi, 56(%r11)
    movq -272(%r15), %r11
    movq %r10, 64(%r11)
    movq -272(%r15), %r11
    movq -944(%rbp), %rax
    movq %rax, 72(%r11)
    movq -272(%r15), %r11
    movq %rdx, 80(%r11)
    movq -272(%r15), %rax
    movq %rax, -16(%r15)
    movq $1, -896(%rbp)
    movq $2, %r11
    movq $3, -904(%rbp)
    movq $4, %rdx
    movq $5, -912(%rbp)
    movq $6, %r10
    movq $7, %r9
    movq $8, %r8
    movq $9, %rcx
    movq $10, %rsi
    movq free_ptr(%rip), %rax
    movq %rax, -952(%rbp)
    addq $88, -952(%rbp)
    movq fromspace_end(%rip), %rax
    cmpq %rax, -952(%rbp)
    jl block_375
    jmp block_376

	.align 16
block_378:
    movq %r15, %rdi
    movq $88, %rsi
    callq collect
    jmp block_377

	.align 16
start:
    movq $1, %r9
    movq $2, %rcx
    movq $3, %r8
    movq $4, -928(%rbp)
    movq $5, -936(%rbp)
    movq $6, %r11
    movq $7, %rsi
    movq $8, %r10
    movq $9, -944(%rbp)
    movq $10, %rdx
    movq free_ptr(%rip), %rax
    movq %rax, -960(%rbp)
    addq $88, -960(%rbp)
    movq fromspace_end(%rip), %rax
    cmpq %rax, -960(%rbp)
    jl block_377
    jmp block_378

	.globl main
	.align 16
main:
    pushq %rbp
    movq %rsp, %rbp
    subq $960, %rsp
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
    movq $0, 0(%r15)
    addq $8, %r15
    movq $0, 0(%r15)
    addq $8, %r15
    jmp start

	.align 16
conclusion:
    addq $960, %rsp
    popq %rbp
    retq 


