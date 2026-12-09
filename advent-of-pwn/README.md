# Advent of Pwn 2026

Notes and exploit scripts from December 2026 challenges on `dojo.pwn.college`, reconstructed from `/home/hacker` and `.bash_history`.

---

## 1. Northlight (WebSocket Game Client)

Source PoC: [`northlight_poc.mjs`](./northlight_poc.mjs)

The challenge runs a Node.js game server (`ws://127.0.0.1/ws`) tracking player coordinates `(x, y)` and world objects. Connecting over WebSocket with a fresh `boot` frame, reading initial coordinates from `init`, sending `walk` directions (`"0"` = north) `y - 97` times to reach `y = 97`, and querying object `id: 12` triggers the flag message.

```javascript
import WebSocket from "/challenge/node_modules/ws/wrapper.mjs";

const ws = new WebSocket("ws://127.0.0.1/ws");
ws.on("open", () => {
  ws.send(JSON.stringify({ c: "boot", id: "pocelf001", fresh: true, profile: { name: "Dreamer" } }));
});
ws.on("message", (data) => {
  const e = JSON.parse(data.toString());
  if (e.e === "init") {
    const steps = "0".repeat(Math.max(0, e.me.y - 97));
    ws.send(JSON.stringify({ c: "walk", x: e.me.x, y: e.me.y, dirs: steps }));
    ws.send(JSON.stringify({ c: "obj", id: 12 }));
  }
});
```

---

## 2. Real-Mode Bootloader Disassembly

Command from `.bash_history` used to inspect the 16-bit MBR boot image loaded at physical address `0x7c00`:

```bash
ndisasm -b 16 -o 0x7c00 /challenge/boot.img
```

- `-b 16`: Disassemble 16-bit x86 real-mode instructions.
- `-o 0x7c00`: Match the BIOS boot-sector load address (`0x0000:0x7c00`) so jump targets and data offsets align with memory.
