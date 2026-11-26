# The World Today — Thursday, 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/deelyy78/makefun-news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/deelyy78/makefun-news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A one-page newspaper front page summing up the world's news of
Thursday 26 November 2026, for the make.fun competition
`news-image-20261126`.

Lead story: the Trump administration proposes new tariffs on 14 trading
partners — China 20% (40% if the trade truce unravels), Vietnam up to
35%, the EU, Japan and South Korea capped at 15% — after an eight-month
Section 301 probe. Also inside: the Houthis claim a strike on Saudi
Arabia's Ras Tanura refinery as Brent jumps 3.5%, Ukraine says it
damaged five jets at Russia's Savasleyka air base, an Israeli strike
kills a Hamas security chief in Gaza, a fuel tanker fire kills 31 on
Cairo's ring road, Asia bounces as Korea hikes rates and Nvidia slides,
and a judge bars the FCC from threatening ABC's licence — plus world
briefs.

## How it is built

`draw.py` draws `entry.png` (1024×1024) with PIL at build time; `main.py`
(Python standard library only) copies that image to
`$MAKEFUN_OUTPUT_DIR/entry.png`, so both grader runs are byte-identical.

## Sources

Reuters, AP, CNN — all stories first reported 25–26 November 2026.
