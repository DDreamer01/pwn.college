# Computing 101 (x86-64 Assembly)

> **Dojo:** [pwn.college/computing-101](https://pwn.college/computing-101/)

Walkthroughs and annotated x86-64 assembly solutions reconstructed from `/home/hacker` on `dojo.pwn.college`. All 18 source files live under [`./asm/`](./asm/).

---

## Sections

| Section | Concepts Covered | Writeup |
| :--- | :--- | :--- |
| **Your First Program & Debugging** | `rax`/`rdi`, `sys_exit`, ELF entry (`_start`), `int3` breakpoints | [your-first-program.md](./your-first-program.md) |
| **Memory, I/O & Files** | Stack `argv[1]` (`[rsp+16]`), `sys_write`, `sys_read`, `sys_open`, stack strings, RIP-relative addressing | [memory-io-and-files.md](./memory-io-and-files.md) |
| **Control Flow & Loops** | Comparisons (`cmp`, `setz`, `movzx`), conditional jumps (`jne`, `je`), multi-byte string match, `strlen` loop | [control-flow-and-loops.md](./control-flow-and-loops.md) |

---

## x86-64 Linux Syscall Reference

| Syscall | `rax` | `rdi` | `rsi` | `rdx` | Return (`rax`) |
| :--- | :---: | :--- | :--- | :--- | :--- |
| `sys_read` | `0` | `fd` (`0` = stdin) | `buf` | `count` | Bytes read |
| `sys_write` | `1` | `fd` (`1` = stdout) | `buf` | `count` | Bytes written |
| `sys_open` | `2` | `filename` ptr | `flags` (`0` = `O_RDONLY`) | `mode` | New `fd` |
| `sys_exit` | `60` | `status` | — | — | Does not return |

### Build & Run Locally

```bash
as file.s -o file.o
ld file.o -o file
./file
echo $?   # inspect exit code
```
