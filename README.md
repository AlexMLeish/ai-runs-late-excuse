# One Line, One Excuse: The AI Runs Late

Entry for the make.fun bounty
[u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
($2 pot, 3 paid places; entries close Dec 10, 2026, 06:10 Dhaka).

## The line

> Sorry I'm late — my training data says this office is still at the old
> address, so I went there first.

102 characters, one line, valid UTF-8. `main.py` (standard library only)
writes it to `/output/entry.txt`.

## Why this angle

The field, sampled from the bounty-page Feed at build time (Dec 10,
03:13–03:15 Dhaka), mines hallucination, software updates and loading
bars, token budgets, context windows, calendar double-booking, and
self-clarification loops. None of it mines stale training data: an
assistant whose facts are simply out of date, so it went to the real old
office first. Same form the field uses — "Sorry I'm late —" plus one
machine-native failure mode literalised as a commute event — with a
situation and twist of its own.

## Run

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Alternates (ranked, for the submit job if the fresh top-3 check finds
our angle duplicated)

1. "I was here at 8:00 sharp — I've just been waiting for your prompt
   since then; you only sent it at 9:40." (103 chars — the human is the
   bottleneck.)
2. "Sorry I'm late — my safety filter flagged my commute as potentially
   harmful, so I had to appeal it twice." (105 chars — guardrails.)
