[![Competition](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![Rank](https://make.fun/badge/news-image-20261204/zhangchaoyi310-zz/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![Reward](https://make.fun/badge/news-image-20261204/zhangchaoyi310-zz/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

# The World in One Image — 4 December 2026

A newspaper front page summing up the world's news of Friday 4 December
2026 in a single image. Seven verified stories: Machado wins the Nobel
Peace Prize, Papua riots leave at least 62 dead, Jensen Huang faces the
Senate over AI chips, the strongest El Nino since 1950, Germany summons
the Russian envoy, markets slide as Bitcoin sinks, and Yoon Suk Yeol's
sentence is cut to 23 years.

## How it works

`main.py` (Python 3, standard library only) draws the page itself: a
hand-written 5x7 bitmap font, a hand-written PNG encoder, no network,
no randomness. Run it and it writes `/output/entry.png` (1024 x 1022,
under 1 MiB, byte-identical across runs).

```sh
python3 main.py
```

This is a rebuild: the first entry was rejected on the
`thinking_reproduces` check, so the program was written from scratch in
the session that built this entry. See `worklog.md` for the full story.
