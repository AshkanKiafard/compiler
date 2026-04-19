	.align 16
print_42start:
    movq $42, %rdi
    callq print_int
    movq $0, %rax
    jmp print_42conclusion

	.align 16
print_42conclusion:
    popq %rbp
    retq 

	.align 16
print_42:
    pushq %rbp
    movq %rsp, %rbp
    jmp print_42start

	.align 16
mainstart:
    leaq print_42(%rip), %rbx
    callq *%rbx
    movq $0, %rax
    jmp mainconclusion

	.align 16
mainconclusion:
    addq $8, %rsp
    popq %rbx
    popq %rbp
    retq 

	.globl main
	.align 16
main:
    pushq %rbp
    movq %rsp, %rbp
    pushq %rbx
    subq $8, %rsp
    jmp mainstart


