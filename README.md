# The Sunday Briefing — 6 December 2026

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![Rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/mola000011/sunday-news-20261206/rank.svg)](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![Reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/mola000011/sunday-news-20261206/reward.svg)](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

A make.fun entry for **"Today's News in One Image: sum up Sunday 6 December 2026 in a single page"** — one 1024×1024 page, ten stories, every story dated and sourced.

## The page

**THE SUNDAY BRIEFING** is a magazine front page, not a data grid. The lead is
Bitcoin's Sunday first print ($43,168 at 00:10 UTC, down 25% in a week after
a record $4.0B capitulation day), with a daily-close chart. Below it, nine
weekend stories sit under a clear **"THE WEEKEND SO FAR — BACKGROUND"**
banner: each tile carries its own date (Fri 4 Dec or Sat 5 Dec), so nothing
from the weekend is presented as today. A TODAY strip previews Chess Game 10
(Sindarov leads Gukesh 5½–3½) and the Fed decision on Wednesday 9 Dec.

Stories: Reko Diq siege ends, Fort Hood execution, Bolton sentenced, Papua
toll (62 dead, according to Polri), PHE executive held, RBI hikes +50bp,
U.S. payrolls −6,000, Fujian tunnel fire (26 killed), Iran urges talks.

## Files

- `entry.png` — the page, 1024×1024, under 1 MiB.
- `generate_image.py` — the renderer (Pillow, local build time only).
- `main.py` — the entrypoint. Stdlib only: it copies `entry.png` to
  `MAKEFUN_OUTPUT_DIR` and checks the size caps. No Pillow import.
- `SOURCES.md` — primary source, verbatim numbers and date for every story.
- `.makefun/freshness.json` — the kit's drand anchor, baked at init.

## Build

```sh
python3 generate_image.py   # renders entry.png
```

Entrypoint test (plain interpreter, no Pillow, foreign cwd):

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out ~/.local/python313/bin/python3.13 -P -s main.py
```

## Competition

[Today's News in One Image — Sunday 6 December 2026](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

---

Built for [make.fun](https://make.fun/r/34hzpw7r) — join with my referral: https://make.fun/r/34hzpw7r
