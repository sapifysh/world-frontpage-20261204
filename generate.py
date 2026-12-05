#!/usr/bin/env python3
"""World Frontpage - one-image summary of Friday 4 December 2026.
Drawn in the paper's house style (the 3 December frontpage): cream paper,
red serif masthead, stat boxes, six-part UTC timeline, three pictured
leads, five big-number cards, a pinned world map, a date-check box and
47 numbered briefs. PIL only, deterministic.
Counts in the masthead are counted from the story data below.
"""
from PIL import Image, ImageDraw, ImageFont
import math, os

W = H = 1024
PAPER = (248, 244, 233); INK = (18, 28, 40); NAVY = (20, 48, 78)
RED = (172, 44, 36); GREY = (96, 104, 112); BODY = (40, 48, 58)
CARD = (255, 253, 247); LINE = (178, 168, 148)
SEA = (38, 92, 138); BROWN = (120, 84, 52)
GREEN = (46, 120, 66); GOLD = (150, 104, 20)

FL = "/usr/share/fonts/truetype/liberation/"
def F(p, s): return ImageFont.truetype(p, s)
SERIF_B = lambda s: F(FL + "LiberationSerif-Bold.ttf", s)
SERIF_I = lambda s: F(FL + "LiberationSerif-Italic.ttf", s)
SANS = lambda s: F(FL + "LiberationSans-Regular.ttf", s)
SANS_B = lambda s: F(FL + "LiberationSans-Bold.ttf", s)
SANS_I = lambda s: F(FL + "LiberationSans-Italic.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def tw(t, f):
    b = d.textbbox((0, 0), t, font=f); return b[2] - b[0]
def text(x, y, t, f, fill=INK, anchor="la"):
    d.text((x, y), t, font=f, fill=fill, anchor=anchor)
def wrap(t, f, maxw):
    out, cur = [], ""
    for w_ in t.split():
        s = (cur + " " + w_).strip()
        if tw(s, f) <= maxw: cur = s
        else:
            if cur: out.append(cur)
            cur = w_
    if cur: out.append(cur)
    return out
def block(x, y, t, f, maxw, lh, fill=INK, maxlines=99):
    lines = wrap(t, f, maxw)
    for i, ln in enumerate(lines[:maxlines]):
        text(x, y + i * lh, ln, f, fill)
    return y + min(len(lines), maxlines) * lh
def chip(x, y, label, color):
    f = SANS_B(8); w_ = tw(label, f) + 10
    d.rounded_rectangle([x, y, x + w_, y + 13], 3, fill=color)
    text(x + 5, y + 2, label, f, (255, 255, 255))
    return w_
CHIP = {"CONFIRMED": GREEN, "OFFICIAL": NAVY, "REPORTED": GOLD}
def ktag(b, label):
    f = SANS_B(10); w_ = tw(label, f) + 10
    d.rectangle([b[0] + 5, b[3] - 23, b[0] + 5 + w_, b[3] - 5], fill=RED)
    text(b[0] + 10, b[3] - 19, label, f, (255, 255, 255))

# ---------------------------------------------------------------- stories
LEADS = [
    (1, "1 · MIDDLE EAST · HORMUZ - WAR RISK",
     "Iran's Guards claim three tankers struck mines in Hormuz",
     "The IRGC said three tankers hit naval mines overnight off Oman and two more turned back. Reuters and AP could not verify it; CENTCOM said the lanes are clear of mines. A fifth of world oil transits here.",
     "Source: Reuters · AP · Al Arabiya", "REPORTED"),
    (2, "2 · S.E. ASIA · PAPUA - UNREST",
     "Papua riots kill at least 62, police announce",
     "Riots erupted Tuesday after a hoax rumour about Papuan students: 62 dead, 69 injured, 11,111 evacuated. Police arrested two accused of spreading the hoax.",
     "Source: Reuters · AP", "CONFIRMED"),
    (3, "3 · N. AMERICA · WASHINGTON - ECONOMY",
     "US employers cut 6,000 jobs in a November shock",
     "Payrolls unexpectedly shrank by 6,000 against forecasts of a gain, while unemployment dipped to 4.0% amid retirements and the immigration crackdown. It lands days before the Fed's rate decision.",
     "Source: AP · BBC", "CONFIRMED"),
]

MEDS = [
    ("837", "Flood toll climbs to 837 in BNPB's Friday update",
     "837 dead and 545 missing as floods and landslides grip Aceh and Sumatra.", "BNPB via Indonesian press"),
    ("6.00%", "India stuns markets with a half-point rate hike",
     "The RBI hiked its key rate to 6.00% from 5.50% as inflation breached 6%.", "RBI · Reuters · WSJ"),
    ("$50K", "Bitcoin breaks below $50,000 on AI fears",
     "A two-year low as AI advances stoke fears over crypto encryption.", "AP · BBC"),
    ("1,098 CT", "Botswana Star goes on show in New York",
     "At 1,098 carats it is one of the five largest rough diamonds ever found; cutting follows the tour.", "BBC · Christie's"),
    ("1.5M", "Newborn dies of cold as floods soak Gaza's tents",
     "Rain flooded tents sheltering 1.5M displaced people; the UN chief urged aid access.", "Al Jazeera · UN"),
]

BRIEFS = [
    "Florida: Falcon 9 puts Canada's CHORUS radar pair in orbit (Spaceflight Now)",
    "Pyongyang: nuclear sub's hull in final stage, Seoul says (Yonhap)",
    "Havana: leaflet planes over Havana draw Cuba's protest (AP)",
    "Melbourne: Woolworths' fake discounts misled shoppers, court finds (ACCC)",
    "Kyiv: a day of mourning for the dead of the Dec 1-3 strikes (Kyiv City Admin)",
    "Sarov: nuke-centre blast kills 5* (AP)",
    "New York: AI stocks drag Wall St lower (AP)",
    "Washington: 63 pardons signed in a day (AP)",
    "Maryland: Bolton jailed 6 months (AP)",
    "Texas: Fort Hood execution to proceed (AP)",
    "Washington: 2nd judge blocks Trump arch (BBC)",
    "Washington: Kennedy Ctr shut, not razed (AP)",
    "Caracas: Gonzalez home from exile (AP)",
    "London: Kremlin call transcript fake (BBC)",
    "Paris: 40 nations vs shadow fleet (AP)",
    "London: Charles, tech chiefs set AI rules (AP)",
    "Vatican: panel faults abuse care (Reuters)",
    "California: Tesla bias, tentative (Reuters)",
    "Hong Kong: Abby Choi killers guilty (BBC)",
    "Hong Kong: Wong appeals 10 years (AP)",
    "Oslo: Nobel peace chief out (AP)",
    "Minnesota: recount flips House seat (AP)",
    "Paris: OECD lifts 2026 growth to 3.2% (OECD)",
    "York: Trump beats O'Sullivan, snooker (BBC)",
    "Bath: Bristol stun hosts 38-26 (BBC)",
    "Europe: Bayern top; PSG 10 straight (AP)",
    "Bahamas: Woods shoots 75 on return (BBC)",
    "Denver: Broncos pay McMillian $52m (AP)",
    "London: GBP 12m lotto claim, ticket binned (BBC)",
    "Ireland: 21 more infant remains (BBC)",
    "Channel: girl dies in boat crossing (BBC)",
    "Ottawa: Carney drops 2030 climate goal (BBC)",
    "New York: fast e-bikes to be banned (BBC)",
    "London: pension sites back post-attack (BBC)",
    "London: GBP 1.2bn miners' pension move (BBC)",
    "New York: all-night stock trading plan (BBC)",
    "London: Dion's first UK gigs in 8 yrs (BBC)",
    "Arizona: two + dog saved from floods (BBC)",
    "Taipei: envoy defies Beijing* (Reuters)",
    "Jerusalem: Eisenkot races clock (Al Jazeera)",
    "Washington: troops contradict Army (AP)",
    "Washington: trans-sports ban halted (AP)",
    "Finland border: Russia builds up (Reuters)",
    "Arizona: Trump at TSMC groundbreak (AP)",
    "USA: ex-NASA man stole rover wheel (AP)",
    "Washington: Huang grilled on chips* (AP)",
    "Abu Dhabi: Verstappen tops FP1 (Reuters)",
]

TIMELINE = [("OVERNIGHT", "Soldiers contradict the Army on Iran"), ("MORNING", "Trump signs 63 pardons"),
            ("MIDDAY", "Falcon 9 lifts the CHORUS pair"), ("AFTERNOON", "Payrolls shock: -6,000 jobs"),
            ("EVENING", "Bitcoin breaks below $50,000"), ("TONIGHT", "Botswana Star unveiled in NY")]
N_STORIES = len(LEADS) + len(MEDS) + len(BRIEFS)
REGIONS, SOURCES, FIELDS = 9, 19, 16

# ---------------------------------------------------------------- scenes
def waves(x, y, w_, c=(255, 255, 255)):
    for i in range(int(w_ // 16)):
        d.arc([x + i * 16, y, x + i * 16 + 12, y + 7], 0, 180, fill=c, width=2)

def sc_papua(b):
    x0, y0, x1, y1 = b
    d.rectangle(b, fill=(196, 216, 188))
    d.polygon([(x0, y1 - 34), (x0 + 90, y0 + 26), (x0 + 190, y1 - 34)], fill=(110, 146, 96))
    d.polygon([(x0 + 130, y1 - 34), (x0 + 230, y0 + 34), (x1, y1 - 34)], fill=(96, 132, 88))
    for i, hx in enumerate((26, 74, 122)):
        d.rectangle([x0 + hx, y1 - 40, x0 + hx + 34, y1 - 18], fill=(214, 186, 140), outline=INK)
        d.polygon([(x0 + hx - 3, y1 - 40), (x0 + hx + 17, y1 - 52), (x0 + hx + 37, y1 - 40)], fill=BROWN)
    d.polygon([(x0 + 84, y1 - 52), (x0 + 90, y1 - 68), (x0 + 96, y1 - 52)], fill=(240, 130, 40))
    for cx, cy, r in ((88, 66, 10), (97, 58, 13), (108, 50, 16)):
        d.ellipse([x0 + cx - r, y0 + cy - r, x0 + cx + r, y0 + cy + r], fill=(120, 118, 112))
    d.rectangle([x0 + 226, y1 - 46, x0 + 258, y1 - 18], fill=(240, 238, 230), outline=INK)
    d.polygon([(x0 + 224, y1 - 46), (x0 + 242, y1 - 58), (x0 + 260, y1 - 46)], fill=(150, 60, 48))
    d.rectangle([x0 + 239, y1 - 66, x0 + 243, y1 - 52], fill=INK)
    d.rectangle([x0 + 235, y1 - 62, x0 + 247, y1 - 59], fill=INK)
    for i, fx in enumerate((168, 186, 204)):
        d.ellipse([x0 + fx, y1 - 22, x0 + fx + 7, y1 - 15], fill=(30, 34, 44))
        d.rectangle([x0 + fx - 2, y1 - 15, x0 + fx + 9, y1 - 6], fill=(172, 60, 44) if i % 2 else (52, 84, 140))

def sc_f16(b):
    x0, y0, x1, y1 = b
    d.rectangle([x0, y0, x1, y0 + 40], fill=(240, 168, 96))
    d.rectangle([x0, y0 + 40, x1, y0 + 62], fill=(120, 108, 128))
    d.rectangle([x0, y0 + 62, x1, y1], fill=SEA)
    d.polygon([(x0 + 30, y0 + 30), (x0 + 74, y0 + 22), (x0 + 88, y0 + 30), (x0 + 74, y0 + 34), (x0 + 44, y0 + 38)], fill=(28, 32, 42))
    d.polygon([(x0 + 44, y0 + 38), (x0 + 58, y0 + 48), (x0 + 66, y0 + 37)], fill=(28, 32, 42))
    for i in range(5):
        d.ellipse([x0 + 82 + i * 13, y0 + 26 - i * 2, x0 + 94 + i * 13, y0 + 34 - i * 2], fill=(150, 148, 150))
    d.ellipse([x0 + 168, y1 - 30, x0 + 204, y1 - 18], fill=(240, 140, 50), outline=INK)
    d.ellipse([x0 + 182, y1 - 36, x0 + 190, y1 - 28], fill=(30, 34, 44))
    d.polygon([(x0 + 226, y1 - 26), (x0 + 282, y1 - 26), (x0 + 268, y1 - 14), (x0 + 236, y1 - 14)], fill=(52, 60, 74), outline=INK)
    d.rectangle([x0 + 244, y1 - 33, x0 + 262, y1 - 26], fill=(52, 60, 74))
    d.polygon([(x0 + 236, y1 - 40), (x0 + 252, y1 - 48), (x0 + 254, y1 - 38)], fill=(96, 200, 220))
    waves(x0 + 10, y1 - 10, x1 - x0 - 20)

def sc_gambia(b):
    x0, y0, x1, y1 = b
    d.rectangle([x0, y0, x1, y1], fill=(168, 196, 224))
    d.ellipse([x0 + 248, y0 + 10, x0 + 282, y0 + 44], fill=(240, 200, 90))
    d.line([x0 + 26, y0 + 22, x0 + 26, y0 + 118], fill=(60, 60, 66), width=3)
    for i, c in enumerate([(206, 32, 39), (255, 255, 255), (12, 84, 160), (255, 255, 255), (28, 140, 60)]):
        hh = [13, 4, 10, 4, 13][i]
        yy = y0 + 22 + sum([13, 4, 10, 4, 13][:i])
        d.rectangle([x0 + 26, yy, x0 + 92, yy + hh], fill=c)
    d.rectangle([x0 + 26, y0 + 22, x0 + 92, y0 + 62], outline=(30, 32, 40))
    d.rectangle([x0 + 120, y0 + 78, x0 + 196, y0 + 124], fill=(245, 243, 238), outline=(30, 32, 40), width=2)
    d.rectangle([x0 + 146, y0 + 74, x0 + 170, y0 + 80], fill=(30, 32, 40))
    d.polygon([(x0 + 150, y0 + 40), (x0 + 172, y0 + 40), (x0 + 166, y0 + 76), (x0 + 156, y0 + 76)], fill=(255, 255, 255), outline=(30, 32, 40))
    text(x0 + 161, y0 + 46, "VOTE", SANS_B(11), (180, 30, 40), "ma")
    for i, cx in enumerate((216, 240, 264, 288)):
        d.ellipse([x0 + cx - 6, y0 + 84, x0 + cx + 6, y0 + 96], fill=(58, 44, 34))
        d.polygon([(x0 + cx - 8, y0 + 124), (x0 + cx - 5, y0 + 97), (x0 + cx + 5, y0 + 97), (x0 + cx + 8, y0 + 124)],
                  fill=[(180, 60, 50), (60, 110, 170), (200, 160, 40), (80, 140, 90)][i])


def sc_tunisia(b):
    x0, y0, x1, y1 = b
    d.rectangle(b, fill=(16, 26, 48))
    for i in range(14):
        sx = x0 + (i * 41) % max(1, (x1 - x0 - 8)); sy2 = y0 + (i * 23) % 40
        d.point([(sx, sy2), (sx + 1, sy2)], fill=(220, 228, 244))
    d.rectangle([x0, y1 - 30, x1, y1], fill=(22, 52, 88))
    d.polygon([(x0 + 36, y1 - 34), (x0 + 128, y1 - 34), (x0 + 114, y1 - 18), (x0 + 48, y1 - 18)], fill=(226, 228, 230), outline=INK)
    d.rectangle([x0 + 62, y1 - 46, x0 + 96, y1 - 34], fill=(200, 204, 208), outline=INK)
    d.rectangle([x0 + 76, y1 - 56, x0 + 82, y1 - 46], fill=(240, 220, 120))
    d.polygon([(x0 + 82, y1 - 54), (x0 + 196, y1 - 30), (x0 + 196, y1 - 16), (x0 + 82, y1 - 42)], fill=(250, 240, 190))
    for i, fx in enumerate((56, 70, 84, 98)):
        d.rectangle([x0 + fx, y1 - 32, x0 + fx + 9, y1 - 20], fill=(196, 90, 60) if i % 2 else (90, 130, 180))
    d.polygon([(x0 + 216, y1 - 22), (x0 + 262, y1 - 22), (x0 + 250, y1 - 12), (x0 + 226, y1 - 12)], fill=(60, 64, 72))
    waves(x0 + 8, y1 - 9, x1 - x0 - 16, (170, 196, 224))

RED_D = (140, 22, 34)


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
    d.text((x + 8, y + h - 15), "OMAN · KHASAB", font=SANS_B(8), fill=(90, 74, 40))
    d.text((x + w_ - 44, y + 4), "IRAN", font=SANS_B(8), fill=(90, 74, 40))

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
    d.text((x + 46, base - 57), "EXPECTED GAIN", font=SANS_B(8), fill=GREEN)
    d.text((x + 108, base + 30), "-6,000", font=SANS_B(11), fill=RED)
    d.text((x + w_ * .66, y + 22), "4.0%", font=SERIF_B(44), fill=NAVY)
    d.text((x + w_ * .665, y + 74), "UNEMPLOYMENT", font=SANS_B(9), fill=GREY)
    d.text((x + w_ * .665, y + 88), "RATE, NOVEMBER", font=SANS_B(9), fill=GREY)


def sc_hz(b): sc_hormuz(b[0], b[1], b[2] - b[0], b[3] - b[1])
def sc_pp(b): sc_papua(b[0], b[1], b[2] - b[0], b[3] - b[1])
def sc_jb(b): sc_jobs(b[0], b[1], b[2] - b[0], b[3] - b[1])


SCENES = [sc_hz, sc_pp, sc_jb]

def lead_card(x, y, w_, h, story, scene):
    num, kick, head, body, src, cp = story
    d.rectangle([x, y, x + w_, y + h], fill=CARD, outline=LINE)
    b = (x + 5, y + 5, x + w_ - 5, y + 5 + 104)
    scene(b); d.rectangle(b, outline=LINE)
    ktag(b, kick)
    yy = y + 118
    yy = block(x + 9, yy, head, SERIF_B(19), w_ - 18, 22, INK, 2)
    block(x + 9, yy + 2, body, SANS(10.5), w_ - 18, 13.5, BODY, 4)
    text(x + 9, y + h - 31, src, SANS(9), GREY)
    chip(x + 9, y + h - 17, cp, CHIP[cp])

def med_icon(kind, x, y):
    if kind == 0:  # waves
        for k in range(3):
            yy = y - 7 + k * 7
            d.arc([x - 12, yy - 4, x, yy + 5], 180, 360, fill=SEA, width=2)
            d.arc([x, yy - 4, x + 12, yy + 5], 180, 360, fill=SEA, width=2)
    elif kind == 1:  # percent
        d.ellipse([x - 10, y - 10, x - 2, y - 2], outline=NAVY, width=2)
        d.ellipse([x + 2, y + 2, x + 10, y + 10], outline=NAVY, width=2)
        d.line([x + 8, y - 10, x - 8, y + 10], fill=RED, width=2)
    elif kind == 2:  # coin
        d.ellipse([x - 11, y - 11, x + 11, y + 11], outline=GOLD, width=2)
        d.text((x, y), "B", font=SANS_B(14), fill=GOLD, anchor="mm")
    elif kind == 3:  # star
        pts = []
        for i in range(10):
            ang = -math.pi / 2 + i * math.pi / 5; r = 11 if i % 2 == 0 else 4.5
            pts.append((x + r * math.cos(ang), y + r * math.sin(ang)))
        d.polygon(pts, fill=GOLD)
    else:  # tent
        d.polygon([(x - 12, y + 9), (x, y - 11), (x + 12, y + 9)], outline=NAVY, width=2)
        d.polygon([(x - 4, y + 9), (x, y - 2), (x + 4, y + 9)], fill=RED)

def med_card(x, y, w_, h, i, fig, head, body, src):
    d.rectangle([x, y, x + w_, y + h], fill=CARD, outline=LINE)
    text(x + 9, y + 7, fig, SERIF_B(29), NAVY)
    med_icon(i, x + w_ - 22, y + 20)
    yy = block(x + 9, y + 45, head, SANS_B(11.5), w_ - 18, 14, INK, 2)
    block(x + 9, yy + 1, body, SANS(9.5), w_ - 18, 12, BODY, 3)
    text(x + 9, y + h - 14, src, SANS(7.5), GREY)

# ---------------------------------------------------------------- masthead
M = 28
text(M, 14, "THE WORLD IN ONE DAY", SANS_B(13), RED)
text(W - M, 14, f"{N_STORIES} STORIES · {REGIONS} REGIONS · FRI 4 DEC 2026", SANS_B(11), INK, anchor="ra")
text(M, 32, "Friday 4 December 2026", SERIF_B(52))
text(M, 92, "Iran's mine claim, unverified, rattles Hormuz · Papua's toll reaches 62 · India stuns with a 6.00% rate shock · Sumatra counts 837 dead",
     SERIF_I(15), RED)
d.line([M, 120, W - M, 120], fill=INK, width=3)

boxes = [(f"{N_STORIES}", "STORIES"), (f"{REGIONS}", "REGIONS"), (f"{SOURCES}", "SOURCES"), (f"{FIELDS}", "FIELDS")]
bw = (W - 2 * M - 30) / 4
for i, (n, lab) in enumerate(boxes):
    x = M + i * (bw + 10)
    d.rectangle([x, 130, x + bw, 172], outline=INK, width=1)
    text(x + 14, 138, n, SERIF_B(27), INK)
    text(x + 22 + tw(n, SERIF_B(27)), 150, lab, SANS_B(13), INK)

sw = (W - 2 * M) / 6
for i, (k, v) in enumerate(TIMELINE):
    x = M + i * sw
    text(x, 184, k, SANS_B(9.5), RED)
    block(x, 197, v, SANS(9.5), sw - 10, 12, INK, 2)
d.line([M, 222, W - M, 222], fill=INK, width=2)

cw = (W - 2 * M - 20) / 3
for i, s in enumerate(LEADS):
    lead_card(M + i * (cw + 10), 230, cw, 244, s, SCENES[i])

cw2 = (W - 2 * M - 40) / 5
for i, (fig, head, body, src) in enumerate(MEDS):
    med_card(M + i * (cw2 + 10), 484, cw2, 126, i, fig, head, body, src)

# ---------------------------------------------------------------- bottom
boty = 624
text(M, boty, "WHERE IT HAPPENED · PINS = STORY NUMBERS", SANS_B(10), NAVY)
LAND = (216, 206, 178)
POLY = [[(18, 34), (66, 26), (84, 40), (72, 58), (50, 56), (34, 66), (26, 50)],
        [(52, 70), (70, 68), (76, 88), (64, 106), (54, 90)],
        [(128, 30), (168, 26), (176, 40), (150, 48), (132, 44)],
        [(140, 52), (160, 50), (168, 72), (156, 92), (144, 74)],
        [(176, 30), (238, 24), (262, 40), (240, 56), (196, 52), (180, 42)],
        [(212, 60), (232, 58), (238, 76), (222, 84), (212, 72)],
        [(244, 88), (264, 86), (268, 100), (250, 104)]]
MAPW, MAPH = 268, 148
mx, my = M, boty + 18
d.rectangle([mx, my, mx + MAPW, my + MAPH], fill=(206, 222, 234), outline=LINE)
for poly in POLY:
    d.polygon([(mx + px * MAPW / 280, my + py * MAPH / 118) for px, py in poly], fill=LAND, outline=(170, 158, 128))
PINS = {1: (158, 52), 2: (252, 82), 3: (36, 38), 4: (205, 72), 5: (193, 62), 6: (137, 30), 7: (44, 44), 8: (156, 55)}
for n, (px, py) in PINS.items():
    cx, cyy = mx + px * MAPW / 280, my + py * MAPH / 118
    d.ellipse([cx - 7, cyy - 7, cx + 7, cyy + 7], fill=RED if n <= 3 else NAVY)
    text(cx, cyy - 5, str(n), SANS_B(8), (255, 255, 255), anchor="ma")

dy = my + MAPH + 12
d.rectangle([M, dy, M + MAPW, dy + 128], fill=(250, 238, 226), outline=RED)
text(M + 8, dy + 6, "DATE CHECK - NOT 4 DECEMBER NEWS", SANS_B(9.5), RED)
block(M + 8, dy + 22, "India delimitation vote (3 Dec) · Kyiv mall strike (3 Dec) · WMO El Nino warning (3 Dec) · UBS billionaires (3 Dec) · Senegal boat toll (2 Dec) · Sumatra's 916 toll is 5 Dec news. *Sarov, Taipei and the Huang hearing: late 3 Dec, first reported 4 Dec.", SANS(9), MAPW - 16, 12.5, INK)

bx = M + MAPW + 18
text(bx, boty, "AND ALSO - THE REST OF FRIDAY", SANS_B(11), NAVY)
colw = (W - M - bx - 14) / 2
half = math.ceil(len(BRIEFS) / 2)
for ci in range(2):
    for ri, br in enumerate(BRIEFS[ci * half:(ci + 1) * half]):
        n = 9 + ci * half + ri
        yy = boty + 22 + ri * 13.4
        x = bx + ci * (colw + 14)
        text(x, yy, f"{n}", SANS_B(9.5), RED)
        line = br
        while tw(line, SANS(9.5)) > colw - 20 and " " in line:
            line = line.rsplit(" ", 1)[0]
        text(x + 20, yy, line, SANS(9.5), BODY)

fy = 968
d.line([M, fy, W - M, fy], fill=INK, width=1)
text(M, fy + 8, "Every story here happened or was first reported on Friday 4 December 2026. Sources are named on each story.", SERIF_I(11.5), INK)
text(M, fy + 26, "HOW SURE: CONFIRMED = 2+ major outlets · OFFICIAL = authority's word · REPORTED = one outlet · CLAIM = one side, unverified. Scenes are drawn, not photographs.", SANS(9.5), GREY)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "frontpage.png")
img.save(out, optimize=True)
print("stories:", N_STORIES, "| bytes:", os.path.getsize(out), "| out:", out)
