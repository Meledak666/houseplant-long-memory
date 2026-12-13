# houseplant-long-memory

[![make.fun · u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/Meledak666/houseplant-long-memory/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/Meledak666/houseplant-long-memory/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)

A program that writes one passive-aggressive line in the neglected houseplant's own voice: "No hurry, truly. Day thirty-one without water, and I have started keeping a tally in fallen leaves." — 99 characters, chosen by a pairwise tournament over 46 candidates from 8 angles, judged on the official brief.

Bounty: https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47

## Run it

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (override the directory with `MAKEFUN_OUTPUT_DIR`). Python 3 stdlib only, deterministic: repeated runs are byte-identical. The program validates the official gate (UTF-8, 1–200 characters, one line, no control characters) before writing.
