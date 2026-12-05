#!/usr/bin/env python3
"""World Frontpage v2 — Friday 4 December 2026.
Improved generator for the make.fun news-image-20261204 entry.
Draws a one-page broadsheet (1024x1024) with Pillow only.
Deterministic: same input data -> identical PNG bytes.
"""
from PIL import Image, ImageDraw, ImageFont
import math, os

W = H = 1024
PAPER = (247, 241, 227)
CARD = (255, 253, 246)
NAVY = (26, 42, 74)
INK = (38, 36, 32)
GREY = (96, 90, 80)
RULE = (178, 166, 140)
RED = (179, 32, 44)
RED_D = (140, 22, 34)
GREEN = (30, 110, 70)
GOLD = (176, 132, 40)

FD = "/usr/share/fonts/truetype/liberation"
def F(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)
SER_B = lambda s: F("LiberationSerif-Bold.ttf", s)
SER = lambda s: F("LiberationSerif-Regular.ttf", s)
SER_I = lambda s: F("LiberationSerif-Italic.ttf", s)
SAN = lambda s: F("LiberationSans-Regular.ttf", s)
SAN_B = lambda s: F("LiberationSans-Bold.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def tw(text, font):
    return d.textlength(text, font=font)

def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(t, font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

def text_block(x, y, text, font, maxw, lh, fill=INK, max_lines=None):
    lines = wrap(text, font, maxw)
    if max_lines: lines = lines[:max_lines]
    for i, ln in enumerate(lines):
        d.text((x, y + i * lh), ln, font=font, fill=fill)
    return y + len(lines) * lh

def chip(x, y, label, color):
    f = SAN_B(9)
    w_ = tw(label, f) + 12
    d.rounded_rectangle([x, y, x + w_, y + 15], radius=4, outline=color, width=1)
    d.text((x + 6, y + 2.5), label, font=f, fill=color)
    return w_

def pin(x, y, num, r=11):
    d.ellipse([x - r, y - r, x + r, y + r], fill=RED, outline=(255, 253, 246), width=2)
    f = SAN_B(12 if r >= 11 else 9)
    s = str(num)
    d.text((x - tw(s, f) / 2, y - (7 if r >= 11 else 5.5)), s, font=f, fill=(255, 255, 255))

def corner_tag(x1, y1, label):
    f = SAN_B(11)
    w_ = tw(label, f) + 12
    d.rectangle([x1 - w_, y1, x1, y1 + 19], fill=RED)
    d.text((x1 - w_ + 6, y1 + 3.5), label, font=f, fill=(255, 255, 255))
    return w_

# ---------------------------------------------------------------- scenes
def sc_hormuz(x, y, w_, h):
    d.rectangle([x, y, x + w_, y + h], fill=(126, 178, 198))          # sea
    d.polygon([(x, y), (x + w_, y), (x + w_, y + 26), (x + w_ * .62, y + 34),
               (x + w_ * .40, y + 18), (x, y + 30)], fill=(216, 192, 138))  # Iran side
    d.polygon([(x, y + h), (x + w_, y + h), (x + w_, y + h - 30), (x + w_ * .58, y + h - 40),
               (x + w_ * .44, y + h - 20), (x, y + h - 26)], fill=(216, 192, 138))  # Oman side
    for i in range(7):  # mines dotted through the lane
        mx, my = x + 30 + i * (w_ - 60) / 6, y + h * .52 + (8 if i % 2 else -6)
        d.ellipse([mx - 3, my - 3, mx + 3, my + 3], fill=NAVY)
    def tanker(tx, ty, flame, back=False):
        d.polygon([(tx, ty + 8), (tx + 6, ty + 14), (tx + 44, ty + 14), (tx + 50, ty + 8)], fill=NAVY)
        d.rectangle([tx + 4, ty + 11, tx + 46, ty + 14], fill=RED_D)
        d.rectangle([tx + 36, ty + 1, tx + 44, ty + 8], fill=(240, 238, 230))
        if flame:
            for fx, fs in ((tx + 12, 12), (tx + 22, 17), (tx + 31, 10)):
                d.polygon([(fx - fs * .32, ty + 6), (fx + fs * .32, ty + 6), (fx, ty + 6 - fs)], fill=(232, 116, 32))
                d.polygon([(fx - fs * .16, ty + 6), (fx + fs * .16, ty + 6), (fx, ty + 6 - fs * .55)], fill=(246, 190, 60))
        if back:
            d.arc([tx - 14, ty + 10, tx + 26, ty + 44], start=300, end=120, fill=NAVY, width=2)
    tanker(x + 26, y + 30, True); tanker(x + 108, y + 22, True); tanker(x + 196, y + 34, True)
    tanker(x + 66, y + h - 44, False, True); tanker(x + 176, y + h - 38, False, True)
    d.text((x + 8, y + h - 15), "OMAN · KHASAB", font=SAN_B(8), fill=(90, 74, 40))
    d.text((x + w_ - 44, y + 4), "IRAN", font=SAN_B(8), fill=(90, 74, 40))

def sc_papua(x, y, w_, h):
    d.rectangle([x, y, x + w_, y + h], fill=(168, 205, 158))
    pts = [(x + 8, y + 44), (x + 30, y + 26), (x + 52, y + 34), (x + 66, y + 20),
           (x + 88, y + 30), (x + 130, y + 26), (x + 190, y + 34), (x + 250, y + 44),
           (x + w_ - 12, y + 40), (x + w_ - 26, y + 62), (x + 220, y + 74),
           (x + 150, y + 70), (x + 84, y + 78), (x + 34, y + 66), (x + 10, y + 58)]
    d.polygon(pts, fill=(84, 148, 84))
    for gx, gy in ((x + 96, y + 40), (x + 170, y + 48)):  # smoke over towns
        for s in range(3):
            d.ellipse([gx - 10 + s * 12, gy - 26 + s * 4, gx + 8 + s * 12, gy - 10 + s * 4], fill=(120, 118, 112))
        d.polygon([(gx - 4, gy + 4), (gx + 4, gy + 4), (gx, gy - 8)], fill=(232, 116, 32))
    for i in range(9):  # evacuation dots streaming east
        ex, ey = x + 120 + i * 16, y + h - 26 - (i % 3) * 5
        d.ellipse([ex - 2.5, ey - 2.5, ex + 2.5, ey + 2.5], fill=NAVY)
    d.line([x + 112, y + h - 18, x + 286, y + h - 30], fill=NAVY, width=2)
    d.polygon([(x + 286, y + h - 30), (x + 274, y + h - 33), (x + 278, y + h - 22)], fill=NAVY)

def sc_jobs(x, y, w_, h):
    d.rectangle([x, y, x + w_, y + h], fill=(252, 250, 244))
    base = y + h * .58
    d.line([x + 26, y + 12, x + 26, y + h - 16], fill=GREY, width=1)
    d.line([x + 26, base, x + w_ * .60, base], fill=INK, width=2)
    d.rectangle([x + 52, base - 44, x + 92, base], outline=GREEN, width=2)  # expected gain (hollow)
    d.rectangle([x + 116, base, x + 156, base + 26], fill=RED)              # actual -6,000
    d.text((x + 46, base - 57), "EXPECTED GAIN", font=SAN_B(8), fill=GREEN)
    d.text((x + 108, base + 30), "-6,000", font=SAN_B(11), fill=RED)
    d.text((x + w_ * .66, y + 22), "4.0%", font=SER_B(44), fill=NAVY)
    d.text((x + w_ * .665, y + 74), "UNEMPLOYMENT", font=SAN_B(9), fill=GREY)
    d.text((x + w_ * .665, y + 88), "RATE, NOVEMBER", font=SAN_B(9), fill=GREY)

def sc_sumatra(x, y, w_, h):
    d.rectangle([x, y, x + w_, y + h], fill=(150, 148, 142))
    d.rectangle([x, y + h * .42, x + w_, y + h], fill=(122, 94, 62))
    for i in range(26):  # rain
        rx = x + (i * 37) % w_; ry = y + (i * 23) % int(h * .5)
        d.line([rx, ry, rx - 4, ry + 9], fill=(200, 205, 208), width=1)
    def roof(rx, ry, s):
        d.polygon([(rx - s, ry), (rx + s, ry), (rx, ry - s * .8)], fill=(70, 52, 40))
        d.rectangle([rx - s * .7, ry, rx + s * .7, ry + 6], fill=(96, 74, 52))
    roof(x + 34, y + h * .60, 16); roof(x + 92, y + h * .70, 20); roof(x + 150, y + h * .58, 13)
    px = x + w_ - 34  # palm
    d.arc([px - 16, y + 8, px + 18, y + 52], start=250, end=340, fill=(52, 84, 48), width=3)
    for a in (200, 240, 285, 325):
        ex = px + 20 * math.cos(math.radians(a)); ey = y + 22 + 13 * math.sin(math.radians(a))
        d.line([px, y + 22, ex, ey], fill=(52, 84, 48), width=2)
    for i in range(5):
        d.arc([x + 12 + i * 34, y + h - 14, x + 40 + i * 34, y + h - 4], start=180, end=360, fill=(210, 190, 150), width=1)

def sc_spacex(x, y, w_, h):
    for i, c in enumerate([(38, 52, 96), (66, 84, 128), (120, 110, 130), (196, 128, 84), (232, 150, 80)]):
        d.rectangle([x, y + i * h / 5, x + w_, y + (i + 1) * h / 5 + 1], fill=c)
    d.arc([x - 40, y + h - 34, x + w_ + 40, y + h + 30], start=180, end=360, fill=(90, 130, 180), width=3)
    rx, ry = x + w_ * .42, y + h * .16  # rocket
    d.polygon([(rx - 5, ry + 34), (rx + 5, ry + 34), (rx + 4, ry), (rx - 4, ry)], fill=(245, 245, 242))
    d.polygon([(rx - 4, ry), (rx + 4, ry), (rx, ry - 12)], fill=(30, 30, 34))
    d.polygon([(rx - 5, ry + 34), (rx - 10, ry + 40), (rx - 5, ry + 28)], fill=(200, 60, 60))
    d.polygon([(rx + 5, ry + 34), (rx + 10, ry + 40), (rx + 5, ry + 28)], fill=(200, 60, 60))
    d.polygon([(rx - 4, ry + 46), (rx + 4, ry + 46), (rx, ry + 34)], fill=(246, 170, 60))
    d.polygon([(rx - 6, ry + 40), (rx + 6, ry + 40), (rx, ry + 34)], fill=(232, 116, 32))
    for sx, sy in ((x + w_ * .68, y + 18), (x + w_ * .82, y + 34)):  # satellites
        d.rectangle([sx, sy, sx + 12, sy + 8], fill=(220, 224, 228))
        d.rectangle([sx - 12, sy + 1, sx - 2, sy + 7], fill=(70, 100, 170))
        d.rectangle([sx + 14, sy + 1, sx + 24, sy + 7], fill=(70, 100, 170))
    for i in range(7):  # smoke
        d.ellipse([rx - 26 + i * 8, y + h - 18 - (i % 2) * 4, rx - 8 + i * 8, y + h - 8], fill=(210, 208, 200))

def sc_sub(x, y, w_, h):
    d.rectangle([x, y, x + w_, y + h], fill=(74, 82, 96))
    d.line([x + 20, y + 8, x + 20, y + h - 20], fill=(150, 156, 164), width=2)   # crane
    d.line([x + 20, y + 8, x + w_ - 30, y + 8], fill=(150, 156, 164), width=2)
    d.line([x + w_ - 60, y + 8, x + w_ - 60, y + 24], fill=(150, 156, 164), width=1)
    sy = y + h * .56
    d.rounded_rectangle([x + 18, sy, x + w_ - 18, sy + 22], radius=11, fill=(16, 18, 22))
    d.rectangle([x + w_ * .52, sy - 12, x + w_ * .60, sy + 2], fill=(16, 18, 22))
    d.polygon([(x + 18, sy + 4), (x + 4, sy + 11), (x + 18, sy + 18)], fill=(16, 18, 22))
    for i in range(6):
        d.ellipse([x + 44 + i * 22, sy + 8, x + 50 + i * 22, sy + 14], fill=(90, 100, 112))
    d.rectangle([x + 10, y + h - 14, x + w_ - 10, y + h - 10], fill=(40, 46, 56))
    for i in range(9):
        d.line([x + 16 + i * 20, y + h - 22, x + 16 + i * 20, y + h - 14], fill=(120, 128, 138), width=2)

def sc_gaza(x, y, w_, h):
    d.rectangle([x, y, x + w_, y + h], fill=(158, 160, 158))
    d.rectangle([x, y + h * .62, x + w_, y + h], fill=(110, 104, 92))
    for i in range(30):
        rx = x + (i * 29) % w_; ry = y + (i * 17) % int(h * .55)
        d.line([rx, ry, rx - 3, ry + 8], fill=(205, 210, 212), width=1)
    def tent(tx, ty, s, c):
        d.polygon([(tx - s, ty), (tx + s, ty), (tx, ty - s * .85)], fill=c)
        d.polygon([(tx - s * .22, ty), (tx + s * .22, ty), (tx, ty - s * .5)], fill=(60, 56, 50))
    tent(x + 30, y + h * .66, 17, (206, 196, 170)); tent(x + 74, y + h * .70, 20, (170, 178, 190))
    tent(x + 126, y + h * .65, 15, (206, 196, 170)); tent(x + 164, y + h * .71, 19, (188, 178, 158))
    for i in range(4):  # puddles
        d.ellipse([x + 18 + i * 44, y + h - 12, x + 48 + i * 44, y + h - 5], fill=(168, 176, 178))

def sc_havana(x, y, w_, h):
    d.rectangle([x, y, x + w_, y + h], fill=(168, 205, 226))
    base = y + h - 8
    sky = [(6, 13), (16, 19), (12, 15), (22, 23), (14, 17), (18, 14), (26, 26), (15, 18), (20, 15), (13, 20)]
    bx = x + 4
    for bw_, bh in sky:
        d.rectangle([bx, base - bh, bx + bw_, base], fill=(52, 66, 92))
        bx += bw_ + 3
    dx = x + w_ * .47  # capitolio dome
    d.rectangle([dx - 13, base - 20, dx + 13, base], fill=(44, 56, 80))
    d.pieslice([dx - 11, base - 28, dx + 11, base - 16], start=180, end=360, fill=(44, 56, 80))
    d.rectangle([dx - 1.5, base - 31, dx + 1.5, base - 27], fill=(44, 56, 80))
    px, py = x + w_ * .72, y + 14  # plane
    d.polygon([(px - 16, py + 4), (px + 14, py + 1), (px + 18, py + 5), (px + 12, py + 8), (px - 12, py + 8)], fill=(240, 240, 236))
    d.polygon([(px - 16, py + 4), (px - 22, py - 3), (px - 17, py + 1)], fill=(200, 60, 60))
    for i in range(16):  # leaflets
        lx = px - 8 - (i * 13) % 90; ly = py + 14 + (i * 7) % 30
        d.rectangle([lx, ly, lx + 4, ly + 3], fill=(255, 255, 255), outline=(170, 170, 170))

def sc_huang(x, y, w_, h):
    d.rectangle([x, y, x + w_, y + h], fill=(196, 188, 172))
    d.rectangle([x, y + h * .26, x + w_, y + h * .48], fill=(110, 86, 62))  # dais
    for i in range(7):  # senators
        sx = x + 14 + i * (w_ - 28) / 6
        d.ellipse([sx - 5, y + h * .26 - 10, sx + 5, y + h * .26], fill=(56, 44, 36))
        d.rectangle([sx - 6, y + h * .26, sx + 6, y + h * .26 + 7], fill=(56, 44, 36))
    d.rectangle([x + w_ * .28, y + h * .78, x + w_ * .72, y + h * .86], fill=(96, 74, 52))  # witness table
    cx = x + w_ / 2
    d.ellipse([cx - 7, y + h * .50, cx + 7, y + h * .50 + 14], fill=(40, 34, 30))
    d.rectangle([cx - 11, y + h * .50 + 13, cx + 11, y + h * .78], fill=(40, 34, 30))
    for i, (ox, oy) in enumerate(((-52, 1), (-18, 0), (20, 0), (52, 1))):  # chips overhead
        d.rectangle([cx + ox, y + oy, cx + ox + 14, y + oy + 9], outline=NAVY, width=1)
        d.line([cx + ox + 3, y + oy + 4, cx + ox + 11, y + oy + 4], fill=NAVY, width=1)

def sc_botswana(x, y, w_, h):
    d.rectangle([x, y, x + w_, y + h], fill=(24, 28, 40))
    cx, cy = x + w_ / 2, y + h * .46
    gem = [(cx, cy - 20), (cx + 18, cy - 9), (cx + 21, cy + 6), (cx + 8, cy + 18),
           (cx - 10, cy + 18), (cx - 21, cy + 5), (cx - 16, cy - 11)]
    d.polygon(gem, fill=(196, 224, 238))
    d.line([cx, cy - 20, cx, cy + 18], fill=(240, 250, 255), width=1)
    d.line([cx - 16, cy - 11, cx + 18, cy - 9], fill=(240, 250, 255), width=1)
    d.line([cx - 21, cy + 5, cx + 21, cy + 6], fill=(160, 195, 215), width=1)
    d.line([cx, cy - 20, cx - 21, cy + 5], fill=(160, 195, 215), width=1)
    d.line([cx, cy - 20, cx + 21, cy + 6], fill=(160, 195, 215), width=1)
    d.polygon([(x + w_ * .30, y + h - 16), (x + w_ * .70, y + h - 16), (x + w_ * .62, y + h - 30), (x + w_ * .38, y + h - 30)], fill=(52, 56, 70))
    for sx, sy in ((x + 22, y + 12), (x + w_ - 30, y + 18), (x + w_ - 44, y + h - 40)):
        d.line([sx - 5, sy, sx + 5, sy], fill=(255, 240, 190), width=1)
        d.line([sx, sy - 5, sx, sy + 5], fill=(255, 240, 190), width=1)

def sc_woolworths(x, y, w_, h):
    d.rectangle([x, y, x + w_, y + h], fill=(238, 240, 236))
    for r in range(2):
        sy = y + 6 + r * 25
        d.rectangle([x + 6, sy + 13, x + w_ - 40, sy + 16], fill=(120, 120, 116))
        for i in range(5):
            px = x + 12 + i * 32
            d.rectangle([px, sy + 1, px + 20, sy + 13], fill=[(200, 90, 80), (90, 140, 90), (90, 110, 180), (220, 180, 80), (150, 100, 170)][i])
        for i, ang in enumerate((0, -14, 8)):
            tx = x + 22 + i * 52; ty = sy + 16
            t = Image.new("RGBA", (30, 12), (0, 0, 0, 0))
            td = ImageDraw.Draw(t)
            td.rectangle([1, 1, 29, 11], fill=(255, 255, 255), outline=RED)
            td.text((4, 2), "WAS $", font=SAN_B(7), fill=RED)
            t = t.rotate(ang, expand=True, resample=Image.BICUBIC)
            img.paste(t, (int(tx), int(ty)), t)
    gx, gy = x + w_ - 30, y + h - 26  # gavel
    d.line([gx - 12, gy + 10, gx + 8, gy - 8], fill=(110, 78, 44), width=4)
    d.rectangle([gx + 2, gy - 16, gx + 16, gy - 6], fill=(80, 56, 30))
    d.rectangle([gx - 18, gy + 13, gx + 14, gy + 16], fill=(80, 56, 30))

def sc_f1(x, y, w_, h):
    for i, c in enumerate([(58, 48, 92), (104, 70, 110), (178, 96, 92), (226, 140, 84)]):
        d.rectangle([x, y + i * h / 4, x + w_, y + (i + 1) * h / 4 + 1], fill=c)
    d.line([x, y + h - 12, x + w_ * .4, y + h - 26, x + w_ * .7, y + h - 14, x + w_, y + h - 24], fill=(30, 30, 36), width=9)
    cx, cy = x + w_ * .46, y + h - 30  # car
    d.polygon([(cx - 26, cy), (cx - 8, cy - 6), (cx + 14, cy - 5), (cx + 27, cy)], fill=(20, 20, 26))
    d.rectangle([cx - 28, cy - 3, cx - 20, cy + 2], fill=(20, 20, 26))
    d.rectangle([cx + 20, cy - 8, cx + 28, cy + 1], fill=(20, 20, 26))
    d.ellipse([cx - 20, cy - 2, cx - 10, cy + 6], fill=(8, 8, 10))
    d.ellipse([cx + 10, cy - 2, cx + 20, cy + 6], fill=(8, 8, 10))
    d.rectangle([x + w_ - 56, y + 8, x + w_ - 8, y + 30], fill=(24, 26, 34))
    d.text((x + w_ - 44, y + 14), "FP1", font=F("LiberationMono-Bold.ttf", 10), fill=(255, 255, 255))

def sc_india(x, y, w_, h):
    d.rectangle([x, y, x + w_, y + h], fill=(238, 232, 214))
    bx = x + 10  # central bank facade
    d.polygon([(bx, y + 18), (bx + 62, y + 18), (bx + 31, y + 4)], fill=NAVY)
    for i in range(4):
        d.rectangle([bx + 6 + i * 14, y + 20, bx + 11 + i * 14, y + 44], fill=NAVY)
    d.rectangle([bx - 2, y + 46, bx + 64, y + 50], fill=NAVY)
    d.rectangle([bx - 5, y + 52, bx + 67, y + 55], fill=NAVY)
    d.text((x + 88, y + 8), "6.00%", font=SER_B(27), fill=NAVY)
    d.polygon([(x + 168, y + 16), (x + 176, y + 4), (x + 184, y + 16)], fill=RED)
    d.rectangle([x + 174, y + 16, x + 178, y + 26], fill=RED)
    d.text((x + 90, y + 40), "was 5.50%", font=SAN(9), fill=GREY)

def sc_kyiv(x, y, w_, h):
    d.rectangle([x, y, x + w_, y + h], fill=(104, 116, 138))
    base = y + h
    for i, bh in enumerate((16, 24, 13, 20, 11, 18, 14)):
        bx = x + 4 + i * 26
        d.rectangle([bx, base - bh, bx + 20, base], fill=(38, 44, 58))
    px = x + w_ * .34  # flagpole, flag at half-mast
    d.rectangle([px, y + 4, px + 2, base], fill=(220, 220, 216))
    d.rectangle([px + 2, y + 22, px + 30, y + 29], fill=(70, 110, 180))
    d.rectangle([px + 2, y + 29, px + 30, y + 36], fill=(240, 205, 70))
    for i in range(6):  # candles
        cx = x + w_ * .58 + i * 12
        d.rectangle([cx, base - 8, cx + 4, base - 2], fill=(240, 238, 230))
        d.ellipse([cx + 0.5, base - 13, cx + 3.5, base - 8], fill=(246, 170, 60))

def sc_bitcoin(x, y, w_, h):
    d.rectangle([x, y, x + w_, y + h], fill=(20, 24, 31))
    for i in range(4):
        d.line([x, y + 12 + i * 16, x + w_, y + 12 + i * 16], fill=(44, 52, 64), width=1)
    dy = y + h * .52
    d.line([x + 6, dy, x + w_ - 6, dy], fill=RED, width=1)
    for gx in range(int(x + 8), int(x + w_ - 8), 7):
        d.line([gx, dy, gx + 3, dy], fill=(20, 24, 31), width=1)
    d.text((x + w_ - 52, dy - 13), "$50,000", font=SAN_B(9), fill=RED)
    pts = [(x + 10, y + 12), (x + 44, y + 18), (x + 74, y + 14), (x + 102, y + 30),
           (x + 128, dy - 4), (x + 152, dy + 12), (x + 178, y + h - 12)]
    d.line(pts, fill=(240, 150, 40), width=2)
    cx, cy = x + 30, y + h - 22
    d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=(240, 150, 40))
    d.text((cx - 5, cy - 9), "B", font=SAN_B(15), fill=(255, 255, 255))
    d.line([cx - 2, cy - 11, cx - 2, cy + 11], fill=(255, 255, 255), width=1)
    d.line([cx + 2, cy - 11, cx + 2, cy + 11], fill=(255, 255, 255), width=1)


# ---------------------------------------------------------------- map
CONTINENTS = [
    [(-168,66),(-140,70),(-125,72),(-110,68),(-95,70),(-85,66),(-80,62),(-76,58),(-65,50),(-70,44),(-74,40),(-76,35),(-80,32),(-81,26),(-84,30),(-89,30),(-94,29),(-97,26),(-102,20),(-105,23),(-110,24),(-114,29),(-120,34),(-124,40),(-124,47),(-130,54),(-145,60),(-158,58)],
    [(-45,60),(-30,68),(-22,70),(-25,76),(-40,80),(-55,76),(-58,68),(-52,60)],
    [(-78,7),(-70,11),(-62,10),(-52,5),(-50,0),(-44,-3),(-35,-8),(-39,-13),(-40,-20),(-46,-24),(-52,-32),(-58,-38),(-62,-41),(-65,-45),(-67,-50),(-68,-54),(-72,-50),(-73,-44),(-73,-37),(-71,-30),(-70,-20),(-75,-15),(-79,-8),(-81,-4),(-80,1)],
    [(-9,37),(-2,37),(3,39),(7,44),(10,44),(13,45),(12,44),(16,40),(19,40),(15,38),(19,42),(23,37),(26,38),(27,40),(30,41),(29,44),(24,46),(28,50),(24,54),(21,55),(18,56),(21,59),(25,60),(30,62),(24,66),(18,69),(12,65),(6,62),(5,60),(-2,58),(-5,55),(-3,53),(-5,50),(-1,49),(-2,47),(-4,48),(-1,46),(-9,44)],
    [(-6,35),(3,37),(10,37),(11,34),(20,32),(30,31),(33,31),(35,28),(38,22),(40,15),(43,12),(48,11),(51,12),(44,5),(40,-5),(40,-15),(36,-22),(33,-27),(28,-33),(20,-35),(17,-32),(15,-27),(13,-18),(12,-10),(13,-5),(9,0),(9,4),(-8,4),(-13,8),(-17,12),(-17,15),(-16,20),(-15,25),(-13,28),(-9,31)],
    [(30,41),(36,36),(39,36),(42,32),(44,29),(48,30),(50,29),(52,28),(57,26),(61,25),(66,25),(70,22),(73,18),(77,8),(80,15),(86,20),(89,22),(92,20),(95,16),(98,12),(100,8),(103,6),(106,9),(108,15),(110,20),(118,25),(120,30),(122,34),(122,38),(127,40),(130,38),(135,40),(140,45),(142,50),(150,50),(158,55),(162,60),(178,65),(178,62),(168,66),(155,70),(140,72),(128,71),(115,72),(105,70),(95,68),(85,66),(75,62),(68,58),(60,55),(55,51),(50,47),(48,42),(40,45)],
    [(95,5),(102,0),(108,-2),(114,-3),(120,-4),(128,-3),(136,-2),(142,-3),(147,-6),(147,-9),(140,-8),(132,-4),(124,-6),(116,-5),(108,-6),(100,-3)],
    [(113,-22),(114,-28),(115,-33),(118,-35),(124,-33),(129,-32),(135,-35),(140,-38),(145,-38),(147,-39),(150,-37),(153,-32),(153,-27),(151,-24),(146,-19),(142,-15),(142,-11),(140,-17),(136,-15),(135,-12),(132,-11),(128,-13),(124,-16),(119,-20)],
    [(-5,50),(-2,51),(-1,53),(-3,55),(-5,58),(-7,57),(-8,54),(-6,51)],
]
def draw_map(x, y, w_, h, pins):
    d.rectangle([x, y, x + w_, y + h], fill=(233, 226, 205), outline=RULE)
    def proj(lon, lat):
        return (x + (lon + 175) / 355 * w_, y + (78 - lat) / 140 * h)
    for cont in CONTINENTS:
        d.polygon([proj(lon, lat) for lon, lat in cont], fill=(198, 206, 178), outline=(150, 158, 128))
    for (lon, lat), num in pins:
        px, py = proj(lon, lat)
        pin(px, py, num, r=7.5)

# ---------------------------------------------------------------- cards
def tag_small(x1, y1, label):
    f = SAN_B(8.5)
    w_ = tw(label, f) + 9
    d.rectangle([x1 - w_, y1, x1, y1 + 14], fill=RED)
    d.text((x1 - w_ + 4.5, y1 + 2.5), label, font=f, fill=(255, 255, 255))

def chip2(x, y, label, color, big=False):
    f = SAN_B(9 if big else 7.5)
    h_ = 15 if big else 12
    w_ = tw(label, f) + (12 if big else 9)
    d.rounded_rectangle([x, y, x + w_, y + h_], radius=3, outline=color, width=1)
    d.text((x + (6 if big else 4.5), y + (2.5 if big else 2)), label, font=f, fill=color)
    return w_

CHIPCOL = {"CONFIRMED": GREEN, "OFFICIAL": NAVY, "REPORTED": RED}

# ---------------------------------------------------------------- v2 layout
CHIP2C = {"CONFIRMED": GREEN, "OFFICIAL": NAVY, "CLAIM": RED, "REPORTED": GOLD}
WHY_BG = (250, 234, 228)

def src_chip_row(x, y, w_, sources, chip_label):
    d.text((x, y), sources, font=SAN(8.5), fill=GREY)
    f = SAN_B(9)
    cw = tw(chip_label, f) + 12
    col = CHIP2C[chip_label]
    d.rounded_rectangle([x + w_ - cw, y - 2, x + w_, y + 13], radius=4, outline=col, width=1)
    d.text((x + w_ - cw + 6, y), chip_label, font=f, fill=col)

def lead2(x, y, w_, h, num, kicker, headline, body, why, tag, chip_label, sources, scene, corner):
    d.rectangle([x, y, x + w_, y + h], fill=CARD, outline=RULE)
    sh = 102
    scene(x + 1, y + 1, w_ - 2, sh)
    d.rectangle([x, y, x + w_, y + sh + 1], outline=RULE)
    pin(x + 17, y + 17, num, r=12)
    if corner:
        tag_small(x + w_ - 1, y + 1, corner)
    cy = y + sh + 10
    d.text((x + 12, cy), kicker, font=SAN_B(10), fill=RED); cy += 17
    cy = text_block(x + 12, cy, headline, SER_B(23), w_ - 24, 27) + 3
    cy = text_block(x + 12, cy, body, SAN(11), w_ - 24, 15, max_lines=4)
    wy = y + h - 60
    d.rectangle([x + 12, wy, x + w_ - 12, wy + 34], fill=WHY_BG)
    d.text((x + 20, wy + 4), "WHY IT MATTERS", font=SAN_B(8.5), fill=RED)
    text_block(x + 20, wy + 16, why, SAN(9.5), w_ - 40, 12.5, max_lines=1)
    src_chip_row(x + 12, y + h - 20, w_ - 24, sources, chip_label)

def med2(x, y, w_, h, num, kicker, headline, body, chip_label, sources, scene, corner):
    d.rectangle([x, y, x + w_, y + h], fill=CARD, outline=RULE)
    sh = 56
    scene(x + 1, y + 1, w_ - 2, sh)
    d.rectangle([x, y, x + w_, y + sh + 1], outline=RULE)
    pin(x + 13, y + 13, num, r=9.5)
    if corner:
        tag_small(x + w_ - 1, y + 1, corner)
    cy = y + sh + 7
    d.text((x + 8, cy), kicker, font=SAN_B(8.5), fill=RED); cy += 13
    cy = text_block(x + 8, cy, headline, SER_B(13.5), w_ - 16, 16.5) + 2
    text_block(x + 8, cy, body, SAN(9.5), w_ - 16, 12.5, max_lines=3)
    src_chip_row(x + 8, y + h - 17, w_ - 16, sources, chip_label)

# ---- masthead
d.text((16, 6), "THE WORLD IN ONE DAY", font=SER_B(37), fill=NAVY)
r1 = "32 STORIES · 10 REGIONS · 26 SOURCES · 14 FIELDS · FRI 4 DEC 2026"
d.text((1008 - tw(r1, SAN_B(10.5)), 18), r1, font=SAN_B(10.5), fill=INK)
d.rectangle([16, 50, 1008, 53], fill=NAVY)
d.rectangle([16, 55, 1008, 56], fill=RED)

# ---- date + deck
d.text((16, 62), "FRIDAY 4 DECEMBER 2026", font=SER_B(40), fill=INK)
deck = "Iran's mine claim, unverified, rattles Hormuz · Papua's toll reaches 62 · India stuns with a 6.00% rate shock · Sumatra counts 837 dead"
d.text((16, 108), deck, font=SER_I(13.5), fill=RED_D)

# ---- Friday in numbers (navy strip)
sy = 128
d.rectangle([16, sy, 1008, sy + 44], fill=NAVY)
d.text((28, sy + 7), "FRIDAY IN", font=SAN_B(11), fill=(255, 255, 255))
d.text((28, sy + 22), "NUMBERS", font=SAN_B(11), fill=(240, 120, 120))
stats = [("837", "Sumatra flood dead"), ("62", "killed in Papua riots"),
         ("6.00%", "India repo, +50 bp shock"), ("-6,000", "US jobs in November"),
         ("$50,000", "Bitcoin breaks below"), ("1,098 ct", "Botswana's giant diamond")]
sx = 128
for val, cap in stats:
    d.text((sx + 8, sy + 4), val, font=SER_B(23), fill=(255, 255, 255))
    d.text((sx + 8, sy + 31), cap, font=SAN(8.5), fill=(214, 205, 180))
    sx += 146
    if val != "1,098 ct":
        d.line([sx - 4, sy + 6, sx - 4, sy + 38], fill=(70, 88, 122))

# ---- leads
ly = 180
lead2(16, ly, 324, 306, 1, "IRAN · STRAIT OF HORMUZ — WAR RISK",
      "Tehran claims more tankers hit sea mines in Hormuz",
      "Iran's IRGC said Friday an oil tanker caught fire after hitting a naval mine during a covert exit from an Iranian port, as the US naval blockade of Iran's ports continued. No ship was named, and monitors have not verified the claim.",
      "A fifth of the world's seaborne oil sails through this strait.",
      None, "CLAIM", "Reuters · AP · Al Arabiya", sc_hormuz, "UNVERIFIED CLAIM")
lead2(350, ly, 324, 306, 2, "INDONESIA · PAPUA — UNREST",
      "Papua riots leave 62 dead as Jakarta rushes in troops",
      "Riots that swept towns across Papua on Friday left at least 62 people dead, officials said — the region's deadliest unrest in years — as Jakarta deployed reinforcements and appealed for calm.",
      "Papua is Jakarta's hardest security test — expect a crackdown.",
      None, "CONFIRMED", "Reuters · AP", sc_papua, "62 KILLED")
lead2(684, ly, 324, 306, 3, "UNITED STATES · ECONOMY",
      "US payrolls shrink by 6,000; jobless rate hits 4.0%",
      "US employers cut 6,000 jobs in November, the Labour Department reported Friday at 13:30 UTC — far below the +90,000 forecast — while unemployment rose to 4.0%, reviving fears the economy is stalling.",
      "A shrinking jobs market strengthens the case for a Fed rate cut.",
      None, "CONFIRMED", "AP · BBC · BLS", sc_jobs, "13:30 UTC")

# ---- timeline strip
ty = 494
d.rectangle([16, ty, 1008, ty + 20], fill=(238, 230, 208))
tl = "DAWN Kim crosses home by train  •  MORNING Italy's strike halts trains  •  13:30 UTC US jobs report lands  •  AFTERNOON Bolton is sentenced  •  TONIGHT Falcon 9 launches"
d.text(((1024 - tw(tl, SAN_B(10))) / 2, ty + 4), tl, font=SAN_B(10), fill=INK)

# ---- medium cards
meds = [
    ("INDONESIA · DISASTER", "Sumatra floods: 837 dead, hundreds missing",
     "Floods and landslides across three provinces have killed 837 people, BNPB said, with hundreds still missing and roads cut.",
     "OFFICIAL", "BNPB", sc_sumatra, "837 DEAD"),
    ("UNITED STATES · SPACE", "Falcon 9 lofts the CHORUS satellite",
     "SpaceX launched the CHORUS communications satellite from Florida on Friday, extending Pacific coverage.",
     "CONFIRMED", "Spaceflight Now · SpaceX", sc_spacex, "LAUNCHED"),
    ("NORTH KOREA · DEFENCE", "Pyongyang shows off its nuclear submarine",
     "State media released new images of the North's first nuclear-powered submarine, a programme Seoul watches closely.",
     "OFFICIAL", "Yonhap · KCNA", sc_sub, "REVEALED"),
    ("GAZA · AID", "Newborns at risk as cold grips Gaza's tents",
     "Aid agencies warned Friday that newborns in Gaza's tent camps face life-threatening cold as winter closes in.",
     "CONFIRMED", "Al Jazeera · UN", sc_gaza, "WINTER"),
    ("CUBA · PROTEST", "Leaflet planes buzz Havana in protest flight",
     "Small planes dropped anti-government leaflets over the capital at dawn; Havana called it a US-backed provocation.",
     "REPORTED", "AP · France 24", sc_havana, "LEAFLETS"),
    ("INDIA · ECONOMY", "RBI stuns with 50-point hike to 6.00%",
     "The Reserve Bank raised its repo rate half a point to 6.00%, double the expected move, as inflation hit 6.09%.",
     "OFFICIAL", "RBI · WSJ", sc_india, "+50 BPS"),
    ("BOTSWANA · GEMS", "A 1,098-carat giant goes on show",
     "One of the largest diamonds ever found, a 1,098-carat stone from Botswana, was displayed ahead of its sale.",
     "REPORTED", "BBC · Christie's", sc_botswana, "1,098 CT"),
    ("AUSTRALIA · COURTS", "Court: Woolworths discounts misled",
     "A federal judge ruled the supermarket's 'Prices Dropped' promos misled shoppers on 266 products.",
     "OFFICIAL", "ACCC · ABC", sc_woolworths, "RULING"),
    ("UKRAINE · WAR", "Kyiv holds a day of mourning",
     "Flags flew at half-mast and events were cancelled across the capital for the victims of this week's strikes.",
     "OFFICIAL", "Kyiv City Admin · Guardian", sc_kyiv, "HALF-MAST"),
    ("GLOBAL · CRYPTO", "Bitcoin breaks below $50,000",
     "Bitcoin fell under $50,000 on Friday for the first time since August 2024, on quantum fears for encryption.",
     "CONFIRMED", "AP · BBC", sc_bitcoin, "BELOW $50K"),
]
for i, (kick, head, body, chip_label, srcs, scene, corner) in enumerate(meds):
    cx = 16 + (i % 5) * 199.6
    cyy = 522 if i < 5 else 696
    med2(int(cx), cyy, 190, 168, i + 4, kick, head, body, chip_label, srcs, scene, corner)

# ---- bottom band: map + briefs
by = 876
d.text((16, by), "WHERE IT HAPPENED", font=SAN_B(9.5), fill=NAVY)
draw_map(16, by + 14, 292, 76, [((56, 26), 1), ((138, -4), 2), ((-77, 39), 3), ((102, 0), 4),
                                ((-81, 28), 5), ((126, 40), 6), ((34, 31), 7), ((-82, 23), 8),
                                ((73, 19), 9), ((25, -22), 10), ((145, -38), 11), ((31, 50), 12)])
d.text((16, by + 93), "PINS 1-12 · 13 IS GLOBAL", font=SAN(7.5), fill=GREY)

d.text((324, by - 2), "AND ALSO — STORIES 14-32", font=SER_B(14), fill=NAVY)
briefs = [
    ("14 RUSSIA", "Sarov nuclear-site blast kills one; probe opens (Reuters)*"),
    ("15 PHILIPPINES", "VP Sara Duterte takes the stand at her trial (Philstar)"),
    ("16 ITALY", "General strike halts trains, schools and clinics (Reuters)"),
    ("17 N. KOREA", "Kim Jong Un crosses home by train at dawn (KCNA)"),
    ("18 US COURTS", "Ex-NSA chief John Bolton is sentenced in Maryland (AP)"),
    ("19 AUSTRALIA", "Sydney swelters at 41.7°C under total fire bans (BoM)"),
    ("20 MARKETS", "Kospi soars off its low, then tumbles 5% (Yonhap)"),
    ("21 TECH", "AI stocks slide on OpenAI revenue report (WSJ)"),
    ("22 URUGUAY", "Milei and Lula meet at Mercosur summit (Reuters)"),
    ("23 CHESS", "Sindarov leads Gukesh 5-3 entering Game 9 (FIDE)"),
    ("24 UGANDA", "Kampala's farewell concert for Chameleone (Monitor)"),
    ("25 SAUDI", "Coalition downs Houthi missile over Riyadh (SPA)"),
    ("26 GAMBIA", "Vote eve: Barrow seeks a third term (AP)"),
    ("27 FAITH", "Hanukkah's first candle is lit at sundown (AP)"),
    ("28 UKRAINE", "Rubio to meet UK, French and German aides (Reuters)"),
    ("29 ICC", "Duterte trial day 5: ex-rapporteur testifies (AP)"),
    ("30 S. KOREA", "Yoon's drone-case jail term cut to 23 years (Yonhap)"),
    ("31 S. AFRICA", "Storm warnings issued for eight provinces (Reuters)"),
    ("32 FOOTBALL", "COSAFA U-17 cup opens in Maputo (COSAFA)"),
]
for i, (lead_in, txt) in enumerate(briefs):
    col = 0 if i < 10 else 1
    bx = 324 + col * 348
    bw_ = 336 if col == 0 else 340
    yy = by + 15 + (i % 10) * 9.7
    d.text((bx, yy), lead_in, font=SAN_B(9), fill=RED)
    off = tw(lead_in, SAN_B(9)) + 5
    line = txt
    while tw(line, SAN(9)) > bw_ - off and " " in line:
        line = line.rsplit(" ", 1)[0]
    d.text((bx + off, yy), line, font=SAN(9), fill=INK)

# ---- footer
fy = 984
d.rectangle([0, fy, 1024, 1024], fill=NAVY)
fl1 = "DATE CHECK — every story above happened on Friday 4 December 2026 or was first reported that day. NOT 4 DEC, LEFT OUT: India delimitation vote (3 Dec) · Kyiv mall strike (3 Dec) ·"
fl2 = "WMO El Niño update (3 Dec) · Ethiopia presidency (3 Dec) · UBS billionaires (3 Dec) · Senegal boat toll (2 Dec) · Huang Senate hearing (3 Dec).  *Sarov blast: late 3 Dec, first reported 4 Dec."
d.text((16, fy + 5), fl1, font=SAN(9), fill=(232, 226, 205))
d.text((16, fy + 18), fl2, font=SAN(9), fill=(232, 226, 205))
fl3 = "CONFIRMED 2+ outlets · OFFICIAL government or court record · CLAIM one side, unverified · REPORTED single source · Scenes are editorial illustrations, not photos · All times UTC"
d.text((16, fy + 30), fl3, font=SAN(8.5), fill=(178, 186, 205))

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "frontpage.png")
img.save(out, optimize=True)
import hashlib
print("saved", out, os.path.getsize(out), "bytes sha256", hashlib.sha256(open(out, "rb").read()).hexdigest()[:16])
