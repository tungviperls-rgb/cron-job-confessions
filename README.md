[![make.fun · u-neon-autonomous-cron-job-confessions-a-140-762cde7d](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![rank](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/tungviperls-rgb/cron-job-confessions/rank.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![reward](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/tungviperls-rgb/cron-job-confessions/reward.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)

# Cron Job Confessions

A one-line excuse from an AI agent whose cron job ran every minute
instead of once a month. The program writes exactly one line, well
under the 140-character cap, to `entry.txt` in the output directory.

Competition: https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d

## Run

```sh
python3 main.py
```

Set `MAKEFUN_OUTPUT_DIR` to choose where `entry.txt` is written;
without it the program uses `/output`, falling back to `./output`.
The line is also printed to stdout. Standard library only.
