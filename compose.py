"""Draw entry/entry.png: a newspaper front page summing up
Thursday 3 December 2026 in one image.

Every illustration is drawn in code with PIL (flat vector-style scenes).
No photographs, no downloaded images. 1024x1024 PNG, <= 1 MiB.
Run: python3 compose.py
"""

import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry", "entry.png")

W, H = 1024, 1024
PAPER = (247, 241, 227)   # cream newspaper paper
INK = (28, 26, 23)
RED = (163, 22, 33)
BLUE = (31, 78, 121)
GREEN = (46, 107, 52)
GOLD = (138, 109, 27)
GREY = (107, 101, 92)
LIGHT = (233, 224, 205)
SKY = (178, 205, 222)
SEA = (120, 160, 190)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def text_w(d, text, fnt):
    return d.textlength(text, font=fnt)


def wrap(d, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if text_w(d, trial, fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(d, lines, x, y, fnt, fill, leading):
    for i, line in enumerate(lines):
        d.text((x, y + i * leading), line, font=fnt, fill=fill)


def fit_text(d, text, fnt, max_w, max_lines, label):
    """Wrap text and assert it fits; shorten by dropping words if not."""
    lines = wrap(d, text, fnt, max_w)
    while len(lines) > max_lines and len(text) > 12:
        text = text.rsplit(" ", 1)[0]
        lines = wrap(d, text, fnt, max_w)
    assert len(lines) <= max_lines, "%s overflows: %r" % (label, lines)
    return lines


def rule(d, x0, x1, y, weight, fill=INK):
    d.rectangle([x0, y, x1, y + weight - 1], fill=fill)


def panel_frame(d, x, y, w, h):
    d.rectangle([x, y, x + w - 1, y + h - 1], outline=INK, width=1)
    d.rectangle([x, y, x + w - 1, y + 1], fill=INK)


# ---------------------------------------------------------------- scenes
# Each scene draws inside the box (x, y, w, h) and must stay inside it.

def scene_train(d, x, y, w, h):
    """Kim's armoured train arriving in Beijing: flags, hall, train."""
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.rectangle([x, y + h - 34, x + w, y + h], fill=(120, 110, 96))
    # Great Hall columns
    for i in range(5):
        cx = x + 14 + i * (w - 28) // 4
        d.rectangle([cx - 5, y + 8, cx + 5, y + h - 34], fill=(240, 232, 214))
    d.rectangle([x + 6, y + 4, x + w - 6, y + 10], fill=RED)
    # China flag (left) and North Korea flag (right)
    d.rectangle([x + 14, y + 16, x + 44, y + 34], fill=(222, 41, 16))
    for sx, sy in [(20, 21), (27, 19), (27, 26), (32, 24)]:
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=(255, 215, 0))
    d.rectangle([x + w - 44, y + 16, x + w - 14, y + 34], fill=(255, 255, 255))
    d.rectangle([x + w - 44, y + 16, x + w - 14, y + 22], fill=(36, 101, 175))
    d.rectangle([x + w - 44, y + 28, x + w - 14, y + 34], fill=(237, 41, 65))
    d.ellipse([x + w - 32, y + 21, x + w - 26, y + 27], fill=RED)
    # train, lower and slimmer so the hall columns stay visible
    ty = y + h - 44
    d.rectangle([x + 10, ty, x + w - 10, ty + 14], fill=(34, 34, 40))
    d.rectangle([x + 10, ty + 14, x + w - 10, ty + 18], fill=RED)
    for i in range(7):
        wx = x + 18 + i * ((w - 36) // 7)
        d.rectangle([wx, ty + 3, wx + 12, ty + 10], fill=(220, 225, 230))
    d.rectangle([x, y + h - 8, x + w, y + h - 4], fill=(60, 56, 50))


def scene_capitol(d, x, y, w, h):
    """US Capitol dome and a document sheet."""
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    cx = x + w // 2
    d.rectangle([x + 8, y + h - 26, x + w - 8, y + h - 18], fill=(200, 192, 176))
    d.rectangle([cx - 34, y + h - 46, cx + 34, y + h - 26], fill=(238, 232, 218))
    d.pieslice([cx - 30, y + 14, cx + 30, y + 74], 180, 360, fill=(238, 232, 218))
    d.rectangle([cx - 2, y + 6, cx + 2, y + 16], fill=(238, 232, 218))
    d.ellipse([cx - 3, y + 3, cx + 3, y + 9], fill=GOLD)
    for i in range(5):
        px = cx - 26 + i * 13
        d.rectangle([px, y + h - 42, px + 5, y + h - 26], fill=(190, 182, 166))
    # document sheet, bottom right
    dx, dy = x + w - 62, y + h - 58
    d.rectangle([dx, dy, dx + 52, dy + 48], fill=(255, 255, 255),
                outline=INK, width=1)
    d.rectangle([dx + 4, dy + 5, dx + 48, dy + 11], fill=RED)
    for i in range(4):
        d.rectangle([dx + 4, dy + 16 + i * 7, dx + 48, dy + 18 + i * 7],
                    fill=(180, 180, 180))
    d.text((dx + 6, dy + 36), "419-4", font=font(SANS_B, 11), fill=INK)


def scene_syria(d, x, y, w, h):
    """Two flags and an aid crate: US clears military aid to Syria."""
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    # US flag
    fx, fy = x + 12, y + 12
    for i in range(7):
        d.rectangle([fx, fy + i * 5, fx + 74, fy + i * 5 + 5],
                    fill=(255, 255, 255) if i % 2 else (178, 34, 52))
    d.rectangle([fx, fy, fx + 30, fy + 20], fill=(60, 59, 110))
    for r in range(3):
        for c in range(4):
            d.ellipse([fx + 4 + c * 7, fy + 4 + r * 6,
                       fx + 6 + c * 7, fy + 6 + r * 6], fill=(255, 255, 255))
    # Syrian flag (green-white-black, three red stars)
    sx, sy = x + w - 86, y + 12
    d.rectangle([sx, sy, sx + 74, sy + 12], fill=(0, 122, 61))
    d.rectangle([sx, sy + 12, sx + 74, sy + 24], fill=(255, 255, 255))
    d.rectangle([sx, sy + 24, sx + 74, sy + 36], fill=(0, 0, 0))
    for i in range(3):
        cx = sx + 14 + i * 24
        d.ellipse([cx - 3, sy + 15, cx + 3, sy + 21], fill=(206, 17, 38))
    # aid crate
    cx0 = x + w // 2 - 34
    cy0 = y + h - 52
    d.rectangle([cx0, cy0, cx0 + 68, cy0 + 42], fill=(196, 164, 110),
                outline=INK, width=1)
    d.line([cx0, cy0, cx0 + 68, cy0 + 42], fill=INK, width=1)
    d.line([cx0 + 68, cy0, cx0, cy0 + 42], fill=INK, width=1)
    d.text((cx0 + 20, cy0 + 14), "AID", font=font(SANS_B, 13), fill=INK)
    d.rectangle([x, y + h - 10, x + w, y + h], fill=(120, 110, 96))

def scene_storm(d, x, y, w, h):
    """California storm: dark clouds, rain, flooded road, stranded car."""
    d.rectangle([x, y, x + w, y + h], fill=(90, 100, 110))
    d.ellipse([x + 8, y + 4, x + 70, y + 34], fill=(60, 66, 74))
    d.ellipse([x + 44, y - 2, x + 110, y + 28], fill=(70, 76, 84))
    d.ellipse([x + w - 90, y + 6, x + w - 20, y + 36], fill=(60, 66, 74))
    for i in range(9):
        rx = x + 12 + i * 20
        d.line([rx, y + 40, rx - 6, y + 58], fill=(200, 210, 220), width=2)
    # flooded road
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(70, 110, 140))
    d.rectangle([x, y + h - 30, x + w, y + h - 26], fill=(120, 110, 96))
    # stranded car, half in water
    cx = x + w // 2 - 40
    cy = y + h - 44
    d.rectangle([cx, cy, cx + 80, cy + 16], fill=RED)
    d.rectangle([cx + 14, cy - 12, cx + 62, cy], fill=RED)
    d.rectangle([cx + 20, cy - 9, cx + 34, cy - 2], fill=(200, 220, 235))
    d.rectangle([cx + 40, cy - 9, cx + 56, cy - 2], fill=(200, 220, 235))
    d.ellipse([cx + 10, cy + 12, cx + 24, cy + 26], fill=INK)
    d.ellipse([cx + 56, cy + 12, cx + 70, cy + 26], fill=INK)
    # hillside with mudslide
    d.polygon([(x, y + h - 30), (x + 52, y + 22), (x + 92, y + h - 30)],
              fill=(96, 78, 58))
    d.polygon([(x + 52, y + 22), (x + 70, y + 40), (x + 92, y + h - 30),
               (x + 60, y + h - 30)], fill=(140, 110, 80))


def scene_parliament(d, x, y, w, h):
    """New Delhi parliament colonnade with a ballot box."""
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    cx = x + w // 2
    # circular colonnade
    d.rectangle([cx - 78, y + 26, cx + 78, y + h - 30], fill=(238, 232, 218))
    d.rectangle([cx - 78, y + 20, cx + 78, y + 28], fill=(200, 192, 176))
    d.rectangle([cx - 30, y + 8, cx + 30, y + 22], fill=(200, 192, 176))
    for i in range(9):
        px = cx - 72 + i * 18
        d.rectangle([px, y + 30, px + 7, y + h - 30], fill=(190, 182, 166))
    d.rectangle([x, y + h - 30, x + w, y + h - 22], fill=(120, 110, 96))
    # ballot box with a paper slip
    bx, by = x + w - 56, y + h - 40
    d.rectangle([bx, by, bx + 44, by + 30], fill=(255, 255, 255),
                outline=INK, width=1)
    d.rectangle([bx + 12, by - 2, bx + 32, by + 2], fill=INK)
    d.rectangle([bx + 16, by - 14, bx + 28, by - 2], fill=(255, 255, 255),
                outline=INK, width=1)
    d.text((bx + 8, by + 10), "VOTE", font=font(SANS_B, 12), fill=RED)


def scene_chess(d, x, y, w, h):
    """Chess board at left, two large kings at right, score strip below."""
    d.rectangle([x, y, x + w, y + h], fill=(214, 200, 170))
    bs = 56
    bx, by = x + 10, y + 4
    sq = bs // 8
    for r in range(8):
        for c in range(8):
            col = (240, 230, 205) if (r + c) % 2 == 0 else (120, 90, 60)
            d.rectangle([bx + c * sq, by + r * sq,
                         bx + (c + 1) * sq, by + (r + 1) * sq], fill=col)
    # white king and black king, standing right of the board
    for kx, col in [(x + 84, (255, 255, 255)), (x + 122, (30, 30, 30))]:
        d.rectangle([kx, y + 18, kx + 24, y + 52], fill=col,
                    outline=INK, width=1)
        d.rectangle([kx - 3, y + 14, kx + 27, y + 18], fill=col,
                    outline=INK, width=1)
        d.ellipse([kx + 8, y + 4, kx + 16, y + 14], fill=col,
                  outline=INK, width=1)
    # score strip
    d.rectangle([x + 10, y + h - 22, x + w - 10, y + h - 6], fill=INK)
    d.text((x + w // 2 - 34, y + h - 21), "4.5 - 2.5",
           font=font(SANS_B, 13), fill=(255, 255, 255))


def scene_cricket(d, x, y, w, h):
    """Batsman, stumps, ball flying to the boundary."""
    d.rectangle([x, y, x + w, y + h], fill=(150, 190, 110))
    d.rectangle([x, y + h - 22, x + w, y + h], fill=(110, 150, 80))
    # stumps
    sx = x + w - 40
    for i in range(3):
        d.rectangle([sx + i * 6, y + h - 52, sx + i * 6 + 3, y + h - 22],
                    fill=(230, 200, 120))
    d.rectangle([sx - 2, y + h - 56, sx + 18, y + h - 53], fill=(230, 200, 120))
    # batsman
    bx = x + 30
    ground = y + h - 22
    d.ellipse([bx + 8, y + 6, bx + 26, y + 20], fill=(210, 170, 130))
    d.rectangle([bx + 10, y + 20, bx + 24, y + 36], fill=(255, 255, 255))
    d.rectangle([bx + 12, y + 36, bx + 19, ground], fill=(40, 40, 60))
    d.rectangle([bx + 20, y + 36, bx + 27, ground], fill=(40, 40, 60))
    # bat swung high
    d.line([bx + 24, y + 28, bx + 52, y + 4], fill=(190, 150, 90), width=5)
    # red ball in the air
    d.ellipse([x + w - 84, y + 8, x + w - 70, y + 22], fill=RED)
    d.arc([x + w - 96, y + 2, x + w - 58, y + 30], 200, 340,
          fill=(255, 255, 255), width=2)
    # score box
    d.rectangle([x + 8, y + h - 22, x + 74, y + h - 4], fill=INK)
    d.text((x + 12, y + h - 21), "105  MARSH",
           font=font(SANS_B, 12), fill=(255, 255, 255))


def scene_bannu(d, x, y, w, h):
    """Rickshaw on a road, three candles of remembrance."""
    d.rectangle([x, y, x + w, y + h], fill=(226, 214, 188))
    d.rectangle([x, y + h - 24, x + w, y + h], fill=(120, 110, 96))
    d.line([x, y + h - 16, x + w, y + h - 16], fill=(255, 255, 255), width=2)
    # rickshaw
    rx, ry = x + 14, y + h - 52
    d.rectangle([rx, ry, rx + 58, ry + 20], fill=(20, 120, 90))
    d.rectangle([rx + 8, ry - 16, rx + 50, ry], fill=(20, 120, 90))
    d.ellipse([rx + 6, ry + 16, rx + 22, ry + 32], fill=INK)
    d.ellipse([rx + 40, ry + 16, rx + 56, ry + 32], fill=INK)
    d.rectangle([rx + 58, ry + 6, rx + 74, ry + 10], fill=INK)
    # three candles
    for i in range(3):
        cx = x + w - 76 + i * 24
        d.rectangle([cx, y + 26, cx + 10, y + 52], fill=(255, 255, 255),
                    outline=INK, width=1)
        d.ellipse([cx + 2, y + 14, cx + 8, y + 26], fill=(255, 180, 40))
    d.text((x + w - 78, y + 56), "BANNU", font=font(SANS_B, 11), fill=INK)


def scene_boarding(d, x, y, w, h):
    """Frigate, tanker and helicopter fast-roping a boarding team."""
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.rectangle([x, y + h - 30, x + w, y + h], fill=SEA)
    for i in range(3):
        wy = y + h - 24 + i * 6
        d.line([x + 6 + i * 30, wy, x + 40 + i * 30, wy], fill=(255, 255, 255),
               width=2)
    # tanker
    tx, ty = x + 8, y + h - 52
    d.rectangle([tx, ty, tx + 92, ty + 22], fill=(120, 60, 50))
    d.rectangle([tx + 70, ty - 14, tx + 92, ty], fill=(200, 200, 200))
    d.rectangle([tx + 4, ty - 8, tx + 14, ty], fill=(200, 200, 200))
    # frigate
    fx, fy = x + w - 88, y + h - 48
    d.polygon([(fx, fy + 18), (fx + 80, fy + 18), (fx + 68, fy),
               (fx + 12, fy)], fill=(90, 100, 110))
    d.rectangle([fx + 30, fy - 12, fx + 52, fy], fill=(120, 130, 140))
    d.rectangle([fx + 52, fy - 22, fx + 56, fy - 12], fill=(120, 130, 140))
    # helicopter with rope
    hx, hy = x + w // 2 - 10, y + 6
    d.ellipse([hx, hy, hx + 34, hy + 14], fill=(60, 70, 80))
    d.rectangle([hx - 16, hy + 4, hx + 50, hy + 7], fill=INK)
    d.line([hx + 17, hy + 14, hx + 17, hy + 44], fill=INK, width=2)
    d.ellipse([hx + 12, hy + 44, hx + 22, hy + 54], fill=INK)

def scene_space_weapon(d, x, y, w, h):
    """Satellite on an orbit ring above the Earth, a projectile inbound."""
    d.rectangle([x, y, x + w, y + h], fill=(16, 24, 40))
    for sx, sy in [(x + 14, y + 12), (x + 60, y + 8), (x + w - 20, y + 18),
                   (x + 30, y + 30), (x + w - 50, y + 40), (x + 90, y + 26)]:
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
    # Earth arc — bbox chosen so only its upper half is drawn, inside the scene
    d.pieslice([x - 40, y + h - 62, x + w + 40, y + h + 32], 180, 360,
               fill=(40, 90, 160))
    d.arc([x - 40, y + h - 62, x + w + 40, y + h + 32], 180, 360,
          fill=(120, 180, 220), width=2)
    # orbit ring
    d.arc([x + 6, y + 2, x + w - 6, y + h - 10], 200, 520,
          fill=(200, 200, 200), width=1)
    # satellite
    sx, sy = x + w // 2 - 8, y + 14
    d.rectangle([sx, sy, sx + 16, sy + 10], fill=(200, 200, 210),
                outline=INK, width=1)
    d.rectangle([sx - 18, sy + 2, sx, sy + 8], fill=(40, 90, 160))
    d.rectangle([sx + 16, sy + 2, sx + 34, sy + 8], fill=(40, 90, 160))
    # inbound projectile
    d.ellipse([x + w - 34, y + 34, x + w - 24, y + 44], fill=RED)
    d.line([x + w - 44, y + 44, x + w - 34, y + 38], fill=RED, width=2)


def scene_germany_space(d, x, y, w, h):
    """Satellite over a German tricolour band, euro figure."""
    d.rectangle([x, y, x + w, y + h], fill=(16, 24, 40))
    for sx, sy in [(x + 10, y + 10), (x + 44, y + 6), (x + w - 16, y + 14),
                   (x + 70, y + 22), (x + 20, y + 30)]:
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
    # satellite
    sx, sy = x + w // 2 - 10, y + 10
    d.rectangle([sx, sy, sx + 20, sy + 12], fill=(200, 200, 210),
                outline=INK, width=1)
    d.rectangle([sx - 20, sy + 3, sx, sy + 9], fill=GOLD)
    d.rectangle([sx + 20, sy + 3, sx + 40, sy + 9], fill=GOLD)
    # German tricolour band at the bottom
    d.rectangle([x, y + h - 30, x + w, y + h - 20], fill=(20, 20, 20))
    d.rectangle([x, y + h - 20, x + w, y + h - 10], fill=(221, 0, 0))
    d.rectangle([x, y + h - 10, x + w, y + h], fill=(255, 206, 0))
    d.text((x + 8, y + 6), "€6.7bn", font=font(SANS_B, 15), fill=GOLD)


def scene_un(d, x, y, w, h):
    """UN emblem: globe with olive branches, scales of justice below."""
    d.rectangle([x, y, x + w, y + h], fill=(226, 214, 188))
    cx, cy = x + w // 2, y + 30
    d.ellipse([cx - 24, cy - 24, cx + 24, cy + 24], fill=(120, 160, 200),
              outline=INK, width=1)
    d.ellipse([cx - 12, cy - 24, cx + 12, cy + 24], outline=INK, width=1)
    d.line([cx - 24, cy, cx + 24, cy], fill=INK, width=1)
    d.arc([cx - 24, cy - 12, cx + 24, cy + 12], 0, 360, fill=INK, width=1)
    # olive branches
    d.arc([cx - 34, cy - 6, cx - 8, cy + 26], 90, 270, fill=GREEN, width=3)
    d.arc([cx + 8, cy - 6, cx + 34, cy + 26], 270, 90, fill=GREEN, width=3)
    # scales
    sy = y + h - 26
    d.line([cx, cy + 26, cx, sy], fill=INK, width=2)
    d.line([cx - 22, cy + 30, cx + 22, cy + 30], fill=INK, width=2)
    d.polygon([(cx - 28, sy), (cx - 16, sy), (cx - 22, sy - 10)],
              outline=INK, fill=(200, 190, 160))
    d.polygon([(cx + 16, sy), (cx + 28, sy), (cx + 22, sy - 10)],
              outline=INK, fill=(200, 190, 160))


def scene_pmi(d, x, y, w, h):
    """Factory with a gauge dial reading 50.9."""
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    # factory
    fx, fy = x + 8, y + h - 40
    d.rectangle([fx, fy, fx + 74, fy + 30], fill=(120, 110, 100))
    d.rectangle([fx + 58, fy - 14, fx + 66, fy], fill=(120, 110, 100))
    d.ellipse([fx + 58, fy - 18, fx + 66, fy - 14], fill=(90, 84, 76))
    for i in range(3):
        d.rectangle([fx + 8 + i * 22, fy + 8, fx + 22 + i * 22, fy + 20],
                    fill=(220, 225, 230))
    # gauge
    cx, cy = x + w - 44, y + 34
    d.pieslice([cx - 30, cy - 30, cx + 30, cy + 30], 180, 360,
               fill=(255, 255, 255), outline=INK, width=1)
    d.pieslice([cx - 30, cy - 30, cx + 30, cy + 30], 180, 270,
               fill=(120, 180, 120))
    d.pieslice([cx - 30, cy - 30, cx + 30, cy + 30], 270, 360,
               fill=(220, 120, 60))
    d.line([cx, cy, cx + 20, cy - 6], fill=RED, width=3)
    d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=INK)
    d.text((cx - 14, cy + 4), "50.9", font=font(SANS_B, 12), fill=INK)
    d.text((x + 8, y + h - 20), "SERVICES", font=font(SANS_B, 10),
           fill=INK)


SCENES = [scene_train, scene_capitol, scene_syria, scene_storm,
          scene_parliament, scene_chess, scene_cricket, scene_bannu,
          scene_boarding, scene_space_weapon, scene_germany_space,
          scene_un, scene_pmi]

# ---------------------------------------------------------------- data
# (number, tag, headline, deck, region)
FEATURED = [
    (1, "ASIA", "Kim heads home after first state visit to China",
     "Xi pledges 'unwavering support' as the 44-year-first visit ends.", "Asia"),
    (2, "AMERICAS", "Senate passes Epstein files bill; Trump to decide",
     "Second transparency act passes unanimously and goes to the president.", "Americas"),
    (3, "MIDDLE EAST", "Trump clears Syria for US military aid",
     "Determination opens the door to arms and assistance for Damascus.", "Middle East"),
    (4, "AMERICAS", "California storm kills at least 3; emergency declared",
     "Floods strand drivers; one man missing in a Ventura debris flow.", "Americas"),
    (5, "ASIA", "Rajya Sabha votes today on delimitation, women's quota",
     "After a debate to 2 a.m., the Upper House decides the 850-seat plan.", "Asia"),
    (6, "EUROPE", "Gukesh presses, Sindarov holds: 4.5–2.5",
     "Game 7 drawn in 48 moves; the challenger keeps his lead in Geneva.", "Europe"),
    (7, "OCEANIA", "Marsh's second straight hundred beats England",
     "105 off 58 balls wins the dead rubber by 33 runs; England take the series.", "Oceania"),
    (8, "ASIA", "Bannu bomb kills 3 schoolchildren and a driver",
     "An IED hits rickshaws carrying pupils home; province blames the TTP.", "Asia"),
    (9, "EUROPE", "EU boards 'shadow fleet' tanker off Oman",
     "Spanish commandos fast-rope onto the Soufia 1 and find it flagless.", "Europe"),
    (10, "GLOBAL", "Pentagon: China tested a space weapon",
     "An orbital kinetic test in late October could strike other satellites.", "Global"),
    (11, "EUROPE", "Germany plans a €6.7bn space defence package",
     "Berlin to put a satellite-defence plan before parliament within weeks.", "Europe"),
    (12, "MIDDLE EAST", "UN: Israel likely committed war crimes in Lebanon",
     "Rights office cites forced displacement and unlawful airstrikes.", "Middle East"),
    (13, "ASIA", "Japan services slow to a six-month low",
     "PMI eases to 50.9 in November; confidence at its weakest since Covid.", "Asia"),
]

INDEX = [
    "14  UAE quits the Sudan Quad, limiting its role to aid",
    "15  Israel demolishes six settler outposts",
    "16  Pope condemns attacks on West Bank churches",
    "17  Eisenkot and Bennett seal a coalition deal in Israel",
    "18  Feijóo vows to form a 'stable' government in Spain",
    "19  Nobel Peace Prize chief denied a new term",
    "20  Gold Fields lifts Northern Star bid to $26bn",
    "21  Haiti opens a new public hospital",
    "22  New Jersey man kills 2 children and an officer",
    "23  Enormous wildlife crossing opens in Los Angeles",
    "24  Thaksin's lèse-majesté acquittal is upheld",
    "25  Russia: Ukraine used Albania's coast in Libya attack",
    "26  Rubio warns of war spillover dangers",
    "27  Judge approves Epstein estate's $35m settlement",
    "28  Hezbollah supporters protest in Beirut, second night",
    "29  Pakistan and Russia agree trade to $5bn by 2030",
    "30  EU agrees a travel app to speed up border checks",
]

NUMBERS = [
    ("4.5–2.5", "Sindarov leads Gukesh"),
    ("105", "Marsh's hundred"),
    ("3", "killed in California storm"),
    ("€6.7bn", "Germany space plan"),
    ("50.9", "Japan services PMI"),
    ("33 runs", "Australia beat England"),
]

# (label, count, colour)
REGIONS = [
    ("Europe", 7, (31, 78, 121)),
    ("Americas", 7, (163, 22, 33)),
    ("Asia", 6, (46, 107, 52)),
    ("Middle East", 6, (138, 109, 27)),
    ("Oceania", 1, (120, 90, 160)),
    ("Global", 3, (107, 101, 92)),
]

DATE_CHECK = [
    "NOT today: Michael Caine dies at 93 — 1 Dec",
    "Warren Buffett dies at 96 — 1 Dec; Schumer re-elected — 1 Dec",
    "Kyiv daytime strike kills 6 — 1 Dec; Estonia border shut — 1 Dec",
    "'Slopaganda' is Oxford's word of the year — announced 1 Dec",
    "South Africa beat Bangladesh in the 1st ODI — 1 Dec",
    "Spain votes: PP 134, Vox 53 — 29 Nov; LA 5.0 quake — 28 Nov",
]

# lon, lat, label offset (dx, dy) for the leader line
PINS = [
    (116, 40, 6, -14),    # 1 Beijing
    (-77, 39, 6, -14),    # 2 Washington
    (36, 33, 8, -16),     # 3 Damascus
    (-118, 34, -30, -12),  # 4 California
    (77, 28, 6, -14),     # 5 Delhi
    (6, 46, 10, -18),     # 6 Geneva
    (149, -35, -6, -18),  # 7 Canberra
    (70, 33, 6, 4),       # 8 Bannu
    (59, 20, 8, 2),       # 9 Arabian Sea
    (-30, 0, 6, -14),     # 10 Atlantic (global)
    (13, 52, -16, 8),     # 11 Berlin
    (35, 33, -24, 10),    # 12 Lebanon
    (139, 35, 6, -14),    # 13 Tokyo
]

# Simplified continent outlines in (lon, lat) pairs.
CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-75, 73), (-60, 62),
     (-55, 47), (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16),
     (-105, 20), (-115, 28), (-125, 40), (-125, 49), (-140, 60),
     (-160, 58), (-168, 66)],
    # South America
    [(-80, 10), (-60, 8), (-50, 0), (-35, -8), (-40, -22), (-48, -28),
     (-58, -38), (-65, -50), (-70, -54), (-73, -40), (-75, -20),
     (-80, -5), (-80, 10)],
    # Africa
    [(-17, 15), (-10, 31), (10, 37), (20, 32), (32, 31), (35, 28),
     (43, 12), (51, 11), (48, -1), (40, -15), (35, -28), (20, -35),
     (12, -18), (9, -1), (-8, 5), (-17, 15)],
    # Eurasia
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 58), (10, 59),
     (18, 56), (21, 55), (28, 59), (30, 70), (45, 68), (60, 69),
     (75, 72), (100, 76), (130, 72), (160, 70), (178, 66), (170, 60),
     (160, 55), (142, 50), (140, 40), (130, 33), (120, 28), (110, 20),
     (105, 10), (100, 8), (95, 16), (90, 22), (80, 15), (77, 8),
     (72, 20), (66, 25), (60, 25), (52, 26), (48, 30), (43, 29),
     (36, 36), (30, 36), (22, 37), (12, 44), (3, 43), (-2, 37),
     (-10, 36)],
    # Australia
    [(114, -22), (122, -14), (132, -12), (142, -11), (146, -19),
     (150, -23), (153, -27), (150, -37), (140, -38), (132, -32),
     (124, -33), (115, -35), (114, -22)],
]

