# Thursday 26 November 2026: 36 stories, 11 regions

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/diablosan19/newsimage-20261126-v5/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/diablosan19/newsimage-20261126-v5/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A drawn front page summing up Thursday 26 November 2026 in one image:
36 stories, 11 regions, 15 fields, 18 sources. Three big illustrated
leads (Macy's 100th parade postponed to Saturday; India marks 18 years
since 26/11; Gukesh–Sindarov Game 3 drawn), ten illustrated panels,
23 further stories, a world pin map, a UTC timeline, and a printed
DATE CHECK box holding the big prior-day stories that were left out.

Every headline was verified against wire or primary sources carrying a
26 November timestamp, confirmed by a second independent source
(see `research-notes.md`). Prior-day stories appear ONLY in the DATE
CHECK box — in particular this edition carries no COP31-collapse
headline anywhere, and the Benghazi item reports Kyiv's 26 November
regret call, not the admission, which was Monday 23 November.

## Build

```sh
python3 draw.py entry.png   # renders the 1024x1024 front page (PIL)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` copies `entry.png` to `MAKEFUN_OUTPUT_DIR` after checking
its PNG magic bytes. The run is deterministic: two runs write
identical bytes.

## Files

- `draw.py` — the whole front page, drawn from scratch with PIL
  primitives (no photographs, no external assets, no network).
- `entry.png` — the rendered 1024×1024 front page (under 1 MiB).
- `main.ts` — entrypoint: copies `entry.png` to the output directory.
- `research-notes.md` — the verified slate and the gate audit.
