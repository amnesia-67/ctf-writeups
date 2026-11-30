---
title: The Lost Banana
ctf: LakeCTF 2026
category: rev
date: 2026-11-27
tags: [befunge-93, esolang, flag-checker, modular-inverse]
summary: A 25-character Befunge-93 flag checker that rewrites its own multiplier mid-run. Map the g/p cells, then invert both mod-95 passes.
---

# The Lost Banana

**[Zero AI use]**

**Challenge:** Rev / The Lost Banana  
**Author:** amnesia (Shellphish)

## Act 1: Overview

The challenge is basically a flagcheck file that checks a 25 character input against a stored secret % 95 which is dynamically generated requiring a 2 pass solve.

The initial source code stores its multiplier at (23, 5), and loops over this overwriting its own multiplier mid run.

Row 7 writes a new digit every round, so the key cannot be read off at the source, it needs to be reversed dynamically. Since everything is % 95, the table (alias: multiplier) is co-prime and hence, invertible using the formula below.

```python
inv = pow(multiplier[i], -1, 95)
```

So, the idea is to log the values that change using a false input (like `A * 25`). This gave me the location (23, 5) which also leaked the seed. I also needed to extract the other constants using a formula described below to reverse the flag.

---

## Act 2: Identification

I started by opening the .txt file to look at what I now know as a variant of the Brainfuck family. This challenge already had a solve so I figured the solution was not too hard. Since all numbers looked formatted and I was unaware of a brainfuck descendent accepting numbers, I thought it had something to do with RGB values. I then converted it to an image using an online tool for text → RGB conversion, and attempted rendering it via another online tool that renders RGB values, but it failed.

