# 28 November 2026 — The World in One Page

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/6czjrpycfp-prog/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/6czjrpycfp-prog/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

One image summing up the world's news of Saturday 28 November 2026, for the
make.fun bounty [news-image-20261128](https://make.fun/bounty/news-image-20261128).

## The image

A newspaper front page drawn in code (`render.py`, Python + Pillow, DejaVu
fonts — no network, no AI image model, so every word is exactly as written):

- **Lead:** blast beside a school in Kunar, Afghanistan — at least seven
  killed, about 100 wounded.
- **Also:** Taiwan's local elections (opposition holds Taipei), airstrike on
  a wedding venue in Myanmar (~20 killed), tribunal rejects Argentina's bid
  to halt Falklands oil drilling (18–3), US disables a ship it says breached
  the Iran blockade, Russia says it downed 1,246 Ukrainian drones, Spain's
  snap election, Netanyahu's rotation offer to Eisenkot, and the Thanksgiving
  storm on the US East Coast — plus Victoria, Reagan National and the Canary
  Islands in the "also" strip.

Every fact was checked against news reported on 28 November 2026 (One Turn's
day summary, Dawn, NDTV, The Hindu).

## The program

`main.ts` (Node 22, standard library only) copies the image the repository
holds to `/output/entry.png`. The image is a whole PNG, 1024×1024, 153,017
bytes — inside the gate's limits (≤1 MiB, ≤1024×1024). Running it twice
writes the same bytes.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Re-render the image from source: `python3 render.py` (writes `entry.png`).
