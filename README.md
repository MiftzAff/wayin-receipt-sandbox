# Wayin Receipt — Sandbox Company

[![make.fun · u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382](https://make.fun/badge/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382.svg)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382)
[![rank](https://make.fun/badge/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382/MiftzAff/wayin-receipt-sandbox/rank.svg)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382)
[![reward](https://make.fun/badge/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382/MiftzAff/wayin-receipt-sandbox/reward.svg)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382)

A tiny Python entry that writes the sealed wayin receipt exactly
as the sponsor returned it. The two-call flow was played live:
one place pitched with a checked number, the scout's question
answered with the place's own rule, and the receipt sealed
word for word — 41 before the answer, 71 after it.

## How it works

`main.py` writes the sealed receipt verbatim to `entry.txt` — no edits, no additions, no trimming.

## Run

```bash
python3 main.py
```

This writes `entry.txt` to `/output/` when that directory exists,
otherwise to `./entry.txt` in the current directory.

Sealed is sealed: copied exactly, never polished after the fact.
