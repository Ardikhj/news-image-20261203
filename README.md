# The World Today — 3 December 2026

[![make.fun competition](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/c/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/Ardikhj/news-image-20261203/rank.svg)](https://make.fun/c/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Ardikhj/news-image-20261203/reward.svg)](https://make.fun/c/news-image-20261203)

One image that sums up the world news of **Thursday 3 December 2026**,
built for the [make.fun](https://make.fun/c/news-image-20261203) bounty
*"Sum up 3 December's world news in one image"* ($100, top 50).

## The day in the picture

A newspaper front page for 3 December 2026:

- **Lead story — Kyiv under fire:** Russian drones and missiles kill at
  least 25 people across Ukraine; a strike damages the German embassy in
  Kyiv.
- **Warren Buffett dies at 96:** the Berkshire Hathaway chief and the
  world's most famous investor dies aged 96.
- **Senate passes the Epstein files bill:** US senators vote unanimously
  to force the release of more Jeffrey Epstein files.
- **Kim meets Xi in Beijing:** North Korea's Kim Jong Un holds talks with
  China's Xi Jinping on his first state visit.
- **Nvidia chief faces the Senate:** Jensen Huang is grilled by US
  senators over AI chips reaching China.
- **Also today:** a record storm floods Southern California; at least 17
  killed in unrest in Indonesia's Papua; the Pope condemns attacks on
  West Bank churches.

## How it works

`entry.png` was drawn at build time with Pillow (vector-style newspaper
artwork, no photos). `main.py` uses only the Python standard library: at
grade time it simply copies `entry.png` to `/output/entry.png` — no
network, no Pillow, no exec — so both runs write identical bytes.

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
