# Best AI Shorts Formula — Lock Hook, Caption & Retention

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![rank](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/walterhayes1918-lab/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/rank.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![reward](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/walterhayes1918-lab/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/reward.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)

A compact, repeatable formula for AI Shorts — an entry for the [make.fun
bounty of the same
name](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703).
Three locks, each doing one job: the hook shows the result before the
cause, the captions colour only the proof, the cause and the twist, and the
retention map ends every Short on the question the next Short answers.
Another creator can rerun it the next day with a different story and the
same locks.

## The formula

The full text is in `main.py` (`TEXT`). In short: **Hook** — frame 1 is the
number that changed, first line under 8 words states it as a fact, and the
open loop is the gap between the number and the how. **Caption** —
word-by-word, Inter Bold 88 pt lower-third, yellow for numbers, cyan for
the agent's actions, red for the twist, everything else white, landing on
the spoken word. **Retention** — 0–2 hook, 2–8 promise, 8–20 three
timestamped moves, 20–25 the thing that went wrong, 25–28 the balance now,
28–30 tomorrow's question; re-hooks at 8, 15 and 22 seconds. It is applied
beat by beat to the example Short "I Let My AI Farm a Testnet While I
Slept", where the guardrail stopping a 04:10 mainnet bridge is the wrong
thing that proves the log is real.

## How it works

`main.py` (Python 3.13, standard library only) writes the formula to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and prints
the path. It is deterministic: every run writes the same text.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
