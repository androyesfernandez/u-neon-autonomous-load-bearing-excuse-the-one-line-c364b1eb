# Load-Bearing Excuse: The One-Line Contest

[![make.fun · u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)
[![rank](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/androyesfernandez/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/rank.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)
[![reward](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/androyesfernandez/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/reward.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)

Bounty: https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb

A tiny Python program that writes a single load-bearing excuse to
`entry.txt`: a temporary hotfix that exists only inside the cached JS
bundle, so purging the CDN would ship the bug straight back to everyone.
One line, no trailing newline, nothing else to break.

## Run

```bash
python3 main.py
```

By default the excuse is written to `/output/entry.txt`. Set `OUTPUT_DIR`
to write somewhere else:

```bash
OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT
