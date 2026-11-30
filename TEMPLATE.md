---
title: Challenge Name
ctf: Example CTF 2026
category: pwn          # pwn | rev | crypto | web | forensics | misc | osint
difficulty: medium     # easy | medium | hard | insane
points: 300
date: 2026-01-31       # YYYY-MM-DD, when the CTF ran
tags: [rop, ret2libc]
summary: One-line TL;DR of the bug and how it fell.
---

# Challenge Name

**[Zero AI use]**

> **Description:** paste the challenge prompt here.
>
> **Files:** `chall`, `libc.so.6` · **Remote:** `nc chall.example.com 1337`

## TL;DR

Two or three sentences: the bug, the primitive it gives you, and how you turned it into the flag.

## Recon

```console
$ checksec ./chall
    Arch:     amd64-64-little
    RELRO:    Partial RELRO
    Stack:    No canary found
    NX:       NX enabled
    PIE:      No PIE (0x400000)
```

## The bug

What's wrong, where, and why it's exploitable. Decompiler output helps:

```c
char buf[64];
gets(buf);
```

## Exploit

```python
from pwn import *

elf = context.binary = ELF("./chall")
io = remote("chall.example.com", 1337)

io.interactive()
```

## Flag

<details>
<summary>Reveal flag</summary>

`flag{...}`

</details>
