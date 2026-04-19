	.align 16
block_4191:
    movq free_ptr(%rip), %r11
    addq $72, free_ptr(%rip)
    movq $17, 0(%r11)
    movq %r11, -1400(%r15)
    movq -1400(%r15), %r11
    movq %r12, 8(%r11)
    movq -1400(%r15), %r11
    movq -24440(%rbp), %rax
    movq %rax, 16(%r11)
    movq -1400(%r15), %r11
    movq %r13, 24(%r11)
    movq -1400(%r15), %r11
    movq %r14, 32(%r11)
    movq -1400(%r15), %r11
    movq -24448(%rbp), %rax
    movq %rax, 40(%r11)
    movq -1400(%r15), %r11
    movq -24456(%rbp), %rax
    movq %rax, 48(%r11)
    movq -1400(%r15), %r11
    movq -24464(%rbp), %rax
    movq %rax, 56(%r11)
    movq -1400(%r15), %r11
    movq -24472(%rbp), %rax
    movq %rax, 64(%r11)
    movq -1400(%r15), %rsi
    movq $0, %r8
    movq %rbx, %r11
    movq 8(%r11), %rcx
    movq %rbx, %r11
    movq 16(%r11), %rdx
    addq %rdx, %rcx
    movq %rbx, %r11
    movq 24(%r11), %rdx
    addq %rdx, %rcx
    movq %rbx, %r11
    movq 32(%r11), %rdx
    movq %rcx, %r8
    addq %rdx, %r8
    movq %rsi, %r11
    movq 8(%r11), %rcx
    movq %r8, %rbx
    addq %rcx, %rbx
    movq %rsi, %r11
    movq 16(%r11), %rcx
    addq %rcx, %rbx
    movq %rsi, %r11
    movq 24(%r11), %rcx
    addq %rcx, %rbx
    movq %rsi, %r11
    movq 32(%r11), %rcx
    movq %rbx, %r8
    addq %rcx, %r8
    movq %r8, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

	.align 16
block_4192:
    movq %r15, %rdi
    movq $72, %rsi
    callq collect
    jmp block_4191

	.align 16
block_4193:
    movq free_ptr(%rip), %r11
    addq $40, free_ptr(%rip)
    movq $9, 0(%r11)
    movq %r11, -1408(%r15)
    movq -1408(%r15), %r11
    movq %r14, 8(%r11)
    movq -1408(%r15), %r11
    movq %r13, 16(%r11)
    movq -1408(%r15), %r11
    movq %rbx, 24(%r11)
    movq -1408(%r15), %r11
    movq %r12, 32(%r11)
    movq -1408(%r15), %rbx
    movq $1, %r12
    movq $1, -24440(%rbp)
    movq $1, %r13
    movq $1, %r14
    movq $1, -24448(%rbp)
    movq $1, -24456(%rbp)
    movq $1, -24464(%rbp)
    movq $1, -24472(%rbp)
    movq free_ptr(%rip), %rcx
    movq %rcx, %rdx
    addq $72, %rdx
    movq fromspace_end(%rip), %rcx
    cmpq %rcx, %rdx
    jl block_4191
    jmp block_4192

	.align 16
block_4194:
    movq %r15, %rdi
    movq $40, %rsi
    callq collect
    jmp block_4193

	.align 16
start:
    movq $1, %r14
    movq $1, %r13
    movq $1, %rbx
    movq $1, %r12
    movq free_ptr(%rip), %rcx
    addq $40, %rcx
    movq fromspace_end(%rip), %rdx
    cmpq %rdx, %rcx
    jl block_4193
    jmp block_4194

	.globl main
	.align 16
