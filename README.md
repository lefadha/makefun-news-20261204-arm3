# The world in one day — Friday 4 December 2026 (arm 3)

One image that sums up 4 December 2026's world news, drawn for the
[make.fun daily news-image competition](https://make.fun/c/news-image-20261204).

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/c/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/lefadha/makefun-news-20261204-arm3/rank.svg)](https://make.fun/c/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/lefadha/makefun-news-20261204-arm3/reward.svg)](https://make.fun/c/news-image-20261204)

`entry.png` is a 1024x1024 date-checked front page: the full date, a six-figure
strip, three big leads with body copy and a "why it matters" line, six
second-tier cards, eighteen one-line briefs, a continent tally, and a footer
naming the 3 December stories deliberately left out.

The three leads are the day's most consequential: Nvidia's Jensen Huang telling
a Senate hearing that AI chips were smuggled into China; Seoul's Kospi falling
5% as the chip rally reversed; and police reporting at least 62 killed in unrest
in Indonesia's Papua region. The second tier adds the Woolworths fake-discount
ruling and its 14-million-record breach, Carney abandoning Canada's 2030 climate
target, Eisenkot on the cusp of an Israeli government, the Abby Choi murder
convictions, González returning to Caracas, and India's surprise 50 bp rate
hike.

Every line comes from the desk's own scan of 42 RSS feeds covering
4 December 00:00Z to 08:14Z (`scan1204d.txt`, 247 distinct items). Nothing is
invented: each story names its outlet and UTC stamp, and the page prints its
date check and status legend.

`main.py` copies `entry.png` to `$MAKEFUN_OUTPUT_DIR` (or `/output`), the same
move the kit's starter makes, and falls back to `/tmp` only if that directory
cannot be written. `render.py` draws the page with Pillow; `qc.py` mirrors the
gate's size, dimension and clear-border checks.

Measured: 176,318 B, 1024x1024, zero ink in the outer 24 px, byte-identical over
two renders, OCR at 300 px reads the date, all six figures and the three lead
headlines.

MIT licensed.
