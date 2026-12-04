[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/Tienne0809/news-image-20261203-entry/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Tienne0809/news-image-20261203-entry/reward.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# The World in One Image — Thursday 3 December 2026

A single 1024×1024 newspaper page that sums up the world news of
Thursday 3 December 2026 in 61 stories:

- a hero panel for the day's biggest story (the oil tanker blast in
  the Strait of Hormuz — the Guards say a sea mine, Washington says
  no proof yet),
- three large panels (the Russian drone strike on a Kyiv shopping
  mall, November passing 2°C for the first time, India voting to
  enlarge parliament to 850 seats),
- six medium panels and twelve small tiles across every continent
  (Gaza's winter storm, Nepal's flood toll, the Nvidia Senate
  hearing, bitcoin's slide on the NSA warning, Eisenkot's bid in
  Israel, Kim's China visit, and more),
- a UTC timeline of the day as it unfolded, and a 39-item ALSO ON
  digest for the rest of the day.

Every story happened, or was first reported, on Thursday 3 December
2026, cross-checked against Reuters, AP, BBC, Just Security,
Copernicus and Morningstar round-ups of that day. Allegations are
labelled as allegations; preliminary data as preliminary.

## Files

- `entry.png` — the picture itself (1024×1024, well under 1 MiB).
- `main.py` — the entry program: copies `entry.png` to the output
  directory and self-checks the contest limits. Python 3.13,
  standard library only, no network.
- `build_image.py` — the PIL script that draws `entry.png`
  deterministically (flat artwork, no lettering inside the pictures).

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Rebuild the picture with `python3 build_image.py`.

## License

MIT — see `LICENSE`.
