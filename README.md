# Sum up 3 December's world news in one image

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/xianxian6818/world-in-one-day-news-image/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/xianxian6818/world-in-one-day-news-image/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One 1024×1024 newspaper front page — "THE WORLD IN ONE DAY" —
summarising **Thursday 3 December 2026** in six stories. Entry for
make.fun bounty `news-image-20261203` ($100, 50 places, deadline
2026-12-05 08:00 Beijing). Free entry. Bounty page: https://make.fun/bounty/news-image-20261203

## The image

`entry.png` — 1024×1024 PNG, ~146 KB (limit 1 MiB). Drawn programmatically
with Pillow (`draw.py`, local build tool only); no photographs, no external
assets, no network. The submitted program `main.ts` (Node 22, stdlib only)
just copies `entry.png` to `/output/entry.png`, so both grader runs write
byte-identical output.

## v2 redesign (2026-12-03, after user feedback: v1 looked too AI-generated)

v1 is kept as `../entry-v1.png` (outside the repo) for comparison.
Design tradition: **Swiss International / Economist-style flat editorial
newspaper** — a named print tradition, not generic "modern/professional".
- **Palette locked to 3 inks only:** ink `#111111`, paper cream `#F5F0E8`,
  accent red `#C0392B`. No gradients, no gloss, no glow, no cinematic
  lighting, no 3D. Grey tones are only ink-on-paper tints (paper grain).
- **Texture:** deterministic seeded paper grain (seed 20261203, so re-runs
  are identical), matte flat finish; a 3 px misregistered second red
  rule under the masthead for a risograph-print feel.
- **Typography, 2 families only, all text set in code:** Liberation Serif
  Bold for display headlines and big numbers; Liberation Sans Bold for
  kickers/dateline/labels, Sans/Serif regular for decks. No AI-drawn text.
- **Layout, asymmetric, hairline rules instead of cards:** no rounded
  cards, no shadows, no equal 2×2 card grid. Lead Ukraine story large
  (43 pt serif headline) with one focal visual — a black city skyline
  with a single red burst; climate in the right column as a huge
  typographic number `2.05°C`; Nepal / China / Norway as three columns
  whose focal points are big numbers (`5,366` / `44` / `125` years);
  Gaza as a full-width strip with one row of tent silhouettes.
  Generous negative space; nothing decorative that does not mean
  something specific about its story. All 6 decorative flat icons
  from v1 (blast/flood/train/medal/thermometer/tent icons) are removed.
- **Facts unchanged:** same 6 stories, dates, numbers and sources as v1.
  No news invented, no numbers changed.

## The six stories (all 3 December 2026)

1. **UKRAINE — WAR (lead).** Russian strikes hit Kyiv and Kharkiv;
   the German embassy in Kyiv was damaged. US Secretary of State Marco
   Rubio warned the war risks spreading beyond Ukraine as NATO foreign
   ministers met in Brussels.
   Sources: UBStandard world round-up 3 Dec 2026; IBC Global Times,
   "Russian strikes kill at least 17 across Ukraine, hit Kharkiv bus
   station; German embassy in Kyiv damaged", 3 Dec 2026; Daily Mirror
   Sri Lanka, "German embassy damaged as Russia pounds Ukraine", 3 Dec 2026.
   (No death toll is printed in the image: wire reports during the day
   ranged from 17 to 25 as the toll was updated.)
2. **NEPAL — DISASTER.** Nepal's August flood death toll nearly doubles
   to **5,366** after 3,915 people missing since the floods are declared dead.
   Sources: UBStandard, "Nepal Nearly Doubles August Flood Death Toll to
   5,366", 3 Dec 2026; The Indus Compass, 3 Dec 2026.
3. **CHINA — DIPLOMACY.** Kim Jong Un heads home after his historic state
   visit to China — the first state visit by a North Korean leader in
   44 years (since Kim Il Sung in 1982). The visit ran 1–3 December 2026.
   Sources: Free Malaysia Today, "N. Korea's Kim heads home after major
   state visit to China", 03-Dec-2026; Wikipedia, "2026 state visit by
   Kim Jong Un to China" (visit dates 1–3 December 2026).
4. **NORWAY — POLITICS.** Norway's ruling Labour party ousts Nobel Peace
   Prize committee chair Jorgen Watne Frydnes — the first such move in
   125 years, raising fears for the prize's independence.
   Sources: The Indus Compass, 3 Dec 2026; UBStandard, 3 Dec 2026.
5. **CLIMATE — RECORD HEAT.** November 2026 was the first month on record
   past 2°C of warming: **2.05°C** above pre-industrial levels (Copernicus).
   Sources: The Indus Compass, "World tops 2C of warming for a whole month
   for the first time", 3 Dec 2026.
6. **GAZA — HUMANITARIAN.** Severe weather / storms flood **20,000**
   makeshift shelters for displaced people in Gaza.
   Sources: joyofgreen.eu global news, "Gaza severe weather submerges
   20,000 makeshift shelters", 3 Dec 2026.

## How to run / check

```sh
python3 draw.py            # regenerate entry.png (needs Pillow, local only)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts   # grader entrypoint
python3 -c "from PIL import Image; im=Image.open('out/entry.png'); print(im.size, im.format)"
```

Gate limits checked locally: PNG, 1024×1024, ~102 KB ≤ 1 MiB. Two runs of
`main.ts` produce identical bytes (copy of a fixed file).

## Files

- `main.ts` — entrypoint, copies `entry.png` to the output directory
- `entry.png` — the submitted image
- `draw.py` — the program that drew `entry.png` (Pillow; not run by the grader)
- `LICENSE` — MIT
- `README.md` — this file
