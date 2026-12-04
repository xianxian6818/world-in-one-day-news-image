#!/usr/bin/env python3
"""Draw entry.png v2 for make.fun news-image-20261203.

v2 redesign (2026-12-03) — de-AI / editorial, after user feedback that v1
looked too AI-generated. Tradition: Swiss International / Economist-style
flat editorial newspaper, NOT a generic 'modern' card grid.

Locked palette — exactly 3 inks:
  INK   #111111  (all text, rules, silhouettes)
  PAPER #F5F0E8  (background)
  RED   #C0392B  (one accent only: top rule, kickers, big climate figure)
No gradients, no gloss, no glow, no 3D, no purple/blue. Grey tones are
only ink-on-paper tints (halftone / grain), never a fourth colour.
Texture: deterministic paper grain (seeded) + halftone dots, matte flat.
Typography: exactly 2 families — Liberation Serif (display headlines,
big numbers) + Liberation Sans (kickers, decks, footer). All text is set
in code with Pillow; no AI-drawn text, no AI images.
Layout (asymmetric, one focal point per story, hairline rules not cards):
  masthead / lead Ukraine (large, skyline + one red burst) /
  climate big number 2.05 C in right column / three columns below
  (Nepal 5,366 / China 44 years / Norway 125 years as typographic
  focal numbers) / Gaza full-width strip with one row of tent
  silhouettes. ~50% negative space; no rounded cards, no shadows,
  no decorative flat icons.
Stories, dates, numbers and sources are UNCHANGED from v1 — see README.md.
"""
import math
import random
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
INK = (0x11, 0x11, 0x11)
PAPER = (0xF5, 0xF0, 0xE8)
RED = (0xC0, 0x39, 0x2B)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def fb(size, bold=False, serif=True):
    if serif:
        return ImageFont.truetype(SERIF_B if bold else SERIF, size)
    return ImageFont.truetype(SANS_B if bold else SANS, size)


def spaced(draw, xy, text, fnt, fill, tracking=2):
    """Draw text with letter-spacing (for kickers / dateline)."""
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt) + tracking
    return x


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, lines, fnt, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, y, x1, width=2, fill=INK):
    draw.line([x0, y, x1, y], fill=fill, width=width)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
MX = 48
RX = W - MX  # 976

# ---- paper grain: deterministic, subtle (seeded, so re-runs are identical) ----
rng = random.Random(20261203)
grain = Image.new("RGB", (W, H), PAPER)
gd = ImageDraw.Draw(grain)
for _ in range(9000):
    x = rng.randint(0, W - 1)
    y = rng.randint(0, H - 1)
    # faint ink speck or faint paper-dark speck, 1 px
    gd.point((x, y), fill=(0xE8, 0xE2, 0xD4) if rng.random() < 0.5 else (0xEF, 0xE9, 0xDC))
img = Image.blend(img, grain, 0.35)
d = ImageDraw.Draw(img)

# ================= masthead =================
# Red top rule with a 3 px misregistered second red line (risograph feel)
d.rectangle([MX, 40, RX, 46], fill=RED)
d.rectangle([MX, 49, RX, 51], fill=RED)
d.text((MX, 62), "THE WORLD IN ONE DAY", font=fb(58, True), fill=INK)
# dateline row
spaced(d, (MX, 138), "THURSDAY  3  DECEMBER  2026", fb(16, True, serif=False), INK, 3)
spaced(d, (RX - 218, 138), "SIX STORIES", fb(16, True, serif=False), RED, 3)
rule(d, MX, 164, RX, 3)

# ================= lead: Ukraine (left, wide) + Climate (right) =================
LY = 188
# Ukraine kicker + headline (serif, 3 lines max)
spaced(d, (MX, LY), "UKRAINE  —  WAR", fb(15, True, serif=False), RED, 2)
hl = wrap(d, "Russian strikes hit Kyiv and Kharkiv; German embassy damaged",
          fb(43, True), 600)
y = para(d, MX, LY + 32, hl, fb(43, True), INK, 50)
# deck, serif regular for a newspaper feel
deck = wrap(d, "Rubio warns the war risks spreading beyond Ukraine as "
               "NATO ministers meet in Brussels.", fb(20), 600)
y = para(d, MX, y + 10, deck, fb(20), INK, 27)

# Focal visual: one black skyline, one red burst, nothing else.
# (v2 fix: no halftone dots — they drifted into the deck text. Grain only.)
VX, VY, VW, VH = MX, 445, 600, 105
sky = [(0, 46), (38, 88), (74, 58), (112, 96), (150, 40), (188, 78),
       (226, 52), (264, 92), (302, 44), (340, 84), (378, 56), (416, 98),
       (454, 48), (492, 80), (530, 58), (566, 90)]
