# CTF Writeups

Writeups by **Anish Subash** (`amnesia`): pwn, rev, and crypto, written up after the scoreboard freezes.

**Read them on the site → [anishsubash.xyz/ctfs](https://www.anishsubash.xyz/ctfs/)**

This repo *is* the source. The site renders these exact Markdown files, so GitHub and the site are always the same copy.

## Writeups

<!-- writeups:start -->
### LakeCTF 2026

| Challenge | Category | Difficulty | Points | Date | |
|---|---|---|---|---|---|
| [The Lost Banana](writeups/lakectf-2026/the-lost-banana) | `rev` | — | — | 2026-11-27 | [site ↗](https://www.anishsubash.xyz/ctfs/writeup.html?w=lakectf-2026/the-lost-banana) |

### h4ckc0n 2026

| Challenge | Category | Difficulty | Points | Date | |
|---|---|---|---|---|---|
| [The Vault Protocol](writeups/h4ckc0n-2026/the-vault-protocol) | `rev` | — | — | 2026-11-14 | [site ↗](https://www.anishsubash.xyz/ctfs/writeup.html?w=h4ckc0n-2026/the-vault-protocol) |

### Spooky CTF 2026

| Challenge | Category | Difficulty | Points | Date | |
|---|---|---|---|---|---|
| [Cleithrophobia](writeups/spooky-ctf-2026/cleithrophobia) | `forensics` | — | — | 2026-11-06 | [site ↗](https://www.anishsubash.xyz/ctfs/writeup.html?w=spooky-ctf-2026/cleithrophobia) |
| [Cyberphobia](writeups/spooky-ctf-2026/cyberphobia) | `pwn` | — | — | 2026-11-06 | [site ↗](https://www.anishsubash.xyz/ctfs/writeup.html?w=spooky-ctf-2026/cyberphobia) |
| [Eisoptrophobia](writeups/spooky-ctf-2026/eisoptrophobia) | `forensics` | — | — | 2026-11-06 | [site ↗](https://www.anishsubash.xyz/ctfs/writeup.html?w=spooky-ctf-2026/eisoptrophobia) |
| [Frankenstein](writeups/spooky-ctf-2026/frankenstein) | `rev` | — | — | 2026-11-06 | [site ↗](https://www.anishsubash.xyz/ctfs/writeup.html?w=spooky-ctf-2026/frankenstein) |
| [Phasmophobia](writeups/spooky-ctf-2026/phasmophobia) | `forensics` | — | — | 2026-11-06 | [site ↗](https://www.anishsubash.xyz/ctfs/writeup.html?w=spooky-ctf-2026/phasmophobia) |
| [Trypophobia](writeups/spooky-ctf-2026/trypophobia) | `pwn` | — | — | 2026-11-06 | [site ↗](https://www.anishsubash.xyz/ctfs/writeup.html?w=spooky-ctf-2026/trypophobia) |

### SunshineCTF 2026

| Challenge | Category | Difficulty | Points | Date | |
|---|---|---|---|---|---|
| [Total Recall](writeups/sunshinectf-2026/total-recall) | `pwn` | — | — | 2026-09-26 | [site ↗](https://www.anishsubash.xyz/ctfs/writeup.html?w=sunshinectf-2026/total-recall) |
<!-- writeups:end -->

## Adding a writeup

1. Copy [`TEMPLATE.md`](TEMPLATE.md) to `writeups/<ctf>/<challenge>/README.md`. Put screenshots, binaries and solve scripts in the same folder and link them with relative paths (`./solve.py`, `./img/leak.png`).
   A single file works too: `writeups/<ctf>/<challenge>.md`.
2. Fill in the frontmatter: `title`, `ctf`, `category`, `date`, and optionally `difficulty`, `points`, `tags`, `summary`.
3. Push to `main`. A GitHub Action rebuilds [`index.json`](index.json) and the table above, and the site picks it up within about 5 minutes.
   To skip the bot commit, run `python3 scripts/build_index.py` yourself before pushing.

Use lowercase-hyphen folder names (`sunhacks-2026/baby-rop`): they become the URL on the site. Files or folders starting with `_` are ignored, and `draft: true` keeps a writeup off the index.

> This repo is public, so anything pushed here can be read even when it's marked as a draft. Keep unfinished writeups on a branch, and wait until a CTF has ended before publishing.
