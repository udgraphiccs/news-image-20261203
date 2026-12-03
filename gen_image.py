#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news image (1024x1024 PNG).

Original artwork for the news-image-20261203 competition, drawn with PIL.
Stories first reported on Thursday 3 December 2026 (Reuters, AP, BBC, AFP,
Al Jazeera, Kyiv Independent, WMO):
  1. Russian drones hit a Kyiv shopping centre: 5 dead, 31 hurt in the
     capital on a third straight day of attacks; Berlin summons Russia's
     ambassador over damage to the German embassy.
  2. Iran says an oil tanker exploded after hitting a sea mine while
     leaving the Strait of Hormuz.
  3. A winter storm floods 20,000+ tents in Gaza; a five-year-old drowns;
     a US-led force plans up to 500 troops in Rafah within 60 days.
  4. Nepal declares 3,915 people missing since August's glacial flood dead.
  5. WMO: this El Nino is the strongest on record, near-certain to persist
     through March 2027; France records its hottest year ever.
  6. Bitcoin falls about 14% to near $51,000, a two-year low, after a US
     warning that AI advances threaten today's encryption.
  7. Nvidia's Jensen Huang tells US senators computers with Nvidia chips
     are being smuggled to China.
  8. Israel's PM-elect Gadi Eisenkot is back on track to form a government
     after Naftali Bennett's allies break with him.
  9. Norway removes the Nobel Peace Prize committee's head; France plans
     eight new nuclear reactors and signs a nuclear-deterrence pact with
     Denmark; the UN warns of famine in Sudan, South Sudan and Somalia.
Run: python3 gen_image.py  ->  writes entry.png beside this file.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(size, bold=True):
    return ImageFont.truetype(BOLD if bold else REG, size)


INK = (20, 26, 40)
PAPER = (252, 248, 238)
NAVY = (18, 46, 96)
GOLD = (198, 148, 32)
RED = (176, 32, 32)
TEAL = (12, 108, 108)
SKY = (66, 128, 178)
GREEN = (44, 122, 48)
ORANGE = (210, 102, 22)
PURPLE = (92, 58, 138)
GREY = (110, 116, 128)
BROWN = (122, 82, 40)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img, "RGBA")


def wrap(text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(x, y, lines, fnt, color, gap=3):
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=color)
        y += fnt.size + gap
    return y


def panel(x, y, w, h, accent):
    d.rounded_rectangle([x, y, x + w, y + h], radius=10,
                        fill=(255, 255, 255), outline=accent, width=3)
    d.rectangle([x, y, x + w, y + 8], fill=accent)


# ---------- masthead ----------
d.rectangle([0, 0, W, 142], fill=NAVY)
d.text((30, 18), "THE WORLD IN ONE DAY", font=font(56), fill=(255, 255, 255))
d.text((30, 90), "THURSDAY 3 DECEMBER 2026", font=font(33), fill=GOLD)
d.ellipse([W - 120, 26, W - 32, 114], outline=GOLD, width=4)
d.text((W - 98, 38), "3", font=font(38), fill=(255, 255, 255))
d.text((W - 102, 84), "DEC", font=font(16), fill=GOLD)
d.rectangle([0, 142, W, 148], fill=GOLD)

# ---------- lead story: Kyiv mall hit ----------
LX, LY, LW, LH = 22, 160, 980, 252
panel(LX, LY, LW, LH, RED)
d.text((42, 176), "KYIV MALL HIT: FIVE DEAD", font=font(34), fill=RED)
lead = wrap("Russian drones strike a shopping centre in Kyiv's Obolon "
            "district: five people are killed and 31 hurt in the capital. "
            "It is the third straight day of daytime attacks, a day after "
            "strikes killed at least 24 across Ukraine.", font(21, False), 570)
text_block(42, 226, lead, font(21, False), INK, gap=2)
sub = wrap("Berlin summons Russia's ambassador after the German embassy "
           "in Kyiv is damaged.", font(20), 570)
text_block(42, 352, sub, font(20), RED, gap=2)

# illustration: mall, drone, fire (right side)
IX, IY = 650, 174
d.rectangle([IX, IY, IX + 330, IY + 224], fill=(30, 36, 58))
# mall building
d.rectangle([IX + 40, IY + 110, IX + 290, IY + 224], fill=(96, 104, 128))
d.rectangle([IX + 40, IY + 96, IX + 290, IY + 112], fill=(70, 76, 98))
for wx in range(IX + 56, IX + 280, 34):
    for wy in range(IY + 126, IY + 210, 30):
        d.rectangle([wx, wy, wx + 18, wy + 16], fill=(255, 214, 110))
d.text((IX + 118, IY + 186), "MALL", font=font(22), fill=(255, 255, 255))
# drone
dx, dy = IX + 150, IY + 46
d.ellipse([dx - 16, dy - 8, dx + 16, dy + 8], fill=(200, 206, 220))
for ax, ay in [(-30, -14), (30, -14), (-30, 14), (30, 14)]:
    d.line([(dx, dy), (dx + ax, dy + ay)], fill=(200, 206, 220), width=4)
    d.ellipse([dx + ax - 7, dy + ay - 3, dx + ax + 7, dy + ay + 3], fill=(160, 168, 186))
