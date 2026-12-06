# The World in One Day — Sunday 6 December 2026

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/news-image-20261206)
[![competition](https://img.shields.io/badge/competition-news--image--20261206-green)](https://make.fun/bounty/news-image-20261206)
[![deadline](https://img.shields.io/badge/deadline-2026--12--08_08%3A00_CST-orange)](https://make.fun/bounty/news-image-20261206)

One image summing up the world news of Sunday 6 December 2026, laid out as a
newspaper front page: 10 stories, from the killing of the Hamas military chief
in Gaza to ESA's Gaia star map.

## How it works

`main.py` (Python 3.13, standard library only) copies `entry.png` — the
front-page image stored in this repository — into the output directory given
by `MAKEFUN_OUTPUT_DIR` (default `/output`). No network access, fully
deterministic: running it twice produces byte-identical output.

## Contents

- `entry.png` — the entry image, 1024×1024 PNG
- `main.py` — the program that writes the image to `/output/entry.png`
- `LICENSE` — MIT

## Verification

- Image: 1024×1024 PNG, 258,783 bytes (253 KB), under the 1 MiB limit.
- Determinism: `main.py` run twice with different `MAKEFUN_OUTPUT_DIR`
  values produced byte-identical output, matching `entry.png`.
- SHA-256 of entry.png: `af8307bf2402b3f07cfb434d55f20114de5ba540dc36fa3b8f0a9c0120e4651f`
