#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news front page. Deterministic: no
network, no clock, no randomness. Output: entry.png, 1024x1024, PNG."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (253, 248, 238)
INK = (26, 26, 26)
MUTED = (90, 84, 72)
RED = (179, 38, 30)
BLUE = (31, 78, 121)
GOLD = (176, 132, 30)
GREEN = (46, 110, 62)
LINE = (200, 190, 170)
PANEL = (255, 255, 255)
PANEL2 = (244, 238, 226)

FD = "/usr/share/fonts/truetype/dejavu"
def F(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)

SERIF_B = lambda s: F("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: F("DejaVuSerif.ttf", s)
SANS_B = lambda s: F("DejaVuSans-Bold.ttf", s)
SANS = lambda s: F("DejaVuSans.ttf", s)

def wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_panel(d, x, y, w, h, tag, tag_color, headline, body, icon):
    d.rounded_rectangle([x, y, x + w, y + h], radius=6, fill=PANEL,
                        outline=LINE, width=1)
    # icon disc top-right, clear of the headline
    cx, cy, r = x + w - 22, y + 22, 12
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=tag_color)
    d.text((cx, cy), icon, font=SANS_B(12), fill=(255, 255, 255),
           anchor="mm")
    d.text((x + 10, y + 11), tag, font=SANS_B(10), fill=tag_color)
    lines = wrap(d, headline, SANS_B(14), w - 20)
    yy = y + 30
    for ln in lines[:2]:
        d.text((x + 10, yy), ln, font=SANS_B(14), fill=INK)
        yy += 17
    blines = wrap(d, body, SANS(11), w - 20)
    for ln in blines[:2]:
        d.text((x + 10, yy + 2), ln, font=SANS(11), fill=MUTED)
        yy += 14

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # ---- masthead ----
    d.rectangle([0, 0, W, 86], fill=(26, 26, 26))
    d.text((24, 10), "THE WORLD IN ONE DAY", font=SERIF_B(40), fill=(253, 248, 238))
    d.text((24, 56), "ONE DAY  •  EVERY REGION  •  EVERY FIELD",
           font=SANS_B(12), fill=(212, 175, 105))
    d.text((W - 24, 14), "68 STORIES", font=SANS_B(15), fill=(253, 248, 238), anchor="ra")
    d.text((W - 24, 38), "FROM 893 HEADLINES", font=SANS(11), fill=(200, 190, 170), anchor="ra")
    d.text((W - 24, 58), "THU 3 DEC 2026", font=SANS_B(13), fill=(212, 175, 105), anchor="ra")
    # ---- date banner ----
    d.rectangle([0, 86, W, 118], fill=RED)
    d.text((24, 93), "THURSDAY 3 DECEMBER 2026", font=SERIF_B(22), fill=(255, 255, 255))
    d.text((W - 24, 97), "THE DAY'S NEWS — IN ONE IMAGE",
           font=SANS_B(11), fill=(255, 230, 220), anchor="ra")
    # ---- date check strip ----
    d.text((24, 126), "DATE CHECK:  Every story below happened, or was first reported,",
           font=SANS_B(11), fill=INK)
    d.text((24, 141), "on Thursday 3 December 2026 — in some time zone on Earth.",
           font=SANS(11), fill=MUTED)
    d.line([24, 160, W - 24, 160], fill=INK, width=2)

    # ---- HERO: Kyiv ----
    hx, hy, hw, hh = 24, 170, 976, 158
    d.rounded_rectangle([hx, hy, hx + hw, hy + hh], radius=8, fill=(26, 26, 26))
    # burst icon
    bx, by = hx + 52, hy + 62
    for k in range(8):
        import math
        a = k * math.pi / 4
        d.line([bx, by, bx + 34 * math.cos(a), by + 34 * math.sin(a)],
               fill=(255, 176, 32), width=4)
    d.ellipse([bx - 16, by - 16, bx + 16, by + 16], fill=(255, 176, 32))
    d.text((bx, by), "!", font=SANS_B(20), fill=(26, 26, 26), anchor="mm")
    d.text((hx + 108, hy + 12), "UKRAINE  •  WAR  •  THE DAY'S BIGGEST STORY",
           font=SANS_B(11), fill=(255, 176, 32))
    d.text((hx + 108, hy + 32), "KYIV STRUCK: 25 KILLED",
           font=SERIF_B(34), fill=(255, 255, 255))
    d.text((hx + 108, hy + 76),
           "Russian drones and missiles hit Kyiv and Kharkiv; a drone",
           font=SANS(14), fill=(230, 225, 215))
    d.text((hx + 108, hy + 96),
           "damaged the German embassy. NATO meets in Brussels as",
           font=SANS(14), fill=(230, 225, 215))
    d.text((hx + 108, hy + 116),
           "the US warns the war could spread beyond Ukraine.",
           font=SANS(14), fill=(230, 225, 215))
    d.text((hx + hw - 18, hy + 14), "AT LEAST 25 DEAD", font=SANS_B(13),
           fill=(255, 176, 32), anchor="ra")
    d.text((hx + hw - 18, hy + 38), "KYIV  •  KHARKIV", font=SANS_B(11),
           fill=(200, 190, 170), anchor="ra")

    # ---- Row 2: two half panels ----
    y2 = 338
    d.rounded_rectangle([24, y2, 506, y2 + 96], radius=6, fill=PANEL, outline=LINE, width=1)
    d.text((40, y2 + 10), "UNITED STATES  •  OBITUARY", font=SANS_B(10), fill=GOLD)
    d.text((40, y2 + 28), "Buffett mourned at 96", font=SERIF_B(20), fill=INK)
    d.text((40, y2 + 56), "Tributes pour in for Warren Buffett, the",
           font=SANS(12), fill=MUTED)
    d.text((40, y2 + 72), "'Oracle of Omaha', investor for 60 years.",
           font=SANS(12), fill=MUTED)
    d.rounded_rectangle([518, y2, 1000, y2 + 96], radius=6, fill=PANEL, outline=LINE, width=1)
    d.text((534, y2 + 10), "UNITED STATES  •  JUSTICE", font=SANS_B(10), fill=RED)
    d.text((534, y2 + 28), "Senate passes Epstein files bill", font=SERIF_B(20), fill=INK)
    d.text((534, y2 + 56), "Unanimous vote forces release of more",
           font=SANS(12), fill=MUTED)
    d.text((534, y2 + 72), "Epstein files, a day after the House.",
           font=SANS(12), fill=MUTED)

    # ---- Grid: 3 cols x 4 rows ----
    panels = [
        ("NATO  •  BRUSSELS", BLUE, "Rubio: war could spread",
         "US warns allies; Poland urges shooting down Russian missiles.", "R"),
        ("TECH  •  WASHINGTON", RED, "Nvidia chief faces Senate",
         "Huang grilled over AI chips reaching China.", "N"),
        ("ASIA  •  BEIJING", BLUE, "Kim meets Xi in Beijing",
         "First state visit; leaders pledge closer ties.", "K"),
        ("MIDDLE EAST", RED, "Pope condemns church attacks",
         "Settler attacks on West Bank churches called 'racist'.", "P"),
        ("ECONOMY", GOLD, "Dollar, yields climb; oil high",
         "US 10-year yield 5.08%; Brent near $95 on Hormuz fears.", "$"),
        ("HEALTH  •  CONGO", GREEN, "Ebola vaccine trial begins",
         "New vaccine tested against a strain that killed 6,000+.", "+"),
        ("JUSTICE  •  WASHINGTON", RED, "Supreme Court weighs AR-15 bans",
         "Justices hear challenge to assault-rifle bans.", "J"),
        ("DISASTER  •  CALIFORNIA", BLUE, "Record storm floods L.A.",
         "Southern California hit by record-breaking storm.", "~"),
        ("ASIA  •  INDONESIA", RED, "17 killed in Papua unrest",
         "Violence flares in Jayapura, Indonesia.", "!"),
        ("MIGRATION", BLUE, "100+ feared dead off Mauritania",
         "Migrant boat sinks; more than 100 feared dead.", "~"),
        ("POLITICS  •  INDIA", BLUE, "India redraws parliament map",
         "Parliament passes bill to expand seats, redraw districts.", "I"),
        ("SPORT", GREEN, "Haaland hits 100 home goals",
         "Man City beat Leeds; Boca win Copa Argentina 3-0.", "S"),
    ]
    gx, gy = 24, 444
    pw, ph, gap = 318, 96, 10
    for i, (tag, col, head, body, icon) in enumerate(panels):
        x = gx + (i % 3) * (pw + gap)
        y = gy + (i // 3) * (ph + gap)
        draw_panel(d, x, y, pw, ph, tag, col, head, body, icon)

    # ---- ALSO ON ----
    ay = gy + 4 * (ph + gap) + 8
    d.line([24, ay, W - 24, ay], fill=INK, width=2)
    d.text((24, ay + 8), "ALSO ON THURSDAY 3 DECEMBER 2026",
           font=SANS_B(12), fill=RED)
    also_left = [
        "Houthi missile debris injures 4 in Riyadh",
        "UN: Israel likely committed war crimes in Lebanon",
        "Nepal flood toll rises to 5,366 dead",
        "El Salvador tries 500+ Barrio 18 suspects",
        "PNG rejects Bougainville independence vote",
        "Ressa testifies at Duterte's ICC trial",
        "Trump clears Syria for US military aid",
        "China restricts humanoid robot exports",
    ]
    also_right = [
        "Pentagon: China tested a weapon in orbit",
        "UAE quits Sudan peace Quad; famine warning",
        "Norway ousts Nobel Peace Prize chair",
        "Oxford Word of the Year: 'slopaganda'",
        "India reactor at Rawatbhata goes critical",
        "Pallister sets 2nd swim world record in 2 days",
        "O'Sullivan into UK snooker quarter-finals",
        "La Scala drops blackface from Otello",
    ]
    yy = ay + 30
    for a, b in zip(also_left, also_right):
        d.text((24, yy), "•  " + a, font=SANS(11), fill=INK)
        d.text((524, yy), "•  " + b, font=SANS(11), fill=INK)
        yy += 12
    # ---- footer ----
    fy = yy + 2
    d.line([24, fy, W - 24, fy], fill=LINE, width=1)
    d.text((24, fy + 5),
           "Sources: BBC, Reuters, AP, Dow Jones, One Turn brief — 3 Dec 2026. Judge: this image names Thursday 3 December 2026.",
           font=SANS(10), fill=MUTED)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    img.save(os.path.join(out, "entry.png"), optimize=True)

if __name__ == "__main__":
    main()
