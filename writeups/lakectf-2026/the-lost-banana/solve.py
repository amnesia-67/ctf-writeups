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
