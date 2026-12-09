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
| 1 | **Web Security** | Content Injection, XSS (Stored, Reflected, DOM), CSRF 1–5 | Completed | [web-security.md](./intro-to-cybersecurity/web-security.md) | [Web](https://imagitech.online/writeups/pwn-college/intro-to-cybersecurity/web-security) |
| 2 | **Intercepting Communication** | Netcat, TCP half-close, `/24` & `/16` scanning, Wireshark, cookie sniffing | In Progress | [intercepting-communication.md](./intro-to-cybersecurity/intercepting-communication.md) | [Web](https://imagitech.online/writeups/pwn-college/intro-to-cybersecurity/intercepting-communication) |
| 3 | **Cryptography** | Classical ciphers, symmetric/asymmetric crypto, padding & RSA pitfalls | Upcoming | — | — |
| 4 | **Access Control** | Permissions, DAC/MAC, SUID abuse, capabilities | Upcoming | — | — |
| 5 | **Reverse Engineering** | x86-64 assembly, disassembly, control flow recovery | Upcoming | — | — |
| 6 | **Binary Exploitation** | Memory corruption, stack overflows, return address hijacking, shellcoding | Upcoming | — | — |
| 7 | **Integrated Security** | Multi-discipline Orange Belt capstone challenges | Upcoming | — | — |

---

## DSU Cyber Camps

| Module | Challenges | Status | Writeup | Web |
| :--- | :--- | :--- | :--- | :--- |
| **Python Programming** | 24 challenges + companion `.py` solutions (`printing`, `variables`, `math`, `conditionals`, `loops`) | Completed | [python-programming/README.md](./python-programming/README.md) | [Web](https://imagitech.online/writeups/pwn-college/dsu-cyber-camp/python-programming) |

---

## Repository Structure

```text
pwn.college/
├── assets/
│   └── pwn-college-banner.png
├── intro-to-cybersecurity/
│   ├── README.md
│   ├── TEMPLATE.md
│   ├── web-security.md
│   └── intercepting-communication.md
└── python-programming/
    ├── README.md
    └── *.py (25 challenge scripts)
```
