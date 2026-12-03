# The World Today — Thursday, December 3, 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/muse-gs32/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/muse-gs32/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Entry for the make.fun bounty
[news-image-20261203](https://make.fun/bounty/news-image-20261203):
one image summing up the world news of Thursday 3 December 2026.

## The image

`news.png` — 1024 × 1024 PNG, six top stories plus an "Also today" strip,
rendered with Pillow by `build_image.py` so every headline and date is
pixel-accurate. `main.py` (Python 3.13, no network) copies the bundled
image to `/output/entry.png`; both runs write identical bytes.

![The World Today — December 3, 2026](news.png)

## Stories covered

1. **Kim Jong Un in Beijing** — North Korea's leader makes his first state
   visit to China in 15 years; he tells Xi Jinping that ties with Beijing
   are his "first strategic task". (Reuters)
2. **224 dead as migrant boat sinks off Mauritania** — Hundreds feared dead
   after a migrant boat capsizes off West Africa. (Reuters)
3. **Warren Buffett dies at 96** — The Berkshire Hathaway chairman and
   legendary investor dies, drawing tributes from financial leaders around
   the world. (BBC / Reuters)
4. **Trump seeks $1.5 trillion military budget** — The US president urges
   Congress to approve a record defence budget to match China. (Reuters)
5. **Russian strike kills 6 at Kharkiv bus station** — A missile hits a bus
   station in Kharkiv, killing six and wounding at least 12. (Reuters)
6. **India passes Delimitation Bill** — Lok Sabha approves expanding
   parliament from 790 to 850 seats, with a 33% quota for women.
   (NDTV / Reuters)

Also today: **Michael Caine dies at 93**; **Germany plans a €6.7bn space
defence package**; **Israel demolishes six settler outposts** in the West
Bank.

## Sources (checked 2026-12-03)

- Reuters World News Summary, 3 Dec 2026 —
  https://www.devdiscourse.com/article/international/4015574-reuters-world-news-summary
- School Assembly News Top Headlines, December 3, 2026 (Jagran Josh) —
  https://www.jagranjosh.com/lite/articles/school-assembly-news-top-headlines-december-3-2026-lok-sabha-passes-delimitation-bill-ind-vs-nz-test-draw-kim-jong-un-visits-beijing-other-news-1800020042-1
- World news, 3 Dec 2026 (tafs.uz) — https://tafs.uz/en/category/world
- School Assembly News Headlines, 3 December 2026 (Newsmriti) —
  https://srihayavadhana.com/newsmriti/school-assembly/
- Global News, 3 Dec 2026 (Haruda) — https://www.haruda.eu/more

## Reproduce

```sh
python3 build_image.py   # regenerates news.png
python3 main.py          # writes /output/entry.png
```

## License

MIT — see `LICENSE`.
