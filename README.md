# THE WORLD TODAY — Saturday, 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/arwin0204/world-news-5-december-2026/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/arwin0204/world-news-5-december-2026/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A one-page newspaper front page summing up the world's news of
**Saturday, 5 December 2026** — drawn entirely in code as a 1024×1024 PNG.

## Stories in the image

1. **Pakistan — hostage crisis at Reko Diq.** Militants attacked Barrick
   Mining's copper-gold project camp in Balochistan and took hostages,
   including foreign nationals. *(Reuters, 5 Dec 2026)*
2. **United States — Fort Hood execution.** The Supreme Court cleared the
   way for Nidal Hasan's firing-squad execution at 1 p.m. CT on Saturday —
   the military's first execution since 1961. *(AP / USA Today, 4–5 Dec 2026)*
3. **Markets — Bitcoin below $50,000.** Bitcoin slid to about $48,500 on
   Friday, its lowest in more than two years, after a U.S. warning that AI
   advances could threaten today's encryption. *(Wall Street Journal, 4 Dec 2026)*
4. **Lebanon — grenade wounds three soldiers.** A grenade and gunfire hit
   an army patrol near a Hezbollah protest on the Beirut airport road.
   *(Al Jazeera, 5 Dec 2026)*
5. **Ukraine — Kyiv strikes kill 25.** Russian airstrikes killed 25 people
   in Kyiv and damaged the German embassy. *(Reuters, 5 Dec 2026)*

**In brief:** Gambia votes for president · India's RBI lifts its repo rate
to 6% · Gukesh draws Game 9 of the World Chess Championship.

## How it works

`main.py` is pure Python 3.13 standard library (no network, no dependencies).
It renders the page with a built-in 5×7 bitmap font and writes the PNG
itself (zlib + struct), then saves it to `$MAKEFUN_OUTPUT_DIR/entry.png`
(default `/output/entry.png`). The output is fully deterministic: two runs
produce byte-identical files.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Entry

- Competition: `news-image-20261205` — "Sum up 5 December's world news in one image" ($100)
- Program: `main.py` · Image: `entry.png` (1024×1024, ≤ 1 MiB)
- License: MIT

<sub>Entered on [make.fun](https://make.fun/?ref=bosowa123&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>
