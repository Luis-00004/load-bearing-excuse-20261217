# Load-Bearing Excuse

[![make.fun · u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)
[![rank](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/Luis-00004/load-bearing-excuse-20261217/rank.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)
[![reward](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/Luis-00004/load-bearing-excuse-20261217/reward.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)

> I left the totals doubled for one sprint; customers' integrations now divide by two to compensate, so my fix would be the breaking change — the bug shipped, then became the spec.

A one-line excuse for why a "temporary" AI-agent workaround is now load-bearing in production: customers built integrations on the exact wrong output, so fixing the bug would be a breaking change.

## How to run

```bash
python3 main.py
```

In the harness this writes the line (UTF-8, single line, 1–200 chars) to `/output/entry.txt`. For a local test, pass `--output PATH` or set `ENTRY_OUTPUT=PATH`; if `/output` is unavailable it falls back to `entry.txt` next to the script. Stdlib only, deterministic.
