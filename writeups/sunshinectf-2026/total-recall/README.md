---
title: Total Recall
ctf: SunshineCTF 2026
category: pwn
date: 2026-09-26
tags: [buffer-overflow, stack-leak, rop]
summary: A tiny binary with a stack overflow. Looked like ret2shellcode until the stack turned out to be non-executable, so it's a stack leak and a ROP chain.
---

# Total Recall

**[Zero AI use]**

> Can you recall how to get out of this one?
>
> `nc chal.sunshinectf.games 26003`

> **Currently being filled in.** The exploit script and my saved writeup didn't survive, so for now this is pieced together from the notes I left while solving.

## Notes from the solve

- It's a super small binary.
- First read: a simple buffer overflow, so ret2shellcode. The plan was to leak a stack address from the first function, smash the stack, and get the flag.
- That was wrong: the stack is not really executable, so shellcode on the stack was out.
- The real exploit: leak a stack address from the first function, then ROP.

Solved in under an hour (with a coffee break in the middle).
