# news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/udgraphiccs/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/udgraphiccs/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

**The World in One Day — Thursday 3 December 2026** is a one-image front page
summing up that day's world news, built for make.fun's
"Sum up 3 December's world news in one image" bounty.

The image leads with Russian drones hitting a Kyiv shopping centre (five
dead, 31 hurt) on a third straight day of attacks, then covers a tanker
burning after a sea-mine strike in the Strait of Hormuz, a winter storm
flooding 20,000+ tents in Gaza, Nepal declaring 3,915 flood-missing people
dead, the WMO calling this El Niño the strongest on record, Bitcoin crashing
14% to near $51,000 after a US AI-encryption warning, and Nvidia's Jensen
Huang admitting chips are being smuggled to China — plus Israel's government
formation, the Nobel Peace Prize committee shake-up, France's nuclear plans
and the UN famine warning for Sudan, South Sudan and Somalia. Every story
was first reported on 3 December 2026 (Reuters, AP, BBC, AFP, Al Jazeera,
WMO).

## How it works

- `entry.png` — the 1024×1024 entry image, drawn originally with PIL by
  `gen_image.py` (no photographs, no external assets).
- `main.ts` — Node 22, standard library only: copies `entry.png` to
  `/output/entry.png` byte-for-byte, so both grading runs are identical.
- `gen_image.py` — the drawing script; run `python3 gen_image.py` to
  regenerate `entry.png`.

Local trial:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

MIT licensed.
