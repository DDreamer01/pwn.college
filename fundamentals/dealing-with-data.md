# Dealing with Data

> **Module:** [Dealing with Data](https://pwn.college/fundamentals/data-dealings/) · **Dojo:** [Fundamentals](https://pwn.college/fundamentals/)

Decoding binary, hexadecimal, UTF-8, and UTF-16 encodings using Python, reconstructed from `/home/hacker` and IPython history (`~/.ipython/profile_default/history.sqlite`).

---

## Overview

| Artifact | Encoding Observed | Decoded Result |
| :--- | :--- | :--- |
| IPython history | Binary literals (`0b...`) | `0b01010011` (`83` / `'S'`), `0b10000111` (`135`) |
| `~/ryfi` | Hex-encoded ASCII | `oimewpfp` |
| `~/rb` | 4-layer nested hex | `333633...` -> `363836...` -> `686e757067677272` -> `hnupggrr` |
| `~/wsjh` | UTF-8 multi-byte hex | `📥 🔋 🍇 ❓` |
| `~/iitt` | UTF-16 LE with BOM (`0xff 0xfe`) | `bjtpzmfh` |

---

## 1. Binary Literals (IPython History)

```python
0b01010011  # 83 ('S')
0b10000111  # 135
```

---

## 2. Single & Multi-Layer Hex (`~/ryfi`, `~/rb`)

### Single Layer (`~/ryfi`)

```python
bytes.fromhex("6f696d6577706670").decode()
# 'oimewpfp'
```

### Nested 4-Layer Hex (`~/rb`)

```python
data = open("rb").read().strip()
for i in range(4):
    data = bytes.fromhex(data).decode()
    print(i + 1, data)
# 1: 3336333833363635333733353337333033363337333633373337333233373332
# 2: 36383665373537303637363737323732
# 3: 686e757067677272
# 4: hnupggrr
```

---

## 3. UTF-8 & UTF-16 LE (`~/wsjh`, `~/iitt`)

### UTF-8 Multi-Byte Characters (`~/wsjh`)

```python
bytes.fromhex("f09f93a520f09f948b20f09f8d8720e29d93").decode("utf-8")
# '📥 🔋 🍇 ❓'
```

### UTF-16 Little-Endian with BOM (`~/iitt`)

Starts with `\xff\xfe` followed by 16-bit little-endian code units:

```python
raw = open("iitt", "rb").read()
# b'\xff\xfeb\x00j\x00t\x00p\x00z\x00m\x00f\x00h\x00'
raw.decode("utf-16")
# 'bjtpzmfh'
```
