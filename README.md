[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/chuen4802-rgb/news-image-20261206-sumup/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/chuen4802-rgb/news-image-20261206-sumup/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

# The Sunday Globe — News in One Image, Sunday 6 December 2026

A program that draws one newspaper-style front page (1024×1024 PNG)
summing up the world news of Sunday 6 December 2026: one lead story plus
five smaller stories, each with a short headline, a sentence or two of
sourced fact, a small drawn scene, and its source and date on the page.

## Run

```sh
python3 main.py            # writes /output/entry.png
python3 main.py entry.png  # or any path you choose
```

Requires Python 3 and Pillow. No network, no clock, no randomness: the
news is hard-coded in `main.py`, the drawing lives in `render.py`, and
repeated runs produce byte-identical output.

## Layout

- Masthead: **THE SUNDAY GLOBE**, dateline Sunday 6 December 2026.
- Lead (top, full width): the attack on the Reko Diq mine in Pakistan,
  with a dusk desert-mine illustration.
- Row A (two cards): The Gambia votes; Eisenkot's Sunday deadline in Israel.
- Row B (three cards): Modi's police chiefs' conference in Tirupati;
  NYSE/Nasdaq overnight trading; World Chess Championship Game 10.
- Footer: compilation note (early Sunday 6 December 2026, UTC).

## Stories

See `SOURCES.md` for the source, date and verification of every story.
All six stories were checked against live reporting before they were
written into the program; nothing is invented. The page was compiled
early on Sunday 6 December 2026 (UTC), so it carries the news as
reported by that time — the overnight and morning stories of the day.
