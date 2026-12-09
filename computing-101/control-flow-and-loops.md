# Control Flow & Loops

> **Dojo:** [pwn.college/computing-101](https://pwn.college/computing-101/)  
> **Sources:** [`comparingvalues.s`](./asm/comparingvalues.s) · [`comparingcharacters.s`](./asm/comparingcharacters.s) · [`conditioncontrolflow.s`](./asm/conditioncontrolflow.s) · [`comparingstrings.s`](./asm/comparingstrings.s) · [`writingloops.s`](./asm/writingloops.s)

---

## 1. Flag-Based Comparison (`comparingvalues.s`)

Compares the 64-bit value at `[rsp]` against `42`, writes `1` or `0` into `dil` (`setz`), and zero-extends `dil` into `rdi` (`movzx`) so stale upper bits don't corrupt the exit code:

```asm
.intel_syntax noprefix
.global _start
_start:
    cmp QWORD PTR [rsp], 42
    setz dil
    movzx rdi, dil
    mov rax, 60
    syscall
```

Source: [`asm/comparingvalues.s`](./asm/comparingvalues.s)

---

## 2. Comparing a Character Byte (`comparingcharacters.s`)

Dereferences `argv[1]` (`mov rax, [rsp+16]`) and compares the first byte (`BYTE PTR [rax]`) to `'p'`:

```asm
.intel_syntax noprefix
.global _start
_start:
    mov rax, [rsp+16]
    cmp BYTE PTR [rax], 'p'
    setz dil
    mov rax, 60
    syscall
```

Source: [`asm/comparingcharacters.s`](./asm/comparingcharacters.s)

---

## 3. Conditional Branching (`conditioncontrolflow.s`)

Uses `jne fail` to split execution into explicit `success` (`exit(0)`) and `fail` (`exit(1)`) paths:

```asm
.intel_syntax noprefix
.global _start
_start:
    mov rax, [rsp+16]
    cmp BYTE PTR [rax], 'p'
    jne fail
success:
    mov rdi, 0
    mov rax, 60
    syscall
fail:
    mov rdi, 1
    mov rax, 60
    syscall
```

Source: [`asm/conditioncontrolflow.s`](./asm/conditioncontrolflow.s)

---

## 4. Comparing Multi-Byte Strings (`comparingstrings.s`)

Checks `argv[1]` byte-by-byte against `"pwn"`, jumping to `fail` on the first mismatch:

```asm
.intel_syntax noprefix
.global _start
_start:
    mov rax, [rsp+16]
    cmp BYTE PTR [rax], 'p'
    jne fail
    cmp BYTE PTR [rax+1], 'w'
    jne fail
    cmp BYTE PTR [rax+2], 'n'
    jne fail
success:
    mov rdi, 0
    mov rax, 60
    syscall
fail:
    mov rdi, 1
    mov rax, 60
    syscall
```

Source: [`asm/comparingstrings.s`](./asm/comparingstrings.s)

---

## 5. Writing a `strlen` Loop (`writingloops.s`)

Walks `argv[1]` starting at `[rsp+16]` until the null terminator (`0`), incrementing counter `rdi` and pointer `rsi` on every character, then returning the string length in the exit status:

```asm
.intel_syntax noprefix
.global _start
_start:
    mov rsi, [rsp+16]
    xor rdi, rdi        # length = 0
loop:
    cmp BYTE PTR [rsi], 0
    je exit
    inc rdi
    inc rsi
    jmp loop
exit:
    mov rax, 60
    syscall
```

Source: [`asm/writingloops.s`](./asm/writingloops.s)
