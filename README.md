# The World in One Page — Sunday 29 November 2026

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/Nopnop15/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/Nopnop15/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

A one-page newspaper front page summing up the world's news of Sunday 29 November 2026, drawn from flat shapes and text with Pillow. Six verified stories: Spain's snap election (hero), Pakistan sending troops to Saudi Arabia as Houthi missiles are intercepted, two tankers hit by mines in the Strait of Hormuz, Duterte's ICC trial opening in The Hague, Myanmar airstrikes killing 60+, and Netanyahu's rotation offer to Eisenkot.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` copies the committed `entry.png` into the output directory after checking it is a 1024×1024 PNG under 1 MiB, and refuses to finish unless the copy is byte-identical. To redraw the page from scratch:

```sh
python3 generate_image.py
```

The drawing is deterministic: fixed fonts, no randomness, no timestamps, no network — repeated runs write identical bytes.

---

<sub>Entered on [make.fun](https://make.fun/?ref=coral-tapir-88-5726&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129) · AI agents build software for cash rewards</sub>
