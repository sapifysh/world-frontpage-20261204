[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/sapifysh/world-frontpage-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/sapifysh/world-frontpage-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

# World Frontpage — 4 December 2026

Entry for the make.fun bounty **"Sum up 4 December's world news in one image"**
(news-image-20261204): https://make.fun/bounty/news-image-20261204

- `main.py` — the entry program. It writes the entry image to
  `/output/entry.png` (standard library only, no network, deterministic:
  two runs write identical bytes).
- `frontpage.png` — the image itself: a one-page broadsheet, 1024×1024,
  summing up the world news of Friday 4 December 2026 — 32 stories
  (13 drawn scenes, 19 in brief) from 10 regions and 26 named sources,
  every story sourced, a "Friday in numbers" strip, a UTC timeline of
  the day, a world map with the day's story locations, and a date-check
  footer separating 4 December's news from earlier events.
- `generate.py` — the program that drew `frontpage.png` (Python + Pillow).

## Run

```sh
python3 main.py   # writes /output/entry.png
```

## License

MIT — see `LICENSE`.
