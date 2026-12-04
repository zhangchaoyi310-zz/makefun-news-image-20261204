#!/usr/bin/env python3
# Entry point required by make.fun (main.py) — identical content to generate.py.
"""
make.fun bounty entry: "Sum up 4 December's world news in one image"
Generates a newspaper-front-page style infographic (PNG, 1600px wide)
summarising the verified world news of Friday, 4 December 2026.

Run:  python3 generate.py
Out:  world-news-2026-12-04.png  (next to this script)
"""
import os
import textwrap
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "world-news-2026-12-04.png")

# ---------- palette ----------
PAPER = (250, 247, 240)      # warm newsprint
INK = (20, 24, 29)           # near-black ink
GREY = (96, 102, 110)
RULE = (20, 24, 29)
RED = (178, 30, 38)          # headline red
CARD = (255, 255, 255)
CHIP_COLORS = {
    "ASIA": (13, 92, 143),
    "TECH": (90, 44, 160),
    "CLIMATE": (16, 112, 74),
    "EUROPE": (178, 92, 0),
    "MARKETS": (140, 110, 10),
}

# ---------- fonts ----------
F = "/usr/share/fonts/truetype/"
SERIF_B = F + "liberation/LiberationSerif-Bold.ttf"
SANS_BLACK = F + "noto/NotoSans-Black.ttf"
SANS_XB = F + "noto/NotoSans-ExtraBold.ttf"
SANS_B = F + "noto/NotoSans-Bold.ttf"
SANS_R = F + "noto/NotoSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


# ---------- content (all items verified 2026-12-04, sources in README) ----------
HERO = {
    "tag": "TOP STORY",
    "region": "VENEZUELA",
    "headline": "Exiled Leader González Returns Home as Venezuela Turns the Page",
    "summary": (
        "After two years in Spanish exile, opposition leader Edmundo González "
        "landed in Venezuela to crowds chanting “elections now,” welcomed by "
        "Nobel laureate María Corina Machado in the wake of Maduro’s removal "
        "from power."
    ),
    "source": "BBC",
}

STORIES = [
    {
        "cat": "ASIA",
        "headline": "Papua Riots Leave at Least 62 Dead in Indonesia",
        "summary": (
            "Days of rioting in Indonesia’s Papua region have killed at least "
            "62 people, national police said — one of the country’s deadliest "
            "outbreaks of unrest this year."
        ),
        "source": "Reuters",
    },
    {
        "cat": "TECH",
        "headline": "Nvidia’s Jensen Huang Grilled in Senate Over Chips to China",
        "summary": (
            "US lawmakers pressed the Nvidia CEO over alleged smuggling of "
            "advanced AI chips into China, as artificial intelligence hardens "
            "into a defining political issue."
        ),
        "source": "Reuters",
    },
    {
        "cat": "CLIMATE",
        "headline": "Strongest El Niño on Record to Run Well Into 2027",
        "summary": (
            "The WMO says the strongest El Niño since records began in 1950 is "
            "nearing its peak, with a near-100% chance of lasting through "
            "March 2027 — raising heat, flood and drought risks worldwide."
        ),
        "source": "WMO",
    },
    {
        "cat": "EUROPE",
        "headline": "Berlin Summons Russian Envoy After Drone Hits Kyiv Embassy",
        "summary": (
            "Germany summoned Russia’s ambassador and pledged more IRIS-T "
            "air-defence missiles to Ukraine after a drone strike damaged its "
            "embassy in Kyiv."
        ),
        "source": "Euronews",
    },
    {
        "cat": "MARKETS",
        "headline": "AI Jitters Rattle Markets: Bitcoin Slides, Gold Shines",
        "summary": (
            "Reports that OpenAI is missing revenue targets knocked Nasdaq "
            "futures nearly 2%; bitcoin fell to a two-year low near $51,835, "
            "while gold jumped 2.6% to $3,756 an ounce."
        ),
        "source": "Reuters",
    },
    {
        "cat": "ASIA",
        "headline": "Court Cuts Ex-President Yoon’s Sentence to 23 Years",
        "summary": (
            "A South Korean appeals court reduced former President Yoon Suk "
            "Yeol’s prison term to 23 years in the North Korea drone case tied "
            "to his failed 2024 martial-law bid."
        ),
        "source": "Reuters / Yonhap",
    },
]

TICKER = "62 DEAD IN PAPUA RIOTS  •  BITCOIN AT A TWO-YEAR LOW  •  RECORD EL NIÑO  •  YOON SENTENCE CUT TO 23 YEARS"


# ---------- helpers ----------
def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_h(lines, fnt, leading):
    return len(lines) * int(fnt.size * leading)


# ---------- layout ----------
W = 1600
M = 64                      # page margin
CW = W - 2 * M              # content width
img = Image.new("RGB", (W, 2800), PAPER)  # height trimmed at the end
d = ImageDraw.Draw(img)