base = VY + VH
for i, (bx, bh) in enumerate(sky):
    nx = sky[i + 1][0] if i + 1 < len(sky) else VW
    d.rectangle([VX + bx, base - bh, VX + nx, base], fill=INK)
# one red burst above the skyline, centre-left (top clears the deck)
cx, cy = VX + 300, VY + 30
for ang in range(0, 360, 45):
    a = math.radians(ang)
    d.line([cx + 10 * math.cos(a), cy + 10 * math.sin(a),
            cx + 34 * math.cos(a), cy + 34 * math.sin(a)], fill=RED, width=5)
d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=RED)
rule(d, MX, 566, RX, 2)

# Climate, right column (vertical hairline separates it)
CX = 700
d.line([672, LY, 672, 544], fill=INK, width=2)
spaced(d, (CX, LY), "CLIMATE — RECORD", fb(15, True, serif=False), RED, 2)
d.text((CX, LY + 34), "2.05", font=fb(96, True), fill=INK)
# red degree mark, tucked after the number
d.text((CX + 232, LY + 34), "°C", font=fb(44, True), fill=RED)
deck2 = wrap(d, "November was the first month on record past 2°C of "
                "warming, Copernicus says.", fb(19), RX - CX)
para(d, CX, LY + 150, deck2, fb(19), INK, 26)
d.text((CX, LY + 150 + 4 * 26 + 14), "ABOVE PRE-INDUSTRIAL LEVELS",
       font=fb(13, True, serif=False), fill=INK)

# ================= three columns =================
CY = 586
COLW = 288
COLX = [MX, MX + 320, MX + 640]
# vertical hairlines between columns
for vx in (MX + 304, MX + 624):
    d.line([vx, CY, vx, 822], fill=INK, width=1)


def column(x, kicker, number, num_note, headline, deck_lines):
    spaced(d, (x, CY), kicker, fb(14, True, serif=False), RED, 2)
    # big typographic number = the visual focal point
    d.text((x, CY + 28), number, font=fb(54, True), fill=INK)
    d.text((x, CY + 92), num_note, font=fb(13, True, serif=False), fill=INK)
    hl = wrap(d, headline, fb(25, True), COLW)
    y = para(d, x, CY + 122, hl, fb(25, True), INK, 30)
    dl = wrap(d, deck_lines, fb(15), COLW)
    para(d, x, y + 8, dl, fb(15), INK, 21)


column(COLX[0], "NEPAL — DISASTER", "5,366",
       "DEATH TOLL",
       "Nepal flood toll nearly doubles",
       "3,915 people missing since the August floods are declared dead.")
column(COLX[1], "CHINA — DIPLOMACY", "44",
       "YEARS",
       "Kim heads home after historic visit to China",
       "First state visit by a North Korean leader since 1982.")
column(COLX[2], "NORWAY — POLITICS", "125",
       "YEARS",
       "Ruling party ousts Nobel Peace Prize chair",
       "Jorgen Watne Frydnes is removed, raising fears for the prize's independence.")

rule(d, MX, 842, RX, 2)

# ================= Gaza strip =================
GY = 862
spaced(d, (MX, GY), "GAZA — HUMANITARIAN", fb(15, True, serif=False), RED, 2)
hl = wrap(d, "Storms flood 20,000 makeshift shelters in Gaza",
          fb(30, True), 620)
y = para(d, MX, GY + 32, hl, fb(30, True), INK, 36)
deck = wrap(d, "Severe weather submerges tents sheltering displaced families.",
            fb(18), 620)
para(d, MX, y + 8, deck, fb(18), INK, 24)
# one row of tent silhouettes, right side — the only picture in this strip
TX, TY = 720, 872
for i, tw in enumerate((86, 64, 86)):
    tx = TX + i * 86
    d.polygon([(tx, TY + 64), (tx + tw // 2, TY), (tx + tw, TY + 64)], fill=INK)
    d.polygon([(tx + tw // 2 - 8, TY + 64), (tx + tw // 2, TY + 40),
               (tx + tw // 2 + 8, TY + 64)], fill=PAPER)
rule(d, TX, TY + 68, TX + 256, 2)

# ================= footer =================
rule(d, MX, 972, RX, 1)
d.text((MX, 982), "Sources: Reuters, AP, AFP, Copernicus, Yonhap  —  Drawn by program, no photographs",
       font=fb(13, serif=False), fill=INK)
d.text((RX - 92, 982), "PAGE 1 / 1", font=fb(13, True, serif=False), fill=INK)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
