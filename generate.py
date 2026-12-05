#!/usr/bin/env python3
"""World Frontpage — Friday 4 December 2026.
Fresh generator for the make.fun news-image-20261204 entry.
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

def lead_card(x, y, w_, h, num, kicker, headline, body, why, tag, chip_label, sources, scene):
    d.rectangle([x, y, x + w_, y + h], fill=CARD, outline=RULE)
    sx, sy, sw, sh = x + 6, y + 6, w_ - 12, 114
    scene(sx, sy, sw, sh)
    d.rectangle([sx, sy, sx + sw, sy + sh], outline=RULE)
    corner_tag(sx + sw, sy, tag)
    d.text((x + 10, y + 128), f"{num} · {kicker}", font=SAN_B(9), fill=RED)
    text_block(x + 10, y + 140, headline, SER_B(17), w_ - 20, 20, NAVY, max_lines=2)
    text_block(x + 10, y + 182, body, SAN(10.5), w_ - 20, 13, INK, max_lines=3)
    lab = "WHY IT MATTERS — "
    lf = SAN_B(9.5)
    d.text((x + 10, y + 224), lab, font=lf, fill=RED)
    lw = tw(lab, lf)
    words = why.split()
    cand = ""
    for wd in words:
        t = (cand + " " + wd).strip()
        if tw(t, SAN(10)) <= w_ - 20 - lw:
            cand = t
        else:
            break
    first = cand
    rest = why[len(first):].strip()
    d.text((x + 10 + lw, y + 223), first, font=SAN(10), fill=INK)
    if rest:
        d.text((x + 10, y + 236), rest, font=SAN(10), fill=INK)
    d.text((x + 10, y + h - 13), sources, font=SAN_B(8), fill=GREY)
    cw = tw(chip_label, SAN_B(9)) + 12
    chip2(x + w_ - 10 - cw, y + h - 16, chip_label, CHIPCOL[chip_label], big=True)

def medium_card(x, y, w_, h, num, kicker, headline, body, tag, chip_label, sources, scene):
    d.rectangle([x, y, x + w_, y + h], fill=CARD, outline=RULE)
    sx, sy, sw, sh = x + 5, y + 5, w_ - 10, 54
    scene(sx, sy, sw, sh)
    d.rectangle([sx, sy, sx + sw, sy + sh], outline=RULE)
    tag_small(sx + sw, sy, tag)
    d.text((x + 7, y + 64), f"{num} · {kicker}", font=SAN_B(7.5), fill=RED)
    text_block(x + 7, y + 74, headline, SER_B(11.5), w_ - 14, 13, NAVY, max_lines=3)
    text_block(x + 7, y + 114, body, SAN(8.8), w_ - 14, 10.5, INK, max_lines=2)
    d.text((x + 7, y + h - 12), sources, font=SAN_B(6.8), fill=GREY)
    cw = tw(chip_label, SAN_B(7.5)) + 9
    chip2(x + w_ - 7 - cw, y + h - 14, chip_label, CHIPCOL[chip_label])


# ---------------------------------------------------------------- content
LEADS = [
    dict(num=1, kicker="MIDDLE EAST · HORMUZ — WAR RISK", tag="CLAIMED - UNVERIFIED", chip_label="REPORTED",
         headline="Iran's Guards claim three tankers struck mines in Hormuz",
         body="The IRGC said three tankers hit naval mines overnight off Oman and two more turned back. Reuters and AP could not verify it; CENTCOM said the lanes are clear of mines.",
         why="A fifth of world oil transits here; an unverified claim alone can move prices and navies.",
         sources="REUTERS · AP · AL ARABIYA", scene=sc_hormuz),
    dict(num=2, kicker="S.E. ASIA · PAPUA — UNREST", tag="62 KILLED", chip_label="CONFIRMED",
         headline="Papua riots kill at least 62, police announce",
         body="Riots erupted Tuesday after a hoax rumour about Papuan students: 62 dead, 69 injured, 11,111 evacuated. Police arrested two accused of spreading the hoax.",
         why="Indonesia's deadliest unrest in years - sparked by a rumour, answered with arrests.",
         sources="REUTERS · AP", scene=sc_papua),
    dict(num=3, kicker="N. AMERICA · WASHINGTON — ECONOMY", tag="-6,000 JOBS", chip_label="CONFIRMED",
         headline="US employers cut 6,000 jobs in a November shock",
         body="Payrolls unexpectedly shrank by 6,000 against forecasts of a gain, while unemployment dipped to 4.0% amid retirements and the immigration crackdown.",
         why="It lands days before the Fed's rate decision and scrambles the case for a cut.",
         sources="AP · BBC", scene=sc_jobs),
]
MEDIUMS = [
    dict(num=4, kicker="S.E. ASIA · SUMATRA — FLOODS", tag="837 DEAD", chip_label="OFFICIAL",
         headline="Flood toll climbs to 837 in BNPB's Friday update",
         body="837 dead and 545 missing as floods and landslides grip Aceh and Sumatra.",
         sources="BNPB VIA INDONESIAN PRESS", scene=sc_sumatra),
    dict(num=5, kicker="N. AMERICA · FLORIDA — SPACE", tag="12:55 UTC", chip_label="CONFIRMED",
         headline="Falcon 9 puts Canada's CHORUS radar pair in orbit",
         body="Five satellites deployed; booster B1090 landed on its 15th flight.",
         sources="SPACEFLIGHT NOW · SPACEX", scene=sc_spacex),
    dict(num=6, kicker="EAST ASIA · PYONGYANG — DEFENCE", tag="8,700 TONS", chip_label="OFFICIAL",
         headline="Nuclear sub's hull in final stage, Seoul says",
         body="Pyongyang's first nuclear-powered missile sub; reactor fit-out still unknown.",
         sources="YONHAP VIA REUTERS", scene=sc_sub),
    dict(num=7, kicker="MIDDLE EAST · GAZA — AID", tag="1.5M DISPLACED", chip_label="CONFIRMED",
         headline="Newborn dies of cold as floods soak Gaza's tents",
         body="Rain flooded tents sheltering 1.5M displaced people; UN chief urged aid access.",
         sources="AL JAZEERA · UN", scene=sc_gaza),
    dict(num=8, kicker="CARIBBEAN · HAVANA — PROTEST", tag="2 PLANES", chip_label="CONFIRMED",
         headline="Leaflet planes over Havana draw Cuba's protest",
         body="Leaflets demanding free elections; Havana called it an airspace violation.",
         sources="AP · BBC · FRANCE 24", scene=sc_havana),
    dict(num=9, kicker="SOUTH ASIA · MUMBAI — ECONOMY", tag="+50 BPS", chip_label="OFFICIAL",
         headline="India stuns markets with a half-point rate hike",
         body="The RBI hiked its key rate to 6.00% from 5.50% as inflation breached 6%.",
         sources="RBI · REUTERS · WSJ", scene=sc_india),
    dict(num=10, kicker="N. AMERICA · NEW YORK — GEMS", tag="1,098 CARATS", chip_label="REPORTED",
         headline="Botswana Star, 1,098 carats, goes on show in NY",
         body="One of the five largest rough diamonds ever found; cutting follows the tour.",
         sources="BBC · CHRISTIE'S", scene=sc_botswana),
    dict(num=11, kicker="OCEANIA · MELBOURNE — RETAIL", tag="266 PRODUCTS", chip_label="CONFIRMED",
         headline="Woolworths' fake discounts misled shoppers, court finds",
         body="All 12 sample 'Prices Dropped' promos misled shoppers, covering 266 products.",
         sources="ACCC · ABC (AUS)", scene=sc_woolworths),
    dict(num=12, kicker="EUROPE · KYIV — WAR", tag="HALF-MAST", chip_label="OFFICIAL",
         headline="Kyiv holds a day of mourning for its dead",
         body="Flags at half-mast, shows cancelled, for civilians killed in Dec 1-3 strikes.",
         sources="KYIV CITY ADMIN · GUARDIAN", scene=sc_kyiv),
    dict(num=13, kicker="GLOBAL · MARKETS — CRYPTO", tag="TWO-YEAR LOW", chip_label="CONFIRMED",
         headline="Bitcoin breaks below $50,000 on AI fears",
         body="A two-year low as AI advances stoke fears over crypto encryption.",
         sources="AP · BBC", scene=sc_bitcoin),
]
BRIEFS = [
    (14, "Sarov: nuke-centre blast kills 5* (AP)"),
    (15, "New York: AI stocks drag Wall St lower (AP)"),
    (16, "Washington: 63 pardons signed in a day (AP)"),
    (17, "Maryland: Bolton jailed 6 months (AP)"),
    (18, "Texas: Fort Hood execution to proceed (AP)"),
    (19, "Washington: 2nd judge blocks Trump arch (BBC)"),
    (20, "Washington: Kennedy Ctr shut, not razed (AP)"),
    (21, "Caracas: González home from exile (AP)"),
    (22, "London: Kremlin call transcript fake (BBC)"),
    (23, "Paris: 40 nations vs shadow fleet (AP)"),
    (24, "London: Charles, tech chiefs set AI rules (AP)"),
    (25, "Vatican: panel faults abuse care (Reuters)"),
    (26, "California: Tesla bias, tentative (Reuters)"),
    (27, "Hong Kong: Abby Choi killers guilty (BBC)"),
    (28, "Hong Kong: Wong appeals 10 years (AP)"),
    (29, "Oslo: Nobel peace chief out (AP)"),
    (30, "Minnesota: recount flips House seat (AP)"),
    (31, "Paris: OECD lifts 2026 growth to 3.2% (OECD)"),
    (32, "York: Trump beats O'Sullivan, snooker (BBC)"),
    (33, "Bath: Bristol stun hosts 38-26 (BBC)"),
    (34, "Europe: Bayern top; PSG 10 straight (AP)"),
    (35, "Bahamas: Woods shoots 75 on return (BBC)"),
    (36, "Denver: Broncos pay McMillian $52m (AP)"),
    (37, "London: \u00a312m lotto claim, ticket binned (BBC)"),
    (38, "Ireland: 21 more infant remains (BBC)"),
    (39, "Channel: girl dies in boat crossing (BBC)"),
    (40, "Ottawa: Carney drops 2030 climate goal (BBC)"),
    (41, "New York: fast e-bikes to be banned (BBC)"),
    (42, "London: pension sites back post-attack (BBC)"),
    (43, "London: \u00a31.2bn miners' pension move (BBC)"),
    (44, "New York: all-night stock trading plan (BBC)"),
    (45, "London: Dion's first UK gigs in 8 yrs (BBC)"),
    (46, "Arizona: two + dog saved from floods (BBC)"),
    (47, "Taipei: envoy defies Beijing* (Reuters)"),
    (48, "Jerusalem: Eisenkot races clock (Al Jazeera)"),
    (49, "Washington: troops contradict Army (AP)"),
    (50, "Washington: trans-sports ban halted (AP)"),
    (51, "Finland border: Russia builds up (Reuters)"),
    (52, "Arizona: Trump at TSMC groundbreak (AP)"),
    (53, "USA: ex-NASA man stole rover wheel (AP)"),
    (54, "Washington: Huang grilled on chips* (AP)"),
    (55, "Abu Dhabi: Verstappen tops FP1 (Reuters)"),
]
STATS = [("837", "dead in Sumatra's floods"), ("62", "killed in Papua's riots"),
         ("6.00%", "India's new repo rate"), ("-6,000", "US jobs shed in November"),
         ("$50,000", "Bitcoin fell below it"), ("63", "pardons signed in a day")]
TIMELINE = [("OVERNIGHT", "Soldiers contradict the Army on Iran"), ("MORNING", "Trump signs 63 pardons"),
            ("MIDDAY", "Falcon 9 lifts the CHORUS pair"), ("AFTERNOON", "Payrolls shock: -6,000 jobs"),
            ("EVENING", "Bitcoin breaks below $50,000"), ("TONIGHT", "Botswana Star unveiled in NY")]
PINS = [((56, 26), 1), ((139, -4), 2), ((-77, 39), 3), ((101, -1), 4), ((-80, 28), 5),
        ((128, 40), 6), ((34, 31), 7), ((-82, 23), 8), ((75, 20), 9), ((-74, 41), 10),
        ((145, -38), 11), ((30, 50), 12), ((0, 52), 13)]

# ---------------------------------------------------------------- layout
# masthead
d.text((16, 8), "THE WORLD IN ONE DAY", font=SER_B(37), fill=NAVY)
r1 = "55 STORIES · 13 DRAWN SCENES · 42 IN BRIEF"
d.text((1008 - tw(r1, SAN_B(10.5)), 14), r1, font=SAN_B(10.5), fill=INK)
r2 = "ALL TIMES UTC · EVERY STORY SOURCED"
d.text((1008 - tw(r2, SAN(10)), 31), r2, font=SAN(10), fill=GREY)
d.rectangle([16, 50, 1008, 53], fill=NAVY)
d.rectangle([16, 55, 1008, 56], fill=RED)
# date + sub-dek
d.text((16, 60), "FRIDAY 4 DECEMBER 2026", font=SER_B(42), fill=NAVY)
d.text((16, 103), "Iran's mine claim, unverified, rattles Hormuz · Papua's toll reaches 62 · India stuns with a 6.00% rate shock · Sumatra counts 837 dead",
       font=SER_I(13), fill=INK)
# stats strip
d.line([16, 120, 1008, 120], fill=RULE, width=1)
d.text((16, 126), "FRIDAY IN", font=SAN_B(10), fill=RED)
d.text((16, 138), "NUMBERS", font=SAN_B(10), fill=RED)
sx = 108
for val, cap in STATS:
    d.text((sx, 124), val, font=SER_B(22), fill=NAVY)
    d.text((sx, 149), cap, font=SAN(8), fill=GREY)
    sx += 150
d.line([16, 162, 1008, 162], fill=RULE, width=1)
# timeline strip
tx = 16
for label, txt in TIMELINE:
    d.text((tx, 168), label, font=SAN_B(8.5), fill=NAVY)
    text_block(tx, 180, txt, SAN(8.5), 152, 10, INK, max_lines=2)
    tx += 166
d.line([16, 202, 1008, 202], fill=RULE, width=1)
# leads
for i, c in enumerate(LEADS):
    lead_card(16 + i * 335, 208, 322, 260, **c)
# mediums
for i, c in enumerate(MEDIUMS):
    row, col = divmod(i, 5)
    medium_card(16 + col * 200, 474 + row * 174, 192, 168, **c)
# bottom band: map + dense briefs
draw_map(16, 822, 320, 152, PINS)
d.text((23, 828), "WHERE IT HAPPENED - PINS 1-13", font=SAN_B(8.5), fill=NAVY)
bx = 352
d.text((bx, 818), "AND ALSO - STORIES 14-55", font=SAN_B(11), fill=NAVY)
d.line([bx, 834, 1008, 834], fill=RED, width=1)
cols = [bx, bx + 222, bx + 444]
for k, (num, txt) in enumerate(BRIEFS):
    col = k // 14
    row = k % 14
    cx = cols[col]
    cy = 842 + row * 9.8
    ns = str(num)
    d.text((cx, cy), ns, font=SAN_B(8.3), fill=RED)
    d.text((cx + 19, cy), txt, font=SAN(8.3), fill=INK)
# footer
d.line([16, 982, 1008, 982], fill=NAVY, width=2)
d.text((16, 986), "DATE CHECK - NOT 4 DECEMBER, so left out: India delimitation vote (3 Dec) · Kyiv mall strike (3 Dec) · WMO El Niño warning (3 Dec) · UBS billionaires (3 Dec) · Senegal boat toll (2 Dec) · Sumatra '916' toll (5 Dec).",
       font=SAN(8.8), fill=INK)
d.text((16, 997), "*Sarov, the Taipei remarks and the Huang hearing happened late on 3 Dec and were first reported on 4 Dec. HOW SURE - CONFIRMED: 2+ outlets · OFFICIAL: an authority's own figure · REPORTED: one outlet or a claim.",
       font=SAN(8.8), fill=INK)
d.text((16, 1008), "Every other story happened on Friday 4 December 2026. Scenes are drawings, not photographs.",
       font=SAN(8.8), fill=GREY)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "frontpage.png")
img.save(out, format="PNG", optimize=False)
import hashlib
b = open(out, "rb").read()
print("saved", out, len(b), "bytes sha256", hashlib.sha256(b).hexdigest()[:16])
