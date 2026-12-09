# pwn.college Writeups & Solutions

<p align="center">
  <img src="./assets/pwn-college-banner.png" alt="pwn.college — Intro to Cybersecurity" width="600" />
</p>

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Dojo](https://img.shields.io/badge/Platform-pwn.college-f97316.svg)](https://pwn.college/intro-to-cybersecurity)
![Belt](https://img.shields.io/badge/Target%20Belt-Orange%20Belt-f97316.svg)
[![Web Showcase](https://img.shields.io/badge/Web%20Writeups-imagitech.online-0ea5e9.svg)](https://imagitech.online/writeups/pwn-college/intro-to-cybersecurity)

> **Disclaimer:** All writeups, scripts, and payloads in this repository are for educational purposes only. Dynamic flags are redacted (`pwn.college{...}`). Solve the challenges yourself before reading walkthroughs.

---

## About

Personal archive of **pwn.college** dojo walkthroughs, exploit skeletons, and Python scripts maintained by [**DDreamer01**](https://github.com/DDreamer01) (`†hε drεαmεr`) on the path to the **Intro to Cybersecurity Orange Belt**.

- **Dojo Track:** [pwn.college/intro-to-cybersecurity](https://pwn.college/intro-to-cybersecurity)
- **Readable Web Showcase:** [imagitech.online/writeups/pwn-college/intro-to-cybersecurity](https://imagitech.online/writeups/pwn-college/intro-to-cybersecurity)
- **GitHub Profile:** [github.com/DDreamer01](https://github.com/DDreamer01)

---

## Intro to Cybersecurity (Orange Belt Track)

| # | Module | Core Topics | Status | Writeup | Web |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 1 | **Web Security** | Path Traversal, Command Injection, Auth Bypass / SQLi, XSS, CSRF 1–5 | Completed | [web-security.md](./intro-to-cybersecurity/web-security.md) | [Web](https://imagitech.online/writeups/pwn-college/intro-to-cybersecurity/web-security) |
| 2 | **Intercepting Communication** | Netcat, TCP half-close, `/24` & `/16` sweeps, Wireshark, cookie sniffing, `iptables` | In Progress | [intercepting-communication.md](./intro-to-cybersecurity/intercepting-communication.md) | [Web](https://imagitech.online/writeups/pwn-college/intro-to-cybersecurity/intercepting-communication) |
| 3 | **Cryptography** | Classical ciphers, symmetric/asymmetric crypto, padding & RSA pitfalls | Upcoming | — | — |
| 4 | **Access Control** | Permissions, DAC/MAC, SUID abuse, capabilities | Upcoming | — | — |
| 5 | **Reverse Engineering** | x86-64 assembly, disassembly, control flow recovery | Upcoming | — | — |
| 6 | **Binary Exploitation** | Memory corruption, stack overflows, return address hijacking, shellcoding | Upcoming | — | — |
| 7 | **Integrated Security** | Multi-discipline Orange Belt capstone challenges | Upcoming | — | — |

---

## Computing 101 (x86-64 Assembly)

> **Dojo:** [pwn.college/computing-101](https://pwn.college/computing-101/) · **Index:** [computing-101/README.md](./computing-101/README.md)

| Section | Concepts Covered | Writeup |
| :--- | :--- | :--- |
| **Your First Program & Debugging** | `rax`/`rdi`, `sys_exit`, `_start` entry, `int3` breakpoints | [your-first-program.md](./computing-101/your-first-program.md) |
| **Memory, I/O & Files** | Stack `[rsp+16]` (`argv[1]`), `sys_read`/`sys_write`/`sys_open`, stack strings, RIP-relative `.asciz` | [memory-io-and-files.md](./computing-101/memory-io-and-files.md) |
| **Control Flow & Loops** | `cmp`/`setz`/`movzx`, `jne`/`je` branching, string matching, `strlen` loop | [control-flow-and-loops.md](./computing-101/control-flow-and-loops.md) |

---

## Fundamentals

> **Dojo:** [pwn.college/fundamentals](https://pwn.college/fundamentals/) · **Index:** [fundamentals/README.md](./fundamentals/README.md)

| Module | Topics Covered | Writeup |
| :--- | :--- | :--- |
| **Dealing with Data** | Binary literals (`0b...`), multi-layer hex, UTF-8 emojis, UTF-16 LE BOM | [dealing-with-data.md](./fundamentals/dealing-with-data.md) |
| **Talking Web** | Raw HTTP via `nc`, `requests`, Flask `User-Agent` / redirect servers, JS exfiltration | [talking-web.md](./fundamentals/talking-web.md) |
| **Program Misuse** | Custom PKCS#11 shared library (`ssh-keygen -D ./lib.so`), SUID archive/file-read misuse | [program-misuse.md](./fundamentals/program-misuse.md) |

---

## Linux Luminarium

> **Dojo:** [pwn.college/linux-luminarium](https://pwn.college/linux-luminarium/)

| Dojo | Modules Covered | Writeup |
| :--- | :--- | :--- |
| **Linux Luminarium** | Pondering Paths, File Globbing, Practicing Piping (`>` vs `>>`, `2>`), Shell Variables, Processes, John `$6$` cracking, `PATH` Hijacking, Bash Scripting | [linux-luminarium/README.md](./linux-luminarium/README.md) |

---

## DSU Cyber Camps & Advent of Pwn

| Dojo / Event | Scope | Writeup | Web |
| :--- | :--- | :--- | :--- |
| **DSU Cyber Camps — Python Programming** | 24 challenges + 25 `.py` solutions (`printing`, `variables`, `math`, `conditionals`, `loops`) | [python-programming/README.md](./python-programming/README.md) | [Web](https://imagitech.online/writeups/pwn-college/dsu-cyber-camp/python-programming) |
| **Advent of Pwn 2026** | Northlight WebSocket PoC (`northlight_poc.mjs`) & 16-bit MBR bootloader (`ndisasm`) | [advent-of-pwn/README.md](./advent-of-pwn/README.md) | — |

---

## Repository Structure

```text
pwn.college/
├── assets/
│   └── pwn-college-banner.png
├── advent-of-pwn/
│   ├── README.md
│   └── northlight_poc.mjs
├── computing-101/
│   ├── README.md
│   ├── your-first-program.md
│   ├── memory-io-and-files.md
│   ├── control-flow-and-loops.md
│   └── asm/ (*.s — 18 x86-64 assembly files)
├── fundamentals/
│   ├── README.md
│   ├── dealing-with-data.md
│   ├── talking-web.md
│   └── program-misuse.md
├── intro-to-cybersecurity/
│   ├── README.md
│   ├── TEMPLATE.md
│   ├── web-security.md
│   └── intercepting-communication.md
├── linux-luminarium/
│   └── README.md
└── python-programming/
    ├── README.md
    └── *.py (25 challenge scripts)
```
