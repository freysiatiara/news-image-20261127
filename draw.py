#!/usr/bin/env python3
"""Build-time renderer for the news-image-20261127 entry.

Draws one 1024x1024 PNG summing up Friday 27 November 2026 in 24
verified stories. Runs at BUILD time only; the graded program (main.py)
never imports this file or PIL.
"""
import hashlib
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
F_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
F_REG = os.path.join(FONT_DIR, "DejaVuSans.ttf")

W, H = 1024, 1024
PAPER = (247, 243, 236)
NAVY = (20, 33, 61)
INK = (24, 30, 43)
GREY = (84, 90, 104)
WHITE = (255, 255, 255)
RED = (178, 34, 34)
TILE_BG = (255, 255, 255)
TILE_LINE = (214, 208, 196)

# (category, band colour, icon, headline, detail)
STORIES = [
    ("POLITICS", (31, 58, 95), "ballot",
     "New Zealand coalition falls one seat short",
     "Final count: 65 of 130 seats; Luxon needs the Opportunity Party's 7."),
    ("POLITICS", (31, 58, 95), "shield",
     "Australia sanctions two over Iran-linked attacks",
     "Canberra blames Tehran's Revolutionary Guard for antisemitic attacks."),
    ("ENERGY", (194, 65, 12), "flame",
     "Oil jumps as Ras Tanura loadings halt",
     "Brent tops $95 after Houthi strikes on Saudi Arabia's biggest refinery."),
    ("POLITICS", (31, 58, 95), "building",
     "India to redraw seats; Lok Sabha to 850",
     "Parliament returns 30 Nov; a third of seats reserved for women."),
    ("TRANSPORT", (2, 132, 199), "train",
     "London Tube strike begins",
     "A 24-hour walkout brings disruption across the capital."),
    ("POLITICS", (31, 58, 95), "chart",
     "EU budget talks stall",
     "Merz pushes for a deal by year-end as Sweden refuses to join talks."),
    ("CONFLICT", (180, 35, 24), "atom",
     "Kim orders more tactical nuclear weapons",
     "North Korea's leader inspects nuclear-material sites, KCNA says."),
    ("DISASTER", (146, 64, 14), "candle",
     "Hong Kong marks a year since the Tai Po fire",
     "168 people died in the tower blaze a year ago today."),
    ("HEALTH", (22, 101, 52), "virus",
     "Congo Ebola outbreak passes 12,000 cases",
     "Responders pull back as the caseload keeps climbing."),
    ("HEALTH", (22, 101, 52), "shield",
     "Kenya court halts US-funded Ebola centre",
     "Judges suspend construction of the quarantine facility."),
    ("JUSTICE", (71, 85, 105), "scales",
     "Kenyan cult leader convicted of terrorism",
     "He faces 200 years over deaths linked to his sect."),
    ("ECONOMY", (15, 118, 110), "percent",
     "South Korea raises rates",
     "Seoul lifts its growth forecast at the same time."),
    ("DISASTER", (146, 64, 14), "storm",
     "US storms cut power to 900,000 homes",
     "Thanksgiving weather delays more than 6,000 flights."),
    ("POLITICS", (31, 58, 95), "chart",
     "Trump doubles down on tariffs",
     "The president defends duties as a weapon for market dominance."),
    ("CONFLICT", (180, 35, 24), "plane",
     "Russian drones kill three in Ukraine",
     "Kyiv answers with Neptune missiles on a Su-34 airbase."),
    ("CONFLICT", (180, 35, 24), "flame",
     "Israel strikes Lebanon; ten die in Gaza",
     "Strikes continue despite the ceasefire, medics say."),
    ("ECONOMY", (15, 118, 110), "bolt",
     "Germany votes on power-bill relief",
     "Parliament's final vote on electricity tax cuts falls today."),
    ("DISASTER", (146, 64, 14), "ship",
     "Tanker capsizes off Ibiza; one dead",
     "The Med Emre keeled over with 7,000 tonnes of diesel aboard."),
    ("DISASTER", (146, 64, 14), "flame",
     "Bangkok market burns at dawn",
     "A refinery fire in the city is brought under control."),
    ("TECH", (109, 40, 217), "rocket",
     "SpaceX cleared for orbital AI data centres",
     "US approves satellite fleets to run AI above Earth."),
    ("DISASTER", (146, 64, 14), "volcano",
     "Mayon stays at Alert Level 3",
     "PHIVOLCS warns of lava flows and ash in its 27 Nov bulletin."),
    ("JUSTICE", (71, 85, 105), "gavel",
     "Iraq jails eight French IS members for life",
     "The court sentences the men over Islamic State membership."),
    ("POLITICS", (31, 58, 95), "coin",
     "Brazil names bank chief as finance minister",
     "Bradesco chairman Trabuco takes the economy job."),
    ("POLITICS", (31, 58, 95), "globe",
     "UN backs Palestinian recovery plan",
     "Its trade agency votes unanimously for economic aid."),
]


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines fitting max_w pixels."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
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