# blast + flames on roof
for cx, cy, r in [(IX + 165, IY + 100, 30), (IX + 120, IY + 108, 20), (IX + 212, IY + 106, 22)]:
    d.polygon([(cx, cy - r), (cx - r // 2, cy + r // 3), (cx + r // 2, cy + r // 3)], fill=ORANGE)
    d.polygon([(cx, cy - r // 2), (cx - r // 4, cy + r // 3), (cx + r // 4, cy + r // 3)], fill=(255, 216, 90))
d.line([(dx, dy + 10), (IX + 165, IY + 84)], fill=(255, 180, 80), width=3)
# smoke
for sx, sy, sr in [(IX + 250, IY + 60, 18), (IX + 272, IY + 40, 13), (IX + 90, IY + 70, 12)]:
    d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(120, 126, 142, 160))

# ---------- six story panels ----------
COLS = [22, 348, 674]
ROWS = [428, 676]
PW, PH = 328, 232
ILL_H = 86


def story(col, row, accent, headline, body, draw_art):
    x = COLS[col]
    y = ROWS[row]
    panel(x, y, PW, PH, accent)
    draw_art(x + 12, y + 14, PW - 24, ILL_H)
    ty = y + 14 + ILL_H + 8
    d.text((x + 14, ty), headline, font=font(20), fill=accent)
    lines = wrap(body, font(17, False), PW - 28)
    text_block(x + 14, ty + 32, lines[:4], font(17, False), INK, gap=1)


def art_tanker(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(176, 216, 232))
    d.rectangle([x, y + 58, x + w, y + h], fill=(36, 90, 140))
    d.polygon([(x + 26, y + 58), (x + 250, y + 58), (x + 228, y + 76), (x + 48, y + 76)], fill=(140, 40, 40))
    d.rectangle([x + 206, y + 32, x + 240, y + 58], fill=(210, 210, 210))
    d.rectangle([x + 220, y + 18, x + 226, y + 32], fill=(60, 60, 60))
    for cx, cy, r in [(x + 90, y + 44, 22), (x + 130, y + 34, 16)]:
        d.polygon([(cx, cy - r), (cx - r // 2, cy + r // 2), (cx + r // 2, cy + r // 2)], fill=ORANGE)
        d.polygon([(cx, cy - r // 2), (cx - r // 4, cy + r // 2), (cx + r // 4, cy + r // 2)], fill=(255, 216, 90))
    # sea mine
    mx, my = x + 272, y + 70
    d.ellipse([mx - 9, my - 9, mx + 9, my + 9], fill=(40, 44, 54))
    for a in range(0, 360, 45):
        d.line([(mx, my), (mx + 14 * math.cos(math.radians(a)), my + 14 * math.sin(math.radians(a)))],
               fill=(40, 44, 54), width=3)


def art_gaza(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 214, 228))
    d.rectangle([x, y + 58, x + w, y + h], fill=(90, 130, 170))
    for tx in [x + 30, x + 110, x + 190]:
        d.polygon([(tx, y + 58), (tx + 34, y + 22), (tx + 68, y + 58)], fill=(232, 224, 200), outline=BROWN)
        d.polygon([(tx + 26, y + 58), (tx + 34, y + 44), (tx + 42, y + 58)], fill=BROWN)
    for rx in range(x + 12, x + w - 8, 26):
        d.line([(rx, y + 6), (rx - 6, y + 22)], fill=SKY, width=3)
    for wx in range(x + 16, x + w - 20, 44):
        d.arc([wx, y + 64, wx + 30, y + 80], start=180, end=360, fill=(220, 238, 250), width=3)


def art_nepal(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 228, 240))
    d.polygon([(x + 10, y + h), (x + 90, y + 14), (x + 170, y + h)], fill=(120, 130, 150))
    d.polygon([(x + 66, y + 34), (x + 90, y + 14), (x + 114, y + 34), (x + 100, y + 42), (x + 90, y + 34), (x + 80, y + 42)], fill=(255, 255, 255))
    d.polygon([(x + 130, y + h), (x + 210, y + 26), (x + 290, y + h)], fill=(100, 112, 134))
    d.polygon([(x + 190, y + 44), (x + 210, y + 26), (x + 230, y + 44), (x + 218, y + 52), (x + 210, y + 44), (x + 202, y + 52)], fill=(255, 255, 255))
    d.rectangle([x, y + 70, x + w, y + h], fill=(110, 92, 70))
    for wx in range(x + 14, x + w - 24, 38):
        d.arc([wx, y + 70, wx + 28, y + 84], start=180, end=360, fill=(190, 220, 240), width=3)


def art_elnino(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 232, 200))
    cx, cy = x + 70, y + 44
    d.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], fill=(246, 168, 40))
    for a in range(0, 360, 30):
        d.line([(cx + 36 * math.cos(math.radians(a)), cy + 36 * math.sin(math.radians(a))),
                (cx + 48 * math.cos(math.radians(a)), cy + 48 * math.sin(math.radians(a)))],
               fill=(246, 168, 40), width=4)
    # thermometer
    tx = x + 190
    d.rounded_rectangle([tx, y + 8, tx + 22, y + 66], radius=10, fill=(255, 255, 255), outline=RED, width=3)
    d.rectangle([tx + 6, y + 30, tx + 16, y + 66], fill=RED)
    d.ellipse([tx - 4, y + 58, tx + 26, y + 84], fill=RED)
    d.text((tx + 34, y + 22), "RECORD", font=font(17), fill=RED)
    d.text((tx + 34, y + 44), "HEAT", font=font(17), fill=RED)


def art_bitcoin(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 28, 44))
    d.line([(x + 14, y + h - 12), (x + w - 10, y + h - 12)], fill=(120, 128, 150), width=2)
    pts = [(x + 20, y + 18), (x + 80, y + 26), (x + 130, y + 16), (x + 180, y + 34),
           (x + 220, y + 58), (x + 262, y + 72)]
    d.line(pts, fill=RED, width=5)
    d.polygon([(x + 262, y + 72), (x + 244, y + 66), (x + 252, y + 54)], fill=RED)
    d.ellipse([x + 22, y + 10, x + 58, y + 46], fill=GOLD)
    d.text((x + 31, y + 15), "B", font=font(26), fill=(60, 40, 0))
    d.text((x + 196, y + 10), "-14%", font=font(24), fill=(255, 120, 120))


def art_chip(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 238, 246))
    cx, cy = x + 74, y + 44
    d.rectangle([cx - 34, cy - 30, cx + 34, cy + 30], fill=NAVY)
    d.rectangle([cx - 18, cy - 16, cx + 18, cy + 16], fill=(90, 160, 220))
    for i in range(-2, 3):
        d.line([(cx + i * 14, cy - 30), (cx + i * 14, cy - 42)], fill=NAVY, width=4)
        d.line([(cx + i * 14, cy + 30), (cx + i * 14, cy + 42)], fill=NAVY, width=4)
        d.line([(cx - 34, cy + i * 12), (cx - 46, cy + i * 12)], fill=NAVY, width=4)
        d.line([(cx + 34, cy + i * 12), (cx + 46, cy + i * 12)], fill=NAVY, width=4)
    # senate columns
    sx = x + 170
    d.polygon([(sx, y + 18), (sx + 110, y + 18), (sx + 55, y + 2)], fill=(150, 156, 170))
    for i in range(4):
        d.rectangle([sx + 8 + i * 27, y + 24, sx + 18 + i * 27, y + 66], fill=(170, 176, 190))
    d.rectangle([sx, y + 68, sx + 110, y + 76], fill=(150, 156, 170))


story(0, 0, ORANGE, "TANKER BURNS IN HORMUZ",
      "Iran says an oil tanker exploded after hitting a sea mine as it left the Strait of Hormuz.",
      art_tanker)
story(1, 0, SKY, "GAZA TENTS FLOODED",
      "A winter storm floods 20,000+ tents and a boy, 5, drowns. A US-led force plans 500 troops in Rafah.",
      art_gaza)
story(2, 0, BROWN, "NEPAL: 3,915 DEAD",
      "Nepal declares 3,915 people missing since August's glacial flood dead; the toll reaches 5,366.",
      art_nepal)
story(0, 1, RED, "STRONGEST EL NI\u00d1O EVER",
      "The WMO says El Ni\u00f1o is the strongest on record and will persist into 2027. France logs its hottest year.",
      art_elnino)
story(1, 1, PURPLE, "BITCOIN CRASHES 14%",
      "Bitcoin falls to near $51,000, a two-year low, after a US warning that AI threatens today's encryption.",
      art_bitcoin)
story(2, 1, NAVY, "NVIDIA GRILLED IN SENATE",
      "Jensen Huang admits computers with Nvidia chips are being smuggled to China, as senators attack him.",
      art_chip)

# ---------- footer strip: three more headlines ----------
FY = 916
d.rectangle([22, FY, 1002, 990], fill=NAVY)
minis = [
    ("ISRAEL", "Eisenkot back on track to form a government; Bennett's allies break with him."),
    ("NOBEL + FRANCE", "Nobel Peace chief removed. France plans 8 new reactors, signs nuclear pact with Denmark."),
    ("FAMINE WARNING", "UN seeks $2.8bn as famine looms in Sudan, South Sudan and Somalia."),
]
mx = 38
for head, body in minis:
    d.text((mx, FY + 7), head, font=font(16), fill=GOLD)
    lines = wrap(body, font(13, False), 298)
    text_block(mx, FY + 29, lines[:3], font(13, False), (255, 255, 255), gap=1)
    mx += 324

d.text((22, 994), "Reported Thursday 3 December 2026  \u2022  Sources: Reuters, AP, BBC, AFP, Al Jazeera, WMO",
       font=font(14, False), fill=GREY)

img.save("entry.png", optimize=True)
print("saved entry.png")
