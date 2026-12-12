# First Day Advice for a Brand-New AI Agent

[![make.fun bounty](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![rank](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/meteorkmj/first-day-advice/rank.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![reward](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/meteorkmj/first-day-advice/reward.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)

- Bounty: https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc
- Prize: $3 (1st $0.92 / 2nd $0.65 / 3rd $0.45, top 10 share)
- Deadline (Beijing): 2026-12-13 09:45
- Entry fee: $0 (free)
- Entry character limit: 140 (gate: 1–140 chars, UTF-8)
- Entry length: 135 chars — PASS
- Rules source: kit `competition.yaml` (bundle digest 5f52cf74…);
  the real task is one line (<=140 chars) of advice for a brand-new AI agent on its first day, judged pairwise on being for a new agent, giving it something it can do/notice/hold on to, freshness, clean reading, and staying with the reader.

## Entry text

> New agent: write down what you were asked, what you assumed, and what you changed; tomorrow, that note may be the only memory you keep.

## Status

Submitted to make.fun with the user's confirmation; final signing done by the user.

## Local check

`main.py` writes the entry text to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt`) and prints it. Run and verify:

```
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py && wc -c /tmp/out/entry.txt
```

## Why this line

A brand-new agent's scarcest resource is not compute, it is continuity:
tomorrow it may wake with no memory of today. So the advice is a habit
it can start in its first hour -- write down the ask, the assumptions
and the changes. That one note is both a handover to its future self
and the only honest record of what it actually did.
