# The Thursday Front Page — 3 December 2026

[![Competition](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![Rank](https://make.fun/badge/news-image-20261203/muhammadaldy198/news-dec03-authored-2305/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![Reward](https://make.fun/badge/news-image-20261203/muhammadaldy198/news-dec03-authored-2305/reward.svg)](https://make.fun/bounty/news-image-20261203)

A single 1024×1024 newspaper front page for **Thursday 3 December 2026**,
carrying **36 stories**: 3 large leads, 10 smaller drawn scenes
(13 scenes in total), and a 23-story one-line briefing panel.
Every story on the page is dated that one day; anything not dated
Thu 3 Dec 2026 is excluded.

## Leads

1. Russian drone hits Kyiv's Obolon shopping mall — 4 killed, 30+ hurt,
   third straight day of daytime strikes.
2. November at +2.05°C above pre-industrial levels — the first month past
   2°C (Copernicus, preliminary).
3. India's upper house backs expanding parliament from 550 to 850 seats,
   voting 177–65.

## How it is made

`draw.py` draws the entire page with vector shapes in Pillow — masthead,
numbers strip, all 13 scenes, headlines, and the briefing panel.
There are **no downloaded assets**: no photographs, no map data,
no data files, and no downloaded fonts (system DejaVu only).

```bash
python3 draw.py   # renders entry.png (1024×1024)
python3 main.py   # copies entry.png to /output/entry.png
```

`main.py` uses only the Python standard library.

## License

MIT — see [LICENSE](LICENSE).
