# Memory, I/O & Files

> **Dojo:** [pwn.college/computing-101](https://pwn.college/computing-101/)  
> **Sources:** [`writingoutput.s`](./asm/writingoutput.s) · [`chainingsyscalls.s`](./asm/chainingsyscalls.s) · [`writingstrings.s`](./asm/writingstrings.s) · [`readingdata.s`](./asm/readingdata.s) · [`readingexactly.s`](./asm/readingexactly.s) · [`openingfiles.s`](./asm/openingfiles.s) · [`hardcodingthefilename.s`](./asm/hardcodingthefilename.s) · [`riprelativestrings.s`](./asm/riprelativestrings.s)

---

## Initial Stack Layout at `_start`

When Linux starts an ELF directly at `_start`, arguments sit on the stack:

| Stack Offset | Value |
| :--- | :--- |
| `[rsp]` | `argc` |
| `[rsp+8]` | `argv[0]` (program name pointer) |
| `[rsp+16]` | `argv[1]` (first CLI argument pointer) |

---

## 1. Writing Output (`writingoutput.s`, `chainingsyscalls.s`, `writingstrings.s`)

### Writing 1 Byte from `argv[1]` ([`asm/writingoutput.s`](./asm/writingoutput.s))

```asm
.intel_syntax noprefix
.global _start
_start:
    mov rdi, 1          # fd = stdout
    mov rsi, [rsp+16]   # buf = argv[1]
    mov rdx, 1          # count = 1 byte
    mov rax, 1          # sys_write
    syscall
```

### Chaining `sys_write` + `sys_exit(42)` ([`asm/chainingsyscalls.s`](./asm/chainingsyscalls.s))

Without a clean `sys_exit`, execution falls past `_start` into unmapped/invalid instructions and segfaults:

```asm
.intel_syntax noprefix
.global _start
_start:
    mov rdi, 1
    mov rsi, [rsp+16]
    mov rdx, 1
    mov rax, 1
    syscall
    mov rdi, 42
    mov rax, 60
    syscall
```

### Writing a Multi-Byte String ([`asm/writingstrings.s`](./asm/writingstrings.s))

Increases `rdx` to `64` bytes so full flag/string buffers in `argv[1]` are printed:

```asm
.intel_syntax noprefix
.global _start
_start:
    mov rdi, 1
    mov rsi, [rsp+16]
    mov rdx, 64
    mov rax, 1
    syscall
    mov rdi, 42
    mov rax, 60
    syscall
```

---

## 2. Reading from `stdin` (`readingdata.s`, `readingexactly.s`)

### Fixed-Length Echo ([`asm/readingdata.s`](./asm/readingdata.s))

Reads up to `128` bytes onto the stack (`rsp`) via `sys_read` (`rax = 0`, `rdi = 0`), then prints `128` bytes back via `sys_write`:

```asm
.intel_syntax noprefix
.global _start
_start:
    mov rdi, 0
    mov rsi, rsp
    mov rdx, 128
    mov rax, 0
    syscall
    mov rdi, 1
    mov rsi, rsp
    mov rdx, 128
    mov rax, 1
    syscall
    mov rdi, 42
    mov rax, 60
    syscall
```

### Writing Exact Bytes Read ([`asm/readingexactly.s`](./asm/readingexactly.s))

`sys_read` returns the actual number of bytes read in `rax`. Moving `rax` into `rdx` avoids printing trailing uninitialized stack bytes:

```asm
.intel_syntax noprefix
.global _start
_start:
    mov rdi, 0
    mov rsi, rsp
    mov rdx, 150
    mov rax, 0
    syscall
    mov rdx, rax        # write exact length returned by read()
    mov rdi, 1
    mov rsi, rsp
    mov rax, 1
    syscall
    mov rdi, 42
    mov rax, 60
    syscall
```

---

## 3. Opening & Reading Files (`openingfiles.s`, `hardcodingthefilename.s`, `riprelativestrings.s`)

### Opening `argv[1]` ([`asm/openingfiles.s`](./asm/openingfiles.s))

Chains `sys_open(argv[1], O_RDONLY=0)` -> `sys_read(fd, rsp, 200)` -> `sys_write(1, rsp, bytes_read)`:

```asm
.intel_syntax noprefix
.global _start
_start:
    mov rdi, [rsp+16]   # filename = argv[1]
    mov rsi, 0          # O_RDONLY
    mov rdx, 200
    mov rax, 2          # sys_open
    syscall
    mov rdi, rax        # fd returned by open()
    mov rsi, rsp
    mov rdx, 200
    mov rax, 0          # sys_read
    syscall
    mov rdi, 1
    mov rsi, rsp
    mov rdx, rax        # exact bytes read
    mov rax, 1          # sys_write
    syscall
    mov rdi, 42
    mov rax, 60
    syscall
```

### Building `"/flag\0"` on the Stack ([`asm/hardcodingthefilename.s`](./asm/hardcodingthefilename.s))

Writes each byte of `"/flag\0"` onto `[rsp]`..`[rsp+5]`, passes `rdi = rsp` to `sys_open`, then reads and prints the flag:

```asm
.intel_syntax noprefix
.global _start
_start:
    mov rdi, rsp
    mov BYTE PTR [rsp], '/'
    mov BYTE PTR [rsp+1], 'f'
    mov BYTE PTR [rsp+2], 'l'
    mov BYTE PTR [rsp+3], 'a'
    mov BYTE PTR [rsp+4], 'g'
    mov BYTE PTR [rsp+5], 0
    mov rsi, 0
    mov rax, 2
    syscall
    mov rdi, rax
    mov rsi, rsp
    mov rdx, 200
    mov rax, 0
    syscall
    mov rdi, 1
    mov rsi, rsp
    mov rdx, rax
    mov rax, 1
    syscall
    mov rdi, 42
    mov rax, 60
    syscall
```

### Position-Independent String with RIP-Relative Addressing ([`asm/riprelativestrings.s`](./asm/riprelativestrings.s))

Instead of constructing bytes at runtime, embeds `.asciz "/flag"` in the binary and resolves its address with `lea rdi, [rip + path]`:

```asm
.intel_syntax noprefix
.global _start
_start:
    lea rdi, [rip + path]
    mov rsi, 0
    mov rdx, 200
    mov rax, 2
    syscall
    mov rdi, rax
    mov rsi, rsp
    mov rdx, 200
    mov rax, 0
    syscall
    mov rdi, 1
    mov rsi, rsp
    mov rdx, rax
    mov rax, 1
    syscall
    mov rdi, 42
    mov rax, 60
    syscall
path:
    .asciz "/flag"
```
