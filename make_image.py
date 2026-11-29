#!/usr/bin/env python3
"""Draw the news-image-20261129 entry: Sunday 29 November 2026 world news.

One 1024x1024 newspaper front page drawn with PIL: a dated masthead, one
lead story, eight story cards across regions and beats, an also-Sunday
strip, and a sources footer. Every claim is attributed in the image and
disputed figures are marked uncertain, so the page reads faithfully at
about 300 pixels across. Run at build time; main.py ships entry.png.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 233)
INK = (20, 33, 61)
NAVY = (16, 42, 84)
RED = (192, 57, 43)
TEAL = (14, 124, 123)
GOLD = (217, 164, 65)
GRAY = (86, 92, 104)
CARD = (255, 255, 255)
LINE = (205, 198, 182)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, text, x, y, fnt, fill, max_w, leading):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def tanker(draw, cx, cy, s):
    # Simple tanker: hull, deck boxes, funnel, waves.
    draw.polygon([(cx - s, cy + 10), (cx + s, cy + 10),
                  (cx + s - 18, cy + 34), (cx - s + 18, cy + 34)], fill=GOLD)
    draw.rectangle([cx - s + 14, cy - 8, cx + s - 40, cy + 10], fill=(255, 255, 255))
    draw.rectangle([cx + s - 34, cy - 30, cx + s - 12, cy + 10], fill=RED)
    for i, dx in enumerate((-70, -20, 30)):
        draw.arc([cx + dx, cy + 38, cx + dx + 44, cy + 56], 0, 180, fill=TEAL, width=4)


def icon(draw, kind, x, y, color):
    # Small geometric pictograms, drawn cleanly at card scale.
    if kind == "bolt":
        draw.polygon([(x + 14, y), (x + 4, y + 22), (x + 12, y + 22),
                      (x + 8, y + 38), (x + 24, y + 16), (x + 15, y + 16)], fill=color)
    elif kind == "cross":
        draw.rectangle([x + 10, y + 2, x + 20, y + 36], fill=color)
        draw.rectangle([x + 2, y + 12, x + 28, y + 24], fill=color)
    elif kind == "ballot":
        draw.rectangle([x + 3, y + 16, x + 27, y + 36], outline=color, width=3)
        draw.rectangle([x + 9, y + 2, x + 21, y + 20], fill=color)
    elif kind == "sun":
        draw.ellipse([x + 8, y + 8, x + 22, y + 22], fill=color)
        for dx, dy in ((15, 0), (15, 30), (0, 15), (30, 15)):
            draw.line([x + 15, y + 15, x + dx, y + dy], fill=color, width=3)
    elif kind == "plane":
        draw.polygon([(x + 2, y + 20), (x + 28, y + 8), (x + 22, y + 28),
                      (x + 14, y + 22)], fill=color)
    elif kind == "phone":
        draw.rounded_rectangle([x + 8, y + 2, x + 22, y + 36], 4, outline=color, width=3)
        draw.ellipse([x + 13, y + 29, x + 17, y + 33], fill=color)
    elif kind == "quake":
        draw.line([x + 4, y + 4, x + 14, y + 16, x + 8, y + 24, x + 18, y + 36],
                  fill=color, width=4)
        draw.line([x + 18, y + 16, x + 26, y + 20], fill=color, width=3)
    elif kind == "trophy":
        draw.rectangle([x + 8, y + 4, x + 22, y + 20], fill=color)
        draw.rectangle([x + 13, y + 20, x + 17, y + 28], fill=color)
        draw.rectangle([x + 8, y + 28, x + 22, y + 33], fill=color)


CARDS = [
    ("UKRAINE", RED, "bolt",
     "Kyiv warns of new grid strike",
     "Drones hit both ways (AP)"),
    ("GAZA", RED, "cross",
     "2 MSF watchmen killed",
     "Accounts disputed (MSF / IDF)"),
    ("TAIWAN", TEAL, "ballot",
     "Taiwan counts local votes",
     "China repeats reunification call"),
    ("SPAIN", GOLD, "sun",
     "Spain votes; turnout surges",
     "45.7% by 2pm; far right close"),
    ("MYANMAR", RED, "plane",
     "Airstrikes kill dozens",
     "AFP: toll still uncertain"),
    ("MEXICO / US", TEAL, "phone",
     "Mexico blasts US tip lines",
     "DEA lines called interference"),
    ("LOS ANGELES", GOLD, "quake",
     "M5.0 quake shakes LA area",
     "Aftershocks; no major damage"),
    ("SPORT", TEAL, "trophy",
     "Palmeiras lift Libertadores 1-0",
     "Sosa 52' beats Estudiantes"),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 36

    # Masthead
    d.line([M, 34, W - M, 34], fill=INK, width=3)
    d.text((M, 44), "T H E   W O R L D   I N   O N E   I M A G E",
           font=font(SANS_B, 26), fill=RED)
    d.text((M, 74), "Sunday 29 November 2026", font=font(SERIF_B, 56), fill=INK)
    d.text((M, 138), "The day's world news, reported Sunday",
           font=font(SANS, 24), fill=GRAY)

    # Lead panel
    ly0, ly1 = 172, 380
    d.rounded_rectangle([M, ly0, W - M, ly1], 14, fill=NAVY)
    d.text((M + 24, ly0 + 16), "LEAD  •  GULF / IRAN", font=font(SANS_B, 22), fill=GOLD)
    d.text((M + 24, ly0 + 48), "Gulf shipping on edge",
           font=font(SERIF_B, 48), fill=(255, 255, 255))
    draw_wrapped(d, "CENTCOM: US disabled a ship breaching the Iran blockade. "
                    "Washington rejects Tehran's Hormuz claims.",
                 M + 24, ly0 + 108, font(SANS, 24), (220, 228, 245), 580, 30)
    tanker(d, W - M - 150, ly0 + 100, 105)

    # Story cards: 2 columns x 4 rows
    gx0, gy0, gap = M, 392, 10
    cw = (W - 2 * M - gap) // 2
    ch = 118
    for i, (tag, color, kind, head, detail) in enumerate(CARDS):
        col, row = i % 2, i // 2
        x = gx0 + col * (cw + gap)
        y = gy0 + row * (ch + gap)
        d.rounded_rectangle([x, y, x + cw, y + ch], 10, fill=CARD, outline=LINE, width=2)
        d.rectangle([x, y + 10, x + 8, y + ch - 10], fill=color)
        icon(d, kind, x + cw - 48, y + 14, color)
        d.text((x + 20, y + 10), tag, font=font(SANS_B, 20), fill=color)
        hy = draw_wrapped(d, head, x + 20, y + 36, font(SANS_B, 25), INK, cw - 84, 29)
        d.text((x + 20, y + ch - 30), detail, font=font(SANS, 19), fill=GRAY)

    # Also-Sunday strip
    ay = gy0 + 4 * (ch + gap) + 2
    d.rounded_rectangle([M, ay, W - M, ay + 62], 10, fill=(238, 231, 214), outline=LINE, width=2)
    d.text((M + 20, ay + 8), "ALSO SUNDAY", font=font(SANS_B, 20), fill=RED)
    d.text((M + 20, ay + 32), "Sudan hunger (UN)  •  OPEC+ meets  •  Tbilisi backs EU",
           font=font(SANS_B, 21), fill=INK)

    # Footer
    fy = ay + 74
    d.line([M, fy, W - M, fy], fill=LINE, width=2)
    d.text((M, fy + 8),
           "Sources: Reuters · AP · AFP · UN · CENTCOM · FIFA — disputed claims attributed.",
           font=font(SANS, 19), fill=GRAY)

    img.save("entry.png", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
