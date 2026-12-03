# THE WORLD TODAY — Thursday 3 December 2026

[![news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/c/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/Ardikhj/news-image-20261203/rank.svg)](https://make.fun/c/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Ardikhj/news-image-20261203/reward.svg)](https://make.fun/c/news-image-20261203)

One image summing up the world news of Thursday 3 December 2026, drawn as
a newspaper front page. Entry for the make.fun
[news-image-20261203](https://make.fun/c/news-image-20261203) bounty.

![THE WORLD TODAY](entry.png)

## The stories in the image

1. **Kyiv under fire** — Russian drones and missiles kill at least 25 people
   across Ukraine; one strike damages the German embassy in Kyiv.
2. **Warren Buffett dies at 96** — the Berkshire Hathaway chief, one of the
   world's most famous investors, passes away.
3. **Senate passes the Epstein files bill** — the US Senate votes
   unanimously to force the release of the Epstein files.
4. **Kim meets Xi in Beijing** — North Korea's leader makes his first
   state visit to China.
5. **Nvidia chief faces the Senate** — Jensen Huang is questioned about
   AI chips reaching China.

Ticker: record storm floods hit Southern California; at least 17 are killed
in unrest in Indonesia's Papua; the Pope condemns attacks on churches in
the West Bank.

## How it works

`entry.png` (1024x1024, under 1 MiB) was rendered at build time from the
day's reporting. At grade time `main.py` only copies it to
`/output/entry.png` — Python standard library only, no Pillow, no network,
no drawing at grade time — so both runs write byte-identical output.

## Verification

Run `main.py` twice with different `MAKEFUN_OUTPUT_DIR` values: both runs
write the same bytes (identical sha256), matching `entry.png` exactly.
The PNG itself is checked before copying — magic bytes and the 1 MiB size
limit — so a corrupt or oversized image fails loudly instead of
producing a bad entry.

## Files

- `entry.png` — the front page image
- `main.py` — the entrypoint, copies `entry.png` to the output directory
- `LICENSE` — MIT