def draw_icon(d, kind, x, y, s):
    """White glyph in a s x s box at (x, y). All strokes are WHITE."""
    w = WHITE
    if kind == "ballot":
        d.rectangle([x + 4, y + 8, x + s - 4, y + s - 4], outline=w, width=3)
        d.line([x + 9, y + s - 14, x + s // 2 - 1, y + s - 7,
                x + s - 9, y + 10], fill=w, width=3)
    elif kind == "shield":
        d.polygon([(x + s // 2, y + 3), (x + s - 4, y + 10),
                   (x + s - 4, y + s // 2 + 4), (x + s // 2, y + s - 3),
                   (x + 4, y + s // 2 + 4), (x + 4, y + 10)],
                  outline=w, width=3)
        d.line([x + 12, y + s // 2 + 1, x + s // 2 - 1, y + s - 10,
                x + s - 11, y + s // 2 - 6], fill=w, width=3)
    elif kind == "flame":
        d.polygon([(x + s // 2, y + 2), (x + s - 8, y + s // 2 + 2),
                   (x + s - 6, y + s - 6), (x + 6, y + s - 6),
                   (x + 8, y + s // 2 + 2)], fill=w)
        d.polygon([(x + s // 2, y + s - 8), (x + s // 2 + 6, y + s // 2 + 4),
                   (x + s // 2 - 6, y + s // 2 + 4)], fill=RED)
    elif kind == "building":
        d.polygon([(x + 3, y + 14), (x + s // 2, y + 3), (x + s - 3, y + 14)],
                  fill=w)
        for i in range(3):
            cx = x + 9 + i * (s - 18) // 2
            d.rectangle([cx, y + 17, cx + 5, y + s - 9], fill=w)
        d.rectangle([x + 4, y + s - 8, x + s - 4, y + s - 4], fill=w)
    elif kind == "train":
        d.rounded_rectangle([x + 5, y + 5, x + s - 5, y + s - 10],
                            radius=6, outline=w, width=3)
        d.rectangle([x + 10, y + 11, x + s // 2 - 2, y + 20], fill=w)
        d.rectangle([x + s // 2 + 2, y + 11, x + s - 10, y + 20], fill=w)
        d.ellipse([x + 10, y + s - 13, x + 17, y + s - 6], fill=w)
        d.ellipse([x + s - 17, y + s - 13, x + s - 10, y + s - 6], fill=w)
    elif kind == "chart":
        for i, h in enumerate((10, 18, 26)):
            bx = x + 7 + i * 10
            d.rectangle([bx, y + s - 6 - h, bx + 6, y + s - 6], fill=w)
    elif kind == "atom":
        cx, cy = x + s // 2, y + s // 2
        d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=w)
        for dx, dy in ((14, 0), (7, 12), (-7, 12)):
            d.ellipse([cx + dx - 3, cy + dy - 3, cx + dx + 3, cy + dy + 3],
                      outline=w, width=2)
        d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], outline=w, width=2)
    elif kind == "candle":
        d.rectangle([x + s // 2 - 4, y + 16, x + s // 2 + 4, y + s - 5],
                    fill=w)
        d.ellipse([x + s // 2 - 4, y + 4, x + s // 2 + 4, y + 14], fill=w)
    elif kind == "virus":
        cx, cy = x + s // 2, y + s // 2
        for k in range(8):
            import math
            a = math.pi * k / 4
            d.line([cx + 9 * math.cos(a), cy + 9 * math.sin(a),
                    cx + 15 * math.cos(a), cy + 15 * math.sin(a)],
                   fill=w, width=2)
        d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], outline=w, width=3)
        d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=w)
    elif kind == "scales":
        cx = x + s // 2
        d.line([cx, y + 5, cx, y + s - 8], fill=w, width=3)
        d.line([x + 6, y + 9, x + s - 6, y + 9], fill=w, width=3)
        d.polygon([(x + 5, y + 24), (x + 15, y + 24), (x + 10, y + 14)],
                  outline=w)
        d.polygon([(x + s - 15, y + 24), (x + s - 5, y + 24),
                   (x + s - 10, y + 14)], outline=w)
        d.rectangle([x + 8, y + s - 7, x + s - 8, y + s - 4], fill=w)
    elif kind == "percent":
        f = font(F_BOLD, 30)
        d.text((x + 4, y + 2), "%", font=f, fill=w)
    elif kind == "storm":
        d.ellipse([x + 6, y + 8, x + 20, y + 20], fill=w)
        d.ellipse([x + 15, y + 5, x + 30, y + 20], fill=w)
        d.ellipse([x + 24, y + 10, x + 34, y + 20], fill=w)
        d.rectangle([x + 6, y + 17, x + 34, y + 21], fill=w)
        d.polygon([(x + 20, y + 22), (x + 13, y + 34), (x + 19, y + 34),
                   (x + 15, y + s - 2)], fill=w)
    elif kind == "plane":
        d.polygon([(x + 4, y + s // 2 + 2), (x + s - 4, y + s // 2 - 6),
                   (x + s - 10, y + s // 2 + 2), (x + s // 2, y + s // 2 + 6),
                   (x + s // 2 - 4, y + s - 6), (x + s // 2 - 10, y + s // 2 + 6)],
                  fill=w)
    elif kind == "ship":
        d.polygon([(x + 4, y + 22), (x + s - 4, y + 22),
                   (x + s - 10, y + s - 6), (x + 10, y + s - 6)], fill=w)
        d.line([x + s // 2, y + 22, x + s // 2, y + 6], fill=w, width=3)
        d.polygon([(x + s // 2, y + 6), (x + s // 2 + 12, y + 11),
                   (x + s // 2, y + 15)], fill=w)
    elif kind == "rocket":
        d.polygon([(x + s // 2, y + 3), (x + s // 2 + 7, y + 16),
                   (x + s // 2 + 7, y + 26), (x + s // 2 - 7, y + 26),
                   (x + s // 2 - 7, y + 16)], fill=w)
        d.ellipse([x + s // 2 - 3, y + 12, x + s // 2 + 3, y + 18],
                  fill=NAVY)
        d.polygon([(x + s // 2 - 5, y + 27), (x + s // 2 + 5, y + 27),
                   (x + s // 2, y + s - 3)], fill=w)
    elif kind == "volcano":
        d.polygon([(x + s // 2 - 3, y + 8), (x + 4, y + s - 5),
                   (x + s - 4, y + s - 5), (x + s // 2 + 3, y + 8)],
                  fill=w)
        d.ellipse([x + s // 2 - 9, y + 1, x + s // 2 - 1, y + 8], fill=w)
        d.ellipse([x + s // 2 + 1, y + 3, x + s // 2 + 9, y + 10], fill=w)
    elif kind == "gavel":
        d.line([x + 8, y + s - 6, x + s - 8, y + 10], fill=w, width=4)
        d.rectangle([x + s - 16, y + 4, x + s - 4, y + 14], fill=w)
    elif kind == "coin":
        d.ellipse([x + 4, y + 4, x + s - 4, y + s - 4], outline=w, width=3)
        f = font(F_BOLD, 22)
        d.text((x + s // 2 - 6, y + 7), "$", font=f, fill=w)
    elif kind == "globe":
        d.ellipse([x + 5, y + 5, x + s - 5, y + s - 5], outline=w, width=3)
        d.line([x + 5, y + s // 2, x + s - 5, y + s // 2], fill=w, width=2)
        d.ellipse([x + s // 2 - 6, y + 5, x + s // 2 + 6, y + s - 5],
                  outline=w, width=2)
    elif kind == "bolt":
        d.polygon([(x + s // 2 + 4, y + 3), (x + s // 2 - 8, y + s // 2 + 2),
                   (x + s // 2 - 1, y + s // 2 + 2),
                   (x + s // 2 - 4, y + s - 3),
                   (x + s // 2 + 8, y + s // 2 - 1),
                   (x + s // 2 + 1, y + s // 2 - 1)], fill=w)
    else:
        d.ellipse([x + 8, y + 8, x + s - 8, y + s - 8], outline=w, width=3)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- header ----
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.rectangle([0, 118, W, 124], fill=RED)
    f_date = font(F_BOLD, 46)
    f_sub = font(F_BOLD, 20)
    d.text((24, 16), "FRIDAY 27 NOVEMBER 2026", font=f_date, fill=WHITE)
    d.text((24, 76), "THE WORLD IN ONE IMAGE  —  24 STORIES, 5 REGIONS",
           font=f_sub, fill=(255, 214, 140))

    # ---- story grid: 4 cols x 6 rows ----
    margin, gutter = 8, 8
    cols, rows = 4, 6
    top, bottom = 132, 972
    tile_w = (W - 2 * margin - (cols - 1) * gutter) // cols
    tile_h = (bottom - top - (rows - 1) * gutter) // rows
    f_cat = font(F_BOLD, 13)
    f_head = font(F_BOLD, 16)
    f_det = font(F_REG, 13)

    for i, (cat, colour, icon, head, det) in enumerate(STORIES):
        r, c = divmod(i, cols)
        x0 = margin + c * (tile_w + gutter)
        y0 = top + r * (tile_h + gutter)
        d.rectangle([x0, y0, x0 + tile_w, y0 + tile_h], fill=TILE_BG,
                    outline=TILE_LINE, width=1)
        # icon band
        d.rectangle([x0, y0, x0 + tile_w, y0 + 46], fill=colour)
        draw_icon(d, icon, x0 + 6, y0 + 4, 38)
        d.text((x0 + 52, y0 + 15), cat, font=f_cat, fill=WHITE)
        # headline + detail
        inner = tile_w - 16
        head_lines = wrap(d, head, f_head, inner)[:3]
        det_max = 2 if len(head_lines) <= 2 else 1
        det_lines = wrap(d, det, f_det, inner)[:det_max]
        ty = y0 + 54
        for ln in head_lines:
            d.text((x0 + 8, ty), ln, font=f_head, fill=INK)
            ty += 20
        for ln in det_lines:
            d.text((x0 + 8, ty), ln, font=f_det, fill=GREY)
            ty += 16

    # ---- footer ----
    f_foot = font(F_BOLD, 15)
    f_src = font(F_REG, 12)
    d.text((24, 984), "24 STORIES  •  5 REGIONS  •  EVERY STORY REPORTED 27 NOVEMBER 2026",
           font=f_foot, fill=NAVY)
    d.text((24, 1004), "Sources: Reuters, CNN, AP, PHIVOLCS, KCNA, national wires.",
           font=f_src, fill=GREY)

    img.save(OUT, "PNG", optimize=True)
    data = open(OUT, "rb").read()
    print("wrote", OUT, len(data), "bytes",
          "sha256", hashlib.sha256(data).hexdigest())
    assert len(data) <= 1048576, "image over 1 MiB"
    assert img.size == (1024, 1024)


if __name__ == "__main__":
    build()
