# Your First Program & Debugging

> **Dojo:** [pwn.college/computing-101](https://pwn.college/computing-101/)  
> **Sources:** [`rax-challenge.s`](./asm/rax-challenge.s) · [`syscall.s`](./asm/syscall.s) · [`rdi.s`](./asm/rdi.s) · [`program.s`](./asm/program.s) · [`m1ir.s`](./asm/m1ir.s)

---

## 1. Setting the Syscall Number (`rax-challenge.s`)

On Linux x86-64, `rax` selects which system call the kernel executes (`60` = `sys_exit`):

```asm
mov rax, 60
```

Source: [`asm/rax-challenge.s`](./asm/rax-challenge.s)

---

## 2. Invoking `syscall` (`syscall.s`)

Loading `rax` alone only prepares the register; `syscall` transfers control into the kernel:

```asm
mov rax, 60
syscall
```

Source: [`asm/syscall.s`](./asm/syscall.s)

---

## 3. Returning an Exit Code (`rdi.s`)

The first syscall argument goes in `rdi`. Passing `42` sets the process exit status (`echo $?` -> `42`):

```asm
mov rdi, 42
mov rax, 60
syscall
```

Source: [`asm/rdi.s`](./asm/rdi.s)

---

## 4. Full Standalone Assembly Program (`program.s`)

To assemble and link a full binary, specify Intel syntax without `%` register prefixes and export `_start` as the ELF entry point:

```asm
.intel_syntax noprefix
.global _start
_start:
    mov rdi, 42
    mov rax, 60
    syscall
```

Source: [`asm/program.s`](./asm/program.s) *(note: the preserved file omits the `_start:` label before `mov rdi, 42`)*

---

## 5. Software Breakpoint Debugging (`m1ir.s`)

Using `int3` (`0xCC`) raises `SIGTRAP` so GDB / introspection harnesses pause at the exact instruction while inspecting `rdi = 1337`:

```asm
.intel_syntax noprefix
.global _start
_start:
    mov rdi, 1337
    int3
```

Source: [`asm/m1ir.s`](./asm/m1ir.s)
