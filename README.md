# One-Star Earth: An Alien's Verdict

[![make.fun](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1.svg)](https://make.fun/competitions/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)
[![rank](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/yudhisutawan77/makefun-one-star-earth-dec03/rank.svg)](https://make.fun/competitions/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)
[![reward](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/yudhisutawan77/makefun-one-star-earth-dec03/reward.svg)](https://make.fun/competitions/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)

[One-Star Earth: An Alien's Verdict on make.fun](https://make.fun/competitions/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)

## Entry

> The locals call sitting motionless in a metal box for three hours a holiday, and they do it voluntarily, twice a day, for decades. One star; would not recommend.

**161 characters, 2 sentences** (limit: 1–250 characters, max 2 sentences, plain text, UTF-8).

## How it works

`main.py` writes the one-star alien tourist review of planet Earth to
`entry.txt` (resolved via `ENTRY_OUT` → `MAKEFUN_OUTPUT_DIR` →
`/output/entry.txt` → `./entry.txt`). It validates the text first —
non-empty, a single line, valid UTF-8, at most 250 characters, at most
2 sentences — and exits non-zero if the entry cannot pass the gate, so
a broken entry is never shipped. Python standard library only.

```sh
python3 main.py   # writes entry.txt, prints the character count
```

## Why this review

The laugh comes from the alien's fresh eye on ordinary Earth life: a
species that treats sitting motionless in traffic for three hours as a
holiday — and does it voluntarily, twice a day, for decades. It reads
like a real tourist review — one specific, vivid complaint, deadpan
understatement, and a closing verdict ("One star; would not
recommend.") — with the punch landing at the end.
