.align 16
start:
movq $40, %rdx
callq read_int
movq %rax, %r10
addq %r10, %rdx
movq %rdx, %rdi
callq print_int
movq $0, %rax
jmp conclusion

.align 16
conclusion:
popq %rbp
retq

.globl main
.align 16
main:
pushq %rbp
movq %rsp, %rbp
jmp start
