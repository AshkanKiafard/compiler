.align 16
block_16:
movq -8(%r15), %r11
movq 8(%r11), %rax
jmp get_funcconclusion

.align 16
block_17:
movq -8(%r15), %r11
movq 16(%r11), %rax
jmp get_funcconclusion

.align 16
block_18:
movq free_ptr(%rip), %r11
addq $24, free_ptr(%rip)
movq $5, 0(%r11)
movq %r11, -16(%r15)
movq -16(%r15), %r11
movq %r12, 8(%r11)
movq -16(%r15), %r11
movq %r13, 16(%r11)
movq -16(%r15), %rax
movq %rax, -8(%r15)
cmpq $0, %r14
je block_16
jmp block_17

.align 16
block_19:
movq %r15, %rdi
movq $24, %rsi
callq collect
jmp block_18

.align 16
get_funcstart:
movq %rdi, %r14
leaq func_0(%rip), %r12
leaq func_1(%rip), %r13
movq free_ptr(%rip), %rbx
movq %rbx, %rcx
addq $24, %rcx
movq fromspace_end(%rip), %rbx
cmpq %rbx, %rcx
jl block_18
jmp block_19

.align 16
get_funcconclusion:
popq %r14
popq %r13
popq %r12
popq %rbx
subq $16, %r15
popq %rbp
retq

.align 16
get_func:
pushq %rbp
movq %rsp, %rbp
pushq %rbx
pushq %r12
pushq %r13
pushq %r14
movq $0, 0(%r15)
movq $0, 8(%r15)
addq $16, %r15
jmp get_funcstart

.align 16
func_0start:
movq %rdi, %rbx
movq %rbx, %rcx
addq %rbx, %rcx
movq %rcx, %rax
addq %rbx, %rax
jmp func_0conclusion

.align 16
func_0conclusion:
addq $8, %rsp
popq %rbx
popq %rbp
retq

.align 16
func_0:
pushq %rbp
movq %rsp, %rbp
pushq %rbx
subq $8, %rsp
jmp func_0start

.align 16
func_1start:
movq %rdi, %rbx
movq %rbx, %rcx
addq %rbx, %rcx
addq %rbx, %rcx
addq %rbx, %rcx
movq %rcx, %rax
addq %rbx, %rax
jmp func_1conclusion

.align 16
func_1conclusion:
addq $8, %rsp
popq %rbx
popq %rbp
retq

.align 16
func_1:
pushq %rbp
movq %rsp, %rbp
pushq %rbx
subq $8, %rsp
jmp func_1start

.align 16
mainstart:
leaq get_func(%rip), %rbx
movq $0, %rdi
callq *%rbx
movq %rax, %rbx
movq $5, %rdi
callq *%rbx
movq %rax, %rbx
movq %rbx, %rdi
callq print_int
leaq get_func(%rip), %rbx
movq $1, %rdi
callq *%rbx
movq %rax, %rbx
movq $9, %rdi
callq *%rbx
movq %rax, %rbx
movq %rbx, %rdi
callq print_int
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
movq $16384, %rdi
movq $16384, %rsi
callq initialize
movq rootstack_begin(%rip), %r15
jmp mainstart
