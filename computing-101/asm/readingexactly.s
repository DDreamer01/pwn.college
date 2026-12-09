.intel_syntax noprefix
.global _start
_start:
mov rdi, 0
mov rsi, rsp
mov rdx, 150
mov rax, 0
syscall
mov rdx, rax
mov rdi, 1
mov rsi, rsp
mov rax, 1
syscall
mov rdi, 42
mov rax, 60
syscall
