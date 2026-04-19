	.align 16
block_4152:
    movq free_ptr(%rip), %r11
    addq $32, free_ptr(%rip)
    movq $775, 0(%r11)
    movq %r11, -1368(%r15)
    movq -1368(%r15), %r11
    movq %r12, 8(%r11)
    movq -1368(%r15), %r11
    movq -1360(%r15), %rax
    movq %rax, 16(%r11)
    movq -1368(%r15), %r11
    movq -1352(%r15), %rax
    movq %rax, 24(%r11)
    movq -1368(%r15), %rbx
    movq %rbx, %r11
    andq $63, 0(%r11)
    sarq $1, 0(%r11)
    movq 0(%r11), %rbx
    movq %rbx, %rdi
    callq print_int
    movq $0, %rax
    jmp conclusion

	.align 16
block_4153:
    movq %r15, %rdi
    movq $32, %rsi
    callq collect
    jmp block_4152

	.align 16
block_4154:
    movq free_ptr(%rip), %r11
    addq $24, free_ptr(%rip)
    movq $261, 0(%r11)
    movq %r11, -1384(%r15)
    movq -1384(%r15), %r11
    movq %rbx, 8(%r11)
    movq -1384(%r15), %r11
    movq -1376(%r15), %rax
    movq %rax, 16(%r11)
    movq -1384(%r15), %rbx
    movq $1, %r12
    movq %r13, -1360(%r15)
    movq %rbx, -1352(%r15)
    movq free_ptr(%rip), %rbx
    addq $32, %rbx
    movq fromspace_end(%rip), %rcx
    cmpq %rcx, %rbx
    jl block_4152
    jmp block_4153

	.align 16
block_4155:
    movq %r15, %rdi
    movq $24, %rsi
    callq collect
    jmp block_4154

	.align 16
block_4156:
    movq free_ptr(%rip), %r11
    addq $8, free_ptr(%rip)
    movq $1, 0(%r11)
    movq %r11, -1392(%r15)
    movq -1392(%r15), %r13
    movq $1, %rbx
    movq %r13, -1376(%r15)
    movq free_ptr(%rip), %rcx
    movq %rcx, %rdx
    addq $24, %rdx
    movq fromspace_end(%rip), %rcx
    cmpq %rcx, %rdx
    jl block_4154
    jmp block_4155

	.align 16
block_4157:
    movq %r15, %rdi
    movq $8, %rsi
    callq collect
    jmp block_4156

	.align 16
start:
    movq free_ptr(%rip), %rbx
    addq $8, %rbx
    movq fromspace_end(%rip), %rcx
    cmpq %rcx, %rbx
    jl block_4156
    jmp block_4157

	.globl main
	.align 16
main:
    pushq %rbp
    movq %rsp, %rbp
    subq $24464, %rsp
    movq %r12, -24440(%rbp)
    movq %r13, -24448(%rbp)
    movq %rbx, -24456(%rbp)
    movq %r14, -24464(%rbp)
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
    addq $1392, %r15
    jmp start

	.align 16
conclusion:
    movq -24440(%rbp), %r12
    movq -24448(%rbp), %r13
    movq -24456(%rbp), %rbx
    movq -24464(%rbp), %r14
    addq $24464, %rsp
    subq $1392, %r15
    popq %rbp
    retq 


