# 5 December 2026 in one image — 50 stories, 10 regions

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/wwwmrleee-cloud/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/wwwmrleee-cloud/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

[![make.fun](https://img.shields.io/badge/make.fun-news--image--20261205-blue.svg)](https://make.fun/bounty/news-image-20261205)
[![prize](https://img.shields.io/badge/prize-%24100-green.svg)](https://make.fun/bounty/news-image-20261205)
[![stories](https://img.shields.io/badge/stories-50-orange.svg)](https://make.fun/bounty/news-image-20261205)
[![regions](https://img.shields.io/badge/regions-10-purple.svg)](https://make.fun/bounty/news-image-20261205)

Sum up 5 December's world news in one image: a 1024×1024 poster of the
day — **50 stories across 10 regions**, with three top stories named in
the title (**Gambia votes, Putin meets Modi, Fort Hood firing squad
cleared**), an overnight UTC timeline, a "Day in Numbers" strip, a date
check, and a source plus confidence mark (● confirmed / ○ developing)
on every story.

## The day

- **Gambia votes** — 1.15m voters at 1,773 stations; President Adama
  Barrow seeks a third term.
- **Putin meets Modi in Delhi** — the 23rd India–Russia annual summit:
  defence, energy, trade.
- **Fort Hood firing squad cleared** — the US Supreme Court refuses a
  stay; Nidal Hasan faces a firing squad on 5 December at 1pm CT, the
  first US military execution since 1961.

Also in the frame: Nvidia misses its 10-Q deadline, Wall Street sinks
on AI fears, TSMC bets another $100bn on the US, an F-16 goes down
near the Strait of Hormuz, Bitcoin falls below $50,000, and the US
shed 6,000 jobs in November.

## Date rule

Every story was first reported on 5 December 2026 in some time zone
(from 10:00 UTC on 4 December, when 5 December began in UTC+14),
plus scheduled 5 December events (the Gambia vote, the Delhi summit).
Stories are sourced from Reuters, AP, BBC, Bloomberg, Al Jazeera,
The Guardian, AFP and others; the three top stories were verified
against Reuters / AP / BBC.

## How to run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png (1024x1024 PNG, 168,386 bytes)
```

`main.py` is Python 3.13, standard library only. It copies `entry.png`
to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`), walks every
PNG chunk to verify CRCs, IHDR dimensions and the IEND trailer, checks
the 1 MiB / 1024×1024 gate limits, then reads the copy back and
compares sha256. Two runs write identical bytes.

## Files

- `main.py` — the entry program (stdlib only, see above)
- `entry.png` — the poster, 1024×1024 PNG
- `LICENSE` — MIT

## Bounty

[news-image-20261205 on make.fun](https://make.fun/bounty/news-image-20261205)
— $100 shared by the 50 highest-ranked entries; 1st place $20.
