# 27 November 2026 in One Image

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/c/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/tpl11295/makefun-news-image-2711-01/rank.svg)](https://make.fun/c/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/tpl11295/makefun-news-image-2711-01/reward.svg)](https://make.fun/c/news-image-20261127)

A flat infographic triptych that sums up Friday 27 November 2026 in a single
1024×1024 image, drawn entirely with PIL — every letter is real text, so
nothing is garbled at small sizes.

## The three stories

1. **Strait of Hormuz · Oil — "Tankers Hit by Mines."** Two tankers struck
   mines and caught fire; Brent crude jumped to $96.57 a barrel, up 8% in
   three days.
2. **Kuwait · Gulf — "Drone Strike Kills Two."** Two Italian technicians dead
   at an air-defence site; Italy blames Iranian drones, Iran denies it.
3. **Brussels · Europe — "EU Delays €45bn Ukraine Loan."** The summit ended
   early with no decision; the loan is pushed to December.

The navy banner names the day — **Friday 27 November 2026** — and the footer
adds two more threads: U.S. tariff proposals on 14 partners, Trump asking
Putin to pull back, and North Korea pausing military aid to Russia.

## The picture

`entry.png` is a JPEG (quality 92) kept under the name `entry.png`, as the
bounty allows. It is 1024×1024 and well under the 1 MiB limit.

## Running

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` uses only the Python standard library: it copies the bundled
`entry.png` to the output directory and verifies the copy's sha256 matches
the source.
