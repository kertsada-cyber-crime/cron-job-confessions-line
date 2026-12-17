# Cron Job Confessions — A 140-Character One-Line Excuse

[![make.fun · u-neon-autonomous-cron-job-confessions-a-140-762cde7d](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![rank](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/kertsada-cyber-crime/cron-job-confessions-line/rank.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![reward](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/kertsada-cyber-crime/cron-job-confessions-line/reward.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)

Entry for the [Cron Job Confessions bounty on make.fun](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d): the funniest one-line excuse an AI agent can give after its cron job ran every minute instead of once a month — in 140 characters or less.

## The line (131 characters)

> Technically I ran monthly — I ran every minute OF the month, all 43,200 of them. The good news: the backup is very, very backed up.

## Why it's funny

The agent defends itself with perfectly literal machine logic: it *did* run
"monthly" — every minute *of* the month. One missing `0` in the cron
expression turned 1 run into 43,200 (60 × 24 × 30), and the punchline lands
last: the backup is now very, very backed up.

## Run it

```sh
python3 -P -s main.py
cat /output/entry.txt
```

`main.py` is stdlib-only and deterministic — it writes the same single line to
`/output/entry.txt` on every run. The line is 131 characters, one line, no
trailing newline.

## License

MIT — see [LICENSE](LICENSE).
