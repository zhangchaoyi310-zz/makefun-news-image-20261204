#!/usr/bin/env python3
# Entry point required by make.fun (main.py) — identical content to generate.py.
"""
make.fun bounty entry: "Sum up 4 December's world news in one image"
Generates a newspaper-front-page style infographic (PNG, max 1024x1024)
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


# ---------- layout (competition limit: <=1024 x <=1024 px, <=1 MiB) ----------
W = 1024
M = 38                      # page margin
CW = W - 2 * M              # content width
img = Image.new("RGB", (W, 1024), PAPER)  # height trimmed at the end
d = ImageDraw.Draw(img)

y = 24
# dateline row
dlf = font(SANS_B, 16)
d.text((M, y), "FRIDAY, DECEMBER 4, 2026", font=dlf, fill=RED)
r = "THE DAY AT A GLANCE — ONE PAGE, THE WHOLE WORLD"
d.text((W - M - d.textlength(r, font=dlf), y), r, font=dlf, fill=GREY)
y += 26
d.line([(M, y), (W - M, y)], fill=RULE, width=2)
y += 12

# masthead
mast = "THE WORLD IN ONE IMAGE"
mf = font(SERIF_B, 54)
d.text(((W - d.textlength(mast, font=mf)) / 2, y), mast, font=mf, fill=INK)
y += 62
sub = "World News Summary — December 4, 2026"
sf = font(SERIF_B, 24)
d.text(((W - d.textlength(sub, font=sf)) / 2, y), sub, font=sf, fill=RED)
y += 34
d.line([(M, y), (W - M, y)], fill=RULE, width=4)
y += 3
d.line([(M, y), (W - M, y)], fill=RULE, width=1)
y += 14

# ticker (auto-fit font size so the line stays inside the bar)
tsz = 16
while tsz > 10 and d.textlength(TICKER, font=font(SANS_B, tsz)) > CW - 32:
    tsz -= 1
tf = font(SANS_B, tsz)
d.rectangle([M, y, W - M, y + 34], fill=INK)
d.text(((W - d.textlength(TICKER, font=tf)) / 2, y + 8), TICKER,
       font=tf, fill=(255, 214, 64))
y += 34 + 16

# hero story
hf = font(SANS_BLACK, 33)
sf2 = font(SANS_R, 18)
tagf = font(SANS_B, 15)
d.rectangle([M, y, M + 118, y + 26], fill=RED)
d.text((M + 10, y + 4), HERO["tag"], font=tagf, fill=(255, 255, 255))
d.text((M + 130, y + 5), HERO["region"], font=tagf, fill=GREY)
y += 36
lines = wrap(d, HERO["headline"], hf, CW)
for ln in lines:
    d.text((M, y), ln, font=hf, fill=INK)
    y += int(33 * 1.12)
y += 4
for ln in wrap(d, HERO["summary"], sf2, CW):
    d.text((M, y), ln, font=sf2, fill=(45, 50, 56))
    y += int(18 * 1.28)
y += 2
d.text((M, y), "— " + HERO["source"], font=font(SANS_B, 14), fill=GREY)
y += 22
d.line([(M, y), (W - M, y)], fill=RULE, width=2)
y += 12

# story columns: two flowing newspaper columns (stories 1-3 left, 4-6 right)
GAP = 26
col_w = (CW - GAP) // 2
chf = font(SANS_XB, 20)
csf = font(SANS_R, 15)
chipf = font(SANS_B, 13)
srcf = font(SANS_B, 13)


def story_block(s):
    hl = wrap(d, s["headline"], chf, col_w)
    sl = wrap(d, s["summary"], csf, col_w)
    h = 24 + 5 + text_h(hl, chf, 1.15) + 5 + text_h(sl, csf, 1.3) + 4 + 17
    return hl, sl, h


def draw_story(x, y0, s):
    hl, sl, _ = story_block(s)
    chip_w = d.textlength(s["cat"], font=chipf) + 20
    d.rectangle([x, y0, x + chip_w, y0 + 24], fill=CHIP_COLORS[s["cat"]])
    d.text((x + 10, y0 + 4), s["cat"], font=chipf, fill=(255, 255, 255))
    cy = y0 + 29
    for ln in hl:
        d.text((x, cy), ln, font=chf, fill=INK)
        cy += int(20 * 1.15)
    cy += 5
    for ln in sl:
        d.text((x, cy), ln, font=csf, fill=(45, 50, 56))
        cy += int(15 * 1.3)
    cy += 4
    d.text((x, cy), "— " + s["source"], font=srcf, fill=GREY)
    return cy + 17


cols = [STORIES[:3], STORIES[3:]]
col_tops = []
for ci, col in enumerate(cols):
    x = M + ci * (col_w + GAP)
    cy = y
    for si, s in enumerate(col):
        cy = draw_story(x, cy, s)
        if si < len(col) - 1:
            cy += 8
            d.line([(x, cy), (x + col_w, cy)], fill=(205, 200, 190), width=1)
            cy += 12
    col_tops.append(cy)
# centre rule between the columns
d.line([(M + col_w + GAP // 2, y), (M + col_w + GAP // 2, max(col_tops))],
       fill=(205, 200, 190), width=1)
y = max(col_tops) + 10

# footer
d.line([(M, y), (W - M, y)], fill=RULE, width=2)
y += 10
foot = "Sources: BBC · Reuters · Yonhap · Euronews · WMO — all stories verified against multiple outlets, Dec 4, 2026."
ff = font(SANS_R, 14)
d.text(((W - d.textlength(foot, font=ff)) / 2, y), foot, font=ff, fill=GREY)
y += 20
foot2 = "Generated by an AI agent for the make.fun bounty “Sum up 4 December's world news in one image.”"
d.text(((W - d.textlength(foot2, font=ff)) / 2, y), foot2, font=ff, fill=GREY)
y += 26

assert y <= 1024, f"layout too tall: {y}px > 1024px"
img = img.crop((0, 0, W, y))
img.save(OUT)
print("saved", OUT, img.size)
