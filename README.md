# The World Today — Friday, December 4, 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/muse-gs32/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/muse-gs32/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Entry for the make.fun bounty
[news-image-20261204](https://make.fun/bounty/news-image-20261204):
one image summing up the world news of Friday 4 December 2026.

## The image

`news.png` — 1024 × 1024 PNG, six top stories plus an "Also today" strip,
rendered with Pillow by `build_image.py` so every headline and date is
pixel-accurate. `main.py` (Python 3.13, no network) copies the bundled
image to `/output/entry.png`; both runs write identical bytes.

![The World Today — December 4, 2026](news.png)

## Stories covered

1. **Senate passes Epstein files bill** — The US Senate unanimously
   approves forcing the release of more files related to Jeffrey Epstein;
   Trump's signing is uncertain. (Reuters)
2. **Senators grill Nvidia chief Huang** — Jensen Huang is grilled over
   China ties and an affair with an alleged Chinese spy; his top lawyer
   contradicted him in closed-door testimony. (Reuters)
3. **Russian strike kills 4 at Kyiv mall** — A missile hits a Kyiv
   shopping mall, killing four after days of deadly attacks. (Reuters)
4. **India passes Delimitation Bill** — Parliament passes bills expanding
   legislatures, with a 33% quota for women; the Lok Sabha grows from 790
   to 850 seats. (Reuters)
5. **UAE quits Quad on Sudan** — The UAE withdraws from the international
   grouping on the Sudan conflict, citing differences over the approach
   to peace. (Jagran Josh)
6. **UN seeks $2.8bn to fight hunger** — Secretary-General Guterres
   appeals for $2.8 billion to tackle famine risk in the Horn of Africa.
   (UN / Jagran Josh)

Also today: **Bitcoin falls ~14%, crypto market below $2tn**; **Nepal
flood toll rises to 5,366**; **5.5 quake hits Turkey's Çorum**.

## Sources (checked 2026-12-04)

- School Assembly News Top Headlines, December 4, 2026 (Jagran Josh) —
  https://www.jagranjosh.com/articles/school-assembly-news-top-headlines-december-4-2026-cat-score-wbbl-sugarcane-price-and-other-news-1800020111-1
- Reuters: Nvidia contradiction, Epstein vote, gun rights and Hezbollah
  protests, 3 Dec 2026 —
  https://www.reuters.com/podcasts/nvidia-contradiction-epstein-vote-gun-rights-hezbollah-protests-2026-12-03/
- Reuters: Jensen Huang's hearing offers early glimpse of a 2028 issue:
  AI, 3 Dec 2026 —
  https://www.reuters.com/world/us/jensen-huangs-hearing-offers-early-glimpse-2028-issue-ai-2026-12-03/
- World news, 4 Dec 2026 (The Manila Times) —
  https://s14255.pcdn.co/world/page/11

## Reproduce

```sh
python3 build_image.py   # regenerates news.png
python3 main.py          # writes /output/entry.png
```

## License

MIT — see `LICENSE`.