main:
    pushq %rbp
    movq %rsp, %rbp
    subq $24512, %rsp
    movq %r12, -24480(%rbp)
    movq %r14, -24488(%rbp)
    movq %rbx, -24496(%rbp)
    movq %r13, -24504(%rbp)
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
    movq $0, 336(%r15)
    movq $0, 344(%r15)
    movq $0, 352(%r15)
    movq $0, 360(%r15)
    movq $0, 368(%r15)
    movq $0, 376(%r15)
    movq $0, 384(%r15)
    movq $0, 392(%r15)
    movq $0, 400(%r15)
    movq $0, 408(%r15)
    movq $0, 416(%r15)
    movq $0, 424(%r15)
    movq $0, 432(%r15)
    movq $0, 440(%r15)
    movq $0, 448(%r15)
    movq $0, 456(%r15)
    movq $0, 464(%r15)
    movq $0, 472(%r15)
    movq $0, 480(%r15)
    movq $0, 488(%r15)
    movq $0, 496(%r15)
    movq $0, 504(%r15)
    movq $0, 512(%r15)
    movq $0, 520(%r15)
    movq $0, 528(%r15)
    movq $0, 536(%r15)
    movq $0, 544(%r15)
    movq $0, 552(%r15)
    movq $0, 560(%r15)
    movq $0, 568(%r15)
    movq $0, 576(%r15)
    movq $0, 584(%r15)
    movq $0, 592(%r15)
    movq $0, 600(%r15)
    movq $0, 608(%r15)
    movq $0, 616(%r15)
    movq $0, 624(%r15)
    movq $0, 632(%r15)
    movq $0, 640(%r15)
    movq $0, 648(%r15)
    movq $0, 656(%r15)
    movq $0, 664(%r15)
    movq $0, 672(%r15)
    movq $0, 680(%r15)
    movq $0, 688(%r15)
    movq $0, 696(%r15)
    movq $0, 704(%r15)
    movq $0, 712(%r15)
    movq $0, 720(%r15)
    movq $0, 728(%r15)
    movq $0, 736(%r15)
    movq $0, 744(%r15)
    movq $0, 752(%r15)
    movq $0, 760(%r15)
    movq $0, 768(%r15)
    movq $0, 776(%r15)
    movq $0, 784(%r15)
    movq $0, 792(%r15)
    movq $0, 800(%r15)
    movq $0, 808(%r15)
    movq $0, 816(%r15)
    movq $0, 824(%r15)
    movq $0, 832(%r15)
    movq $0, 840(%r15)
    movq $0, 848(%r15)
    movq $0, 856(%r15)
    movq $0, 864(%r15)
    movq $0, 872(%r15)
    movq $0, 880(%r15)
    movq $0, 888(%r15)
    movq $0, 896(%r15)
    movq $0, 904(%r15)
    movq $0, 912(%r15)
    movq $0, 920(%r15)
    movq $0, 928(%r15)
    movq $0, 936(%r15)
    movq $0, 944(%r15)
    movq $0, 952(%r15)
    movq $0, 960(%r15)
    movq $0, 968(%r15)
    movq $0, 976(%r15)
    movq $0, 984(%r15)
    movq $0, 992(%r15)
    movq $0, 1000(%r15)
    movq $0, 1008(%r15)
    movq $0, 1016(%r15)
    movq $0, 1024(%r15)
    movq $0, 1032(%r15)
    movq $0, 1040(%r15)
    movq $0, 1048(%r15)
    movq $0, 1056(%r15)
    movq $0, 1064(%r15)
    movq $0, 1072(%r15)
    movq $0, 1080(%r15)
    movq $0, 1088(%r15)
    movq $0, 1096(%r15)
    movq $0, 1104(%r15)
    movq $0, 1112(%r15)
    movq $0, 1120(%r15)
    movq $0, 1128(%r15)
    movq $0, 1136(%r15)
    movq $0, 1144(%r15)
    movq $0, 1152(%r15)
    movq $0, 1160(%r15)
    movq $0, 1168(%r15)
    movq $0, 1176(%r15)
    movq $0, 1184(%r15)
    movq $0, 1192(%r15)
    movq $0, 1200(%r15)
    movq $0, 1208(%r15)
    movq $0, 1216(%r15)
    movq $0, 1224(%r15)
    movq $0, 1232(%r15)
    movq $0, 1240(%r15)
    movq $0, 1248(%r15)
    movq $0, 1256(%r15)
    movq $0, 1264(%r15)
    movq $0, 1272(%r15)
    movq $0, 1280(%r15)
    movq $0, 1288(%r15)
    movq $0, 1296(%r15)
    movq $0, 1304(%r15)
    movq $0, 1312(%r15)
    movq $0, 1320(%r15)
    movq $0, 1328(%r15)
    movq $0, 1336(%r15)
    movq $0, 1344(%r15)
    movq $0, 1352(%r15)
    movq $0, 1360(%r15)
    movq $0, 1368(%r15)
    movq $0, 1376(%r15)
    movq $0, 1384(%r15)
    movq $0, 1392(%r15)
    movq $0, 1400(%r15)
    addq $1408, %r15
    jmp start

	.align 16
conclusion:
    movq -24480(%rbp), %r12
    movq -24488(%rbp), %r14
    movq -24496(%rbp), %rbx
    movq -24504(%rbp), %r13
    addq $24512, %rsp
    subq $1408, %r15
    popq %rbp
    retq 


