#!/usr/bin/env python3
"""Build entry.png for make.fun news-image-20261203 (refresh 2).

Fresh composition: a 1024x1024 newspaper front page summing up Thursday
3 December 2026 in 61 stories / 22 illustrated panels, drawn with PIL
only, no network, deterministic. Original (pre-29/11) palette sampled
from the 27 Nov entry: warm paper, dark ink, red/blue/teal/gold accents.

Layout (top to bottom): masthead + date, UTC timeline, hero panel
(Hormuz tanker blast), 3 large panels, 6 medium panels, 12 small
tiles, ALSO ON digest (39 items), DATE CHECK footer.
"""
import hashlib
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

# ---- ORIGINAL palette (sampled from the 27 Nov entry) ----
PAPER = (250, 246, 236)
PAPER2 = (244, 238, 224)
INK = (28, 28, 28)
INK2 = (70, 66, 58)
RED = (176, 32, 32)
BLUE = (30, 79, 163)
NAVY = (16, 48, 112)
TEAL = (47, 127, 143)
GOLD = (217, 164, 0)
MAROON = (128, 48, 80)
GREEN = (46, 110, 62)
ORANGE = (214, 110, 20)
SKY = (112, 176, 192)
LIGHT = (218, 214, 205)
RULE = (180, 32, 32)

FD = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FD + "DejaVuSerif-Bold.ttf"
SERIF = FD + "DejaVuSerif.ttf"
SANS_B = FD + "DejaVuSans-Bold.ttf"
SANS = FD + "DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns list of lines fitting width."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill, leading=None, max_lines=None):
    if leading is None:
        leading = fnt.size + 2
    if max_lines is not None:
        lines = lines[:max_lines]
    for i, ln in enumerate(lines):
        draw.text((x, y + i * leading), ln, font=fnt, fill=fill)
    return y + len(lines) * leading


def panel_box(draw, x, y, w, h, bg=PAPER2, border=INK):
    draw.rectangle([x, y, x + w - 1, y + h - 1], fill=bg, outline=border, width=1)


def tag(draw, x, y, label, fill, fnt):
    tw = draw.textlength(label, font=fnt) + 10
    th = fnt.size + 6
    draw.rectangle([x, y, x + tw, y + th], fill=fill)
    draw.text((x + 5, y + 3), label, font=fnt, fill=(255, 255, 255))
    return tw


# ---------------------------------------------------------------- scenes
# Every scene is flat vector-style art drawn with PIL shapes. No text
# inside pictures (avoids garbled lettering); labels sit outside.

def scene_ship(d, x, y, w, h):
    """Oil tanker ablaze in a strait, mine below."""
    sky = (168, 205, 220)
    d.rectangle([x, y, x + w, y + h], fill=sky)
    d.rectangle([x, y + int(h * 0.62), x + w, y + h], fill=(38, 90, 130))
    d.rectangle([x, y + int(h * 0.62), x + w, y + int(h * 0.66)], fill=(120, 170, 200))
    # sun
    d.ellipse([x + w - 46, y + 10, x + w - 14, y + 42], fill=(240, 200, 60))
    # tanker hull
    hy = y + int(h * 0.55)
    d.polygon([(x + 12, hy), (x + w - 12, hy), (x + w - 34, hy + 26),
               (x + 34, hy + 26)], fill=(120, 30, 26))
    d.rectangle([x + 22, hy - 26, x + w - 60, hy], fill=(200, 60, 40))
    d.rectangle([x + 30, hy - 44, x + 70, hy - 26], fill=(240, 230, 210))
    d.rectangle([x + w - 52, hy - 34, x + w - 40, hy - 14], fill=(60, 60, 60))
    # flames
    fx = x + int(w * 0.42)
    for i, (dx, fh, col) in enumerate([(0, 52, (230, 90, 20)), (14, 40, (245, 160, 30)),
                                       (28, 46, (230, 90, 20)), (7, 30, (250, 210, 60))]):
        d.polygon([(fx + dx, hy - 20), (fx + dx + 12, hy - 20 - fh),
                   (fx + dx + 24, hy - 20)], fill=col)
    # smoke
    for i, (dx, dy, r) in enumerate([(0, -70, 12), (16, -84, 15), (34, -96, 12)]):
        d.ellipse([fx + dx, hy - 20 + dy - r, fx + dx + 2 * r, hy - 20 + dy + r],
                  fill=(90, 90, 90))
    # sea mine, spiked circle
    mx, my, mr = x + int(w * 0.82), y + int(h * 0.86), 12
    for ang in range(0, 360, 45):
        import math
        a = math.radians(ang)
        d.line([mx + int(mr * 0.9 * math.cos(a)), my + int(mr * 0.9 * math.sin(a)),
                mx + int((mr + 9) * math.cos(a)), my + int((mr + 9) * math.sin(a))],
               fill=(30, 30, 30), width=3)
    d.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=(30, 30, 30))
    d.ellipse([mx - 4, my - 4, mx + 4, my + 4], fill=(200, 60, 40))


def scene_mall(d, x, y, w, h):
    """Shopping centre with smoke column and drone."""
    d.rectangle([x, y, x + w, y + h], fill=(210, 222, 235))
    d.rectangle([x, y + int(h * 0.72), x + w, y + h], fill=(120, 125, 120))
    bx, by, bw, bh = x + int(w * 0.12), y + int(h * 0.42), int(w * 0.76), int(h * 0.34)
    d.rectangle([bx, by, bx + bw, by + bh], fill=(150, 160, 175))
    d.rectangle([bx, by, bx + bw, by + 10], fill=(90, 100, 115))
    for i in range(5):
        wx = bx + 8 + i * (bw // 5)
        if bh > 26:
            d.rectangle([wx, by + 18, wx + bw // 5 - 12, by + bh - 8], fill=(240, 220, 120))
    # smoke
    for i, (dx, dy, r) in enumerate([(0, 0, 14), (10, -16, 18), (24, -34, 16), (16, -52, 13)]):
        d.ellipse([bx + bw // 2 + dx - r, by + dy - r, bx + bw // 2 + dx + r, by + dy + r],
                  fill=(80, 80, 80))
    # drone silhouette
    dx, dy = x + int(w * 0.72), y + int(h * 0.16)
    d.ellipse([dx - 16, dy - 5, dx + 16, dy + 5], fill=(30, 30, 30))
    d.line([dx - 26, dy - 8, dx + 26, dy - 8], fill=(30, 30, 30), width=2)
    d.line([dx - 26, dy + 8, dx + 26, dy + 8], fill=(30, 30, 30), width=2)


def scene_thermo(d, x, y, w, h):
    """Thermometer breaking a record line, globe below."""
    d.rectangle([x, y, x + w, y + h], fill=(245, 225, 200))
    if h < 40:
        # tiny tile: just the record line and a red bulb
        ry = y + h // 2
        d.line([x + 6, ry, x + w - 6, ry], fill=RED, width=3)
        d.ellipse([x + w // 2 - 8, ry - 8, x + w // 2 + 8, ry + 8], fill=RED)
        return
    # record line
    ry = y + int(h * 0.30)
    d.line([x + 8, ry, x + w - 8, ry], fill=RED, width=3)
    d.text((x + 8, ry - 16), "2.0 C", font=font(SANS_B, 11), fill=RED)
    # thermometer
    tx = x + int(w * 0.5)
    d.rectangle([tx - 9, y + 12, tx + 9, y + h - 30], fill=(255, 255, 255), outline=INK, width=2)
    d.ellipse([tx - 17, y + h - 36, tx + 17, y + h - 4], fill=RED, outline=INK, width=2)
    d.rectangle([tx - 5, y + int(h * 0.22), tx + 5, y + h - 30], fill=RED)
    for i in range(4):
        ty = y + 20 + i * 14
        d.line([tx + 9, ty, tx + 16, ty], fill=INK, width=2)
    # globe
    gx, gy, gr = x + int(w * 0.78), y + int(h * 0.72), 18
    d.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], fill=TEAL, outline=NAVY, width=2)
    d.arc([gx - gr, gy - gr, gx + gr, gy + gr], 200, 340, fill=GREEN, width=4)
    d.arc([gx - gr, gy - gr, gx + gr, gy + gr], 20, 120, fill=GREEN, width=4)


def scene_parliament(d, x, y, w, h):
    """Columned parliament building with dome."""
    d.rectangle([x, y, x + w, y + h], fill=(225, 235, 245))
    d.rectangle([x, y + int(h * 0.78), x + w, y + h], fill=(140, 160, 120))
    cx = x + w // 2
    d.pieslice([cx - 34, y + 8, cx + 34, y + 76], 180, 360, fill=(200, 90, 40))
    d.rectangle([cx - 2, y + 2, cx + 2, y + 12], fill=GOLD)
    bx, by, bw, bh = x + int(w * 0.14), y + int(h * 0.42), int(w * 0.72), int(h * 0.36)
    d.rectangle([bx, by, bx + bw, by + bh], fill=(235, 225, 200), outline=INK, width=2)
    for i in range(5):
        px = bx + 10 + i * ((bw - 20) // 4)
        d.rectangle([px, by + 6, px + 8, by + bh - 6], fill=(180, 160, 120))
    d.polygon([(bx - 8, by), (bx + bw + 8, by), (cx, by - 18)], fill=(200, 90, 40))


def scene_tents(d, x, y, w, h):
    """Flooded tent camp in rain."""
    d.rectangle([x, y, x + w, y + h], fill=(200, 215, 230))
    d.rectangle([x, y + int(h * 0.72), x + w, y + h], fill=(90, 130, 170))
    for i, tx in enumerate([0.14, 0.42, 0.70]):
        bx = x + int(w * tx)
        by = y + int(h * 0.48)
        d.polygon([(bx, by), (bx + 34, by), (bx + 17, by - 26)], fill=(240, 230, 200),
                  outline=INK)
        d.line([bx + 17, by, bx + 17, by + 14], fill=INK, width=2)
    # rain streaks
    for i in range(14):
        rx = x + 8 + (i * 23) % (w - 16)
        ry = y + 8 + (i * 17) % int(h * 0.4)
        d.line([rx, ry, rx - 5, ry + 12], fill=(60, 110, 160), width=2)
    # water waves
    for i in range(3):
        wy = y + int(h * 0.80) + i * 8
        d.arc([x + 10, wy - 6, x + w - 10, wy + 6], 0, 180, fill=(255, 255, 255), width=2)


def scene_mountains(d, x, y, w, h):
    """Himalayan peaks, river, memorial candles."""
    d.rectangle([x, y, x + w, y + h], fill=(215, 228, 240))
    d.polygon([(x, y + h), (x + int(w * 0.28), y + int(h * 0.18)),
               (x + int(w * 0.55), y + h)], fill=(120, 130, 150))
    d.polygon([(x + int(w * 0.28), y + int(h * 0.18)), (x + int(w * 0.42), y + int(h * 0.34)),
               (x + int(w * 0.55), y + int(h * 0.30))], fill=(255, 255, 255))
    d.polygon([(x + int(w * 0.45), y + h), (x + int(w * 0.72), y + int(h * 0.26)),
               (x + w, y + h)], fill=(90, 100, 120))
    d.rectangle([x, y + int(h * 0.82), x + w, y + h], fill=(70, 110, 160))
    for i in range(3):
        cx = x + int(w * (0.2 + i * 0.28))
        d.rectangle([cx, y + h - 16, cx + 5, y + h - 6], fill=(240, 240, 230))
        d.ellipse([cx - 1, y + h - 24, cx + 6, y + h - 15], fill=GOLD)


def scene_chip(d, x, y, w, h):
    """AI chip on a circuit board."""
    d.rectangle([x, y, x + w, y + h], fill=(30, 60, 70))
    cx, cy = x + w // 2, y + h // 2
    for i in range(-2, 3):
        d.line([x + 6, cy + i * 12, cx - 26, cy + i * 12], fill=(90, 180, 150), width=2)
        d.line([cx + 26, cy + i * 12, x + w - 6, cy + i * 12], fill=(90, 180, 150), width=2)
    d.rectangle([cx - 26, cy - 26, cx + 26, cy + 26], fill=(20, 20, 20), outline=GOLD, width=2)
    d.rectangle([cx - 14, cy - 14, cx + 14, cy + 14], fill=TEAL)
    d.text((cx - 6, cy - 9), "AI", font=font(SANS_B, 13), fill=(255, 255, 255))
    for i in range(3):
        d.ellipse([x + 10 + i * 14, y + 10, x + 18 + i * 14, y + 18], fill=GOLD)


def scene_coin(d, x, y, w, h):
    """Bitcoin coin falling on a chart."""
    d.rectangle([x, y, x + w, y + h], fill=(245, 235, 210))
    cx, cy, r = x + int(w * 0.5), y + int(h * 0.42), 26
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD, outline=(160, 110, 0), width=3)
    d.text((cx - 8, cy - 13), "B", font=font(SANS_B, 24), fill=(160, 110, 0))
    pts = [(x + 8, y + h - 14), (x + int(w * 0.3), y + h - 26),
           (x + int(w * 0.55), y + h - 18), (x + w - 8, y + h - 44)]
    d.line(pts, fill=RED, width=3, joint="curve")
    d.polygon([(x + w - 20, y + h - 46), (x + w - 6, y + h - 44), (x + w - 14, y + h - 30)],
              fill=RED)


def scene_ballot(d, x, y, w, h):
    """Ballot box and raised hands."""
    d.rectangle([x, y, x + w, y + h], fill=(225, 235, 245))
    bx, by = x + int(w * 0.32), y + int(h * 0.42)
    d.rectangle([bx, by, bx + 56, by + 40], fill=(240, 240, 235), outline=INK, width=2)
    d.rectangle([bx - 4, by - 8, bx + 60, by], fill=BLUE)
    d.rectangle([bx + 20, by - 22, bx + 36, by - 8], fill=(255, 255, 255), outline=INK)
    for i, hx in enumerate([0.12, 0.78]):
        px = x + int(w * hx)
        d.rectangle([px, y + h - 26, px + 8, y + h - 8], fill=(200, 150, 110))
        d.ellipse([px - 2, y + h - 36, px + 10, y + h - 24], fill=(200, 150, 110))


def scene_train(d, x, y, w, h):
    """Armoured train crossing a bridge."""
    d.rectangle([x, y, x + w, y + h], fill=(220, 230, 235))
    d.rectangle([x, y + int(h * 0.70), x + w, y + h], fill=(140, 150, 140))
    ty = y + int(h * 0.46)
    d.rectangle([x + 8, ty, x + w - 8, ty + 30], fill=(40, 60, 80))
    for i in range(4):
        wx = x + 18 + i * (w // 5)
        d.rectangle([wx, ty + 7, wx + 22, ty + 20], fill=(180, 210, 230))
    d.rectangle([x + 8, ty - 8, x + 30, ty], fill=(40, 60, 80))
    for i in range(6):
        d.line([x + 6 + i * (w // 6), y + int(h * 0.70), x + 6 + i * (w // 6),
                y + int(h * 0.70) + 12], fill=INK, width=2)


def scene_passport(d, x, y, w, h):
    """Passport with a red stamp."""
    d.rectangle([x, y, x + w, y + h], fill=(235, 228, 215))
    px, py, pw, ph = x + int(w * 0.30), y + int(h * 0.18), int(w * 0.40), int(h * 0.64)
    d.rectangle([px, py, px + pw, py + ph], fill=(30, 60, 110), outline=INK, width=2)
    d.ellipse([px + pw // 2 - 12, py + 10, px + pw // 2 + 12, py + 34], fill=GOLD)
    d.line([px + 8, py + 46, px + pw - 8, py + 46], fill=(255, 255, 255), width=2)
    d.line([px + 8, py + 54, px + pw - 8, py + 54], fill=(255, 255, 255), width=2)
    d.ellipse([x + int(w * 0.62), y + int(h * 0.55), x + int(w * 0.92), y + int(h * 0.85)],
              outline=RED, width=3)
    d.text((x + int(w * 0.66), y + int(h * 0.66)), "NO", font=font(SANS_B, 13), fill=RED)


def scene_briefcase(d, x, y, w, h):
    """Briefcase with a rising chart."""
    d.rectangle([x, y, x + w, y + h], fill=(235, 240, 235))
    bx, by = x + int(w * 0.22), y + int(h * 0.40)
    d.rectangle([bx, by, bx + 62, by + 38], fill=(120, 70, 40), outline=INK, width=2)
    d.rectangle([bx + 22, by - 8, bx + 40, by], fill=(120, 70, 40), outline=INK, width=2)
    d.rectangle([bx + 28, by + 14, bx + 34, by + 24], fill=GOLD)
    pts = [(x + 8, y + int(h * 0.30)), (x + int(w * 0.35), y + int(h * 0.22)),
           (x + int(w * 0.6), y + int(h * 0.26)), (x + w - 10, y + 10)]
    d.line(pts, fill=GREEN, width=3, joint="curve")
    d.polygon([(x + w - 22, y + 8), (x + w - 8, y + 10), (x + w - 14, y + 22)], fill=GREEN)


def scene_phone(d, x, y, w, h):
    """Phone with a warning triangle (scam ads)."""
    d.rectangle([x, y, x + w, y + h], fill=(230, 235, 240))
    px, py, pw, ph = x + int(w * 0.36), y + int(h * 0.12), int(w * 0.28), int(h * 0.76)
    d.rounded_rectangle([px, py, px + pw, py + ph], radius=6, fill=(30, 30, 40))
    if ph < 24:
        d.rectangle([px + 3, py + 4, px + pw - 3, py + ph - 3], fill=GOLD)
        return
    d.rectangle([px + 4, py + 12, px + pw - 4, py + ph - 8], fill=(200, 220, 240))
    cx = px + pw // 2
    d.polygon([(cx, py + 22), (cx + 14, py + 46), (cx - 14, py + 46)], fill=GOLD,
              outline=RED)
    d.text((cx - 3, py + 32), "!", font=font(SANS_B, 12), fill=RED)


def scene_atom(d, x, y, w, h):
    """Atom: nuclear deterrence pact."""
    d.rectangle([x, y, x + w, y + h], fill=(225, 232, 245))
    cx, cy = x + w // 2, y + h // 2
    for ang in (0, 60, 120):
        import math
        a = math.radians(ang)
        d.ellipse([cx - 34, cy - 13, cx + 34, cy + 13], outline=NAVY, width=2)
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=RED)
    d.rectangle([x + 8, y + 8, x + 26, y + 20], fill=BLUE)
    d.rectangle([x + w - 26, y + 8, x + w - 8, y + 20], fill=RED)


def scene_shield(d, x, y, w, h):
    """Shield with olive branch: stabilisation force."""
    d.rectangle([x, y, x + w, y + h], fill=(230, 238, 230))
    cx, cy = x + w // 2, y + int(h * 0.48)
    d.polygon([(cx - 26, cy - 24), (cx + 26, cy - 24), (cx + 26, cy + 4),
               (cx, cy + 30), (cx - 26, cy + 4)], fill=BLUE, outline=NAVY, width=2)
    d.line([cx - 12, cy - 10, cx + 12, cy + 12], fill=(255, 255, 255), width=3)
    d.ellipse([cx - 3, cy - 2, cx + 3, cy + 4], fill=(255, 255, 255))
    for i in range(3):
        ly = y + h - 14 - i * 6
        d.ellipse([x + 10 + i * 8, ly - 3, x + 18 + i * 8, ly + 3], fill=GREEN)


def scene_tower(d, x, y, w, h):
    """Power plant towers retaken."""
    d.rectangle([x, y, x + w, y + h], fill=(225, 228, 235))
    for i, tx in enumerate([0.18, 0.48]):
        bx = x + int(w * tx)
        d.polygon([(bx, y + h - 10), (bx + 10, y + int(h * 0.30)), (bx + 30, y + int(h * 0.30)),
                   (bx + 40, y + h - 10)], fill=(160, 165, 175), outline=INK)
    d.rectangle([x + int(w * 0.72), y + int(h * 0.55), x + int(w * 0.84), y + h - 10],
                fill=(120, 130, 145))
    d.line([x + 8, y + int(h * 0.22), x + w - 8, y + int(h * 0.22)], fill=GOLD, width=3)


def scene_bolt(d, x, y, w, h):
    """Capitol dome with lightning bolt: energy law."""
    d.rectangle([x, y, x + w, y + h], fill=(235, 230, 215))
    cx = x + w // 2
    d.pieslice([cx - 22, y + 10, cx + 22, y + 54], 180, 360, fill=(200, 90, 40))
    d.rectangle([x + int(w * 0.2), y + int(h * 0.55), x + int(w * 0.8), y + int(h * 0.62)],
                fill=(235, 225, 200), outline=INK)
    d.polygon([(cx + 6, y + 12), (cx - 8, y + 38), (cx + 2, y + 38), (cx - 6, y + 62),
               (cx + 10, y + 34), (cx, y + 34)], fill=GOLD)


def scene_rocket(d, x, y, w, h):
    """Spacecraft flying past a planet."""
    d.rectangle([x, y, x + w, y + h], fill=(20, 30, 60))
    for i in range(12):
        sx = x + (i * 37) % w
        sy = y + (i * 23) % h
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(255, 255, 255))
    gx, gy, gr = x + int(w * 0.72), y + int(h * 0.68), 20
    d.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], fill=(200, 120, 60), outline=GOLD, width=2)
    d.ellipse([gx - gr - 8, gy - 4, gx + gr + 8, gy + 4], outline=GOLD, width=2)
    rx, ry = x + int(w * 0.30), y + int(h * 0.30)
    d.polygon([(rx, ry - 18), (rx + 12, ry + 10), (rx, ry + 4), (rx - 12, ry + 10)],
              fill=(240, 240, 240))
    d.polygon([(rx - 8, ry + 10), (rx, ry + 22), (rx + 8, ry + 10)], fill=ORANGE)


def scene_quake(d, x, y, w, h):
    """Cracked ground and seismograph line."""
    d.rectangle([x, y, x + w, y + h], fill=(240, 235, 220))
    d.polygon([(x, y + int(h * 0.62)), (x + int(w * 0.3), y + int(h * 0.55)),
               (x + int(w * 0.42), y + int(h * 0.68)), (x + int(w * 0.6), y + int(h * 0.58)),
               (x + w, y + int(h * 0.66)), (x + w, y + h), (x, y + h)], fill=(150, 120, 90))
    d.line([x + 6, y + int(h * 0.30), x + int(w * 0.3), y + int(h * 0.30),
            x + int(w * 0.38), y + int(h * 0.14), x + int(w * 0.46), y + int(h * 0.34),
            x + int(w * 0.54), y + int(h * 0.22), x + w - 6, y + int(h * 0.30)],
           fill=RED, width=3, joint="curve")


def scene_chess(d, x, y, w, h):
    """Chess board, drawn game."""
    d.rectangle([x, y, x + w, y + h], fill=(235, 225, 205))
    s = min(w, h) - 16
    ox, oy = x + (w - s) // 2, y + (h - s) // 2
    cell = s // 4
    for r in range(4):
        for c in range(4):
            if (r + c) % 2 == 0:
                d.rectangle([ox + c * cell, oy + r * cell, ox + (c + 1) * cell,
                             oy + (r + 1) * cell], fill=(120, 90, 60))
    d.ellipse([ox + cell // 2, oy + cell // 2, ox + cell + cell // 2, oy + cell + cell // 2],
              fill=(255, 255, 255), outline=INK, width=2)
    d.ellipse([ox + 2 * cell + cell // 2, oy + 2 * cell + cell // 2,
               ox + 3 * cell + cell // 2, oy + 3 * cell + cell // 2],
              fill=(30, 30, 30), outline=INK, width=2)


def scene_flag(d, x, y, w, h):
    """Flag on a pole: Brazil security law (green/yellow)."""
    d.rectangle([x, y, x + w, y + h], fill=(230, 238, 230))
    px = x + int(w * 0.18)
    d.line([px, y + 8, px, y + h - 8], fill=INK, width=3)
    d.polygon([(px, y + 10), (px + int(w * 0.62), y + 10), (px + int(w * 0.62), y + int(h * 0.5)),
               (px, y + int(h * 0.5))], fill=(0, 140, 60))
    d.polygon([(px + int(w * 0.12), y + int(h * 0.16)), (px + int(w * 0.5), y + int(h * 0.30)),
               (px + int(w * 0.12), y + int(h * 0.44))], fill=(250, 210, 0))
    d.ellipse([px + int(w * 0.26), y + int(h * 0.22), px + int(w * 0.38), y + int(h * 0.38)],
              fill=BLUE)


SCENES = {
    "ship": scene_ship, "mall": scene_mall, "thermo": scene_thermo,
    "parliament": scene_parliament, "tents": scene_tents,
    "mountains": scene_mountains, "chip": scene_chip, "coin": scene_coin,
    "ballot": scene_ballot, "train": scene_train, "passport": scene_passport,
    "briefcase": scene_briefcase, "phone": scene_phone, "atom": scene_atom,
    "shield": scene_shield, "tower": scene_tower, "bolt": scene_bolt,
    "rocket": scene_rocket, "quake": scene_quake, "chess": scene_chess,
    "flag": scene_flag,
}


def draw_scene(name, d, x, y, w, h):
    """Render a scene into a temp image and paste it: clips any drawing
    that would spill past the scene box (small tiles)."""
    tmp = Image.new("RGB", (max(w, 1), max(h, 1)), PAPER)
    td = ImageDraw.Draw(tmp)
    SCENES[name](td, 0, 0, max(w, 1), max(h, 1))
    d._image.paste(tmp, (x, y))

# ---------------------------------------------------------------- stories
# All stories happened, or were first reported, on Thursday 3 December
# 2026 (cross-checked 2026-12-04 against Just Security Early Edition,
# Morningstar/Dow Jones, Investopedia, newsbyagents.com round-up, AP /
# Reuters wires). Wording stays faithful: allegations are labelled as
# allegations, preliminary data as preliminary.

HERO = {
    "kicker": "STRAIT OF HORMUZ  ·  IRAN WAR",
    "headline": "TANKER ABLAZE AFTER BLAST IN THE STRAIT OF HORMUZ",
    "body": [
        "Iran's Revolutionary Guards say an oil tanker exploded and",
        "caught fire after striking a sea mine as it tried to leave",
        "the strait by what Tehran calls an unauthorised southern",
        "route, under the cover of US military aircraft.",
        "Washington says it has seen no proof of a mine so far.",
    ],
    "chips": ["TANKER ON FIRE", "IRGC: SEA MINE", "US: NO PROOF YET"],
}

TIER2 = [
    {"scene": "mall", "tag": "EUROPE · WAR", "color": RED,
     "headline": "RUSSIAN DRONE HITS KYIV SHOPPING MALL, KILLING FOUR",
     "body": "Daytime strike on the Oasis mall in Obolon, minutes after an all-clear. 30+ hurt."},
    {"scene": "thermo", "tag": "WORLD · CLIMATE", "color": ORANGE,
     "headline": "NOVEMBER PASSES 2°C FOR THE FIRST TIME",
     "body": "Preliminary Copernicus data: November 2.05°C above pre-industrial — a first."},
    {"scene": "parliament", "tag": "ASIA · PARLIAMENT", "color": BLUE,
     "headline": "INDIA VOTES TO ENLARGE PARLIAMENT TO 850 SEATS",
     "body": "Rajya Sabha backs the bills 177–65; the lower house may grow before 2029."},
]

TIER3 = [
    {"scene": "tents", "tag": "MIDDLE EAST", "color": TEAL,
     "headline": "WINTER STORM FLOODS GAZA CAMPS",
     "body": "20,000+ tents damaged; 4,902 families hit."},
    {"scene": "mountains", "tag": "ASIA · DISASTER", "color": NAVY,
     "headline": "NEPAL DECLARES 3,915 FLOOD MISSING DEAD",
     "body": "August flood toll rises to 5,366."},
    {"scene": "chip", "tag": "AMERICAS · TECH", "color": BLUE,
     "headline": "SENATE GRILLS NVIDIA CHIEF ON CHIPS",
     "body": "Huang vows probe into China diversion."},
    {"scene": "coin", "tag": "MARKETS · CRYPTO", "color": GOLD,
     "headline": "BITCOIN TUMBLES ~14% ON NSA WARNING",
     "body": "Bitcoin near $52,000, lowest since 2024."},
    {"scene": "ballot", "tag": "ISRAEL · POLITICS", "color": MAROON,
     "headline": "EISENKOT BID TO OUST NETANYAHU GAINS",
     "body": "Six MPs back the PM-elect as deadline nears."},
    {"scene": "train", "tag": "ASIA · N. KOREA", "color": NAVY,
     "headline": "KIM WRAPS THREE-DAY CHINA VISIT",
     "body": "Tours Tianjin port, then takes train home."},
]

TIER4 = [
    {"scene": "passport", "tag": "EUROPE", "color": BLUE,
     "headline": "EU CURBS RUSSIAN VISAS",
     "body": "Eight-step plan cuts non-essential travel."},
    {"scene": "briefcase", "tag": "US ECONOMY", "color": GREEN,
     "headline": "JOBLESS CLAIMS AT 1969 LOW",
     "body": "Weekly filings fall to 181,000."},
    {"scene": "phone", "tag": "EU · TECH", "color": MAROON,
     "headline": "BRUSSELS FAULTS META",
     "body": "Commission: Meta failed to curb AI scam ads."},
    {"scene": "atom", "tag": "EUROPE", "color": NAVY,
     "headline": "DENMARK JOINS FRANCE PACT",
     "body": "Nuclear deterrence pact signed in Paris."},
    {"scene": "shield", "tag": "GAZA", "color": TEAL,
     "headline": "GAZA FORCE IN 60 DAYS",
     "body": "Stabilisation force deployment takes shape."},
    {"scene": "tower", "tag": "CARIBBEAN", "color": ORANGE,
     "headline": "HAITI RETAKES POWER PLANT",
     "body": "Haitian, Salvadoran troops secure facility."},
    {"scene": "bolt", "tag": "US POLITICS", "color": GOLD,
     "headline": "TRUMP SIGNS PERMIT LAW",
     "body": "Bipartisan energy permitting overhaul."},
    {"scene": "mall", "tag": "MIDDLE EAST", "color": RED,
     "headline": "HOUTHI DEBRIS HITS RIYADH",
     "body": "Missile debris strikes a tower; four hurt."},
    {"scene": "rocket", "tag": "SPACE", "color": NAVY,
     "headline": "EUROPA CLIPPER FLYBY",
     "body": "NASA probe passes ~3,200 km off Africa."},
    {"scene": "quake", "tag": "OCEANIA", "color": ORANGE,
     "headline": "M5.3 QUAKE IN QUEENSLAND",
     "body": "Tremor off Mackay rattles 1,700 km of coast."},
    {"scene": "chess", "tag": "SPORT", "color": MAROON,
     "headline": "CHESS: GAME 8 DRAWN",
     "body": "Sindarov leads champion Gukesh 5–3."},
    {"scene": "flag", "tag": "AMERICAS", "color": GREEN,
     "headline": "BRAZIL SECURITY LAW",
     "body": "Congress passes policing, anti-gang laws."},
]

# ALSO ON: one line each, three columns. Every item verified in the
# same 3 Dec 2026 round-ups as the panels above.
ALSO_ON = [
    "US cuts Pakistani bank UBL off dollar access",
    "Army review: Port Shuaiba raid killed six",
    "Nvidia chips trained satellite AI — CNBC",
    "Germany summons Russian envoy over Kyiv blast",
    "UK, France reject 'fake' Kaliningrad call",
    "Le Pen: would reverse Palestine recognition",
    "Nobel Peace Prize head Frydnes removed",
    "Trump: Nobel chair ouster shows bias",
    "Gonzalez returns to Venezuela from exile",
    "China moves US scholar Min Zin to detention",
    "Top State Dept lawyer quits in under 6 months",
    "Wall St mixed: Nasdaq +0.3%, Dow +0.2%",
    "Brent crude falls 2.5% to $92.94",
    "Yen near 161 per dollar; US-Japan FX talks",
    "US services PMI 55.8; layoffs hit 75,321",
    "EU summer weather losses top $120bn",
    "FAO: farm output up 62%, 645m still hungry",
    "UK to ban ransom payments by public bodies",
    "Canada export system offline after AI attack",
    "UK probes suspected AI attack on pensions",
    "Google launches Gemini 4 Live, '3x faster'",
    "Spotify Wrapped: Bad Bunny tops, fifth time",
    "BHP & Lundin approve $8.7bn copper mine",
    "US Supreme Court split on assault-weapons bans",
    "Syria declared eligible for US military aid",
    "Canada services PMI 47.7, sixth month down",
    "Texas mosques set on fire; hate blamed",
    "Billionaires pass 3,000; wealth near $20tn",
    "Kushner sues Simon & Schuster over book",
    "Rubio: Russia 'not serious' on peace deal",
    "China cyber stocks surge on security fears",
    "Nepal unveils Kathmandu Valley Vision 2040",
    "M5.5 quake strikes Turkey's Corum province",
    "Tanvi Sharma reaches Guwahati Masters last 16",
    "Indian boxers reach World Boxing Cup finals",
    "CISA orders patch of exploited server flaw",
    "Salesforce: Agentforce grows, outlook lags",
    "Cloudflare, Palo Alto jump on NSA warning",
    "Int'l Day of Persons with Disabilities marked",
]

# ---------------------------------------------------------------- page
def fit_font(draw, text, path, size, width):
    """Largest font size <= size that fits text on one line."""
    while size > 7:
        f = font(path, size)
        if draw.textlength(text, font=f) <= width:
            return f
        size -= 1
    return font(path, 7)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 16  # side margin

    # ---- masthead ----
    d.rectangle([0, 0, W, 4], fill=RED)
    f_title = font(SERIF_B, 46)
    title = "THE WORLD IN ONE IMAGE"
    tw = d.textlength(title, font=f_title)
    d.text(((W - tw) / 2, 10), title, font=f_title, fill=INK)
    f_sub = font(SANS_B, 16)
    sub = "THURSDAY  3  DECEMBER  2026"
    sw = d.textlength(sub, font=f_sub)
    d.text(((W - sw) / 2, 60), sub, font=f_sub, fill=RED)
    d.line([M, 84, W - M, 84], fill=INK, width=2)
    d.line([M, 87, W - M, 87], fill=INK, width=1)

    # ---- UTC timeline: the day as it unfolded ----
    y0 = 92
    f_tl = font(SANS_B, 11)
    d.text((M, y0), "THE DAY, HOUR BY HOUR  ·  UTC", font=f_tl, fill=INK2)
    ty = y0 + 16
    d.line([M, ty, W - M, ty], fill=INK, width=2)
    f_tick = font(SANS, 9)
    for hr in (0, 4, 8, 12, 16, 20, 24):
        tx = M + (W - 2 * M) * hr / 24
        d.line([tx, ty - 4, tx, ty + 4], fill=INK, width=2)
        lab = f"{hr:02d}:00"
        d.text((tx - d.textlength(lab, font=f_tick) / 2, ty + 6), lab,
               font=f_tick, fill=INK2)
    # story dots in rough morning -> night order; labels under the ticks
    dots = [(1.5, "KYIV MALL HIT"), (5.5, "NEPAL TOLL"),
            (9.5, "INDIA VOTE"), (13.0, "GAZA STORM"),
            (16.5, "NVIDIA HEARING"), (19.5, "BITCOIN SLIDE"),
            (21.5, "WALL ST CLOSE")]
    f_dot = font(SANS_B, 8)
    for hr, lab in dots:
        tx = M + (W - 2 * M) * hr / 24
        d.ellipse([tx - 4, ty - 4, tx + 4, ty + 4], fill=RED, outline=(255, 255, 255))
        lw = d.textlength(lab, font=f_dot)
        d.text((tx - lw / 2, ty + 17), lab, font=f_dot, fill=RED)

    # ---- hero: Hormuz tanker ----
    hy, hh = 138, 254
    panel_box(d, M, hy, W - 2 * M, hh, bg=PAPER2)
    img_w = 470
    draw_scene("ship", d, M + 1, hy + 1, img_w, hh - 2)
    d.line([M + img_w + 1, hy, M + img_w + 1, hy + hh], fill=INK, width=1)
    tx = M + img_w + 18
    tw2 = W - M - tx
    f_kick = font(SANS_B, 13)
    d.text((tx, hy + 12), HERO["kicker"], font=f_kick, fill=RED)
    f_h = font(SERIF_B, 28)
    hl = wrap(d, HERO["headline"], f_h, tw2)
    text_block(d, tx, hy + 34, hl, f_h, INK, leading=31, max_lines=3)
    f_b = font(SANS, 14)
    by = hy + 34 + 3 * 31 + 8
    text_block(d, tx, by, HERO["body"], f_b, INK2, leading=17)
    # fact chips
    cy = hy + hh - 28
    cx = tx
    f_chip = font(SANS_B, 11)
    for c in HERO["chips"]:
        cx += tag(d, cx, cy, c, RED, f_chip) + 8

    # ---- tier 2: three large panels ----
    y2, h2 = 402, 142
    pw2 = (W - 2 * M - 2 * 10) // 3
    for i, s in enumerate(TIER2):
        px = M + i * (pw2 + 10)
        panel_box(d, px, y2, pw2, h2)
        ih = 68
        draw_scene(s["scene"], d, px + 1, y2 + 1, pw2 - 2, ih)
        d.line([px, y2 + ih + 1, px + pw2, y2 + ih + 1], fill=INK, width=1)
        f_t = font(SANS_B, 10)
        d.text((px + 6, y2 + ih + 4), s["tag"], font=f_t, fill=s["color"])
        f_h2 = font(SANS_B, 13)
        hl = wrap(d, s["headline"], f_h2, pw2 - 12)
        ty2 = y2 + ih + 19
        text_block(d, px + 6, ty2, hl, f_h2, INK, leading=14, max_lines=2)
        f_b2 = font(SANS, 10)
        bl = wrap(d, s["body"], f_b2, pw2 - 12)
        text_block(d, px + 6, ty2 + 2 * 14 + 2, bl, f_b2, INK2, leading=11,
                   max_lines=2)

    # ---- tier 3: six medium panels, one row ----
    y3, h3 = 552, 124
    pw3 = (W - 2 * M - 5 * 8) // 6
    for i, s in enumerate(TIER3):
        px = M + i * (pw3 + 8)
        panel_box(d, px, y3, pw3, h3)
        ih = 52
        draw_scene(s["scene"], d, px + 1, y3 + 1, pw3 - 2, ih)
        d.line([px, y3 + ih + 1, px + pw3, y3 + ih + 1], fill=INK, width=1)
        f_t = font(SANS_B, 9)
        d.text((px + 5, y3 + ih + 4), s["tag"], font=f_t, fill=s["color"])
        f_h3 = font(SANS_B, 11)
        hl = wrap(d, s["headline"], f_h3, pw3 - 10)
        ty3 = y3 + ih + 17
        text_block(d, px + 5, ty3, hl, f_h3, INK, leading=12, max_lines=2)
        f_b3 = font(SANS, 9)
        bl = wrap(d, s["body"], f_b3, pw3 - 10)
        text_block(d, px + 5, ty3 + 2 * 12 + 1, bl, f_b3, INK2, leading=11,
                   max_lines=2)

    # ---- tier 4: twelve small tiles, two rows ----
    y4, h4 = 684, 62
    pw4 = (W - 2 * M - 5 * 8) // 6
    for i, s in enumerate(TIER4):
        row, col = divmod(i, 6)
        px = M + col * (pw4 + 8)
        py = y4 + row * (h4 + 8)
        panel_box(d, px, py, pw4, h4)
        ih = 26
        draw_scene(s["scene"], d, px + 1, py + 1, pw4 - 2, ih)
        d.line([px, py + ih + 1, px + pw4, py + ih + 1], fill=INK, width=1)
        f_h4 = fit_font(d, s["headline"], SANS_B, 10, pw4 - 8)
        d.text((px + 4, py + ih + 3), s["headline"], font=f_h4, fill=INK)
        f_b4 = font(SANS, 9)
        bl = wrap(d, s["body"], f_b4, pw4 - 8)
        text_block(d, px + 4, py + ih + 15, bl, f_b4, INK2, leading=10,
                   max_lines=2)

    # ---- ALSO ON digest ----
    ya = 824
    d.line([M, ya, W - M, ya], fill=RED, width=2)
    f_ao = font(SANS_B, 13)
    d.text((M, ya + 6), "ALSO ON — THURSDAY 3 DECEMBER 2026", font=f_ao, fill=RED)
    f_n = font(SANS, 10)
    cols = 3
    cw = (W - 2 * M) // cols
    rows = (len(ALSO_ON) + cols - 1) // cols
    for i, item in enumerate(ALSO_ON):
        col, row = divmod(i, rows)
        ix = M + col * cw
        iy = ya + 26 + row * 11
        num = f"{i + 1}."
        d.text((ix, iy), num, font=f_n, fill=RED)
        nw = d.textlength(num + " ", font=f_n)
        # trim at a word boundary to fit the column
        txt = item
        while txt and d.textlength(txt, font=f_n) > cw - nw - 6:
            txt = txt.rsplit(" ", 1)[0] if " " in txt else txt[:-1]
        d.text((ix + nw, iy), txt, font=f_n, fill=INK)

    # ---- footer: DATE CHECK ----
    yf = 992
    d.line([M, yf, W - M, yf], fill=INK, width=2)
    f_f = font(SANS_B, 11)
    d.text((M, yf + 6),
           "DATE CHECK — THURSDAY 3 DECEMBER 2026: every story on this page happened,",
           font=f_f, fill=INK)
    d.text((M, yf + 19),
           "or was first reported, on this day. Sources: Reuters · AP · BBC · Just Security · Copernicus · Morningstar.",
           font=f_f, fill=INK2)
    return img


def main():
    img = build()
    out = "entry.png"
    img.save(out, optimize=True)
    import os
    size = os.path.getsize(out)
    md5 = hashlib.md5(open(out, "rb").read()).hexdigest()
    stories = 1 + len(TIER2) + len(TIER3) + len(TIER4) + len(ALSO_ON)
    panels = 1 + len(TIER2) + len(TIER3) + len(TIER4)
    print(f"size={img.size} bytes={size} md5={md5}")
    print(f"stories={stories} panels={panels} also_on={len(ALSO_ON)}")
    assert img.size == (1024, 1024), "wrong size"
    assert size <= 1048576, "over 1 MiB"
    print("GATE OK: 1024x1024, <=1MiB")


if __name__ == "__main__":
    main()
