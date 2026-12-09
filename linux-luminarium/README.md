# Linux Luminarium

> **Dojo:** [pwn.college/linux-luminarium](https://pwn.college/linux-luminarium/)

Walkthroughs and solutions reconstructed from artifacts, scripts, and logs preserved in `/home/hacker` on `dojo.pwn.college`.

---

## Modules Covered

| Module | Concepts & Techniques | Artifacts |
| :--- | :--- | :--- |
| **Pondering Paths** | Nested directory traversal, symbolic links (`ln -s`) | `~/leap/secret`, `~/not-the-flag -> /flag` |
| **File Globbing** | Single-char (`?`), multi-char (`*`), and bracket (`[...]`) expansion | `file_a`, `file_b`, `file_c`, `file_cc` |
| **Practicing Piping** | `stdout` (`>`) vs `stderr` (`2>`), truncate vs append (`>>`), `grep` | `~/myflag`, `~/instructions`, `~/data.txt`, `~/test`, `~/t` |
| **Shell Variables** | Case-sensitive identifiers & environment export | `COLLEGE`, `PWN`, `college`, `pwn`, `message` |
| **Processes and Jobs** | Command chaining (`;`) and background execution (`&`) | `~/destruction.sh` |
| **Perceiving Permissions** | Cracking `/etc/shadow` `$6$` hashes with John the Ripper, `chmod +x` | `~/.john/john.pot`, `~/win`, `~/x.sh` |
| **Pondering PATH** | Shadowing core binaries (`rm`) via `PATH="$HOME:$PATH"` | `~/rm` |
| **Silly Shenanigans** | Bash `if`/`elif`/`else` scripting, Practice Mode verification | `~/solve.sh`, `~/result` |

---

## 1. Pondering Paths & Symbolic Links

- Navigating relative/nested directories (`~/leap/secret`) and creating symbolic links pointing to `/flag`:

```bash
ln -s /flag ~/not-the-flag
ls -la ~/not-the-flag
```

---

## 2. File Globbing

Practiced shell wildcard matching using `file_a`, `file_b`, `file_c`, and `file_cc` in `/home/hacker`:

| Pattern | Matches | Why |
| :--- | :--- | :--- |
| `file_?` | `file_a`, `file_b`, `file_c` | `?` matches exactly one character (excludes `file_cc`) |
| `file_*` | `file_a`, `file_b`, `file_c`, `file_cc` | `*` matches zero or more characters |
| `file_[ab]` | `file_a`, `file_b` | `[...]` matches any single character in the set |

---

## 3. Practicing Piping & Redirection

### Splitting `stdout` and `stderr`

Redirecting standard output (`1>`) and standard error (`2>`) independently captures the flag stream separately from challenge diagnostics:

```bash
/challenge/run > ~/myflag 2> ~/instructions
```

- `~/instructions` (`stderr`) prints the validation checks (`[PASS] The file at the other end of my stdout looks okay!`).
- `~/myflag` (`stdout`) receives `[FLAG] pwn.college{...}`.

### Truncate (`>`) vs Append (`>>`)

From `.ipynb_checkpoints/the-flag-checkpoint`, redirecting with `>` truncates the target file before the second half of the flag is written—using `>>` preserves both halves:

```bash
/challenge/run >> ~/myflag
```

### Filtering Streams (`data.txt`, `test`, `t`)

- `data.txt` (`hello hackers` / `hello world`) — line filtering with `grep`.
- `test` (`KEY:VALUE` format) — field extraction with `cut -d: -f2` or `awk`.
- `t` — tee/redirected flag capture (`pwn.college{...}`).

---

## 4. Shell Variables

Files `COLLEGE`, `PWN`, `college`, `pwn`, and `message` in `/home/hacker` reflect exercises on case-sensitive variable names and writing expanded values to files/arguments (`echo "$VAR"`).

---

## 5. Processes & Background Jobs (`destruction.sh`)

```bash
#!/bin/bash

ls ; echo "I" ; echo "am" ; echo "destroyer"
./destruction.sh &
./destruction.sh
```

Demonstrates sequential chaining (`;`) and spawning background child processes (`&`).

---

## 6. Permissions & Password Cracking

### Cracking `/etc/shadow` with John the Ripper

Recorded in `~/.john/john.pot`:

```text
$6$wIi3rHZq/CH9pd2C$gitiMTCKfBaVI5hdO6VonSK0OpRYeR.nrP5J9ax81IA5kZcpDf9swqhUwvZ8EcsONt9/GhGoF9qpM8jo6bhqR.:aardvark
```

Cracking the `$6$` SHA-512 crypt hash recovers the password `aardvark` to escalate via `su`.

### Executable Scripts (`win`, `x.sh`)

```bash
# ~/win
#!/bin/bash
cat /flag
```

```bash
chmod +x ~/win
```

---

## 7. `PATH` Hijacking (`~/rm`)

When a privileged binary or script calls `rm` without an absolute path (`/bin/rm`), placing an executable `rm` script in `/home/hacker` and prepending `$HOME` to `PATH` hijacks execution:

```bash
cat << 'EOF' > ~/rm
#!/bin/bash
/bin/cat /flag
EOF

chmod +x ~/rm
PATH="$HOME:$PATH" /challenge/run
```

---

## 8. Bash Conditionals & Practice Mode (`solve.sh`, `result`)

Argument-driven branching saved in `~/solve.sh`:

```bash
#!/bin/bash

if [ "$1" == "hack" ]
then
	echo "the planet"
elif [ "$1" == "pwn" ]
then
	echo "college"
elif [ "$1" == "learn" ]
then
	echo "linux"
else
	echo "unknown"
fi
```

And testing scripts in Practice Mode produces `~/result`:

```text
pwn.college{practice}
```