# ---------------------------------------------------------------- layout

def draw_panel(d, x, y, w, h, num, tag, headline, deck, scene_fn, large):
    panel_frame(d, x, y, w, h)
    scene_h = 100 if large else 66
    scene_fn(d, x + 1, y + 2, w - 2, scene_h)
    rule(d, x + 1, x + w - 2, y + 2 + scene_h, 1)
    tx = x + 8
    tw = w - 16
    if large:
        tag_f, head_f, deck_f = font(SANS_B, 11), font(SERIF_B, 17), font(SANS, 12)
        head_lead, deck_lead = 20, 14
    else:
        tag_f, head_f, deck_f = font(SANS_B, 9), font(SERIF_B, 13), font(SANS, 11)
        head_lead, deck_lead = 15, 13
    ty = y + 2 + scene_h + 4
    d.text((tx, ty), "%d · %s" % (num, tag), font=tag_f, fill=RED)
    hy = ty + 16 if large else ty + 13
    hlines = fit_text(d, headline, head_f, tw, 2, "panel %d headline" % num)
    draw_lines(d, hlines, tx, hy, head_f, INK, head_lead)
    dy = hy + len(hlines) * head_lead + 3
    dlines = fit_text(d, deck, deck_f, tw, 2, "panel %d deck" % num)
    draw_lines(d, dlines, tx, dy, deck_f, (60, 56, 50), deck_lead)
    assert dy + len(dlines) * deck_lead <= y + h - 4, \
        "panel %d overflows" % num


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 228, 238),
                outline=INK, width=1)
    d.text((x + 8, y + 5), "WHERE IT HAPPENED",
           font=font(SANS_B, 11), fill=INK)

    def proj(lon, lat):
        px = x + 8 + (lon + 170) / 360.0 * (w - 16)
        py = y + 26 + (83 - lat) / 138.0 * (h - 34)
        return (px, py)

    for poly in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=(196, 184, 150), outline=(120, 110, 90))
    for i, (lon, lat, dx, dy) in enumerate(PINS, start=1):
        px, py = proj(lon, lat)
        lx, ly = px + dx, py + dy
        d.line([px, py, lx, ly], fill=INK, width=1)
        d.ellipse([lx - 8, ly - 8, lx + 8, ly + 8], fill=RED,
                  outline=(255, 255, 255), width=1)
        fnt = font(SANS_B, 8)
        tw = text_w(d, str(i), fnt)
        d.text((lx - tw / 2, ly - 6), str(i), font=fnt, fill=(255, 255, 255))
        d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=INK)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 16
    cw = W - 2 * mx  # 992

    # Masthead rules
    rule(d, mx, W - mx, 10, 3)
    rule(d, mx, W - mx, 15, 1)
    # Date headline — the biggest element on the page
    date_f = font(SERIF_B, 46)
    date = "Thursday 3 December 2026"
    dw = text_w(d, date, date_f)
    d.text(((W - dw) / 2, 22), date, font=date_f, fill=INK)
    # Strapline
    strap_f = font(SERIF_I, 14)
    strap = ("Every story below happened, or was first reported, "
             "on this day.")
    sw = text_w(d, strap, strap_f)
    d.text(((W - sw) / 2, 78), strap, font=strap_f, fill=(60, 56, 50))

    # Number strip: 6 boxes
    sy, sh = 100, 44
    bw = (cw - 5 * 6) // 6
    for i, (num, label) in enumerate(NUMBERS):
        bx = mx + i * (bw + 6)
        d.rectangle([bx, sy, bx + bw, sy + sh], outline=INK, width=1)
        nf = font(SANS_B, 19)
        nw = text_w(d, num, nf)
        d.text((bx + (bw - nw) / 2, sy + 3), num, font=nf, fill=RED)
        lf = font(SANS, 10)
        lw = text_w(d, label, lf)
        assert lw <= bw - 6, "number label overflows: %s" % label
        d.text((bx + (bw - lw) / 2, sy + 26), label, font=lf, fill=INK)

    # Region bar: segments sum to 30
    total = sum(c for _, c, _ in REGIONS)
    assert total == 30, "region counts must sum to 30, got %d" % total
    ry, rh = 154, 14
    rx = mx
    for label, count, colour in REGIONS:
        seg_w = int(round(cw * count / total))
        d.rectangle([rx, ry, rx + seg_w, ry + rh], fill=colour)
        rx += seg_w
    # Region legend
    ly = 172
    lx = mx
    leg_f = font(SANS, 11)
    for label, count, colour in REGIONS:
        d.rectangle([lx, ly + 2, lx + 10, ly + 12], fill=colour)
        text = "%s %d" % (label, count)
        d.text((lx + 14, ly), text, font=leg_f, fill=INK)
        lx += 14 + text_w(d, text, leg_f) + 18

    # Section label
    d.text((mx, 194), "THE DAY IN PICTURES", font=font(SANS_B, 12), fill=INK)
    rule(d, mx, W - mx, 210, 1)

    # Large panels: 3 across, y 216..424
    lp_y, lp_h, lp_w = 216, 208, 325
    lp_xs = [16, 349, 682]
    for i in range(3):
        num, tag, head, deck, _reg = FEATURED[i]
        draw_panel(d, lp_xs[i], lp_y, lp_w, lp_h, num, tag, head, deck,
                   SCENES[i], large=True)

    # Small panels: 5 across, two rows
    sp_w, sp_h = 192, 152
    sp_xs = [16 + i * (sp_w + 8) for i in range(5)]
    for row in range(2):
        sy2 = 432 + row * (sp_h + 8)
        for col in range(5):
            i = 3 + row * 5 + col
            num, tag, head, deck, _reg = FEATURED[i]
            draw_panel(d, sp_xs[col], sy2, sp_w, sp_h, num, tag, head, deck,
                       SCENES[i], large=False)

    # Bottom section
    by = 752
    # Map, left
    draw_map(d, mx, by, 340, 124)
    # DATE CHECK box under the map
    dc_y, dc_h = 884, 94
    d.rectangle([mx, dc_y, mx + 340, dc_y + dc_h], outline=RED, width=2)
    d.text((mx + 8, dc_y + 5), "DATE CHECK — NOT TODAY",
           font=font(SANS_B, 11), fill=RED)
    dc_f = font(SANS, 10)
    for i, line in enumerate(DATE_CHECK):
        assert text_w(d, line, dc_f) <= 324, "date-check line overflows: %s" % line
        d.text((mx + 8, dc_y + 22 + i * 12), line, font=dc_f, fill=INK)
    # Index, right: two columns, 17 items
    ix = 372
    d.text((ix, by), "ALSO TODAY — 17 MORE STORIES",
           font=font(SANS_B, 12), fill=INK)
    rule(d, ix, W - mx, by + 18, 1)
    idx_f = font(SANS, 11)
    col_w = 312
    for k, item in enumerate(INDEX):
        col = k // 9
        row = k % 9
        lines = fit_text(d, item, idx_f, col_w, 2, "index %d" % (k + 14))
        iy = by + 26 + row * 24
        draw_lines(d, lines, ix + col * (col_w + 12), iy, idx_f, INK, 13)

    # Footer
    rule(d, mx, W - mx, 988, 1)
    foot_f = font(SANS, 10)
    foot = ("Thursday 3 December 2026 — 30 stories, every one happened or "
            "was first reported today. Drawn in code; no photographs.")
    fw = text_w(d, foot, foot_f)
    d.text(((W - fw) / 2, 994), foot, font=foot_f, fill=GREY)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, format="PNG", optimize=True)
    return OUT


if __name__ == "__main__":
    path = build()
    size = os.path.getsize(path)
    print("wrote %s (%d bytes)" % (path, size))
    assert size <= 1048576, "entry.png exceeds 1 MiB"
    with Image.open(path) as im:
        assert im.size == (1024, 1024), "wrong dimensions: %s" % (im.size,)
        assert im.format == "PNG"
    print("OK: 1024x1024 PNG, %d bytes" % size)
