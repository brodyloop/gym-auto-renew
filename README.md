# Gym Auto-Renew

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-ronigrv-the-funniest-gym-excuse-59c7324c)

Entry 2 for the make.fun bounty [The Funniest Gym Excuse](https://make.fun/bounty/u-ronigrv-the-funniest-gym-excuse-59c7324c): a single line, the funniest excuse for skipping the gym today.

> My gym membership auto-renews every month — the most consistent workout I have.

## How it runs

`main.py` writes the line above to `/output/entry.txt` (UTF-8, one line, no trailing newline), then self-checks it against the bounty gate (1–200 characters, single line, byte-exact).

```sh
python3 main.py
```
