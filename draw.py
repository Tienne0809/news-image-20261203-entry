#!/usr/bin/env python3
"""THE WORLD IN ONE IMAGE - Thursday 3 December 2026 - refresh3
Original PIL front page: 14 drawn scenes + 24 briefs = 38 stories.
Deterministic (seeded texture). Output: entry.png 1024x1024.
"""
import random
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 241, 227)
INK = (28, 26, 22)
RED = (179, 53, 44)
BLUE = (46, 95, 138)
AMBER = (217, 147, 13)
CREAM2 = (255, 252, 244)
GREY = (105, 100, 92)
LIGHT = (232, 222, 198)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

_cache = {}
def F(path, size):
    k = (path, size)
    if k not in _cache:
        _cache[k] = ImageFont.truetype(path, size)
    return _cache[k]

def wrap(draw, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def text_block(draw, x, y, text, font, fill, maxw, leading=1.12, max_lines=None):
    lines = wrap(draw, text, font, maxw)
    if max_lines: lines = lines[:max_lines]
    lh = int(font.size * leading)
    for ln in lines:
        draw.text((x, y), ln, font=font, fill=fill); y += lh
    return y

def grad(draw, box, top, bot, steps=28):
    x0, y0, x1, y1 = box
    for i in range(steps):
        t = i / max(1, steps - 1)
        c = tuple(int(top[j] + (bot[j] - top[j]) * t) for j in range(3))
        yy0 = y0 + (y1 - y0) * i // steps
        yy1 = y0 + (y1 - y0) * (i + 1) // steps + 1
        draw.rectangle([x0, yy0, x1, yy1], fill=c)

def smoke(draw, cx, cy, scale=1.0, n=9):
    rng = random.Random(int(cx * 7 + cy))
    for i in range(n):
        r = (7 + i * 2.1) * scale
        ox = rng.randint(-6, 6) * scale + i * 1.8 * scale
        oy = -i * 5.2 * scale
        col = (88 + i * 6, 84 + i * 6, 80 + i * 6)
        draw.ellipse([cx + ox - r, cy + oy - r * 0.72, cx + ox + r, cy + oy + r * 0.72], fill=col)

def flames(draw, cx, cy, w, h):
    for (dx, ww, hh, col) in [(0, w, h, (214, 74, 28)), (-w*0.28, w*0.62, h*0.72, (238, 128, 22)),
                              (w*0.3, w*0.58, h*0.66, (240, 156, 30)), (0, w*0.4, h*0.48, (250, 205, 72))]:
        draw.polygon([(cx+dx-ww/2, cy), (cx+dx, cy-hh), (cx+dx+ww/2, cy)], fill=col)
        draw.ellipse([cx+dx-ww/2, cy-ww*0.28, cx+dx+ww/2, cy+ww*0.28], fill=col)

def waves(draw, x0, y, x1, col=(70, 120, 160), n=3):
    for k in range(n):
        yy = y + k * 7
        for x in range(x0, x1 - 18, 22):
            draw.arc([x, yy - 5, x + 20, yy + 6], 180, 360, fill=col, width=2)

# ---------------- scenes (box = scene rect) ----------------
def sc_mall(d, b):
    x0, y0, x1, y1 = b
    grad(d, b, (154, 172, 196), (214, 205, 182))
    # distant blocks
    for bx in range(x0 + 8, x1 - 60, 74):
        d.rectangle([bx, y0 + 26, bx + 46, y1 - 52], fill=(148, 150, 148))
        for wy in range(y0 + 34, y1 - 62, 14):
            for wx in range(bx + 6, bx + 40, 12):
                d.rectangle([wx, wy, wx + 6, wy + 7], fill=(236, 224, 160))
    # mall
    mx0, my0, mx1, my1 = x0 + 92, y0 + 44, x1 - 92, y1 - 30
    d.rectangle([mx0, my0, mx1, my1], fill=(196, 178, 148))
    d.polygon([(mx0 - 12, my0), (mx0 + (mx1-mx0)//2, my0 - 26), (mx1 + 12, my0)], fill=(122, 62, 48))
    d.text(((mx0+mx1)//2 - 52, my0 + 4), "O A S I S", font=F(SANS_B, 17), fill=(70, 44, 30))
    # broken glass front
    for i, gx in enumerate(range(mx0 + 14, mx1 - 28, 34)):
        col = (96, 138, 168) if i % 3 else (52, 58, 62)
        d.rectangle([gx, my0 + 30, gx + 26, my1 - 8], fill=col, outline=(60, 55, 48), width=2)
        if i % 3 == 0:
            d.line([gx, my0 + 30, gx + 26, my1 - 8], fill=(220, 220, 210), width=2)
            d.line([gx + 26, my0 + 30, gx, my1 - 8], fill=(220, 220, 210), width=1)
    smoke(d, (mx0 + mx1)//2 + 60, my0 + 16, 1.0)
    smoke(d, (mx0 + mx1)//2 - 90, my0 + 20, 0.65)
    # drone silhouette
    dx, dy = x1 - 178, y0 + 22
    d.ellipse([dx - 13, dy - 5, dx + 13, dy + 5], fill=INK)
    for a in (-26, 26):
        d.line([dx, dy, dx + a, dy - 9], fill=INK, width=3); d.ellipse([dx + a - 7, dy - 13, dx + a + 7, dy - 7], outline=INK, width=2)
    # ground, rescue vehicles with lights
    d.rectangle([x0, y1 - 30, x1, y1], fill=(112, 104, 92))
    for vx, col in [(x0 + 60, (198, 52, 42)), (x0 + 168, (238, 238, 232)), (x1 - 210, (52, 96, 158))]:
        d.rectangle([vx, y1 - 26, vx + 78, y1 - 6], fill=col, outline=INK, width=1)
        d.rectangle([vx + 10, y1 - 34, vx + 52, y1 - 26], fill=col, outline=INK, width=1)
        d.ellipse([vx + 10, y1 - 11, vx + 22, y1 + 1], fill=INK); d.ellipse([vx + 56, y1 - 11, vx + 68, y1 + 1], fill=INK)
        d.ellipse([vx + 24, y1 - 40, vx + 32, y1 - 32], fill=(250, 210, 60))
        d.ellipse([vx + 36, y1 - 40, vx + 44, y1 - 32], fill=(250, 70, 60))
    # snow flecks
    rng = random.Random(9)
    for _ in range(46):
        sx, sy = rng.randint(x0 + 4, x1 - 4), rng.randint(y0 + 4, y1 - 36)
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(250, 250, 246))

def sc_tanker(d, b):
    x0, y0, x1, y1 = b
    grad(d, (x0, y0, x1, y0 + (y1-y0)//2), (238, 178, 110), (196, 120, 84))
    d.polygon([(x0, y0 + 30), (x0 + 90, y0 + 12), (x0 + 150, y0 + 34), (x0, y0 + 52)], fill=(128, 104, 78))  # coast
    d.polygon([(x1 - 130, y0 + 26), (x1, y0 + 8), (x1, y0 + 48), (x1 - 80, y0 + 40)], fill=(128, 104, 78))
    sea_y = y0 + (y1 - y0)//2
    grad(d, (x0, sea_y, x1, y1), (52, 96, 132), (26, 58, 92))
    waves(d, x0 + 6, y1 - 18, x1 - 6, (140, 180, 205), 2)
    hx0, hy = x0 + 34, sea_y + 4
    hx1 = x1 - 30
    d.polygon([(hx0, hy + 10), (hx0 + 22, hy + 19), (hx1 - 18, hy + 19), (hx1, hy + 9), (hx1, hy), (hx0, hy)], fill=(38, 36, 34))
    d.rectangle([hx0 + 8, hy - 5, hx1 - 10, hy + 1], fill=(150, 52, 40))
    d.rectangle([hx1 - 62, hy - 17, hx1 - 34, hy - 5], fill=(210, 205, 195), outline=INK)
    flames(d, (hx0+hx1)//2, hy - 1, 52, 30); flames(d, (hx0+hx1)//2 + 52, hy, 34, 22)
    smoke(d, (hx0+hx1)//2 + 8, hy - 14, 0.55)
    # sea mine
    mx, my = x0 + 42, y1 - 26
    d.ellipse([mx - 13, my - 13, mx + 13, my + 13], fill=(30, 30, 30))
    for a in range(0, 360, 45):
        import math; d.line([mx, my, mx + int(19*math.cos(a*3.14159/180)), my + int(19*math.sin(a*3.14159/180))], fill=(30,30,30), width=3)

def sc_boat(d, b):
    x0, y0, x1, y1 = b
    grad(d, b, (120, 142, 166), (52, 92, 128))
    waves(d, x0 + 4, y1 - 30, x1 - 4, (190, 215, 232), 3)
    cx, cy = (x0+x1)//2, y0 + (y1-y0)//2 + 4
    d.polygon([(cx-72, cy), (cx+58, cy+26), (cx+78, cy-4), (cx-52, cy-16)], fill=(112, 74, 44))
    d.line([cx - 8, cy - 12, cx + 2, cy - 52], fill=(40, 32, 24), width=4)
    for i, px in enumerate(range(cx - 56, cx + 52, 16)):
        d.ellipse([px, cy - 26 + (i % 2) * 5, px + 9, cy - 17 + (i % 2) * 5], fill=(52, 40, 30))
        d.rectangle([px + 1, cy - 18 + (i % 2) * 5, px + 8, cy - 6], fill=[(198,80,50),(60,110,160),(220,170,40)][i % 3])
    # helicopter
    hx, hy = x1 - 66, y0 + 18
    d.ellipse([hx - 20, hy - 7, hx + 20, hy + 7], fill=(226, 120, 36), outline=INK)
    d.line([hx + 18, hy, hx + 42, hy - 5], fill=INK, width=3)
    d.line([hx - 34, hy - 13, hx + 34, hy - 13], fill=INK, width=3)
    d.line([hx, hy + 6, hx, hy + 26], fill=(240, 240, 230), width=1)

def sc_climate(d, b):
    x0, y0, x1, y1 = b
    grad(d, b, (246, 196, 110), (214, 92, 48))
    cx, cy = (x0+x1)//2, (y0+y1)//2
    d.ellipse([cx-30, cy-30, cx+30, cy+30], fill=(86, 138, 178), outline=(40, 80, 120), width=2)
    d.polygon([(cx-20, cy-12), (cx-4, cy-18), (cx-2, cy-4), (cx-18, cy+2)], fill=(86, 156, 92))
    d.polygon([(cx+6, cy+6), (cx+24, cy+2), (cx+26, cy+16), (cx+10, cy+20)], fill=(86, 156, 92))
    d.polygon([(cx-14, cy+16), (cx+2, cy+12), (cx+4, cy+24), (cx-10, cy+26)], fill=(230, 226, 210))
    # thermometer (height-adaptive)
    tx = x1 - 30
    hh = y1 - y0
    d.rectangle([tx-5, y0+4, tx+5, y1-int(hh*0.32)], fill=(240, 238, 230), outline=INK)
    d.rectangle([tx-3, y0+int(hh*0.3), tx+3, y1-int(hh*0.32)], fill=RED)
    d.ellipse([tx-9, y1-int(hh*0.42), tx+9, y1-4], fill=RED, outline=INK)
    d.text((x0+8, y0+6), "+2.05 C", font=F(SERIF_B, 20), fill=(120, 30, 22))

def sc_india(d, b):
    x0, y0, x1, y1 = b
    grad(d, b, (240, 214, 160), (226, 190, 140))
    cx = (x0+x1)//2
    hh = y1 - y0
    base_y = y1 - 4
    d.rectangle([cx-58, base_y-int(hh*0.62), cx+58, base_y], fill=(196, 168, 128), outline=INK)
    d.polygon([(cx-66, base_y-int(hh*0.62)), (cx, y0+2), (cx+66, base_y-int(hh*0.62))], fill=(168, 84, 52))
    for px in range(cx-48, cx+44, 16):
        d.rectangle([px, base_y-int(hh*0.58), px+7, base_y-3], fill=(250, 246, 235))
    d.ellipse([cx-11, y0+6, cx+11, y0+6+int(hh*0.5)], fill=(250, 248, 240), outline=INK)
    d.text((cx-7, y0+9), "IN", font=F(SANS_B, 11), fill=BLUE)
    d.rectangle([x0, y0, x1, y0+7], fill=(238, 140, 44)); d.rectangle([x0, y1-7, x1, y1], fill=(52, 130, 62))

def sc_gaza(d, b):
    x0, y0, x1, y1 = b
    grad(d, b, (104, 122, 142), (70, 88, 110))
    rng = random.Random(4)
    for _ in range(38):
        sx = rng.randint(x0+4, x1-16); sy = rng.randint(y0+2, y1-30)
        d.line([sx, sy, sx-4, sy+11], fill=(190, 208, 226), width=2)
    for i, tx in enumerate(range(x0+10, x1-52, 58)):
        ty = y1 - 34 + (i % 2) * 4
        d.polygon([(tx, ty+20), (tx+22, ty), (tx+44, ty+20)], fill=(216, 210, 196))
        d.rectangle([tx+3, ty+20, tx+41, ty+30], fill=(188, 182, 168))
        d.rectangle([tx-3, ty+30, tx+47, ty+34], fill=(52, 92, 138))
    d.rectangle([x0, y1-10, x1, y1], fill=(46, 84, 124))

def sc_nepal(d, b):
    x0, y0, x1, y1 = b
    grad(d, b, (52, 58, 84), (30, 34, 52))
    d.polygon([(x0, y1-26), (x0+52, y0+12), (x0+104, y1-26)], fill=(88, 94, 112))
    d.polygon([(x0+44, y0+22), (x0+52, y0+12), (x0+62, y0+24), (x0+52, y0+30)], fill=(240, 240, 235))
    for i, cx in enumerate(range(x0+18, x1-10, 22)):
        cy = y1 - 16 + (i % 2) * 4
        d.rectangle([cx-3, cy, cx+3, cy+8], fill=(240, 230, 200))
        flames(d, cx, cy, 7, 12)

def sc_nvidia(d, b):
    x0, y0, x1, y1 = b
    grad(d, b, (44, 62, 52), (26, 40, 32))
    cx, cy = (x0+x1)//2, (y0+y1)//2
    d.rectangle([cx-34, cy-26, cx+34, cy+26], fill=(24, 24, 24), outline=(118, 190, 60), width=3)
    for gy in range(cy-18, cy+18, 9):
        d.line([cx-34, gy, cx-58, gy], fill=(200, 190, 120), width=2); d.line([cx+34, gy, cx+58, gy], fill=(200, 190, 120), width=2)
    d.text((cx, cy), "AI", font=F(SANS_B, 20), fill=(140, 210, 80), anchor="mm")
    d.text((x0+8, y0+5), "SENATE HEARING", font=F(SANS_B, 10), fill=(220, 220, 200))

def sc_bitcoin(d, b):
    x0, y0, x1, y1 = b
    grad(d, b, (250, 240, 214), (240, 214, 170))
    pts = [(x0+10, y0+26), (x0+44, y0+31), (x0+76, y0+24), (x0+108, y0+40), (x0+140, y0+52), (x0+168, y1-12)]
    pts = [(min(px, x1-12), min(py, y1-8)) for px, py in pts]
    d.line(pts, fill=RED, width=4)
    for px, py in pts: d.ellipse([px-4, py-4, px+4, py+4], fill=RED)
    d.polygon([(x1-24, y1-22), (x1-12, y1-6), (x1-36, y1-8)], fill=RED)
    d.rectangle([x0+4, y0+3, x0+158, y0+19], fill=(250, 240, 214))
    d.text((x0+8, y0+5), "BTC  $52,000  -14%", font=F(SANS_B, 13), fill=(140, 34, 26))

def sc_kimtrain(d, b):
    x0, y0, x1, y1 = b
    grad(d, b, (170, 186, 204), (120, 140, 168))
    d.rectangle([x0, y1-24, x1, y1-16], fill=(90, 84, 76))
    for rx in range(x0+4, x1-4, 18): d.line([rx, y1-16, rx-6, y1-6], fill=(70, 64, 58), width=3)
    ty = y1 - 30
    d.rectangle([x0+16, ty, x1-38, ty+24], fill=(52, 84, 62), outline=INK)
    d.polygon([(x1-38, ty+3), (x1-14, ty+10), (x1-14, ty+24), (x1-38, ty+24)], fill=(40, 66, 50))
    for wx in range(x0+26, x1-52, 24): d.rectangle([wx, ty+6, wx+15, ty+15], fill=(240, 226, 160))
    d.rectangle([x0+16, ty-6, x0+70, ty], fill=(120, 40, 36))
    smoke(d, x1-30, ty+2, 0.4)

def sc_generic(d, b, kind):
    x0, y0, x1, y1 = b
    hh = y1 - y0
    if kind == "court":
        grad(d, b, (236, 226, 200), (210, 196, 168)); cx = (x0+x1)//2
        d.polygon([(cx-44, y0+int(hh*0.55)), (cx, y0+2), (cx+44, y0+int(hh*0.55))], fill=(150, 120, 84))
        for px in range(cx-36, cx+32, 18): d.rectangle([px, y0+int(hh*0.6), px+8, y1-5], fill=(250, 248, 240), outline=GREY)
        d.rectangle([x0+8, y1-4, x1-8, y1-1], fill=(150, 120, 84))
    elif kind == "knesset":
        grad(d, b, (220, 230, 242), (178, 196, 220)); cx = (x0+x1)//2
        d.rectangle([cx-46, y0+int(hh*0.4), cx+46, y1-3], fill=(232, 226, 210), outline=GREY)
        d.polygon([(cx-52, y0+int(hh*0.4)), (cx, y0+2), (cx+52, y0+int(hh*0.4))], fill=(120, 110, 96))
        for wy in range(y0+int(hh*0.5), y1-8, 7):
            for wx in range(cx-36, cx+30, 16): d.rectangle([wx, wy, wx+9, wy+4], fill=(90, 120, 160))
    elif kind == "eu":
        grad(d, b, (42, 74, 140), (30, 56, 108))
        cx, cy = (x0+x1)//2, (y0+y1)//2
        import math
        for i in range(10):
            a = i * 36 * 3.14159 / 180
            sx, sy = cx + int(30*math.cos(a)), cy + int(22*math.sin(a))
            d.text((sx-4, sy-6), "*", font=F(SANS_B, 13), fill=(250, 204, 40))
        d.text((cx-16, cy-8), "EU", font=F(SANS_B, 15), fill=(250, 250, 245))
    else:  # force — armoured vehicle + flag, height-adaptive
        grad(d, b, (206, 198, 168), (168, 158, 128))
        d.rectangle([x0+16, y1-16, x0+74, y1-7], fill=(92, 102, 72), outline=INK)
        d.polygon([(x0+58, y1-16), (x0+86, y1-11), (x0+86, y1-7), (x0+58, y1-7)], fill=(80, 90, 62))
        d.ellipse([x0+26, y1-9, x0+38, y1+1], fill=INK); d.ellipse([x0+56, y1-9, x0+68, y1+1], fill=INK)
        d.rectangle([x0+96, y0+2, x0+99, y1-4], fill=(110, 100, 84))
        d.polygon([(x0+99, y0+2), (x0+124, y0+6), (x0+99, y0+11)], fill=BLUE)

SCENES = {"mall": sc_mall, "tanker": sc_tanker, "boat": sc_boat, "climate": sc_climate,
          "india": sc_india, "gaza": sc_gaza, "nepal": sc_nepal, "nvidia": sc_nvidia,
          "bitcoin": sc_bitcoin, "train": sc_kimtrain}

def render_scene(scene, w, h):
    """Draw a scene on its own layer so nothing can escape its box."""
    simg = Image.new("RGB", (w, h), CREAM2)
    sd = ImageDraw.Draw(simg)
    fn = SCENES.get(scene)
    if fn: fn(sd, (0, 0, w, h))
    else: sc_generic(sd, (0, 0, w, h), scene)
    # seeded grain inside the scene for print texture
    rng = random.Random(w * 131 + h * 17 + len(scene))
    for _ in range(w * h // 9):
        x, y = rng.randint(0, w - 2), rng.randint(0, h - 2)
        base = simg.getpixel((x, y))
        delta = rng.choice([-16, -10, 10, 16])
        col = tuple(max(0, min(255, c + delta)) for c in base)
        sd.point((x, y), fill=col); sd.point((x + 1, y), fill=col)
    sd.rectangle([0, 0, w - 1, h - 1], outline=INK, width=1)
    return simg

def panel(img, box, kicker, headline, sub, scene=None, hsize=24, ssize=12, scene_h=None, side=False):
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=CREAM2, outline=INK, width=1)
    ty = y0 + 5
    d.text((x0 + 8, ty), kicker, font=F(SANS_B, 11), fill=RED); ty += 15
    tx = x0 + 8
    if scene and side:
        sw = 86
        sh = y1 - ty - 6
        img.paste(render_scene(scene, sw, sh), (x0 + 5, ty))
        tx = x0 + 5 + sw + 8
    elif scene:
        sh = scene_h if scene_h else max(44, (y1 - y0)//3)
        img.paste(render_scene(scene, (x1 - x0) - 10, sh), (x0 + 5, ty))
        ty += sh + 5
    ty = text_block(d, tx, ty, headline, F(SERIF_B, hsize), INK, (x1 - tx) - 8, 1.05)
    if sub:
        text_block(d, tx, ty + 1, sub, F(SANS, ssize), (62, 58, 52), (x1 - tx) - 8, 1.12)

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # paper texture (deterministic, sparse)
    rng = random.Random(20261203)
    for _ in range(15000):
        x, y = rng.randint(0, W-1), rng.randint(0, H-1)
        v = rng.choice([(238, 230, 208), (252, 248, 234), (240, 233, 212)])
        d.point((x, y), fill=v)
    # masthead
    d.text((512, 26), "THE WORLD IN ONE IMAGE", font=F(SERIF_B, 40), fill=INK, anchor="mm")
    d.rectangle([18, 48, 1006, 52], fill=RED)
    d.text((512, 66), "THURSDAY  3  DECEMBER  2026", font=F(SANS_B, 19), fill=INK, anchor="mm")
    d.text((20, 58), "ONE PAGE  -  ONE DAY  -  38 STORIES", font=F(SANS, 10), fill=GREY)
    d.text((1004, 58), "6 CONTINENTS", font=F(SANS, 10), fill=GREY, anchor="ra")
    # timeline strip
    ty = 88
    d.rectangle([14, 78, 1010, 104], fill=(238, 231, 210), outline=INK)
    d.line([30, 87, 994, 87], fill=INK, width=2)
    tags = ["KYIV MALL HIT", "NEPAL TOLL", "INDIA VOTE", "GAZA STORM", "NVIDIA HEARING", "BITCOIN SLIDE", "WALL ST CLOSE"]
    for i, t in enumerate(tags):
        x = 76 + i * 140
        d.ellipse([x-4, 83, x+4, 91], fill=RED, outline=INK)
        d.text((x, 93), t, font=F(SANS_B, 8), fill=INK, anchor="ma")
    d.text((20, 80), "UTC", font=F(SANS_B, 8), fill=GREY)
    d.text((1004, 80), "24H", font=F(SANS_B, 8), fill=GREY, anchor="ra")
    # HERO
    panel(img, (14, 108, 1010, 350), "UKRAINE  -  WAR", "RUSSIAN STRIKE ON KYIV MALL KILLS 24",
          "Missiles and drones hit the Oasis mall in Obolon after an all-clear; toll climbs to 24 dead, dozens hurt, as rescuers dig.",
          scene="mall", hsize=38, ssize=13, scene_h=118)
    # Row of 2
    panel(img, (14, 354, 507, 486), "STRAIT OF HORMUZ  -  IRAN WAR", "TANKER ABLAZE AFTER BLAST IN THE STRAIT OF HORMUZ",
          "Tehran says a sea mine stopped the tanker on an unauthorised route; Washington has seen no proof of a mine.",
          scene="tanker", hsize=18, ssize=9, scene_h=40)
    panel(img, (517, 354, 1010, 486), "ATLANTIC  -  MIGRATION", "224 DEAD AS MIGRANT BOAT CAPSIZES OFF MAURITANIA",
          "Wooden boat bound for the Canaries founders in heavy swell; few survivors from more than 300 aboard.",
          scene="boat", hsize=18, ssize=9, scene_h=40)
    # Row of 3
    panel(img, (14, 490, 340, 612), "WORLD  -  CLIMATE", "NOVEMBER PASSES 2C FOR THE FIRST TIME",
          "Copernicus: November ran 2.05C above pre-industrial - a first in the record.", scene="climate", hsize=17, ssize=10, scene_h=34)
    panel(img, (350, 490, 676, 612), "ASIA  -  PARLIAMENT", "INDIA VOTES TO ENLARGE PARLIAMENT TO 850 SEATS",
          "Rajya Sabha backs the bills 177-65; the lower house may grow before 2029.", scene="india", hsize=17, ssize=10, scene_h=34)
    panel(img, (686, 490, 1010, 612), "MIDDLE EAST", "WINTER STORM FLOODS GAZA CAMPS",
          "20,000+ tents damaged; 4,902 families hit as rain swamps the camps.", scene="gaza", hsize=17, ssize=10, scene_h=34)
    # Row of 4
    panel(img, (14, 616, 256, 730), "ASIA  -  DISASTER", "NEPAL FLOOD TOLL REACHES 5,366",
          "August flood missing now declared dead; memorial candles lit in Kathmandu.", scene="nepal", hsize=14, ssize=9, scene_h=28)
    panel(img, (266, 616, 508, 730), "AMERICAS  -  TECH", "SENATE GRILLS NVIDIA CHIEF ON CHIPS",
          "Huang vows a probe into China diversion of AI chips.", scene="nvidia", hsize=14, ssize=9, scene_h=28)
    panel(img, (518, 616, 760, 730), "MARKETS  -  CRYPTO", "BITCOIN TUMBLES ~14% ON NSA WARNING",
          "Near $52,000, the lowest since 2024, after the spy agency's alert.", scene="bitcoin", hsize=14, ssize=9, scene_h=28)
    panel(img, (770, 616, 1010, 730), "ASIA  -  N. KOREA", "KIM WRAPS THREE-DAY CHINA VISIT",
          "Tours Tianjin port, then takes the armoured train home.", scene="train", hsize=14, ssize=9, scene_h=28)
    # Row of 4 small — scene as a side thumbnail so text keeps its room
    panel(img, (14, 734, 256, 812), "ASIA  -  S. KOREA", "KIM KEON HEE FIVE-YEAR TERM UPHELD",
          "Appeal court backs the former first lady's sentence.", scene="court", hsize=12, ssize=8, side=True)
    panel(img, (266, 734, 508, 812), "ISRAEL  -  POLITICS", "EISENKOT BID TO OUST NETANYAHU GAINS",
          "Six MPs back the PM-elect as the deadline nears.", scene="knesset", hsize=12, ssize=8, side=True)
    panel(img, (518, 734, 760, 812), "EUROPE", "EU CURBS RUSSIAN VISAS",
          "Eight-step plan cuts non-essential travel.", scene="eu", hsize=12, ssize=8, side=True)
    panel(img, (770, 734, 1010, 812), "MIDDLE EAST", "GAZA FORCE IN 60 DAYS",
          "Stabilisation force deployment takes shape.", scene="force", hsize=12, ssize=8, side=True)
    # ALSO ON
    briefs = [
        "US cuts Pakistani bank UBL off dollar access", "Jobless claims at 1969 low: filings fall to 181,000",
        "Brussels faults Meta over AI scam ads", "Denmark joins France nuclear deterrence pact",
        "Haiti retakes power plant with Salvadoran troops", "Trump signs bipartisan permit law",
        "Houthi missile debris hits Riyadh tower, four hurt", "Europa Clipper flies by - NASA probe passes off Africa",
        "M5.3 quake off Mackay rattles Queensland coast", "Gonzalez returns to Venezuela from exile",
        "Le Pen: would reverse Palestine recognition", "Nobel Peace Prize chair Frydnes removed",
        "Germany summons Russian envoy over Kyiv blast", "UK, France reject 'fake' Kaliningrad call",
        "China moves US scholar Min Zin to detention", "Top State Dept lawyer quits inside six months",
        "Wall St mixed: Nasdaq +0.3%, Dow +0.2%", "Brent crude falls 2.5% to $92.94",
        "Yen near 161 per dollar; US-Japan FX talks", "US services PMI 55.8; layoffs hit 75,321",
        "EU summer weather losses top $120bn", "FAO: farm output up 62%, 645m still hungry",
        "Syria declared eligible for US military aid", "M5.5 quake strikes Turkey's Corum province",
    ]
    d.rectangle([14, 816, 1010, 976], fill=(238, 231, 210), outline=INK, width=1)
    d.text((24, 821), "ALSO ON - THURSDAY 3 DECEMBER 2026", font=F(SANS_B, 13), fill=RED)
    d.line([24, 840, 1000, 840], fill=INK, width=1)
    bf = F(SANS, 11)
    for col in range(3):
        x = 24 + col * 330
        y = 845
        for i in range(8):
            n = col * 8 + i
            lines = wrap(d, briefs[n], bf, 288)
            d.text((x, y), f"{n+1}.", font=F(SANS_B, 11), fill=RED)
            for ln in lines:
                d.text((x + 22, y), ln, font=bf, fill=INK); y += 13
            y += 2
    # footer
    d.rectangle([14, 982, 1010, 1016], fill=INK)
    d.text((512, 990), "DATE CHECK - THURSDAY 3 DECEMBER 2026: every story on this page happened, or was first reported, on this day.",
           font=F(SANS_B, 11), fill=(247, 241, 227), anchor="ma")
    d.text((512, 1004), "Sources: Reuters - AP - BBC - Copernicus - Morningstar.", font=F(SANS, 10), fill=(216, 208, 188), anchor="ma")
    # Fine print grain over the whole page (seeded, deterministic):
    # a subtle newsprint tooth so flat colour reads as printed paper.
    import numpy as np
    arr = np.asarray(img).astype(np.int16)
    noise = np.random.default_rng(20261203).integers(-4, 5, size=arr.shape[:2])
    yy, xx = np.mgrid[0:arr.shape[0], 0:arr.shape[1]]
    noise = noise * (((xx + yy) % 2 == 0) & (xx % 3 != 0))  # sparse halftone tooth
    img = Image.fromarray(np.clip(arr + noise[..., None], 0, 255).astype("uint8"))
    img.save("entry.png", optimize=True)
    print("saved entry.png")

if __name__ == "__main__":
    main()
