	.align 16
block_177:
    movq %rbx, %rdi
    callq print_int
    movq $0, %rax
    jmp mainconclusion

	.align 16
block_179:
    addq %rdx, %rbx
    subq $1, %rdx
    jmp while_178

	.align 16
while_178:
    cmpq $0, %rcx
    je block_177
    jmp block_179

	.align 16
mainstart:
    movq $0, %rbx
    movq $5, %rdx
    cmpq $0, %rdx
    setg %al
    movzbq %al, %rcx
    jmp while_178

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


