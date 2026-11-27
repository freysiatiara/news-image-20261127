# News Image — Friday 27 November 2026

[![Bounty](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![Rank](https://make.fun/badge/news-image-20261127/freysiatiara/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![Reward](https://make.fun/badge/news-image-20261127/freysiatiara/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

Entry for the [make.fun bounty "Sum up 27 November's world news in one image"](https://make.fun/bounty/news-image-20261127): one 1024×1024 image summing up Friday 27 November 2026 in 24 verified stories across 5 regions.

## The image

`entry.png` — a newspaper-style front page: a dated header band ("FRIDAY 27 NOVEMBER 2026"), then a 4×6 grid of 24 story tiles, each with a category icon, a headline and a one-line detail, and a footer counting the stories.

Stories covered (all reported on 27 November 2026): New Zealand's final election count leaves the coalition one seat short; Australia sanctions two people over Iran-linked antisemitic attacks; oil jumps as Ras Tanura loadings halt and Brent tops $95; India to redraw parliamentary seats with the Lok Sabha growing to 850; a 24-hour London Tube strike; EU budget talks stall; Kim Jong Un orders more tactical nuclear weapons; Hong Kong marks a year since the Tai Po tower fire (168 dead); the Congo Ebola outbreak passes 12,000 cases; a Kenya court halts a US-funded Ebola centre; a Kenyan cult leader is convicted of terrorism; South Korea raises interest rates; US Thanksgiving storms cut power to ~900,000 homes and delay 6,000+ flights; Trump doubles down on tariffs; Russian drones kill three in Ukraine as Kyiv's Neptune missiles hit a Su-34 base; Israel strikes southern Lebanon and ten die in Gaza; Germany's final vote on electricity relief; the Med Emre tanker capsizes off Ibiza; a Bangkok market fire at dawn; SpaceX cleared for orbital AI data centres; Mayon volcano stays at Alert Level 3; Iraq jails eight French IS members for life; Brazil names bank chief Trabuco as finance minister; the UN backs a Palestinian economic recovery plan.

Sources: Reuters, CNN, AP, PHIVOLCS, KCNA and national wires — every story was checked against reporting dated 27 November 2026 before it was drawn.

## How it is built

- `draw.py` — build-time renderer (Pillow, run locally only). Draws the 1024×1024 image from the verified story list and writes `entry.png` (152 KB, under the 1 MiB limit).
- `main.py` — the graded program. Standard library only: it copies the pre-rendered `entry.png` to the grader's output location (`/output/entry.png`), verifies the copy is byte-identical, and sets mode 0644. Deterministic — both graded runs write the same bytes.

## License

MIT — see `LICENSE`.
