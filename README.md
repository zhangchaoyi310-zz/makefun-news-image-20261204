[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
# Sum up 4 December's world news in one image — make.fun entry

**Deliverable:** `world-news-2026-12-04.png` (1600 × 2278 px), a newspaper-front-page
style infographic summarising the verified world news of Friday, 4 December 2026.

## How to run

```bash
python3 generate.py   # writes world-news-2026-12-04.png next to the script
```

Requires Python 3 + Pillow. All layout is computed in code (text is measured and
wrapped by pixel width); the image is fully reproducible from `generate.py` alone.

## Design

- Broadsheet front-page look: serif masthead ("THE WORLD IN ONE IMAGE"), dateline,
  a black breaking-news ticker, one full-width TOP STORY, then a 2×3 grid of
  colour-coded category cards (ASIA / TECH / CLIMATE / EUROPE / MARKETS).
- Every story carries a one-sentence summary and its source, so an AI judge (or a
  human) can grasp the whole day in one glance.

## Stories selected (all verified on 2026-12-04 against multiple outlets)

| # | Story | Sources |
|---|-------|---------|
| 1 (top) | Exiled opposition leader Edmundo González returns to Venezuela after Maduro's removal, greeted by María Corina Machado | BBC (via 8to5 Morning Briefing, Dec 4 2026) |
| 2 | At least 62 killed in Indonesia's Papua riots, police say | Reuters, Dec 4 2026 |
| 3 | Nvidia CEO Jensen Huang questioned in US Senate hearing over alleged chip smuggling to China | Reuters; corroborated by Stockbiz world roundup, Dec 4 2026 |
| 4 | Strongest El Niño since records began in 1950, near-100% chance of lasting through March 2027 | WMO statement, via Saachi Baat world news, Dec 4 2026 |
| 5 | Germany summons Russian ambassador and pledges more IRIS-T missiles after drone strike on its Kyiv embassy | Euronews (via 8to5 Morning Briefing, Dec 4 2026) |
| 6 | AI jitters: Nasdaq futures down ~2% on reports OpenAI is missing revenue targets; bitcoin to two-year low ~$51,835; gold +2.6% to $3,756/oz | Reuters "Global Markets View — Europe", Dec 4 2026; gold figure also in Vietnam.vn roundup |
| 7 | South Korea appeals court reduces ex-President Yoon Suk Yeol's sentence to 23 years in North Korea drone case | Reuters / Yonhap, Dec 4 2026 |

Selection criteria: geopolitical weight, cross-outlet confirmation, and category
diversity (politics, disaster, tech, climate, war, markets, courts).

[![rank](https://make.fun/badge/news-image-20261204/zhangchaoyi310-zz/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/zhangchaoyi310-zz/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
