#!/usr/bin/env python3
"""Render the Dec 3, 2026 world-news summary infographic (1024x1024 PNG).

All copy below was written for this image from the day's reporting; the
script draws it with Pillow so every headline and date is pixel-accurate.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (13, 27, 46)          # deep navy
CARD = (23, 42, 66)        # card navy
CARD_EDGE = (52, 84, 122)
INK = (240, 244, 248)      # near-white
MUTED = (178, 193, 208)    # soft grey-blue
GOLD = (232, 184, 75)
FOOT_BG = (17, 34, 56)

REG = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines = []
    for para in text.split("\n"):
        cur = ""
        for word in para.split():
            trial = (cur + " " + word).strip()
            if draw.textlength(trial, font=fnt) <= max_w:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
    return lines


def chip(draw, x, y, label, color):
    f = font(BOLD, 19)
    tw = draw.textlength(label, font=f)
    pad_x, pad_y = 12, 6
    draw.rounded_rectangle(
        [x, y, x + tw + pad_x * 2, y + 30], radius=15, fill=color
    )
    draw.text((x + pad_x, y + pad_y - 1), label, font=f, fill=(255, 255, 255))


def card(draw, x, y, w, h, tag, tag_color, headline, summary, source):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=14, fill=CARD,
                           outline=CARD_EDGE, width=2)
    # gold tick at the card's left edge
    draw.rounded_rectangle([x, y + 14, x + 6, y + h - 14], radius=3, fill=GOLD)
    cx = x + 24
    chip(draw, cx, y + 16, tag, tag_color)
    hf = font(BOLD, 27)
    lines = wrap(draw, headline, hf, w - 48)
    ty = y + 58
    for ln in lines[:2]:
        draw.text((cx, ty), ln, font=hf, fill=INK)
        ty += 33
    sf = font(REG, 21)
    slines = wrap(draw, summary, sf, w - 48)
    ty += 6
    max_lines = max(1, ((y + h - 34) - ty) // 26)
    for ln in slines[:max_lines]:
        draw.text((cx, ty), ln, font=sf, fill=MUTED)
        ty += 26
    srcf = font(REG, 16)
    draw.text((cx, y + h - 28), "Source: " + source, font=srcf,
              fill=(120, 140, 165))


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # subtle top band
    d.rectangle([0, 0, W, 8], fill=GOLD)

    # ---- header ----
    d.text((36, 34), "THE WORLD IN ONE PICTURE", font=font(BOLD, 22),
           fill=GOLD)
    d.text((36, 62), "THE WORLD TODAY", font=font(BOLD, 66), fill=INK)
    d.text((36, 136), "Thursday, December 3, 2026",
           font=font(REG, 30), fill=MUTED)
    d.line([36, 182, W - 36, 182], fill=CARD_EDGE, width=2)

    stories = [
        ("ASIA  ·  DIPLOMACY", (178, 84, 58),
         "Kim Jong Un in Beijing",
         "Kim's first state visit to China in 15 years; he tells Xi "
         "that ties with Beijing are his \u201cfirst strategic task\u201d.",
         "Reuters"),
        ("TRAGEDY  ·  MIGRATION", (158, 62, 92),
         "224 dead as migrant boat sinks off Mauritania",
         "Hundreds feared dead after a migrant boat capsizes off "
         "West Africa.",
         "Reuters"),
        ("OBITUARY  ·  BUSINESS", (46, 110, 92),
         "Warren Buffett dies at 96",
         "The Berkshire Hathaway chairman and legendary investor dies, "
         "drawing tributes from financial leaders around the world.",
         "BBC / Reuters"),
        ("USA  ·  DEFENCE", (36, 96, 160),
         "Trump seeks $1.5 trillion military budget",
         "Urges Congress to approve a record $1.5 trillion defence "
         "budget to match China.",
         "Reuters"),
        ("WAR  ·  UKRAINE", (158, 62, 62),
         "Russian strike kills 6 at Kharkiv bus station",
         "A missile hits a bus station in Kharkiv, killing six and "
         "wounding at least 12.",
         "Reuters"),
        ("INDIA  ·  POLITICS", (120, 88, 150),
         "India passes Delimitation Bill",
         "Lok Sabha approves expanding parliament from 790 to 850 seats, "
         "with a 33% quota for women.",
         "NDTV / Reuters"),
    ]

    # ---- 2 x 3 story grid ----
    gx, gy = 36, 196
    cw, ch, gap = 464, 228, 20
    for i, (tag, color, head, summ, src) in enumerate(stories):
        x = gx + (i % 2) * (cw + gap)
        y = gy + (i // 2) * (ch + gap)
        card(d, x, y, cw, ch, tag, color, head, summ, src)

    # ---- footer: also today ----
    fy = gy + 3 * ch + 2 * gap + 12   # 196 + 684 + 40 + 12 = 932
    d.rounded_rectangle([36, fy, W - 36, fy + 68], radius=12, fill=FOOT_BG,
                        outline=CARD_EDGE, width=1)
    d.text((56, fy + 8), "ALSO TODAY", font=font(BOLD, 19), fill=GOLD)
    d.text((56, fy + 34),
           "Michael Caine dies at 93  ·  Germany's \u20ac6.7bn space "
           "defence plan  ·  Israel razes six settler outposts",
           font=font(REG, 18), fill=MUTED)

    img.save("news.png", optimize=True)
    print("saved news.png", img.size)


if __name__ == "__main__":
    main()