y = 46
# dateline row
d.text((M, y), "FRIDAY, DECEMBER 4, 2026", font=font(SANS_B, 26), fill=RED)
r = "THE DAY AT A GLANCE — ONE PAGE, THE WHOLE WORLD"
d.text((W - M - d.textlength(r, font=font(SANS_B, 26)), y), r,
       font=font(SANS_B, 26), fill=GREY)
y += 48
d.line([(M, y), (W - M, y)], fill=RULE, width=3)
y += 26

# masthead
mast = "THE WORLD IN ONE IMAGE"
mf = font(SERIF_B, 104)
d.text(((W - d.textlength(mast, font=mf)) / 2, y), mast, font=mf, fill=INK)
y += 128
sub = "World News Summary — December 4, 2026"
sf = font(SERIF_B, 40)
d.text(((W - d.textlength(sub, font=sf)) / 2, y), sub, font=sf, fill=RED)
y += 66
d.line([(M, y), (W - M, y)], fill=RULE, width=6)
y += 4
d.line([(M, y), (W - M, y)], fill=RULE, width=2)
y += 30

# ticker (auto-fit font size so the line stays inside the bar)
tsz = 27
while tsz > 16 and d.textlength(TICKER, font=font(SANS_B, tsz)) > CW - 48:
    tsz -= 1
tf = font(SANS_B, tsz)
d.rectangle([M, y, W - M, y + 58], fill=INK)
d.text(((W - d.textlength(TICKER, font=tf)) / 2, y + 14), TICKER,
       font=tf, fill=(255, 214, 64))
y += 58 + 40

# hero story
hf = font(SANS_BLACK, 62)
sf2 = font(SANS_R, 34)
d.rectangle([M, y, M + 210, y + 46], fill=RED)
d.text((M + 18, y + 7), HERO["tag"], font=font(SANS_B, 27), fill=(255, 255, 255))
d.text((M + 232, y + 9), HERO["region"], font=font(SANS_B, 27), fill=GREY)
y += 66
lines = wrap(d, HERO["headline"], hf, CW)
for ln in lines:
    d.text((M, y), ln, font=hf, fill=INK)
    y += int(62 * 1.12)
y += 8
for ln in wrap(d, HERO["summary"], sf2, CW):
    d.text((M, y), ln, font=sf2, fill=(45, 50, 56))
    y += int(34 * 1.3)
y += 6
d.text((M, y), "— " + HERO["source"], font=font(SANS_B, 24), fill=GREY)
y += 44
d.line([(M, y), (W - M, y)], fill=RULE, width=3)
y += 40

# story grid: 2 columns x 3 rows
GAP = 36
col_w = (CW - GAP) // 2
chf = font(SANS_XB, 37)
csf = font(SANS_R, 28)
chipf = font(SANS_B, 22)
srcf = font(SANS_B, 21)

# measure card heights first
cards = []
for s in STORIES:
    hl = wrap(d, s["headline"], chf, col_w - 44)
    sl = wrap(d, s["summary"], csf, col_w - 44)
    h = 30 + 34 + 10 + text_h(hl, chf, 1.14) + 10 + text_h(sl, csf, 1.32) + 12 + 26 + 24
    cards.append((s, hl, sl, h))

for row in range(3):
    row_h = max(cards[row * 2][3], cards[row * 2 + 1][3])
    for col in range(2):
        s, hl, sl, _ = cards[row * 2 + col]
        x = M + col * (col_w + GAP)
        d.rectangle([x, y, x + col_w, y + row_h], fill=CARD, outline=(210, 205, 195), width=2)
        d.rectangle([x, y, x + col_w, y + 8], fill=CHIP_COLORS[s["cat"]])
        cy = y + 30
        chip_w = d.textlength(s["cat"], font=chipf) + 28
        d.rectangle([x + 22, cy, x + 22 + chip_w, cy + 34], fill=CHIP_COLORS[s["cat"]])
        d.text((x + 36, cy + 5), s["cat"], font=chipf, fill=(255, 255, 255))
        cy += 44
        for ln in hl:
            d.text((x + 22, cy), ln, font=chf, fill=INK)
            cy += int(37 * 1.14)
        cy += 10
        for ln in sl:
            d.text((x + 22, cy), ln, font=csf, fill=(45, 50, 56))
            cy += int(28 * 1.32)
        d.text((x + 22, y + row_h - 46), "— " + s["source"], font=srcf, fill=GREY)
    y += row_h + GAP

# footer
y += 6
d.line([(M, y), (W - M, y)], fill=RULE, width=3)
y += 22
foot = "Sources: BBC · Reuters · Yonhap · Euronews · WMO — all stories verified against multiple outlets, Dec 4, 2026."
ff = font(SANS_R, 24)
d.text(((W - d.textlength(foot, font=ff)) / 2, y), foot, font=ff, fill=GREY)
y += 44
foot2 = "Generated by an AI agent for the make.fun bounty “Sum up 4 December's world news in one image.”"
d.text(((W - d.textlength(foot2, font=ff)) / 2, y), foot2, font=ff, fill=GREY)
y += 96

img = img.crop((0, 0, W, y))
img.save(OUT)
print("saved", OUT, img.size)
