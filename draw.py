#!/usr/bin/env python3
"""Draw a 1024x1024 newspaper front page for Thursday 3 December 2026.

Everything on the page is drawn with vector shapes in this file.
No downloaded images, maps, data files, or fonts are used; text is set
in the system DejaVu family through Pillow.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 24
CONTENT_W = W - 2 * MARGIN

PAPER = (247, 242, 231)
INK = (22, 22, 24)
MUTED = (92, 88, 80)
RULE = (196, 188, 172)
RED = (178, 34, 24)
BLUE = (29, 78, 137)
TEAL = (18, 110, 105)
AMBER = (196, 124, 18)
GREEN = (52, 112, 62)
PURPLE = (94, 64, 138)
WHITE = (255, 255, 255)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
_font_cache = {}


def font(name, size):
    key = (name, size)
    if key not in _font_cache:
        _font_cache[key] = ImageFont.truetype(os.path.join(FONT_DIR, name), size)
    return _font_cache[key]


def sans(size):
    return font("DejaVuSans.ttf", size)


def sans_b(size):
    return font("DejaVuSans-Bold.ttf", size)


def serif_b(size):
    return font("DejaVuSerif-Bold.ttf", size)


def serif(size):
    return font("DejaVuSerif.ttf", size)


def text_w(draw, text, fnt):
    return draw.textlength(text, font=fnt)


def wrap(draw, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if text_w(draw, trial, fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrap(draw, text, x, y, max_w, fnt, fill, leading, max_lines=None):
    lines = wrap(draw, text, fnt, max_w)
    if max_lines:
        lines = lines[:max_lines]
    for i, line in enumerate(lines):
        draw.text((x, y + i * leading), line, font=fnt, fill=fill)
    return y + len(lines) * leading


def right_text(draw, text, x_right, y, fnt, fill):
    draw.text((x_right - text_w(draw, text, fnt), y), text, font=fnt, fill=fill)


def chip(draw, x, y, text, bg):
    fnt = sans_b(10)
    w = int(text_w(draw, text, fnt)) + 12
    draw.rounded_rectangle([x, y, x + w, y + 17], radius=3, fill=bg)
    draw.text((x + 6, y + 3), text, font=fnt, fill=WHITE)
    return w


# ---------------------------------------------------------------- scenes

def sky(draw, x, y, w, h, top, bottom=None):
    bottom = bottom or top
    steps = 24
    for i in range(steps):
        t = i / max(steps - 1, 1)
        c = tuple(int(top[k] + (bottom[k] - top[k]) * t) for k in range(3))
        y0 = y + h * i // steps
        y1 = y + h * (i + 1) // steps
        draw.rectangle([x, y0, x + w, y1], fill=c)


def windows(draw, x, y, cols, rows, cw, ch, gap, lit):
    for r in range(rows):
        for c in range(cols):
            wx = x + c * (cw + gap)
            wy = y + r * (ch + gap)
            fill = (250, 205, 110) if (r * cols + c) % 3 else lit
            draw.rectangle([wx, wy, wx + cw, wy + ch], fill=fill)


def flame(draw, cx, cy, s):
    draw.polygon([(cx - s, cy), (cx, cy - 2.2 * s), (cx + s, cy)], fill=(232, 116, 28))
    draw.polygon([(cx - s * 0.55, cy), (cx, cy - 1.4 * s), (cx + s * 0.55, cy)],
                 fill=(250, 190, 60))


def figure(draw, cx, cy, s, color, bundle=False):
    draw.ellipse([cx - s * 0.32, cy - s * 1.7, cx + s * 0.32, cy - s * 1.06], fill=color)
    draw.line([cx, cy - s * 1.06, cx, cy - s * 0.25], fill=color, width=max(2, int(s * 0.22)))
    draw.line([cx, cy - s * 0.25, cx - s * 0.5, cy], fill=color, width=max(2, int(s * 0.2)))
    draw.line([cx, cy - s * 0.25, cx + s * 0.5, cy], fill=color, width=max(2, int(s * 0.2)))
    draw.line([cx, cy - s * 0.85, cx + s * 0.55, cy - s * 0.45], fill=color,
              width=max(2, int(s * 0.18)))
    if bundle:
        draw.ellipse([cx - s * 0.85, cy - s * 1.45, cx - s * 0.15, cy - s * 0.8],
                     fill=(150, 96, 52))


def scene_kyiv(draw, x, y, w, h):
    sky(draw, x, y, w, h, (70, 84, 112), (196, 150, 118))
    draw.rectangle([x, y + h - 16, x + w, y + h], fill=(58, 56, 60))
    bx, by, bw, bh = x + 30, y + 40, w - 92, h - 56
    draw.rectangle([bx, by, bx + bw, by + bh], fill=(214, 202, 182), outline=INK, width=2)
    draw.rectangle([bx, by, bx + bw, by + 20], fill=(38, 52, 78))
    draw.text((bx + 10, by + 4), "OBOLON MALL", font=sans_b(12), fill=WHITE)
    windows(draw, bx + 12, by + 28, 9, 2, 13, 10, 6, (140, 158, 176))
    draw.rectangle([bx, by + bh - 14, bx + bw, by + bh], fill=(96, 104, 116))
    for i in range(6):
        door_x = bx + 14 + i * ((bw - 28) // 5)
        draw.rectangle([door_x, by + bh - 11, door_x + 18, by + bh - 2],
                       fill=(52, 66, 84))
    # neighbouring blocks
    draw.rectangle([x + 8, y + 58, x + 30, y + h - 16], fill=(120, 116, 118))
    windows(draw, x + 12, y + 64, 1, 3, 10, 9, 6, (90, 100, 116))
    # drone, top left, with approach trail
    dx, dy = x + 52, y + 22
    for i in range(5):
        tx, ty = dx - 34 - i * 8, dy - 10 - i * 2
        if tx > x + 4:
            draw.ellipse([tx, ty, tx + 3, ty + 3], fill=(240, 230, 210))
    draw.line([dx - 16, dy - 12, dx + 16, dy + 12], fill=INK, width=3)
    draw.line([dx - 16, dy + 12, dx + 16, dy - 12], fill=INK, width=3)
    for ox, oy in ((-16, -12), (16, -12), (-16, 12), (16, 12)):
        draw.ellipse([dx + ox - 8, dy + oy - 3, dx + ox + 8, dy + oy + 3],
                     outline=(230, 230, 230), width=2)
    draw.rounded_rectangle([dx - 10, dy - 7, dx + 10, dy + 7], radius=3, fill=(30, 30, 34))
    draw.ellipse([dx - 3, dy - 3, dx + 3, dy + 3], fill=RED)
    # blast on the mall roof edge, kept inside the frame
    ex, ey = bx + bw - 24, by + 6
    for ang in range(0, 360, 30):
        rad = math.radians(ang)
        draw.line([ex, ey, ex + 17 * math.cos(rad), ey + 17 * math.sin(rad)],
                  fill=(250, 170, 50), width=3)
    draw.ellipse([ex - 9, ey - 9, ex + 9, ey + 9], fill=(250, 205, 80))
    for sx, sy, sr in [(ex + 22, ey - 14, 10), (ex + 38, ey - 26, 13),
                       (ex + 12, ey - 28, 9)]:
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(88, 86, 90))
    flame(draw, bx + bw - 34, by + 30, 8)
    flame(draw, bx + bw - 54, by + 34, 6)


def scene_temp(draw, x, y, w, h):
    sky(draw, x, y, w, h, (250, 238, 220), (244, 214, 180))
    gx, gy, gw, gh = x + 34, y + 16, w - 96, h - 44
    draw.line([gx, gy, gx, gy + gh], fill=INK, width=2)
    draw.line([gx, gy + gh, gx + gw, gy + gh], fill=INK, width=2)
    heights = [0.22, 0.34, 0.44, 0.58, 0.72, 0.94]
    bw = gw // (len(heights) * 2 - 1)
    pts = []
    for i, frac in enumerate(heights):
        bx = gx + 8 + i * 2 * bw
        bh = int(gh * frac)
        col = RED if i == len(heights) - 1 else (232, 150, 84)
        draw.rectangle([bx, gy + gh - bh, bx + bw, gy + gh], fill=col)
        pts.append((bx + bw // 2, gy + gh - bh - 4))
    draw.line(pts, fill=RED, width=3)
    for px, py in pts:
        draw.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED)
    two_y = gy + int(gh * 0.16)
    for sx in range(gx + 4, gx + gw - 6, 14):
        draw.line([sx, two_y, sx + 8, two_y], fill=RED, width=2)
    draw.text((gx + 6, two_y - 16), "2°C line", font=sans_b(11), fill=RED)
    # thermometer at right
    tx = x + w - 42
    draw.rounded_rectangle([tx - 7, y + 14, tx + 7, y + h - 34], radius=7,
                           fill=WHITE, outline=INK, width=2)
    draw.rectangle([tx - 3, y + 26, tx + 3, y + h - 34], fill=RED)
    draw.ellipse([tx - 13, y + h - 40, tx + 13, y + h - 14], fill=RED, outline=INK, width=2)
    chip(draw, x + 10, y + h - 24, "NOVEMBER +2.05°C", RED)


def scene_india(draw, x, y, w, h):
    sky(draw, x, y, w, h, (206, 226, 240), (240, 232, 210))
    base = y + h - 18
    draw.rectangle([x, base, x + w, y + h], fill=(110, 140, 92))
    cx = x + w // 2
    # dome
    draw.pieslice([cx - 40, y + 12, cx + 40, y + 84], 180, 360, fill=(196, 120, 64),
                  outline=INK, width=2)
    draw.rectangle([cx - 40, y + 46, cx + 40, y + 54], fill=(160, 92, 52))
    draw.rectangle([cx - 3, y + 6, cx + 3, y + 18], fill=INK)
    draw.polygon([(cx + 3, y + 6), (cx + 24, y + 11), (cx + 3, y + 16)], fill=(238, 140, 40))
    # wings and columns
    draw.rectangle([x + 24, y + 54, x + w - 24, base], fill=(232, 220, 196),
                   outline=INK, width=2)
    draw.rectangle([x + 24, y + 54, x + w - 24, y + 63], fill=(160, 92, 52))
    for i in range(11):
        colx = x + 38 + i * ((w - 76) // 10)
        draw.rectangle([colx, y + 68, colx + 7, base - 5], fill=WHITE, outline=RULE)
    # entrance steps
    draw.rectangle([cx - 34, base - 8, cx + 34, base - 4], fill=(196, 178, 150))
    draw.rectangle([cx - 44, base - 4, cx + 44, base], fill=(176, 156, 128))
    chip(draw, x + 10, y + 10, "550 → 850 SEATS", BLUE)
    chip(draw, x + w - 86, y + 10, "VOTE 177–65", INK)


def scene_jobs(draw, x, y, w, h):
    sky(draw, x, y, w, h, (224, 236, 246))
    gx, gy = x + 16, y + h - 12
    draw.line([gx, y + 8, gx, gy], fill=INK, width=2)
    draw.line([gx, gy, x + w - 10, gy], fill=INK, width=2)
    vals = [0.85, 0.68, 0.55, 0.4, 0.26]
    bw = (w - 44) // 9
    pts = []
    for i, v in enumerate(vals):
        bx = gx + 8 + i * 2 * bw
        bh = int((h - 26) * v)
        draw.rectangle([bx, gy - bh, bx + bw, gy], fill=TEAL if i < 4 else GREEN)
        pts.append((bx + bw // 2, gy - bh - 3))
    draw.line(pts, fill=GREEN, width=3)
    draw.polygon([(pts[-1][0] + 12, pts[-1][1] + 8), (pts[-1][0] - 2, pts[-1][1] + 10),
                  (pts[-1][0] + 4, pts[-1][1] - 4)], fill=GREEN)
    chip(draw, x + w - 64, y + 6, "181,000", GREEN)


def scene_eu_visa(draw, x, y, w, h):
    sky(draw, x, y, w, h, (214, 226, 244))
    px, py, pw, ph = x + 30, y + 6, 68, h - 12
    draw.rounded_rectangle([px, py, px + pw, py + ph], radius=5, fill=(28, 52, 110),
                           outline=INK, width=2)
    cx, cy = px + pw // 2, py + 17
    for i in range(12):
        ang = math.radians(i * 30)
        sx, sy = cx + 15 * math.cos(ang), cy + 15 * math.sin(ang)
        draw.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(250, 205, 60))
    draw.text((px + 12, py + ph - 18), "VISA", font=sans_b(13), fill=WHITE)
    draw.rounded_rectangle([px + pw + 10, py + ph - 30, px + pw + 74, py + ph - 8],
                           radius=3, outline=RED, width=3)
    draw.text((px + pw + 18, py + ph - 26), "8 STEPS", font=sans_b(12), fill=RED)
    draw.line([px + pw + 2, py + ph - 19, px + pw + 10, py + ph - 19], fill=RED, width=3)


def scene_chip(draw, x, y, w, h):
    sky(draw, x, y, w, h, (32, 40, 56), (52, 66, 92))
    cx, cy, s = x + 58, y + h // 2, 30
    for i in range(-2, 3):
        draw.line([cx + i * 12, cy - s - 12, cx + i * 12, cy - s], fill=(200, 210, 225), width=3)
        draw.line([cx + i * 12, cy + s, cx + i * 12, cy + s + 12], fill=(200, 210, 225), width=3)
        draw.line([cx - s - 12, cy + i * 12, cx - s, cy + i * 12], fill=(200, 210, 225), width=3)
        draw.line([cx + s, cy + i * 12, cx + s + 12, cy + i * 12], fill=(200, 210, 225), width=3)
    draw.rounded_rectangle([cx - s, cy - s, cx + s, cy + s], radius=5,
                           fill=(20, 24, 34), outline=(140, 220, 170), width=2)
    draw.rectangle([cx - 14, cy - 14, cx + 14, cy + 14], outline=(140, 220, 170), width=2)
    draw.text((cx - 11, cy - 7), "AI", font=sans_b(13), fill=(140, 220, 170))
    # smuggling route arrow to a crate
    draw.line([cx + s + 16, cy, x + w - 52, cy], fill=(250, 190, 60), width=3)
    draw.polygon([(x + w - 44, cy), (x + w - 58, cy - 7), (x + w - 58, cy + 7)],
                 fill=(250, 190, 60))
    bx, by = x + w - 42, cy - 18
    draw.rectangle([bx, by, bx + 34, by + 36], fill=(150, 104, 58), outline=INK, width=2)
    draw.line([bx, by, bx + 34, by + 36], fill=INK, width=2)
    draw.line([bx + 34, by, bx, by + 36], fill=INK, width=2)
    chip(draw, x + w - 62, y + 5, "TO CHINA", RED)


def tents(draw, x, y, w, h, water):
    sky(draw, x, y, w, h, (150, 168, 188), (196, 206, 216))
    for i in range(26):
        rx = x + 6 + (i * 37) % (w - 12)
        ry = y + 4 + (i * 23) % (h - 34)
        draw.line([rx, ry, rx - 4, ry + 10], fill=(90, 120, 160), width=2)
    ground = y + h - 18
    for i, tx in enumerate((x + 14, x + w // 2 - 30, x + w - 74)):
        draw.polygon([(tx, ground), (tx + 30, ground - 30), (tx + 60, ground)],
                     fill=(226, 220, 204) if i != 1 else (198, 210, 222), outline=INK)
        draw.polygon([(tx + 22, ground), (tx + 30, ground - 16), (tx + 38, ground)],
                     fill=(70, 66, 60))
    draw.rectangle([x, ground, x + w, y + h], fill=water)
    for i in range(6):
        wx = x + 8 + i * (w // 6)
        draw.arc([wx, ground + 2, wx + 24, ground + 12], 0, 180, fill=WHITE, width=2)


def scene_nepal(draw, x, y, w, h):
    sky(draw, x, y, w, h, (196, 216, 232), (232, 238, 240))
    draw.polygon([(x, y + h - 20), (x + 52, y + 8), (x + 104, y + h - 20)],
                 fill=(110, 128, 150))
    draw.polygon([(x + 40, y + 22), (x + 52, y + 8), (x + 64, y + 22)], fill=WHITE)
    draw.polygon([(x + 70, y + h - 20), (x + 128, y + 18), (x + w, y + h - 20)],
                 fill=(88, 108, 134))
    draw.polygon([(x + 117, y + 30), (x + 128, y + 18), (x + 139, y + 30)], fill=WHITE)
    draw.rectangle([x, y + h - 20, x + w, y + h], fill=(64, 116, 160))
    for i in range(5):
        wx = x + 10 + i * (w // 5)
        draw.arc([wx, y + h - 18, wx + 26, y + h - 6], 0, 180, fill=WHITE, width=2)
    hx, hy = x + w - 52, y + h - 44
    draw.rectangle([hx, hy, hx + 34, hy + 24], fill=(222, 206, 180), outline=INK)
    draw.polygon([(hx - 4, hy), (hx + 17, hy - 14), (hx + 38, hy)], fill=(150, 72, 48))
    chip(draw, x + 8, y + 6, "3,915 DEAD", INK)


def scene_train(draw, x, y, w, h):
    sky(draw, x, y, w, h, (238, 216, 196), (246, 236, 220))
    # pagoda silhouette
    px = x + w - 34
    for i, (pw, py) in enumerate(((36, 34), (29, 22), (22, 11))):
        draw.polygon([(px - pw // 2, y + py), (px, y + py - 9), (px + pw // 2, y + py)],
                     fill=(96, 74, 66))
        draw.rectangle([px - pw // 4, y + py, px + pw // 4, y + py + 9], fill=(120, 96, 82))
    ty = y + h - 34
    draw.rectangle([x + 10, ty, x + w - 34, ty + 24], fill=(44, 58, 44), outline=INK, width=2)
    draw.polygon([(x + w - 34, ty), (x + w - 14, ty + 10), (x + w - 14, ty + 24),
                  (x + w - 34, ty + 24)], fill=(44, 58, 44), outline=INK)
    windows(draw, x + 18, ty + 6, 6, 1, 14, 9, 6, (60, 76, 62))
    draw.rectangle([x + 10, ty + 18, x + w - 14, ty + 21], fill=(196, 164, 84))
    for i in range(6):
        wx = x + 24 + i * ((w - 70) // 5)
        draw.ellipse([wx - 6, ty + 22, wx + 6, ty + 34], fill=INK)
    draw.line([x + 4, y + h - 4, x + w - 4, y + h - 4], fill=INK, width=3)
    for i in range(9):
        sx = x + 10 + i * ((w - 20) // 8)
        draw.line([sx, y + h - 8, sx, y + h - 1], fill=(110, 84, 60), width=3)
    chip(draw, x + 8, y + 6, "TIANJIN · 3 DAYS", INK)


def scene_congo(draw, x, y, w, h):
    sky(draw, x, y, w, h, (222, 232, 206), (244, 238, 214))
    draw.polygon([(x, y + h), (x, y + 26), (x + 70, y + 14), (x + 120, y + h)],
                 fill=(120, 156, 96))
    draw.polygon([(x + 90, y + h), (x + 140, y + 20), (x + w, y + 30), (x + w, y + h)],
                 fill=(96, 138, 84))
    draw.polygon([(x + 30, y + h), (x + w // 2 - 8, y + 30), (x + w // 2 + 16, y + 30),
                  (x + w - 40, y + h)], fill=(214, 192, 150))
    figure(draw, x + 62, y + h - 8, 17, INK, bundle=True)
    figure(draw, x + 96, y + h - 16, 14, (60, 50, 44), bundle=True)
    figure(draw, x + 122, y + h - 24, 11, (80, 64, 50), bundle=True)
    sx = x + w - 72
    draw.rectangle([sx + 26, y + 14, sx + 30, y + 44], fill=(110, 84, 60))
    draw.rounded_rectangle([sx, y + 6, sx + 60, y + 22], radius=3, fill=WHITE, outline=INK)
    draw.text((sx + 6, y + 9), "BURUNDI", font=sans_b(9), fill=INK)


def scene_brazil(draw, x, y, w, h):
    sky(draw, x, y, w, h, (216, 238, 222))
    cx = x + 56
    draw.polygon([(cx - 30, y + 8), (cx + 30, y + 8), (cx + 30, y + 30),
                  (cx, y + h - 6), (cx - 30, y + 30)], fill=GREEN, outline=INK, width=2)
    draw.ellipse([cx - 15, y + 16, cx + 15, y + 46], fill=(36, 70, 150))
    draw.arc([cx - 15, y + 22, cx + 15, y + 40], 20, 160, fill=WHITE, width=3)
    for sx, sy in ((-7, 26), (4, 32), (8, 24)):
        draw.ellipse([cx + sx - 2, y + sy - 2, cx + sx + 2, y + sy + 2], fill=WHITE)
    dx, dy = x + 104, y + 10
    draw.rectangle([dx, dy, dx + 52, dy + h - 20], fill=WHITE, outline=INK, width=2)
    draw.rectangle([dx, dy, dx + 52, dy + 12], fill=(250, 205, 60))
    for i in range(4):
        ly = dy + 20 + i * 9
        draw.line([dx + 8, ly, dx + 44 - (i % 2) * 12, ly], fill=MUTED, width=2)
    draw.ellipse([dx + 32, dy + h - 38, dx + 48, dy + h - 22], fill=RED)


def scene_quake(draw, x, y, w, h):
    sky(draw, x, y, w, h, (206, 230, 240))
    draw.rectangle([x, y + h - 26, x + w // 2, y + h], fill=(120, 160, 104))
    draw.rectangle([x + w // 2, y + h - 26, x + w, y + h], fill=(64, 140, 190))
    for i in range(3):
        wx = x + w // 2 + 10 + i * 26
        draw.arc([wx, y + h - 22, wx + 22, y + h - 10], 0, 180, fill=WHITE, width=2)
    cx, cy = x + w // 2 + 18, y + 26
    for r in (10, 20, 30):
        draw.arc([cx - r, cy - r, cx + r, cy + r], 300, 130, fill=RED, width=3)
    draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=RED)
    crack = [(x + 16, y + h - 24), (x + 34, y + h - 14), (x + 48, y + h - 22),
             (x + 66, y + h - 10), (x + 84, y + h - 18)]
    draw.line(crack, fill=INK, width=3)
    hx = x + 18
    draw.rectangle([hx, y + 16, hx + 34, y + h - 26], fill=(232, 222, 200), outline=INK)
    draw.polygon([(hx - 4, y + 16), (hx + 17, y + 4), (hx + 38, y + 16)],
                 fill=(150, 72, 48))
    chip(draw, x + w - 58, y + 6, "M5.3", RED)


def scene_europa(draw, x, y, w, h):
    sky(draw, x, y, w, h, (14, 18, 38), (30, 38, 70))
    for i in range(22):
        sx = x + 6 + (i * 41) % (w - 12)
        sy = y + 4 + (i * 19) % (h - 10)
        draw.ellipse([sx, sy, sx + 2, sy + 2], fill=WHITE)
    ex, ey, er = x + 34, y + h - 26, 24
    draw.ellipse([ex - er, ey - er, ex + er, ey + er], fill=(52, 110, 190))
    draw.pieslice([ex - er, ey - er, ex + er, ey + er], 200, 320, fill=(84, 160, 96))
    draw.arc([ex - er, ey - er, ex + er, ey + er], 0, 360, fill=(170, 210, 245), width=2)
    mx, my, mr = x + w - 30, y + 24, 17
    draw.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=(226, 214, 196))
    for i in range(4):
        ly = my - 10 + i * 7
        draw.line([mx - mr + 4, ly, mx + mr - 4, ly + 4], fill=(178, 120, 84), width=2)
    draw.arc([ex - 6, y + 6, mx + 10, ey + 16], 285, 95, fill=(250, 205, 90), width=2)
    # spacecraft on the arc
    px, py = x + w // 2 + 6, y + 22
    draw.rectangle([px - 34, py - 7, px - 10, py + 7], fill=(52, 90, 160), outline=WHITE)
    draw.rectangle([px + 10, py - 7, px + 34, py + 7], fill=(52, 90, 160), outline=WHITE)
    for i in range(3):
        draw.line([px - 28 + i * 8, py - 7, px - 28 + i * 8, py + 7], fill=WHITE, width=1)
        draw.line([px + 16 + i * 8, py - 7, px + 16 + i * 8, py + 7], fill=WHITE, width=1)
    draw.rounded_rectangle([px - 9, py - 10, px + 9, py + 10], radius=3,
                           fill=(210, 214, 220), outline=INK)
    draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=AMBER)
    chip(draw, x + 8, y + 6, "~3,200 KM", BLUE)


SCENES = {
    "kyiv": scene_kyiv,
    "temp": scene_temp,
    "india": scene_india,
    "jobs": scene_jobs,
    "eu": scene_eu_visa,
    "chip": scene_chip,
    "gaza": lambda d, x, y, w, h: tents(d, x, y, w, h, (64, 116, 160)),
    "nepal": scene_nepal,
    "train": scene_train,
    "congo": scene_congo,
    "brazil": scene_brazil,
    "quake": scene_quake,
    "europa": scene_europa,
}

LEADS = [
    ("kyiv", "UKRAINE · KYIV", RED,
     "Russian drone hits Kyiv mall; 4 killed, 30+ hurt",
     "Obolon mall; third day of daytime strikes.",
     "Why it matters: daytime civilian risk.",
     "KYIV REPORTS · REPORTED"),
    ("temp", "CLIMATE · COPERNICUS", RED,
     "November passes 2°C: +2.05°C above pre-industrial",
     "First month beyond the 2°C mark.",
     "Why it matters: 2°C now breached.",
     "COPERNICUS PRELIMINARY · OFFICIAL"),
    ("india", "INDIA · PARLIAMENT", BLUE,
     "India upper house backs 550→850 seats, 177–65",
     "Lower-house expansion plan endorsed.",
     "Why it matters: representation redrawn.",
     "PARLIAMENT VOTE · CONFIRMED"),
]

SMALL = [
    ("jobs", "USA · LABOUR", TEAL, "US jobless claims 181,000", "Lowest since 1969",
     "US OFFICIAL DATA · OFFICIAL"),
    ("eu", "EU · MINISTERS", BLUE, "EU curb on Russian visas", "Ministers agree 8 steps",
     "EU MINISTERS · CONFIRMED"),
    ("chip", "USA · SENATE", PURPLE, "Huang: chips smuggled", "Nvidia: chips reach China",
     "SENATE TESTIMONY · REPORTED"),
    ("gaza", "GAZA · STORM", BLUE, "Winter storm floods camps", "67 camps · 4,902 families",
     "AID REPORTS · REPORTED"),
    ("nepal", "NEPAL · FLOODS", BLUE, "Flood missing declared dead", "3,915 people confirmed",
     "NEPAL OFFICIALS · CONFIRMED"),
    ("train", "N. KOREA · CHINA", INK, "Kim ends 3-day China visit", "Armored train home",
     "STATE REPORTS · REPORTED"),
    ("congo", "DR CONGO · BURUNDI", GREEN, "Rebels force mass flight", "1,725 flee to Burundi",
     "AID REPORTS · REPORTED"),
    ("brazil", "BRAZIL · LAW", GREEN, "Security amendment enacted", "New measure now in force",
     "ENACTED LAW · CONFIRMED"),
    ("quake", "AUSTRALIA · QLD", RED, "M5.3 quake off Queensland", "Coast shaken by tremor",
     "SEISMIC REPORT · CONFIRMED"),
    ("europa", "NASA · SPACE", BLUE, "Europa Clipper Earth flyby", "Pass at about 3,200 km",
     "NASA · CONFIRMED"),
]

BRIEFS = [
    ("CLIMATE · WMO", "El Niño strongest since 1950 forecast"),
    ("HORMUZ · CBS", "Tanker mine claim; US sees no proof"),
    ("CRYPTO · MARKETS", "Bitcoin falls to two-year low"),
    ("WALL ST · MARKETS", "Mixed: Nasdaq +0.3%, Dow −0.2%"),
    ("JAPAN · MARKETS", "Yen breaches 161 per dollar"),
    ("DENMARK · FRANCE", "Joins nuclear deterrence pact"),
    ("EU · COMMISSION", "Faults Meta over AI scam ads"),
    ("RUSSIA · ENVOYS", "UK/French summoned over Macron–Burnham call"),
    ("NORWAY · NOBEL", "Committee chair ousted"),
    ("ISRAEL · KNESSET", "Six MPs back Eisenkot bid"),
    ("BEIRUT · LEBANON", "Hezbollah–army clashes, day 3"),
    ("HAITI · CARREFOUR", "Joint force retakes plant"),
    ("CANADA · BILL C-39", "Passes; 2030 climate target to be missed"),
    ("SUDAN · NYALA", "Drone hits UN guesthouse"),
    ("ETHIOPIA", "Parliament backs presidential shift"),
    ("PAPUA · UNREST", "At least 37 dead"),
    ("USA · ENERGY", "Trump signs 2.5% permitting law"),
    ("ARGENTINA · MINING", "BHP–Lundin $8.7B copper-gold"),
    ("OIL · BRENT", "Falls 2.5% to $92.94"),
    ("MALAYSIA · COURT", "Ex-PM Muhyiddin acquitted of sedition"),
    ("CHESS · WORLD CH", "Game 8 drawn; Sindarov leads 5–3"),
    ("GAZA · HOSPITALS", "Days of fuel left"),
    ("SAUDI · RIYADH", "Houthi debris hits tower; 4 hurt"),
]

STATS = [
    ("4 KILLED", "KYIV MALL"),
    ("+2.05°C", "NOVEMBER"),
    ("550→850", "INDIA SEATS"),
    ("177–65", "INDIA VOTE"),
    ("181,000", "US JOBLESS"),
    ("67 CAMPS", "GAZA FLOODS"),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead
    d.rectangle([MARGIN, 14, W - MARGIN, 17], fill=INK)
    d.text((MARGIN, 22), "Thursday 3 December 2026", font=serif_b(38), fill=INK)
    right_text(d, "FRONT PAGE", W - MARGIN, 32, sans_b(15), RED)
    d.text((MARGIN, 66), "The Thursday front page — every story below is dated this one day.",
           font=sans(12), fill=MUTED)
    right_text(d, "36 stories · 13 drawn scenes", W - MARGIN, 66, sans_b(12), INK)
    d.rectangle([MARGIN, 84, W - MARGIN, 86], fill=INK)

    # ---- numbers strip
    strip_y, strip_h = 92, 34
    d.rectangle([MARGIN, strip_y, W - MARGIN, strip_y + strip_h], fill=INK)
    cell_w = CONTENT_W / len(STATS)
    for i, (value, label) in enumerate(STATS):
        cx = MARGIN + cell_w * i + cell_w / 2
        vw = text_w(d, value, sans_b(16))
        d.text((cx - vw / 2, strip_y + 3), value, font=sans_b(16), fill=WHITE)
        lw = text_w(d, label, sans_b(9))
        d.text((cx - lw / 2, strip_y + 22), label, font=sans_b(9), fill=(196, 188, 172))
        if i:
            d.line([MARGIN + cell_w * i, strip_y + 5,
                    MARGIN + cell_w * i, strip_y + strip_h - 5],
                   fill=(90, 88, 84), width=1)

    # ---- three leads
    lead_y, lead_h = 134, 252
    lead_ws = [317, 317, 318]
    lead_xs = [MARGIN, MARGIN + 329, MARGIN + 658]
    for (kind, kicker, color, headline, deck, why, source), x, w in zip(
            LEADS, lead_xs, lead_ws):
        d.rectangle([x, lead_y, x + w, lead_y + lead_h], outline=RULE, width=1)
        d.rectangle([x, lead_y, x + w, lead_y + 4], fill=color)
        SCENES[kind](d, x + 1, lead_y + 5, w - 2, 100)
        tx = x + 12
        d.text((tx, lead_y + 112), kicker, font=sans_b(11), fill=color)
        draw_wrap(d, headline, tx, lead_y + 128, w - 24, serif_b(22), INK, 24,
                  max_lines=3)
        d.text((tx, lead_y + 202), deck, font=sans(12), fill=MUTED)
        d.text((tx, lead_y + 218), why, font=sans_b(12), fill=INK)
        d.line([tx, lead_y + 236, x + w - 12, lead_y + 236], fill=RULE, width=1)
        d.ellipse([tx, lead_y + 241, tx + 7, lead_y + 248], fill=color)
        d.text((tx + 12, lead_y + 240), source, font=sans_b(9), fill=MUTED)

    # ---- ten small scenes
    sec_y = lead_y + lead_h + 12
    d.text((MARGIN, sec_y), "TEN MORE SCENES", font=sans_b(13), fill=INK)
    d.line([MARGIN + 150, sec_y + 8, W - MARGIN, sec_y + 8], fill=RULE, width=1)
    grid_y = sec_y + 22
    cols, gap = 5, 12
    cell_w = (CONTENT_W - gap * (cols - 1)) / cols
    cell_h = 128
    for i, (kind, kicker, color, headline, detail, source) in enumerate(SMALL):
        col, row = i % cols, i // cols
        x = MARGIN + col * (cell_w + gap)
        y = grid_y + row * (cell_h + 10)
        d.rectangle([x, y, x + cell_w, y + cell_h], outline=RULE, width=1)
        SCENES[kind](d, x + 1, y + 1, int(cell_w) - 2, 50)
        tx = x + 8
        d.text((tx, y + 55), kicker, font=sans_b(9), fill=color)
        hy = draw_wrap(d, headline, tx, y + 67, cell_w - 16, sans_b(14), INK, 15,
                       max_lines=2)
        d.text((tx, hy + 1), detail, font=sans(11), fill=MUTED)
        d.line([tx, y + cell_h - 15, x + cell_w - 8, y + cell_h - 15], fill=RULE, width=1)
        d.ellipse([tx, y + cell_h - 11, tx + 6, y + cell_h - 5], fill=color)
        d.text((tx + 10, y + cell_h - 12), source, font=sans_b(8), fill=MUTED)

    # ---- brief panel: 23 one-line stories
    brief_y = grid_y + 2 * cell_h + 10 + 10
    brief_h = 260
    d.rectangle([MARGIN, brief_y, W - MARGIN, brief_y + brief_h], outline=INK, width=2)
    d.rectangle([MARGIN, brief_y, W - MARGIN, brief_y + 28], fill=INK)
    d.text((MARGIN + 12, brief_y + 6), "BRIEFING — 23 MORE STORIES",
           font=sans_b(14), fill=WHITE)
    right_text(d, "one line each · region + source", W - MARGIN - 12, brief_y + 8,
               sans(11), (196, 188, 172))
    rows = 12
    row_h = (brief_h - 40) / rows
    col_xs = [MARGIN + 12, W // 2 + 12]
    col_w = CONTENT_W // 2 - 24
    d.line([W // 2, brief_y + 36, W // 2, brief_y + brief_h - 8], fill=RULE, width=1)
    for i, (label, text) in enumerate(BRIEFS):
        col = 0 if i < rows else 1
        row = i if i < rows else i - rows
        x = col_xs[col]
        y = brief_y + 38 + row * row_h
        num = str(i + 14)
        d.ellipse([x, y + 1, x + 17, y + 18], fill=RED if i % 2 == 0 else BLUE)
        nw = text_w(d, num, sans_b(9))
        d.text((x + 8.5 - nw / 2, y + 4), num, font=sans_b(9), fill=WHITE)
        label_text = label + " — "
        d.text((x + 23, y + 3), label_text, font=sans_b(12), fill=INK)
        lx = x + 23 + text_w(d, label_text, sans_b(12))
        d.text((lx, y + 3), text, font=sans(12), fill=(52, 50, 48))
        if row < rows - 1:
            d.line([x, y + row_h - 2, x + col_w, y + row_h - 2], fill=(226, 220, 204),
                   width=1)

    # ---- footer
    foot_y = brief_y + brief_h + 8
    d.line([MARGIN, foot_y, W - MARGIN, foot_y], fill=INK, width=2)
    d.text((MARGIN, foot_y + 7),
           "Excluded, not 3 Dec: 2 Dec Kyiv embassy blast; Mauritania boat; "
           "UAE quits Sudan Quad",
           font=sans(11), fill=MUTED)
    d.text((MARGIN, foot_y + 26), "All scenes drawn in code · no photographs · no downloads",
           font=sans(11), fill=MUTED)
    right_text(d, "36 stories · 13 drawn scenes · all Thu 3 Dec 2026",
               W - MARGIN, foot_y + 26, sans_b(12), INK)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    print(out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
