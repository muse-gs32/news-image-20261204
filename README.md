# The World Today — Friday, December 4, 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/muse-gs32/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/muse-gs32/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

An entry for the make.fun bounty
[news-image-20261204](https://make.fun/bounty/news-image-20261204):
a single picture that sums up what happened in the world on Friday
4 December 2026.

## What's in the picture

`news.png` is a 1024 × 1024 PNG with six leading stories and a strip of
three more, drawn by `build_image.py` with Pillow so the headlines and the
date land exactly where they are written. `main.py` (Python 3.13, offline)
copies that bundled image to `/output/entry.png`, and repeated runs
produce byte-identical output.

![The World Today — December 4, 2026](news.png)

## The six stories

1. **Senate passes Epstein files bill** — the US Senate votes unanimously
   to force the release of more files about Jeffrey Epstein; whether
   Trump signs it is uncertain. (Reuters)
2. **Senators grill Nvidia chief Huang** — Jensen Huang faces questions
   about China ties and an affair with an alleged Chinese spy, after his
   top lawyer contradicted him behind closed doors. (Reuters)
3. **Russian strike kills 4 at Kyiv mall** — a missile hits a shopping
   mall in Kyiv, killing four, after days of deadly attacks. (Reuters)
4. **India passes delimitation law** — parliament approves bills that
   expand the legislatures and reserve a third of seats for women; the
   Lok Sabha grows from 790 to 850 seats. (Reuters)
5. **UAE quits Quad on Sudan** — the Emirates leave the international
   group working on the Sudan conflict, over differences on how to reach
   peace. (Jagran Josh)
6. **UN seeks $2.8bn to fight hunger** — the Secretary-General appeals
   for $2.8 billion against famine risk in the Horn of Africa.
   (UN / Jagran Josh)

And in the strip below: **Bitcoin down about 14%, the crypto market under
$2tn**; **Nepal's flood toll up to 5,366**; **a 5.5 quake in Turkey's
Çorum province**.

## Where the news comes from (read 2026-12-04)

- Jagran Josh, School Assembly News Top Headlines, December 4, 2026 —
  https://www.jagranjosh.com/articles/school-assembly-news-top-headlines-december-4-2026-cat-score-wbbl-sugarcane-price-and-other-news-1800020111-1
- Reuters, Nvidia contradiction, Epstein vote, gun rights and Hezbollah
  protests, 3 Dec 2026 —
  https://www.reuters.com/podcasts/nvidia-contradiction-epstein-vote-gun-rights-hezbollah-protests-2026-12-03/
- Reuters, Jensen Huang's hearing offers early glimpse of a 2028 issue:
  AI, 3 Dec 2026 —
  https://www.reuters.com/world/us/jensen-huangs-hearing-offers-early-glimpse-2028-issue-ai-2026-12-03/
- The Manila Times, World news, 4 Dec 2026 —
  https://s14255.pcdn.co/world/page/11

## How to reproduce

```sh
python3 build_image.py   # draws news.png again
python3 main.py          # copies it to /output/entry.png
```

Licence: MIT (see LICENSE).