My next idea was to check it against the brainfuck family so I spent some time looking at: [esolangs.org/wiki/Category:Brainfuck_equivalents](https://esolangs.org/wiki/Category:Brainfuck_equivalents)

I did not get very far with that, but I found some pretty funny languages which might be inappropriate to share in this writeup.

After about 30 mins of searching, I started looking for 'How to search for brainfuck variants' which also yielded no results.

I then started describing the language in my own words to see if that would go anywhere, and yes, it did. My google search to find out what the language was is as follows:

```text
2d esoteric language that allows arrows, grid stacks, esolang instruction pointer, moves in 2 dimensions -ai
```

> Note: `-ai` is a flag for google searches that disables AI overview

That popped up a page on wikipedia talking about Befunge-93.

It was only after this that my teammate pointed out a banana in the bottom right that literally read "BEFUNGE 93" backwards. All I saw was GNU FEB 39 and I thought it would have something to do with GNU, February, and the number 39.

I then pulled the rest of the instructions. Befunge-93 has the following commands:

| Cmd | Description |
|:---:|---|
| `+` | Addition: Pop two values a and b, then push the result of a+b |
| `-` | Subtraction: Pop two values a and b, then push the result of b-a |
| `*` | Multiplication: Pop two values a and b, then push the result of a*b |
| `/` | Integer division: Pop two values a and b, then push the result of b/a, rounded down. According to the specifications, if a is zero, ask the user what result they want. |
| `%` | Modulo: Pop two values a and b, then push the remainder of the integer division of b/a. |
| `!` | Logical NOT: Pop a value. If the value is zero, push 1; otherwise, push zero. |
| `` ` `` | Greater than: Pop two values a and b, then push 1 if b>a, otherwise zero. |
| `>` | PC direction right |
| `<` | PC direction left |
| `^` | PC direction up |
| `v` | PC direction down |
| `?` | Random PC direction |
| `_` | Horizontal IF: pop a value; set direction to right if value=0, set to left otherwise |
| `\|` | Vertical IF: pop a value; set direction to down if value=0, set to up otherwise |
| `"` | Toggle stringmode (push each character's ASCII value all the way up to the next `"`) |
| `:` | Duplicate top stack value |
| `\` | Swap top stack values |
| `$` | Pop top of stack and discard |
| `.` | Pop top of stack and output as integer |
| `,` | Pop top of stack and output as ASCII character |
| `#` | Bridge: jump over next command in the current direction of the current PC |
| `g` | A "get" call (a way to retrieve data in storage). Pop two values y and x, then push the ASCII value of the character at that position in the program. If (x,y) is out of bounds, push 0 |
| `p` | A "put" call (a way to store a value for later use). Pop three values y, x and v, then change the character at the position (x,y) in the program to the character with ASCII value v |
| `&` | Get integer from user and push it |
| `~` | Get character from user and push it |
| `@` | End program |
| `0`–`9` | Push corresponding number onto the stack |

*Table 1. Source: [esolangs.org/wiki/Befunge](https://esolangs.org/wiki/Befunge)*

---

## Act 3: Decoding

```text
An equality test looks like   : b a - !
An inequality test looks like : b a - !!
```

The first formula subtracts a from b and checks using `!`. The inequality is exactly the same but the second `!` flips the bit (0 flips to 1 and 1 flips to 0), causing the opposite of an equality test.

The operand `p`:

`<val> <x> <y> p` : `"G"238*p` does as follows:

```text
push(ord('G')); push(2); push(8*3); pop(24, 2)
```

Numbers are written to the stack by either multiplying 2 numbers: `38*` will `push(3*8)`.

Or by using a `"` to switch to character mode: `"G"` will push `ord('G')` = `push(71)`.

A quick stack overview of the challenge:

```text
1        push 1              [1]
3        push 3              [1, 3]
8        push 8              [1, 3, 8]
*        multiply            [1, 24]
g        pop y=24, x=1       [value at (1,24)]
3        push 3              [i, 3]
7        push 7              [i, 3, 7]
*        multiply            [i, 21]
g        pop y=21, x=i       [value at (i,21)]
```

Luckily though, you do not need to understand and reverse the entire file to get the flag. You only need to reverse the important part.

In the program, this was the important section:

```befunge
055+"): !tcerroC" >:#,_@
055+"(: !gnorW"   >:#,_@
```

Since `@` terminates the program (Table 1), this tells us that it is the checker which tells us that the program is a flagchecker.

Going back from the check, we notice that `338*g 038*g55*-!! + #v_` sits on row 15, and since we know that `-!!` is an inequality check, we also know that (3, 24) carries what we need to be equal. Math → `338*g` → `pop(push(3) push(24))`.

So now we need to figure out what writes to that address. Looking for the exact location, we find on row 13:

```befunge
138*g45*g -!!  338*g+338*p
```

Here is the comparison. `45*` indicates that it is measuring against row 20 (which we now know is our ciphertext).

### Taking a shortcut

Logging every `g` and `p` value and grouping by row tells us which rows the program treats as data without having to read anything at all.

Row map:

| Cell | Holds | Written by |
|---|---|---|
| (0, 24) | Input length counter | Row 0 once per input char |
| (1, 24) | Loop index i | Row 7, 9, 13 |
| (2, 24) | Pass 1 accumulator (seed = 71) | Row 0, then Row 5 every round |
| (3, 24) | Running mismatch count | Row 13 every round |
| (4, 24) | Pass 2 accumulator (seed = 83) | |
| (23, 5) | Pass one multiplier, start = 7 | Row 7 each round |

### Important rows and what they do

**Row 0 (first half: important constants)**

```text
0038*p     0, 0, 24   →  (0,24) = 0     input length counter
0338*p     0, 3, 24   →  (3,24) = 0     mismatch count
"G"238*p  71, 2, 24   →  (2,24) = 71    pass 1 accumulator A
"S"438*p  83, 4, 24   →  (4,24) = 83    pass 2 accumulator B
```

**Row 0 (second half: the input loop)**

```text
~         read one character
:         duplicate it
55+       push 10
`         pop 10, pop char → 1 if char > 10
!         invert → 1 if char is newline or EOF
#v_       # skips the v, then _ branches on that flag
```

**Row 5 (transform round 1)**

```text
138*g37*g      buf[i]               fetch (1,24)=i, then fetch (i,21)
7*             × 7                  the 7 lives at cell (23,5)
138*g"%"*+     + i × 37             "%" pushes 37
238*g+         + A                  fetch (2,24)
"_"%           mod 95               "_" pushes 95
48*+           + 32                 4 8 * = 32
:238*p         A = result           dup, then store to (2,24)
:8%45*2+g      table[result mod 8]  dup, mod 8, fetch (that, 22)
```

**Row 7 (store all and loop)**

```text
27*9+5p        23, 5, p   →  (23,5) = the table byte
138*g37*p      i, 21, p   →  (i,21) = the transform result
138*g1+138*p   i = i + 1
038*g138*g`    1 if counter > i
```

**Row 11 (transform round 2)**

```text
138*g37*g      buf[i]
22*7+*         × 11                 2 2 * = 4, 7 + = 11
138*g"5"*+     + i × 53             "5" pushes 53
438*g+         + B                  fetch (4,24)
"_"%           mod 95
48*+           + 32
:438*p         B = result
```

**Row 13 (compare and accumulate)**

```text
138*g45*g      cipher[i]            fetch (i,20)
-              result - cipher[i]
!!             1 if they differ
338*g+338*p    mismatches += that
138*g1-138*p   i = i - 1
138*g01-`      1 if i > -1
```

**Row 15 (verdict)**

```text
338*g          mismatches
038*g55*-!!    1 if counter != 25   55* = 25
+              add
#v_            branch on the sum
```

---

## Act 4: The Solve

Now that we know exactly how the program works, we can write our solve script.

Stripped of the befunge, the program is basically:

```python
# pass 1, forwards, writes back into the buffer
m, A = 7, 71
for i in range(25):
    buf[i] = (buf[i]*m + i*37 + A) % 95 + 32
    A = buf[i]
    m = int("12346789"[buf[i] % 8])

# pass 2, backwards, compares as it goes
B = 83
for i in range(24, -1, -1):
    B = (buf[i]*11 + i*53 + B) % 95 + 32
    assert B == cipher[i]
```

Since we now have this, we can easily reverse it with a 10 line python script.

**Undo pass 2:**

```text
i = 24   ->  B = 83          the seed, the only round that needs it
i < 24   ->  B = cipher[i+1] already known
```

**Undo pass 1:**

This needs to go forwards, because M and A both come from the previous round's data. But since pass 2 just gave me the information, the schedule is fully determined before I begin.

**The `inc()` function:**

This one got me. Solving the formula gives a value in [0, 94], but every value the cipher actually produced was `x % 95 + 32`, so it actually is in [32, 126].

Cleaned up solve script ([`solve.py`](./solve.py)):

```python
#!/usr/bin/env python3

# Author : amnesia (Shellphish)

H, W, MOD = 25, 80, 95
A0, B0 = 71, 83
MUL1, MUL2 = 7, 11

input_buf = ""
multiplier = ""
cipher = ""
with open("golden-banana.txt", 'r') as file:
    for i in range(23):
        if i == 20:
            input_buf = file.readline().split()[0].strip()
        elif i == 21:
            multiplier = file.readline().split()[0].strip()
        file.readline().strip()
        continue

cipher = [ord(c) for c in input_buf]
n = len(cipher)
buf = [0] * n

def inc(n):
    if n > 32:
        return n
    return n+MOD

inv = 26 # 11x = 1 % 95

for i in range(n):
    prev = B0 if i == n-1 else cipher[1+i]
    buf[i] = inc(inv * (cipher[i] - 32 - i*53 - prev) % MOD)

flag, m, a = "", MUL1, A0

for i, t in enumerate(buf):
    flag += chr(inc(pow(m, -1, MOD) * ( t - 32 - i * 37- a) % MOD))
    a, m = t, int(multiplier[t % len(multiplier)])

print(f"[+] {flag}")
```

---

## Flag

<details>
<summary>Reveal flag</summary>

```text
EPFL{!>nw0dtL3m@_,n14rB<}
```

`Correct :)` is the end of it.

</details>
