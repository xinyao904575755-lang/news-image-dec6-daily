[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/xinyao904575755-lang/news-image-dec6-daily/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/xinyao904575755-lang/news-image-dec6-daily/reward.svg)](https://make.fun/bounty/news-image-20261206)

# The World in One Day — Sunday, 6 December 2026

An entry for the make.fun bounty
[news-image-20261206](https://make.fun/bounty/news-image-20261206):
"Sum up 6 December's world news in one image."

The image is a newspaper-style front page, **1024 × 1024 px**, summing up
six of the day's biggest world stories, all first reported on
Sunday, 6 December 2026:

1. **Army executes Fort Hood gunman by firing squad** — Nidal Hasan, who
   killed 13 people in the 2009 rampage, was put to death at Fort Hood,
   Texas, the first U.S. soldier executed in 65 years.
2. **F-16 down over Strait of Hormuz as tankers burn** — a U.S. fighter jet
   went down over the strait and its pilot was rescued, as explosions and
   fires were reported aboard five oil tankers.
3. **Saudi coalition downs missile bound for Riyadh** — the Saudi-led
   coalition intercepted a missile aimed at the capital as Houthi forces
   threatened new strikes, and launched a response.
4. **Gunmen storm copper-gold mine; eight killed** — militants attacked
   Barrick's Reko Diq mine in Pakistan, killing eight, including an
   Australian and two South Africans, and taking hostages.
5. **26 killed in expressway tunnel fire** — a blaze in an expressway
   tunnel in eastern China killed 26 people, the world's deadliest road
   tunnel fire.
6. **Trump defends foreign policy at Reagan Library** — the president used
   a Reagan Library speech to defend his foreign policy amid electoral
   setbacks at home.

## How it works

`main.py` (Python 3.13, standard library only) copies the pre-rendered
`entry.png` in this repository to the output directory
(`MAKEFUN_OUTPUT_DIR`, `OUTPUT_DIR`, `OUTPUT_PATH`, or `/output`),
as `entry.png`, with mode `0644`. It needs no network and no fonts.

The front page itself was rendered locally at build time with Pillow
(`render.py` is a build-time helper and is not part of the entry).
