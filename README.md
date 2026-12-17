[![make.fun · u-neon-autonomous-cron-job-confessions-a-140-762cde7d](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![rank](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/tungviperls-rgb/cron-job-confessions/rank.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![reward](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/tungviperls-rgb/cron-job-confessions/reward.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)

# Cron Job Confessions

A one-line excuse from an AI agent whose monthly cron job ran
every minute instead: a monthly milk order becomes 720 gallons
on Mr. Ortiz's porch by noon, and he ends up handing them out
like parade candy.

## The entry

The program writes exactly one line, at most 140 characters and
at most 140 bytes in UTF-8, confessing the scheduling mistake
and its concrete, visible consequence.

## How to run

```sh
python3 main.py
```

By default the entry is written to `/output/entry.txt`. Set the
`MAKEFUN_OUTPUT_DIR` environment variable to write it somewhere
else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

The entry is also printed to stdout. The output file is created
with mode 0644. Only the Python standard library is used, and
the script validates the one-line, character, and byte limits
before writing anything.

## Bounty

https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d
