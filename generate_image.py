#!/usr/bin/env python3
"""Draw the front page for Sunday 29 November 2026.

One 1024x1024 newspaper page: a masthead with the date, a hero story
(Spain's snap election), then five more verified stories from the same
day. Everything is drawn from flat shapes and text with Pillow, so the
output is byte-identical on every run: no randomness, no timestamps,
no network, fixed fonts.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 36
PAPER = (248, 244, 233)
INK = (22, 21, 19)
RED = (164, 31, 36)
NAVY = (31, 58, 95)
GOLD = (201, 162, 39)
GRAY = (107, 101, 92)
PANEL = (239, 231, 211)
RULE = (22, 21, 19)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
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


def para(draw, x, y, text, fnt, max_w, leading, fill=INK):
    """Draw wrapped text; return the y just below the last line."""
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, text, size=19):
    fnt = font(SANS_B, size)
    draw.text((x, y), text, font=fnt, fill=RED)
    return y + size + 8


def headline(draw, x, y, text, fnt, max_w, leading):
    return para(draw, x, y, text, fnt, max_w, leading)


# ---------------------------------------------------------------- pictograms
def ballot_box(draw, x, y, s):
    """A ballot box with a paper going in; s is the box width."""
    # panel is drawn by caller; box body
    bx, by = x + int(0.12 * s), y + int(0.42 * s)
    bw, bh = int(0.76 * s), int(0.46 * s)
    draw.rectangle([bx, by, bx + bw, by + bh], fill=NAVY)
    draw.rectangle([bx - 6, by - 14, bx + bw + 6, by + 2], fill=(24, 46, 76))
    draw.rectangle([bx + int(bw * 0.30), by - 10, bx + int(bw * 0.70), by - 4],
                   fill=(10, 10, 10))
    # ballot paper sliding into the slot, tilted
    px, py = bx + int(bw * 0.42), by - int(0.30 * s)
    paper = [(px, py), (px + int(0.30 * s), py - 12),
             (px + int(0.34 * s), py + int(0.30 * s)),
             (px + int(0.04 * s), py + int(0.32 * s))]
    draw.polygon(paper, fill=(255, 255, 255), outline=INK)
    # red check mark on the paper
    cx, cy = px + int(0.10 * s), py + int(0.10 * s)
    draw.line([(cx, cy + 12), (cx + 12, cy + 24), (cx + 34, cy - 6)],
              fill=RED, width=7)
    # small Spanish flag on the box front: red - gold - red
    fx, fy = bx + bw // 2 - 23, by + bh // 2 - 8
    draw.rectangle([fx, fy, fx + 46, fy + 5], fill=RED)
    draw.rectangle([fx, fy + 5, fx + 46, fy + 11], fill=GOLD)
    draw.rectangle([fx, fy + 11, fx + 46, fy + 16], fill=RED)


def shield(draw, x, y, s):
    """A shield with a star: protection / interception."""
    cx = x + s // 2
    top = y + int(0.08 * s)
    pts = [(cx - int(0.42 * s), top),
           (cx + int(0.42 * s), top),
           (cx + int(0.38 * s), y + int(0.45 * s)),
           (cx, y + int(0.92 * s)),
           (cx - int(0.38 * s), y + int(0.45 * s))]
    draw.polygon(pts, fill=NAVY)
    # star
    sx, sy, r = cx, y + int(0.42 * s), int(0.20 * s)
    star = []
    for i in range(10):
        ang = -90 + i * 36
        rad = r if i % 2 == 0 else int(r * 0.45)
        import math
        star.append((sx + rad * math.cos(math.radians(ang)),
                     sy + rad * math.sin(math.radians(ang))))
    draw.polygon(star, fill=(255, 255, 255))


def tanker(draw, x, y, s):
    """An oil tanker on waves, with a small mine above it."""
    # mine: spiked circle
    mx, my, mr = x + int(0.72 * s), y + int(0.16 * s), int(0.10 * s)
    draw.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=INK)
    import math
    for a in range(0, 360, 45):
        x1 = mx + int((mr - 2) * math.cos(math.radians(a)))
        y1 = my + int((mr - 2) * math.sin(math.radians(a)))
        x2 = mx + int((mr + 12) * math.cos(math.radians(a)))
        y2 = my + int((mr + 12) * math.sin(math.radians(a)))
        draw.line([(x1, y1), (x2, y2)], fill=INK, width=3)
    # hull
    hx, hy = x + int(0.08 * s), y + int(0.52 * s)
    hw, hh = int(0.84 * s), int(0.22 * s)
    draw.polygon([(hx, hy), (hx + hw, hy), (hx + hw - 12, hy + hh),
                  (hx + 12, hy + hh)], fill=(38, 38, 40))
    # containers
    cw = int(0.16 * s)
    cols = [RED, GOLD, NAVY, (90, 90, 90)]
    for i, col in enumerate(cols):
        cx0 = hx + 10 + i * (cw + 4)
        draw.rectangle([cx0, hy - 26, cx0 + cw, hy - 2], fill=col)
    # funnel
    draw.rectangle([hx + hw - 30, hy - 34, hx + hw - 12, hy - 2], fill=RED)
    # waves
    for wy in (hy + hh + 10, hy + hh + 24):
        for k in range(4):
            wx = x + int(0.06 * s) + k * int(0.22 * s)
            draw.arc([wx, wy, wx + int(0.20 * s), wy + 16], 180, 360,
                     fill=NAVY, width=3)


def courthouse(draw, x, y, s):
    """A courthouse: pediment, three columns, steps."""
    # pediment
    draw.polygon([(x + int(0.08 * s), y + int(0.34 * s)),
                  (x + int(0.92 * s), y + int(0.34 * s)),
                  (x + s // 2, y + int(0.06 * s))], fill=NAVY)
    # columns
    for i in range(3):
        cx0 = x + int(0.16 * s) + i * int(0.30 * s)
        draw.rectangle([cx0, y + int(0.38 * s), cx0 + int(0.10 * s),
                        y + int(0.78 * s)], fill=NAVY)
    # base steps
    draw.rectangle([x + int(0.08 * s), y + int(0.78 * s),
                    x + int(0.92 * s), y + int(0.84 * s)], fill=NAVY)
    draw.rectangle([x + int(0.04 * s), y + int(0.86 * s),
                    x + int(0.96 * s), y + int(0.92 * s)], fill=INK)


def pagoda(draw, x, y, s):
    """Tiered temple roofs, dark red, with a gold finial."""
    # base
    draw.rectangle([x + int(0.10 * s), y + int(0.84 * s),
                    x + int(0.90 * s), y + int(0.92 * s)], fill=(70, 22, 20))
    # three roof tiers, widest at the bottom
    tiers = [(0.78, 0.66), (0.58, 0.48), (0.38, 0.30)]
    for (wfrac, yfrac) in tiers:
        tw = int(wfrac * s)
        tx = x + (s - tw) // 2
        ty = y + int(yfrac * s)
        draw.polygon([(tx, ty + 10), (tx + tw, ty + 10),
                      (tx + tw - 10, ty + 22), (tx + 10, ty + 22)],
                     fill=(122, 32, 28))
        bw = int(tw * 0.55)
        bx = x + (s - bw) // 2
        draw.rectangle([bx, ty + 22, bx + bw, ty + 34], fill=(70, 22, 20))
    # gold finial
    cx = x + s // 2
    draw.line([(cx, y + int(0.08 * s)), (cx, y + int(0.28 * s))],
              fill=(70, 22, 20), width=4)
    draw.ellipse([cx - 7, y + int(0.04 * s), cx + 7, y + int(0.14 * s)],
                 fill=GOLD)


def rotation(draw, x, y, s):
    """Two arrows chasing each other in a circle: a rotation deal."""
    import math
    cx, cy, r = x + s // 2, y + int(0.48 * s), int(0.34 * s)
    draw.arc([cx - r, cy - r, cx + r, cy + r], 200, 340, fill=NAVY, width=8)
    draw.arc([cx - r, cy - r, cx + r, cy + r], 20, 160, fill=RED, width=8)
    # arrowheads
    ax, ay = cx + r * math.cos(math.radians(340)), cy + r * math.sin(math.radians(340))
    draw.polygon([(ax, ay - 12), (ax + 18, ay + 4), (ax - 10, ay + 10)],
                 fill=NAVY)
    bx, by = cx + r * math.cos(math.radians(160)), cy + r * math.sin(math.radians(160))
    draw.polygon([(bx, by + 12), (bx - 18, by - 4), (bx + 10, by - 10)],
                 fill=RED)
    # two seats
    draw.ellipse([cx - r - 8, cy - r - 8, cx - r + 8, cy - r + 8], fill=NAVY)
    draw.ellipse([cx + r - 8, cy + r - 8, cx + r + 8, cy + r + 8], fill=RED)


# ---------------------------------------------------------------- page
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    x0, x1 = MARGIN, W - MARGIN

    # ---- masthead
    mast = font(SERIF_B, 62)
    d.text((W // 2, 24), "THE WORLD IN ONE PAGE", font=mast, fill=INK,
           anchor="ma")
    date_f = font(SANS_B, 27)
    d.text((W // 2, 100), "SUNDAY, 29 NOVEMBER 2026", font=date_f, fill=RED,
           anchor="ma")
    d.rectangle([x0, 142, x1, 147], fill=RULE)
    d.rectangle([x0, 151, x1, 153], fill=RED)

    # ---- hero: Spain
    hy = 168
    d.rectangle([x0, hy, x1, hy + 314], outline=(200, 190, 160), width=1)
    # hero panel tint behind pictogram
    d.rectangle([636, hy + 10, 978, hy + 286], fill=PANEL)
    y = kicker(d, x0 + 14, hy + 16, "MADRID · POLITICS", 20)
    y = headline(d, x0 + 14, y, "Spain votes in snap election",
                 font(SERIF_B, 54), 560, 58)
    y = para(d, x0 + 14, y + 8,
             "Conservatives lead the polls — the far right may hold the "
             "balance of power.",
             font(SANS, 24), 560, 30)
    y += 6
    for fact in ("350 deputies and 209 senators elected",
                 "PM Sánchez called the vote after a housing-bill defeat",
                 "Housing and migration topped the campaign"):
        d.text((x0 + 14, y), "•  " + fact, font=font(SANS, 19), fill=INK)
        y += 26
    ballot_box(d, 664, hy + 22, 286)

    # ---- divider
    d.rectangle([x0, 496, x1, 498], fill=RULE)

    # ---- row 2: two half-width stories
    def half_cell(x, w, y, pic, kick, head, body):
        pic(d, x + 8, y + 8, 120)
        tx = x + 140
        yy = kicker(d, tx, y + 12, kick, 17)
        yy = headline(d, tx, yy, head, font(SERIF_B, 29), w - 148, 33)
        para(d, tx, yy + 4, body, font(SANS, 18), w - 148, 24)

    half_cell(x0, 462, 508, shield, "RIYADH · CONFLICT",
              "Pakistan sends troops to Saudi Arabia",
              "Houthi missiles aimed at Riyadh were intercepted; Red Sea "
              "ports threatened. Troop numbers not disclosed.")
    half_cell(524, 464, 508, tanker, "STRAIT OF HORMUZ · ENERGY",
              "Two tankers hit mines in Hormuz",
              "One tanker caught fire; the US says it disabled a ship "
              "breaching its blockade. The rial hit a record low.")
    d.line([(512, 508), (512, 694)], fill=(200, 190, 160), width=1)

    # ---- divider
    d.rectangle([x0, 710, x1, 712], fill=RULE)

    # ---- row 3: three third-width stories
    def third_cell(x, w, y, pic, kick, head, body):
        pic(d, x + (w - 84) // 2, y + 4, 84)
        yy = kicker(d, x + 8, y + 94, kick, 15)
        yy = headline(d, x + 8, yy, head, font(SERIF_B, 25), w - 16, 28)
        para(d, x + 8, yy + 4, body, font(SANS, 16), w - 16, 20)

    third_cell(x0, 306, 724, courthouse, "THE HAGUE · JUSTICE",
               "Duterte's ICC trial begins",
               "Ex-president, 81, faces charges over a drug war that "
               "killed thousands.")
    third_cell(359, 306, 724, pagoda, "MYANMAR · CONFLICT",
               "Airstrikes kill 60+ in Myanmar",
               "Four strikes in three days hit a wedding venue and a "
               "market, witnesses say.")
    third_cell(682, 306, 724, rotation, "JERUSALEM · POLITICS",
               "Netanyahu offers rotation deal",
               "Rival Eisenkot could serve as PM first in a unity "
               "government.")
    d.line([(347, 724), (347, 950)], fill=(200, 190, 160), width=1)
    d.line([(670, 724), (670, 950)], fill=(200, 190, 160), width=1)

    # ---- footer
    d.rectangle([x0, 966, x1, 968], fill=RULE)
    foot = font(SANS, 15)
    d.text((x0, 978),
           "Sources: The Guardian · BBC · Al Jazeera · France 24 · CBS News "
           "· Middle East Eye",
           font=foot, fill=GRAY)
    d.text((x1, 978), "29 NOVEMBER 2026", font=font(SANS_B, 15), fill=GRAY,
           anchor="ra")
    return img


if __name__ == "__main__":
    page = build()
    page.save("entry.png", format="PNG")
    print("saved entry.png", page.size)
