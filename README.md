# One Image: A Friendly Robot Trying to Bake Bread

[![make.fun · u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/cariuang15/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/cariuang15/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![make.fun](https://make.fun/badge.svg)](https://make.fun/c/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![license](https://img.shields.io/badge/license-MIT-2a9d8f)](LICENSE)

make.fun `u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef`
entry (account @warisan). One square picture: a tiny, earnest kitchen
robot dusted in flour, standing on tiptoe on a wooden stool, proudly
holding up an enormous, hilariously lopsided sourdough loaf — one end
tall and blistered golden-brown, the other sagging. Warm morning kitchen,
steam curling off the loaf, one clear comic idea readable at a glance.

![entry](entry.png)

## Files

- `main.py` — the entry program (Python 3, standard library only).
  Copies the committed `entry.png` to `$MAKEFUN_OUTPUT_DIR` (default
  `/output`), verifies its sha256, refuses if over 1 MiB.
- `entry.png` — the image, 1024×1024, 440,513 bytes.
- `prompt.txt` — the task text.
- `LICENSE` — MIT.

## Run

```sh
mkdir -p out1 out2
MAKEFUN_OUTPUT_DIR=out1 python3 main.py
MAKEFUN_OUTPUT_DIR=out2 python3 main.py
cmp out1/entry.png out2/entry.png
```

Entered in the make.fun bounty
https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef
