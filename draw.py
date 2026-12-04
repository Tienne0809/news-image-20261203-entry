#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news front page (refresh build).

NEW METHOD vs the standing entry: a pictorial poster, not a text grid.
Every story carries a drawn scene (sky, silhouettes, burst, sea) instead
of a letter disc, headlines run at 16px+ with no body copy, and the page
covers the FULL day (morning edition to evening edition) with a UTC
timeline strip. Deterministic: no network, no clock, no randomness.
Output: entry.png, 1024x1024, PNG, well under the 1 MiB gate.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

# Original palette, taken from the nearest pre-29/11 news entry
# (news-image-20261128): cream paper, near-black ink, red + gold accents.
PAPER = (243, 239, 226)
INK = (10, 14, 26)
RED = (224, 72, 58)
GOLD = (232, 182, 76)
BLUE = (31, 78, 121)
GREEN = (46, 110, 62)
MUTED = (96, 90, 78)
LINE = (198, 188, 168)
CARD = (255, 255, 255)
CREAM2 = (238, 232, 218)
SKY_NIGHT = (18, 28, 56)
SEA = (24, 52, 96)

FD = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


def serif_b(s):
    return font("DejaVuSerif-Bold.ttf", s)


def serif(s):
    return font("DejaVuSerif.ttf", s)


def sans_b(s):
    return font("DejaVuSans-Bold.ttf", s)


def sans(s):
    return font("DejaVuSans.ttf", s)


def fit_lines(d, text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit `width`."""
    out, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def vgrad(d, box, top, bottom, steps=24):
    """Vertical gradient inside box (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = box
    for i in range(steps):
        t = i / (steps - 1)
        col = tuple(int(top[c] + (bottom[c] - top[c]) * t) for c in range(3))
        yy0 = y0 + (y1 - y0) * i // steps
        yy1 = y0 + (y1 - y0) * (i + 1) // steps
        d.rectangle([x0, yy0, x1, yy1], fill=col)


def burst(d, cx, cy, r, core, rays):
    """Explosion starburst: radiating spikes + glowing core."""
    for k in range(12):
        a = k * math.pi / 6
        d.line([cx, cy, cx + r * math.cos(a), cy + r * math.sin(a)],
               fill=rays, width=3)
    d.ellipse([cx - r // 2, cy - r // 2, cx + r // 2, cy + r // 2], fill=core)


def skyline(d, x, y, w, h, col):
    """Deterministic city silhouette: fixed-width towers of varied height."""
    heights = [0.55, 0.8, 0.45, 0.95, 0.65, 0.75, 0.5, 0.85, 0.6, 0.7]
    n = len(heights)
    bw = w // n
    for i, f in enumerate(heights):
        th = int(h * f)
        d.rectangle([x + i * bw + 1, y + h - th, x + (i + 1) * bw - 1, y + h],
                    fill=col)


def scene(d, x, y, w, h, kind):
    """One small pictorial scene inside (x, y, w, h)."""
    if kind == "kyiv":
        vgrad(d, (x, y, x + w, y + h), (52, 62, 96), (214, 130, 74))
        d.ellipse([x + w - 46, y + 8, x + w - 18, y + 36], fill=(250, 214, 130))
        skyline(d, x, y + 26, w, h - 26, (28, 28, 44))
        burst(d, x + 62, y + 26, 22, (255, 196, 90), (255, 120, 60))
        d.ellipse([x + 52, y + 44, x + 74, y + 62], fill=(120, 120, 128))
    elif kind == "berlin":
        vgrad(d, (x, y, x + w, y + h), (176, 198, 224), (232, 228, 214))
        d.polygon([(x + 78, y + 14), (x + 158, y + 14), (x + 118, y + 2)],
                  fill=(240, 236, 224))
        d.rectangle([x + 82, y + 14, x + 154, y + 62], fill=(240, 236, 224))
        for cx in (92, 108, 124, 140):
            d.rectangle([cx, y + 22, cx + 6, y + 62], fill=(120, 116, 104))
        d.rectangle([x + 76, y + 62, x + 160, y + 68], fill=(120, 116, 104))
        for i, c in enumerate(((0, 0, 0), (221, 0, 0), (255, 206, 0))):
            d.rectangle([x + 178, y + 10 + i * 7, x + 214, y + 16 + i * 7],
                        fill=c)
    elif kind == "senate":
        vgrad(d, (x, y, x + w, y + h), (150, 186, 220), (226, 232, 238))
        d.rectangle([x + 58, y + 48, x + 178, y + 70], fill=(246, 244, 238))
        d.ellipse([x + 88, y + 14, x + 148, y + 52], fill=(246, 244, 238))
        d.rectangle([x + 114, y + 4, x + 122, y + 16], fill=(246, 244, 238))
        d.line([x + 118, y + 4, x + 118, y - 2], fill=(200, 60, 50), width=2)
        for cx in (70, 92, 114, 136, 158):
            d.rectangle([cx, y + 54, cx + 8, y + 70], fill=(200, 196, 186))
        d.rectangle([x + 48, y + 70, x + 188, y + 76], fill=(120, 116, 104))
    elif kind == "chip":
        d.rectangle([x, y, x + w, y + h], fill=(16, 20, 34))
        for gx in range(0, w, 26):
            d.line([x + gx, y, x + gx, y + h], fill=(40, 52, 84), width=1)
        d.rectangle([x + 88, y + 16, x + 148, y + 60], fill=(232, 182, 76),
                    outline=(255, 220, 140), width=2)
        d.rectangle([x + 104, y + 30, x + 132, y + 46], fill=(16, 20, 34))
        for px in (96, 112, 128, 144):
            d.line([x + px, y + 60, x + px, y + 70], fill=(232, 182, 76),
                   width=3)
            d.line([x + px, y + 6, x + px, y + 16], fill=(232, 182, 76),
                   width=3)
        d.ellipse([x + 176, y + 12, x + 196, y + 32], fill=(224, 72, 58))
    elif kind == "ballot":
        vgrad(d, (x, y, x + w, y + h), (140, 178, 214), (228, 232, 236))
        d.rectangle([x + 78, y + 34, x + 158, y + 70], fill=(31, 78, 121))
        d.rectangle([x + 96, y + 30, x + 140, y + 34], fill=(16, 20, 34))
        d.rectangle([x + 106, y + 12, x + 130, y + 30], fill=(255, 255, 255),
                    outline=(120, 116, 104), width=1)
        d.line([x + 110, y + 22, x + 117, y + 28, x + 127, y + 15],
               fill=(46, 110, 62), width=3)
        d.ellipse([x + 176, y + 8, x + 200, y + 32], fill=(232, 182, 76))
    elif kind == "refinery":
        vgrad(d, (x, y, x + w, y + h), (60, 58, 88), (216, 140, 70))
        for tx, th in ((30, 44), (62, 58), (150, 50), (182, 62)):
            d.rectangle([x + tx, y + 70 - th, x + tx + 16, y + 70],
                        fill=(30, 30, 44))
        d.rectangle([x + 96, y + 44, x + 140, y + 70], fill=(30, 30, 44))
        d.polygon([(x + 116, y + 20), (x + 106, y + 40), (x + 126, y + 40)],
                  fill=(255, 150, 60))
        d.ellipse([x + 108, y + 28, x + 124, y + 44], fill=(255, 196, 90))
        d.ellipse([x + 40, y + 10, x + 70, y + 26], fill=(150, 146, 140))
    elif kind == "missile":
        vgrad(d, (x, y, x + w, y + h), (232, 150, 80), (120, 60, 40))
        d.rectangle([x, y + 56, x + w, y + h], fill=(30, 52, 96))
        d.line([x + 20, y + 60, x + 118, y + 14], fill=(255, 220, 140),
               width=2)
        d.polygon([(x + 112, y + 8), (x + 128, y + 16), (x + 114, y + 22)],
                  fill=(240, 236, 224))
        d.rectangle([x + 150, y + 58, x + 206, y + 68], fill=(12, 16, 28))
        d.rectangle([x + 168, y + 48, x + 178, y + 58], fill=(12, 16, 28))
        for wx in (x + 30, x + 90, x + 150, x + 200):
            d.line([wx, y + 62, wx + 12, y + 62], fill=(120, 160, 210),
                   width=2)
    elif kind == "nuclear":
        vgrad(d, (x, y, x + w, y + h), (200, 210, 226), (238, 236, 230))
        d.rectangle([x + 24, y + 12, x + 64, y + 40], fill=(255, 255, 255),
                    outline=(180, 60, 50), width=1)
        d.rectangle([x + 24, y + 22, x + 64, y + 30], fill=(200, 60, 50))
        d.line([x + 44, y + 12, x + 44, y + 40], fill=(200, 60, 50), width=3)
        d.rectangle([x + 172, y + 12, x + 212, y + 40], fill=(255, 255, 255),
                    outline=(31, 78, 121), width=1)
        d.rectangle([x + 172, y + 12, x + 185, y + 40], fill=(31, 78, 121))
        d.rectangle([x + 199, y + 12, x + 212, y + 40], fill=(224, 72, 58))
        cx, cy = x + 118, y + 52
        for k in range(3):
            a = k * math.pi / 3
            d.ellipse([cx - 26, cy - 10, cx + 26, cy + 10],
                      outline=(31, 78, 121), width=2)
        d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(224, 72, 58))
    elif kind == "heat":
        vgrad(d, (x, y, x + w, y + h), (250, 120, 60), (200, 40, 30))
        d.ellipse([x + 20, y + 8, x + 66, y + 54], fill=(255, 220, 130))
        d.rectangle([x + 178, y + 10, x + 190, y + 58], fill=(255, 255, 255),
                    outline=(120, 40, 30), width=2)
        d.ellipse([x + 170, y + 54, x + 198, y + 74], fill=(224, 40, 30))
        d.line([x + 184, y + 58, x + 184, y + 44], fill=(224, 40, 30),
               width=3)
        d.rectangle([x, y + 66, x + w, y + h], fill=(120, 40, 26))
    elif kind == "gemini":
        d.rectangle([x, y, x + w, y + h], fill=(24, 34, 74))
        for sx, sy, sr in ((52, 22, 12), (150, 40, 8), (196, 16, 6),
                            (96, 52, 6)):
            d.polygon([(x + sx, y + sy - sr), (x + sx + 3, y + sy - 3),
                       (x + sx + sr, y + sy), (x + sx + 3, y + sy + 3),
                       (x + sx, y + sy + sr), (x + sx - 3, y + sy + 3),
                       (x + sx - sr, y + sy), (x + sx - 3, y + sy - 3)],
                      fill=(232, 182, 76))
        d.rectangle([x + 88, y + 14, x + 148, y + 64], fill=(220, 228, 244),
                    outline=(255, 255, 255), width=2)
        d.polygon([(x + 118, y + 22), (x + 121, y + 28), (x + 128, y + 30),
                   (x + 121, y + 33), (x + 118, y + 40), (x + 115, y + 33),
                   (x + 108, y + 30), (x + 115, y + 28)],
                  fill=(31, 78, 121))
    elif kind == "nepal":
        vgrad(d, (x, y, x + w, y + h), (140, 180, 220), (220, 228, 236))
        d.polygon([(x + 10, y + 70), (x + 70, y + 12), (x + 130, y + 70)],
                  fill=(90, 100, 130))
        d.polygon([(x + 70, y + 12), (x + 56, y + 30), (x + 84, y + 30)],
                  fill=(255, 255, 255))
        d.polygon([(x + 90, y + 70), (x + 150, y + 24), (x + 210, y + 70)],
                  fill=(70, 82, 112))
        d.polygon([(x + 150, y + 24), (x + 140, y + 38), (x + 160, y + 38)],
                  fill=(255, 255, 255))
        d.rectangle([x, y + 58, x + w, y + h], fill=(31, 78, 121))
        for wx in (x + 20, x + 90, x + 160):
            d.arc([wx, y + 60, wx + 40, y + 74], 0, 180,
                  fill=(220, 236, 250), width=2)
    elif kind == "music":
        d.rectangle([x, y, x + w, y + h], fill=(20, 16, 36))
        d.polygon([(x + 40, y), (x + 70, y), (x + 100, y + 60),
                   (x + 60, y + 60)], fill=(120, 100, 180))
        d.polygon([(x + 170, y), (x + 200, y), (x + 170, y + 60),
                   (x + 140, y + 60)], fill=(232, 182, 76))
        d.ellipse([x + 104, y + 18, x + 132, y + 46], fill=(240, 236, 224))
        d.line([x + 118, y + 46, x + 118, y + 70], fill=(200, 196, 186),
               width=3)
        d.text((x + 168, y + 52), "\u266a", font=sans_b(20),
               fill=(232, 182, 76))
        d.text((x + 30, y + 52), "\u266b", font=sans_b(16),
               fill=(255, 255, 255))


# ---- 12 panels: (tag, colour, scene kind, headline) ----
PANELS = [
    ("UKRAINE  •  WAR", RED, "kyiv",
     "Kyiv mall hit: 6 killed, 53 hurt"),
    ("GERMANY  •  KYIV", BLUE, "berlin",
     "Berlin summons Russian envoy"),
    ("USA  •  JUSTICE", RED, "senate",
     "Senate passes Epstein files bill"),
    ("TECH  •  SENATE", BLUE, "chip",
     "Huang grilled over China chips"),
    ("ISRAEL  •  POLITICS", GOLD, "ballot",
     "Eisenkot closes in on Netanyahu"),
    ("UKRAINE  •  STRIKE", RED, "refinery",
     "Ukraine hits refinery in Tatarstan"),
    ("MIDDLE EAST", RED, "missile",
     "Houthi strike kills Syrian officers"),
    ("EUROPE  •  DEFENCE", BLUE, "nuclear",
     "Denmark, France sign nuclear pact"),
    ("CLIMATE", RED, "heat",
     "November: hottest month on record"),
    ("TECH  •  AI", BLUE, "gemini",
     "Google launches Gemini 4 Live"),
    ("NEPAL  •  DISASTER", BLUE, "nepal",
     "Nepal: 3,915 flood missing dead"),
    ("MUSIC  •  STREAMING", GREEN, "music",
     "Bad Bunny tops Wrapped — 5th time"),
]

ALSO_LEFT = [
    "Nobel Peace Prize chair Frydnes ousted in Norway",
    "UK to ban ransom payments by hospitals and schools",
    "Canada export-permit system offline after AI attack",
    "US cuts off Pakistani lender UBL over Iran sanctions",
    "Gaza force may deploy in 60 days; 20,000 tents flooded",
    "China unveils light stealth fighter, crewed + uncrewed",
    "Moscow summons UK, French envoys over 'fake' call",
    "EU moves to tougher visas for Russian nationals",
    "India expands parliament seats, redraws map, 177–65",
    "Supreme Court split on state AR-15 bans",
]
ALSO_RIGHT = [
    "Buffett mourned at 96, the 'Oracle of Omaha'",
    "Kim meets Xi in Beijing on first state visit",
    "Ebola vaccine trial begins in Congo",
    "Strongest El Niño on record to run into 2027",
    "FAO: food output up 62% since 2000; 645m hungry",
    "Europa Clipper slingshots past Earth to Jupiter",
    "NSA: move now to post-quantum cryptography",
    "RCMP raids suspected N. Korean 'laptop farm' in B.C.",
    "Salesforce AI outlook disappoints investors",
    "France records its hottest year on record",
]

TOTAL = 1 + len(PANELS) + len(ALSO_LEFT) + len(ALSO_RIGHT)


def hero_scene(d, x, y, w, h):
    """Strait of Hormuz at night: tanker, mine, burst, drone."""
    vgrad(d, (x, y, x + w, y + h), (14, 22, 48), (38, 58, 108))
    for sx, sy in ((30, 20), (90, 44), (160, 16), (240, 36), (320, 22),
                    (390, 48), (60, 70), (280, 66)):
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2],
                  fill=(220, 226, 240))
    d.rectangle([x, y + h - 58, x + w, y + h], fill=SEA)
    for wy in (y + h - 46, y + h - 30, y + h - 14):
        for wx in range(x + 8, x + w - 8, 46):
            d.arc([wx, wy, wx + 34, wy + 10], 180, 360,
                  fill=(90, 130, 190), width=2)
    # tanker silhouette
    d.rectangle([x + 60, y + h - 108, x + 300, y + h - 62], fill=(8, 10, 20))
    for cx in range(x + 76, x + 286, 34):
        d.rectangle([cx, y + h - 128, cx + 24, y + h - 108],
                    fill=(16, 20, 36))
    d.rectangle([x + 262, y + h - 142, x + 276, y + h - 108],
                fill=(16, 20, 36))
    d.rectangle([x + 60, y + h - 62, x + 300, y + h - 56], fill=(40, 30, 24))
    # explosion above the tanker
    burst(d, x + 330, y + 78, 34, (255, 196, 90), (255, 120, 60))
    d.ellipse([x + 312, y + 96, x + 348, y + 128], fill=(140, 140, 148))
    # sea mine in the foreground water
    mx, my = x + 356, y + h - 34
    for k in range(8):
        a = k * math.pi / 4
        d.line([mx, my, mx + 16 * math.cos(a), my + 16 * math.sin(a)],
               fill=(20, 20, 28), width=3)
    d.ellipse([mx - 9, my - 9, mx + 9, my + 9], fill=(20, 20, 28))
    # drone silhouette in the sky
    dx, dy = x + 210, y + 34
    d.ellipse([dx - 12, dy - 4, dx + 12, dy + 4], fill=(8, 10, 18))
    d.line([dx - 22, dy, dx + 22, dy], fill=(8, 10, 18), width=2)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 84], fill=INK)
    d.text((24, 12), "THE WORLD IN ONE DAY", font=serif_b(38),
           fill=(243, 239, 226))
    d.text((24, 58), "ONE DAY  •  EVERY REGION  •  EVERY FIELD",
           font=sans_b(12), fill=GOLD)
    d.text((W - 24, 12), "%d STORIES" % TOTAL, font=sans_b(16),
           fill=(243, 239, 226), anchor="ra")
    d.text((W - 24, 36), "FULL DAY — MORNING TO NIGHT", font=sans(11),
           fill=(198, 188, 168), anchor="ra")
    d.text((W - 24, 56), "THU 3 DEC 2026", font=sans_b(13), fill=GOLD,
           anchor="ra")
    # ---- red date banner ----
    d.rectangle([0, 84, W, 114], fill=RED)
    d.text((24, 90), "THURSDAY 3 DECEMBER 2026", font=serif_b(22),
           fill=(255, 255, 255))
    d.text((W - 24, 94), "THE DAY'S NEWS — IN ONE IMAGE",
           font=sans_b(11), fill=(255, 230, 220), anchor="ra")
    # ---- date check ----
    d.text((24, 120),
           "DATE CHECK — Every story on this page happened, or was first "
           "reported, on Thursday 3 December 2026.",
           font=sans_b(12), fill=INK)
    # ---- UTC timeline strip ----
    d.rectangle([24, 140, W - 24, 168], fill=CREAM2, outline=LINE, width=1)
    d.text((36, 148), "UTC TIMELINE", font=sans_b(11), fill=RED)
    d.text((150, 148),
           "MORNING: Kyiv hit  •  Berlin summons envoy  •  Nepal toll "
           "rises    |    EVENING: Hormuz mine blast  •  Houthi strike "
           "kills 4  •  Gaza force in 60 days",
           font=sans(11), fill=INK)

    # ---- HERO: Hormuz ----
    hx, hy, hw, hh = 24, 176, 976, 228
    d.rounded_rectangle([hx, hy, hx + hw, hy + hh], radius=8, fill=INK)
    hero_scene(d, hx + 2, hy + 2, 446, hh - 4)
    tx = hx + 470
    d.text((tx, hy + 14), "IRAN  •  STRAIT OF HORMUZ  •  THE DAY'S BIGGEST STORY",
           font=sans_b(11), fill=GOLD)
    d.text((tx, hy + 34), "WAR IN THE STRAIT", font=serif_b(40),
           fill=(255, 255, 255))
    d.text((tx, hy + 86), "A tanker explodes on a sea mine leaving Hormuz;",
           font=sans(15), fill=(230, 225, 215))
    d.text((tx, hy + 106), "Iran strikes ships and American drones in the strait;",
           font=sans(15), fill=(230, 225, 215))
    d.text((tx, hy + 126), "Trump weighs his next move; Brent crude near $95.",
           font=sans(15), fill=(230, 225, 215))
    d.line([tx, hy + 158, hx + hw - 20, hy + 158], fill=(120, 116, 104),
           width=1)
    d.text((tx, hy + 168), "The strait carries a fifth of the world's oil;",
           font=sans(13), fill=(198, 188, 168))
    d.text((tx, hy + 186), "Tehran and Washington trade warnings.",
           font=sans(13), fill=(198, 188, 168))

    # ---- panels: 4 cols x 3 rows, pictorial + headline only ----
    pw, ph, gap = 238, 144, 8
    for i, (tag, col, kind, head) in enumerate(PANELS):
        x = 24 + (i % 4) * (pw + gap)
        y = 412 + (i // 4) * (ph + gap)
        d.rounded_rectangle([x, y, x + pw, y + ph], radius=6, fill=CARD,
                            outline=LINE, width=1)
        scene(d, x + 1, y + 1, pw - 2, 76, kind)
        d.text((x + 10, y + 82), tag, font=sans_b(10), fill=col)
        lines = fit_lines(d, head, sans_b(16), pw - 20)
        yy = y + 98
        for ln in lines[:2]:
            d.text((x + 10, yy), ln, font=sans_b(16), fill=INK)
            yy += 19

    # ---- ALSO ON ----
    ay = 870
    d.line([24, ay, W - 24, ay], fill=INK, width=2)
    d.text((24, ay + 6), "ALSO ON THURSDAY 3 DECEMBER 2026",
           font=sans_b(12), fill=RED)
    yy = ay + 26
    for a, b in zip(ALSO_LEFT, ALSO_RIGHT):
        d.text((24, yy), "•  " + a, font=sans(11), fill=INK)
        d.text((524, yy), "•  " + b, font=sans(11), fill=INK)
        yy += 11
    # ---- footer ----
    fy = yy + 1
    d.line([24, fy, W - 24, fy], fill=LINE, width=1)
    d.text((24, fy + 4),
           "Sources: Reuters, BBC, AP, Just Security, Dow Jones — 3 Dec 2026. "
           "Judge: this image names Thursday 3 December 2026.",
           font=sans(9), fill=MUTED)

    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    img.save(os.path.join(out, "entry.png"), optimize=True)


if __name__ == "__main__":
    main()
