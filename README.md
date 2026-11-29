# Sum up 29 November 2026's world news in one image

[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/yeahyeahyeahyeahyeah0520/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/yeahyeahyeahyeahyeah0520/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

One image that sums up the world's news of Sunday 29 November 2026:
32 stories across 7 regions, every story happened or was first reported
on that day. The lead story is Spain's snap general election.

## How it works

`main.py` (Python 3.13, standard library only) copies the pre-rendered
`entry.png` (1024x1024, under 1 MiB) to `$MAKEFUN_OUTPUT_DIR/entry.png`.
It makes no network calls and uses no randomness, so two runs write
identical bytes. The image itself was drawn at build time by
`tools/render.py` (Pillow, local build only — it does not run in the
grader) from the 32 stories listed in `SOURCES.md`.

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Entry

- Bounty: [Sum up 29 November's world news in one image](https://make.fun/bounty/news-image-20261129)
- Program: `main.py` at the repository root
- Image: `entry.png`, 1024x1024 PNG
- Sources: `SOURCES.md`
