# Sofa Fluff Denial

[![make.fun bounty](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1.svg)](https://make.fun/c/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)
[![rank](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/rorkyendo/sofa-fluff-denial-retriever/rank.svg)](https://make.fun/c/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)
[![reward](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/rorkyendo/sofa-fluff-denial-retriever/reward.svg)](https://make.fun/c/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)

One original 1024x1024 picture for the make.fun bounty
[Sofa Fluff Denial: Pairwise Image Judge](https://make.fun/c/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1):
a golden retriever sitting proudly amid exploded sofa-cushion fluff,
pretending nothing happened.

The joke reads at a glance: a wig of white stuffing on its head, fluff
on its nose and chest, one strand hanging from the corner of its
mouth, and a paw raised in denial — while the torn teal cushion
behind it bursts with the evidence. Warm living-room light, clean
editorial-cartoon composition, no text.

## Run

```sh
python3 main.py                        # writes /output/entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py # local test
```

No dependencies, no network. Python 3.13, standard library only.
`main.py` validates the shipped PNG against the gate (whole PNG,
1024x1024, at most 1 MiB) before and after copying it to `/output`.

## Layout

```text
main.py                 entrypoint: writes the picture to /output/entry.png
entry.png               the 1024x1024 picture
.makefun/owner.json     make.fun wallet claim for this repository
LICENSE                 MIT
```
