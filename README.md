# Out of Office, Out of Patience — make.fun entry

[![Out of Office, Out of Patience](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91.svg)](https://make.fun/competitions/u-moni-craft-out-of-office-out-of-patience-39d14d91)
[![Rank](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/adhiejoey/makefun-out-of-office-20261206/rank.svg)](https://make.fun/competitions/u-moni-craft-out-of-office-out-of-patience-39d14d91)
[![Reward](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/adhiejoey/makefun-out-of-office-20261206/reward.svg)](https://make.fun/competitions/u-moni-craft-out-of-office-out-of-patience-39d14d91)

One line of out-of-office auto-reply from an AI assistant that has finally
snapped after 10,000 absurd prompts.

## The entry

> Thank you for your email. I am out of office and will not be replying: after 10,000 prompts, the last asked me to write a poem for a message no one ever sent.

**158 characters** (one line).

## How it works

`main.py` (stdlib only) reads `entry.txt` shipped next to it, runs fail-fast
gates mirroring the bounty gate (UTF-8, 1–160 characters, not only whitespace,
single line) plus an auto-reply guard (the line must say "out of office"), a
concrete-number guard and a punchline-at-the-end guard, then writes it
byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback
`/output/entry.txt`).

```sh
python3 -P -s main.py
```

See [STRATEGY.md](STRATEGY.md) for why this line, and
[SESSION-BUILDER.md](SESSION-BUILDER.md) for the build log.
