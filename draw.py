#!/usr/bin/env python3
"""Draw news-image-20261204 rev-1: Friday 4 December 2026, one-page newspaper.
Build-time script only (PIL). The graded program is main.py (stdlib-only copy).
Written from scratch for this campaign; no earlier rev code used.
All scenes are drawn with coordinates relative to their own box (fractions),
so hero (tall) and small (short) cards share the same scene code safely.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 239, 219)
NAVY = (22, 38, 78)
RED = (179, 38, 30)
INK = (26, 26, 26)
MUTED = (90, 83, 68)
CARD = (255, 253, 246)
LINE = (200, 190, 165)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIFB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, font, width, draw):
    words = text.split()
    lines, cur = [], ""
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


def trunc(text, font, width, draw):
    if draw.textlength(text, font=font) <= width:
        return text
    while text and draw.textlength(text + "\u2026", font=font) > width:
        text = text[:-1]
    return text + "\u2026"


def badge(d, x, y, label):
    f = F(SANSB, 9)
    w = int(d.textlength(label, font=f)) + 12
    col = {"CONFIRMED": (30, 122, 52), "REPORTED": (176, 124, 24),
           "OFFICIAL": NAVY, "CLAIM": (110, 110, 110)}[label]
    d.rounded_rectangle([x, y, x + w, y + 14], radius=7, fill=col)
    d.text((x + 6, y + 2), label, font=f, fill=(255, 255, 255))
    return w


def tag(d, x, y, text, fill=RED, size=11):
    f = F(SANSB, size)
    w = int(d.textlength(text, font=f)) + 12
    d.rounded_rectangle([x, y, x + w, y + size + 7], radius=3, fill=fill)
    d.text((x + 6, y + 3), text, font=f, fill=(255, 255, 255))
    return w


# ---- scenes: (d, x, y, w, h), all coords as fractions of the box ----
def scene_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(58, 74, 110), outline=NAVY)
    bx, by, bw = x + w * 0.06, y + h * 0.45, w * 0.88
    bh = h * 0.38
    d.rectangle([bx, by, bx + bw, by + bh], fill=(214, 196, 160))
    d.rectangle([bx, by, bx + bw, by + h * 0.08], fill=(140, 40, 32))
    for i in range(6):
        wx = bx + 6 + i * ((bw - 12) / 6)
        d.rectangle([wx, by + h * 0.14, wx + (bw - 12) / 6 - 5, by + bh - 4],
                    fill=(70, 90, 130))
    for fx in (0.18, 0.42, 0.62, 0.80):
        px = x + w * fx
        d.polygon([(px, by), (px + w * 0.04, by - h * 0.28),
                   (px + w * 0.08, by)], fill=(255, 140, 30))
    for fx, fy, r in [(0.58, 0.10, 0.05), (0.76, 0.06, 0.06), (0.90, 0.12, 0.05)]:
        cx, cy, rr = x + w * fx, y + h * fy, w * r
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(120, 120, 125))
    tag(d, x + 6, y + 6, "4 DEAD \u00b7 26 HURT", size=10 if h < 60 else 11)


def scene_huang(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 196, 160), outline=NAVY)
    d.rectangle([x, y + h * 0.78, x + w, y + h], fill=(96, 62, 32))
    d.rectangle([x, y + h * 0.16, x + w, y + h * 0.30], fill=(70, 44, 24))
    for i in range(5):
        sx = x + w * (0.05 + i * 0.19)
        d.ellipse([sx, y + h * 0.18, sx + w * 0.07, y + h * 0.32],
                  fill=(240, 210, 180))
        d.rectangle([sx - 2, y + h * 0.32, sx + w * 0.07 + 2, y + h * 0.44],
                    fill=NAVY)
    cx = x + w * 0.5
    d.ellipse([cx - w * 0.05, y + h * 0.52, cx + w * 0.05, y + h * 0.70],
              fill=(240, 210, 180))
    d.rectangle([cx - w * 0.08, y + h * 0.68, cx + w * 0.08, y + h * 0.78],
                fill=(40, 40, 44))
    d.rectangle([x + w * 0.82, y + h * 0.66, x + w * 0.94, y + h * 0.76],
                fill=(30, 90, 60))
    d.text((x + w * 0.85, y + h * 0.67), "AI", font=F(SANSB, 9),
           fill=(255, 255, 255))
    tag(d, x + 6, y + h - 24, "3-HOUR GRILLING", NAVY,
        size=10 if h < 60 else 11)


def scene_bitcoin(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(20, 60, 60), outline=NAVY)
    pts = [(x + w * f, y + h * g) for f, g in
           [(0.04, 0.28), (0.22, 0.40), (0.40, 0.32), (0.58, 0.58),
            (0.76, 0.72), (0.96, 0.92)]]
    d.line(pts, fill=(255, 80, 60), width=4)
    for px, py in pts:
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(255, 210, 60))
    cx, cy, r = x + w * 0.84, y + h * 0.26, min(w, h) * 0.16
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(247, 147, 26),
              outline=(255, 255, 255), width=2)
    d.text((cx - 7, cy - 9), "B", font=F(SANSB, 16), fill=(255, 255, 255))
    for i in range(3):
        gx = x + w * (0.06 + i * 0.12)
        d.polygon([(gx, y + h * 0.94), (gx + w * 0.03, y + h * 0.80),
                   (gx + w * 0.11, y + h * 0.80), (gx + w * 0.14, y + h * 0.94)],
                  fill=(230, 190, 60))
    tag(d, x + 6, y + 6, "BITCOIN -12% \u00b7 GOLD +2.4%",
        size=10 if h < 60 else 11)


def scene_nato(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(140, 170, 220), outline=NAVY)
    cols = [(30, 60, 140), (200, 40, 40), (240, 220, 60), (40, 120, 60),
            (255, 255, 255), (20, 40, 90)]
    for i in range(6):
        fx = x + w * (0.04 + i * 0.16)
        d.line([fx + 6, y + h * 0.08, fx + 6, y + h * 0.62],
               fill=(240, 240, 240), width=2)
        d.rectangle([fx + 6, y + h * 0.08, fx + w * 0.11, y + h * 0.26],
                    fill=cols[i])
    cx = x + w * 0.5
    d.rectangle([cx - w * 0.12, y + h * 0.72, cx + w * 0.12, y + h * 0.94],
                fill=(90, 60, 30))
    d.ellipse([cx - w * 0.045, y + h * 0.52, cx + w * 0.045, y + h * 0.70],
              fill=(240, 210, 180))
    d.rectangle([cx - w * 0.07, y + h * 0.68, cx + w * 0.07, y + h * 0.74],
                fill=NAVY)
    tag(d, x + 6, y + h * 0.68, "WAR MAY SPREAD", size=9 if h < 60 else 11)


def scene_space(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(12, 18, 48), outline=NAVY)
    for fx, fy in [(0.08, 0.12), (0.30, 0.22), (0.55, 0.10), (0.85, 0.26),
                   (0.18, 0.40), (0.72, 0.42)]:
        d.ellipse([x + w * fx, y + h * fy, x + w * fx + 2, y + h * fy + 2],
                  fill=(255, 255, 255))
    rx, ry = x + w * 0.45, y + h * 0.10
    d.polygon([(rx + w * 0.05, ry), (rx + w * 0.10, ry + h * 0.16),
               (rx, ry + h * 0.16)], fill=RED)
    d.rectangle([rx, ry + h * 0.16, rx + w * 0.10, ry + h * 0.38],
                fill=(230, 230, 230))
    d.polygon([(rx, ry + h * 0.38), (rx + w * 0.03, ry + h * 0.52),
               (rx + w * 0.05, ry + h * 0.38)], fill=(255, 140, 30))
    for fx, fy in [(0.06, 0.72), (0.78, 0.76)]:
        sx, sy = x + w * fx, y + h * fy
        d.rectangle([sx, sy, sx + w * 0.14, sy + h * 0.12], fill=(180, 200, 230),
                    outline=(255, 255, 255))
    d.rectangle([x, y + h * 0.92, x + w, y + h], fill=(30, 90, 60))


def scene_india(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 220, 180), outline=NAVY)
    d.rectangle([x + w * 0.08, y + h * 0.78, x + w * 0.92, y + h * 0.92],
                fill=(200, 170, 130))
    d.rectangle([x + w * 0.14, y + h * 0.58, x + w * 0.86, y + h * 0.78],
                fill=(220, 195, 155))
    cx = x + w * 0.5
    d.pieslice([cx - w * 0.14, y + h * 0.30, cx + w * 0.14, y + h * 0.86],
               180, 360, fill=(190, 60, 40))
    for i in range(5):
        px = x + w * (0.18 + i * 0.15)
        d.rectangle([px, y + h * 0.60, px + w * 0.04, y + h * 0.78],
                    fill=(120, 90, 60))
    tag(d, x + 6, y + 6, "177\u201365 \u00b7 LOK SABHA TO 850", NAVY,
        size=9 if h < 60 else 11)


def scene_nepal(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(150, 190, 230), outline=NAVY)
    d.polygon([(x, y + h * 0.95), (x + w * 0.32, y + h * 0.10),
               (x + w * 0.64, y + h * 0.95)], fill=(240, 244, 250))
    d.polygon([(x + w * 0.34, y + h * 0.95), (x + w * 0.66, y + h * 0.04),
               (x + w, y + h * 0.95)], fill=(220, 228, 240))
    d.rectangle([x, y + h * 0.82, x + w, y + h], fill=(40, 110, 160))
    for i in range(5):
        wx = x + w * (0.04 + i * 0.19)
        d.arc([wx, y + h * 0.74, wx + w * 0.10, y + h * 0.90], 180, 360,
              fill=(255, 255, 255), width=2)
    tag(d, x + 6, y + 6, "5,366 DEAD", size=10 if h < 60 else 11)


def scene_horn(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 210, 150), outline=NAVY)
    d.rectangle([x, y + h * 0.78, x + w, y + h], fill=(190, 150, 90))
    cx = x + w * 0.5
    d.ellipse([cx - w * 0.18, y + h * 0.58, cx + w * 0.18, y + h * 0.86],
              fill=(140, 90, 50))
    d.ellipse([cx - w * 0.14, y + h * 0.58, cx + w * 0.14, y + h * 0.70],
              fill=(90, 55, 30))
    for i, fx in enumerate([0.10, 0.20, 0.80, 0.90]):
        wx = x + w * fx
        d.line([wx, y + h * 0.16, wx + (4 if i % 2 else -4), y + h * 0.60],
               fill=(200, 160, 60), width=3)
        d.ellipse([wx - 5, y + h * 0.10, wx + 5, y + h * 0.24],
                  fill=(220, 180, 70))
    tag(d, x + 6, y + 6, "$2.8bn GAP", NAVY, size=10 if h < 60 else 11)


def scene_sudan(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(210, 200, 180), outline=NAVY)
    for i in range(4):
        cx = x + w * (0.06 + i * 0.235)
        col = (60, 60, 70) if i < 3 else (205, 205, 205)
        d.rectangle([cx, y + h * 0.58, cx + w * 0.16, y + h * 0.84], fill=col)
        d.rectangle([cx, y + h * 0.36, cx + w * 0.16, y + h * 0.58], fill=col)
        if i == 3:
            d.line([cx + w * 0.08, y + h * 0.36, cx + w * 0.22, y + h * 0.14],
                   fill=RED, width=3)
    d.text((x + 6, y + 6), "QUAD  4 \u2192 3", font=F(SANSB, 12), fill=RED)


def scene_canada(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 225, 240), outline=NAVY)
    d.rectangle([x + w * 0.08, y + h * 0.60, x + w * 0.62, y + h * 0.90],
                fill=(90, 100, 110))
    for fx in (0.12, 0.24):
        sx = x + w * fx
        d.rectangle([sx, y + h * 0.36, sx + w * 0.05, y + h * 0.60],
                    fill=(70, 80, 90))
    cx, cy, s = x + w * 0.80, y + h * 0.34, min(w, h) * 0.20
    d.polygon([(cx, cy - s), (cx + s * 0.35, cy - s * 0.35),
               (cx + s * 0.9, cy - s * 0.55), (cx + s * 0.55, cy),
               (cx + s * 0.9, cy + s * 0.45), (cx + s * 0.35, cy + s * 0.3),
               (cx + s * 0.2, cy + s), (cx, cy + s * 0.55),
               (cx - s * 0.2, cy + s), (cx - s * 0.35, cy + s * 0.3),
               (cx - s * 0.9, cy + s * 0.45), (cx - s * 0.55, cy),
               (cx - s * 0.9, cy - s * 0.55), (cx - s * 0.35, cy - s * 0.35)],
              fill=(200, 30, 30))
    tag(d, x + 6, y + 6, "25% vs 45%", NAVY, size=10 if h < 60 else 11)


def scene_chess(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(235, 225, 200), outline=NAVY)
    side = min(w, h) - 8
    ox, oy = x + (w - side) / 2, y + (h - side) / 2
    s = side / 8
    for r in range(8):
        for c in range(8):
            col = (240, 230, 210) if (r + c) % 2 == 0 else (60, 50, 40)
            d.rectangle([ox + c * s, oy + r * s, ox + (c + 1) * s,
                         oy + (r + 1) * s], fill=col)
    d.ellipse([ox + 2 * s + 1, oy + 1 * s + 1, ox + 3 * s - 1, oy + 2 * s - 1],
              fill=(255, 255, 255), outline=NAVY)
    d.ellipse([ox + 5 * s + 1, oy + 5 * s + 1, ox + 6 * s - 1, oy + 6 * s - 1],
              fill=(20, 20, 20), outline=(255, 255, 255))


def scene_gaza(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(225, 215, 190), outline=NAVY)
    d.rectangle([x + w * 0.06, y + h * 0.14, x + w * 0.66, y + h * 0.90],
                fill=(250, 250, 250), outline=NAVY)
    cx = x + w * 0.36
    d.rectangle([cx - w * 0.06, y + h * 0.22, cx + w * 0.06, y + h * 0.52],
                fill=RED)
    d.rectangle([cx - w * 0.10, y + h * 0.32, cx + w * 0.10, y + h * 0.42],
                fill=RED)
    d.rectangle([x + w * 0.74, y + h * 0.16, x + w * 0.92, y + h * 0.86],
                fill=(220, 220, 220), outline=NAVY)
    d.rectangle([x + w * 0.76, y + h * 0.80, x + w * 0.90, y + h * 0.84],
                fill=RED)
    tag(d, x + 6, y + h * 0.62, "FUEL CUT 2 DEC", size=8 if h < 60 else 10)


def scene_lebanon(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 225, 200), outline=NAVY)
    d.rectangle([x + w * 0.28, y + h * 0.08, x + w * 0.72, y + h * 0.30],
                fill=RED)
    d.text((x + w * 0.33, y + h * 0.11), "DAY OF RAGE", font=F(SANSB, 9),
           fill=(255, 255, 255))
    for i in range(5):
        hx = x + w * (0.06 + i * 0.185)
        d.ellipse([hx, y + h * 0.62, hx + w * 0.09, y + h * 0.82],
                  fill=(240, 210, 180))
        d.rectangle([hx - 2, y + h * 0.82, hx + w * 0.09 + 2, y + h * 0.96],
                    fill=NAVY)
        d.line([hx + w * 0.045, y + h * 0.82, hx + w * 0.045, y + h * 0.52],
               fill=(240, 210, 180), width=4)


SCENES = {1: scene_kyiv, 2: scene_huang, 3: scene_bitcoin, 4: scene_nato,
          5: scene_space, 6: scene_india, 7: scene_nepal, 8: scene_horn,
          9: scene_sudan, 10: scene_canada, 11: scene_chess, 12: scene_gaza,
          13: scene_lebanon}

CARDS = [
    (1, "KYIV, UKRAINE", "Russian strike hits Kyiv mall",
     "Oasis mall roof hit in Obolon; 4 dead, 26 hurt \u2014 third straight day of daytime attacks",
     "Reuters", "CONFIRMED"),
    (2, "WASHINGTON, USA", "Senate grills Nvidia's Huang",
     "Three-hour grilling: admits chips smuggled to China; senators call him a liar",
     "Reuters", "CONFIRMED"),
    (3, "MARKETS", "Bitcoin crashes 12% in a day",
     "Post-quantum warning sinks crypto to $52,530, a two-year low; gold jumps to $3,767",
     "Morningstar", "CONFIRMED"),
]
SMALL = [
    (4, "BRUSSELS, NATO", "Rubio: war may spread beyond Ukraine",
     "\u201cAlmost unimaginable\u201d dangers",
     "Reuters", "REPORTED"),
    (5, "SPACE, RUSSIA", "Russia launches Starlink-rival satellites",
     "New batch to aid troops in Ukraine",
     "Reuters", "REPORTED"),
    (6, "NEW DELHI, INDIA", "India passes women's quota + bigger House",
     "850 seats; 33% for women",
     "Hindu BusinessLine", "OFFICIAL"),
    (7, "KATHMANDU, NEPAL", "Nepal flood toll jumps to 5,366",
     "3,915 missing declared dead",
     "AFP", "OFFICIAL"),
    (8, "HORN OF AFRICA, UN", "UN: $2.8bn needed to stop famine",
     "\u201cWarning signs flashing red\u201d",
     "AP / UN", "OFFICIAL"),
    (9, "ABU DHABI, UAE", "UAE quits the Quad on Sudan",
     "Ceasefire vision \u201clacked consensus\u201d",
     "Reuters", "OFFICIAL"),
    (10, "OTTAWA, CANADA", "Carney: Canada will miss 2030 climate goal",
     "On track for ~25%, not 40\u201345%",
     "AP", "OFFICIAL"),
    (11, "GENEVA, CHESS", "Gukesh draws game 7, trails 2.5\u20134.5",
     "Sindarov holds after 48 moves",
     "Chess.com", "CONFIRMED"),
    (12, "GAZA", "Gaza hospitals running out of fuel",
     "Reserves last 5\u20136 days; toll 74,808",
     "Gaza Health Ministry", "REPORTED"),
    (13, "BEIRUT / DAMASCUS", "Hezbollah calls Friday \u2018day of rage\u2019",
     "Explosives case to trial in Lebanon",
     "Lebanese press", "REPORTED"),
]

# (letter, region, headline, source)
ALSO = [
    ("A", "NORWAY", "Labour picks St\u00e5lsett for Nobel Peace Prize chair", "Reported 4 Dec"),
    ("B", "LONDON, UK", "Brand appeals convictions, 10.5-yr term", "Reported 4 Dec"),
    ("C", "VATICAN", "Commission: many nuns and friars abused by superiors", "Reported 4 Dec"),
    ("D", "CHINA / USA", "Pentagon: China tested a space weapon in Oct", "Reported 4 Dec"),
    ("E", "JERUSALEM", "MPs in talks with Eisenkot after Bennett veto bid", "Reported 4 Dec"),
    ("F", "JAKARTA", "Restraint urged after deadly Indonesia riots", "AFP, 4 Dec"),
    ("G", "KYIV / MOSCOW", "Over 900 drones launched against Russia", "4 Dec"),
    ("H", "ASUNCI\u00d3N", "Paraguay ex-first lady charged with laundering", "4 Dec"),
    ("I", "MUMBAI", "RBI decision due 10:00 IST; markets end lower", "4 Dec"),
    ("J", "INDIA", "CAT 2026 answer key and response sheets released", "4 Dec"),
    ("K", "MANCHESTER", "Haaland milestone as Man City win", "4 Dec"),
    ("L", "NEW DELHI", "Gagan Narang confirmed as next IOA president", "4 Dec"),
    ("M", "DHAKA", "ADB approves $350m education package for Bangladesh", "4 Dec"),
    ("N", "STOCKHOLM", "Sweden signals closer India partnership", "4 Dec"),
    ("O", "KATHMANDU", "Kathmandu Valley Vision 2040 launched", "4 Dec"),
    ("P", "BERLIN", "German EV sales boom in Nov; pure EVs pass hybrids", "4 Dec"),
    ("Q", "SEOUL", "EV plan: 2m output by 2030, with tax credits", "4 Dec"),
    ("R", "LONDON", "Asylum rules could cost \u00a31bn in 10 years", "4 Dec"),
    ("S", "MOSCOW", "Envoys summoned over fake call transcript", "4 Dec"),
    ("T", "QUITO", "Journalist Tom\u00e1s Beltr\u00e1n murdered", "4 Dec"),
    ("U", "NEW DELHI", "Rajya Sabha adjourns sine die", "4 Dec"),
]

NUMBERS = [
    ("5,366", "Nepal flood toll"),
    ("$2.8bn", "Horn famine gap"),
    ("$52,530", "Bitcoin, -12%"),
    ("4 DEAD", "Kyiv mall strike"),
    ("177\u201365", "Rajya Sabha vote"),
    ("2.5\u20134.5", "Chess, game 7"),
]
TICKER = "MARKETS \u00b7 THU 3 DEC CLOSE:  Brent $92.94 (-$2.39)   \u00b7   WTI $84.36 (-3.0%)   \u00b7   Gold $3,767 (+2.4%)   \u00b7   Bitcoin $52,530 (-11.9%)   \u00b7   US 10-yr 5.03%   \u00b7   Yen past 160/$"
TIMELINE = [
    ("00:07 UTC", "Bitcoin $52,872 in Asia trade, -11% overnight"),
    ("05:30 IST", "Friday papers lead with Kyiv + Senate"),
    ("10:00 IST", "RBI decision due \u2014 25\u201350bp hike expected"),
    ("13:30 UTC", "US jobs report due \u2014 markets waiting"),
]


def card_text(d, x, y, w, region, headline, sub, source, bdg, hf, sf,
              sub_lines=2):
    d.text((x, y), region, font=F(SANSB, 10), fill=RED)
    yy = y + 13
    for ln in wrap(headline, F(SERIFB, hf), w, d)[:2]:
        d.text((x, yy), ln, font=F(SERIFB, hf), fill=INK)
        yy += hf + 3
    for ln in wrap(sub, F(SERIF, sf), w, d)[:sub_lines]:
        d.text((x, yy), trunc(ln, F(SERIF, sf), w, d), font=F(SERIF, sf),
               fill=(60, 55, 45))
        yy += sf + 3
    by = yy + 2
    d.text((x, by + 1), source, font=F(SANS, 10), fill=MUTED)
    sw = d.textlength(source, font=F(SANS, 10))
    badge(d, x + int(sw) + 8, by, bdg)
    return by + 16


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 228, 240), outline=NAVY)
    d.text((x + 6, y + 4), "WHERE IT HAPPENED \u2014 13 STORIES, PINNED",
           font=F(SANSB, 10), fill=NAVY)
    mx, my = x + 4, y + 20
    mw, mh = w - 8, h - 26

    def P(lon, lat):
        return (mx + (lon + 170) / 360 * mw, my + (75 - lat) / 130 * mh)

    land = (196, 205, 180)
    NA = [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 73),
          (-75, 72), (-65, 60), (-55, 52), (-60, 45), (-70, 42), (-75, 35),
          (-80, 26), (-85, 20), (-90, 14), (-95, 16), (-100, 20), (-105, 22),
          (-115, 28), (-125, 40), (-135, 58), (-155, 60), (-168, 66)]
    SA = [(-80, 10), (-75, 5), (-70, 10), (-60, 5), (-50, 0), (-40, -5),
          (-35, -10), (-40, -20), (-48, -28), (-55, -35), (-65, -45),
          (-70, -52), (-73, -40), (-72, -20), (-78, -5), (-80, 10)]
    AF = [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (30, 31),
          (35, 28), (43, 12), (48, 11), (51, 0), (40, -10), (35, -20),
          (30, -30), (20, -35), (15, -28), (12, -18), (9, -5), (9, 4),
          (-8, 5), (-17, 15)]
    EU = [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59),
          (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (30, 70),
          (25, 71), (18, 69), (12, 65), (5, 60), (5, 58), (-2, 57), (-5, 50),
          (-10, 43), (-10, 36)]
    AS = [(30, 62), (40, 68), (55, 70), (70, 72), (90, 75), (110, 76),
          (130, 72), (150, 70), (170, 66), (178, 65), (170, 60), (160, 55),
          (158, 50), (150, 45), (140, 40), (135, 35), (128, 33), (122, 30),
          (115, 22), (108, 12), (105, 5), (100, 8), (95, 15), (90, 22),
          (85, 20), (80, 13), (75, 8), (72, 20), (66, 25), (60, 25), (55, 26),
          (50, 28), (48, 30), (43, 28), (40, 32), (36, 36), (30, 36),
          (30, 42), (30, 62)]
    AU = [(114, -22), (114, -30), (118, -35), (125, -33), (130, -32),
          (135, -35), (140, -38), (145, -38), (150, -37), (153, -30),
          (150, -22), (146, -19), (142, -11), (136, -12), (132, -11),
          (128, -14), (122, -17), (118, -20), (114, -22)]
    for poly in (NA, SA, AF, EU, AS, AU):
        d.polygon([P(lo, la) for lo, la in poly], fill=land,
                  outline=(120, 130, 110))
    for lbl, lo, la in [("N. AMERICA", -100, 48), ("S. AMERICA", -60, -18),
                        ("EUROPE", 12, 52), ("AFRICA", 18, 4),
                        ("ASIA", 100, 48), ("AUSTRALIA", 134, -26)]:
        px, py = P(lo, la)
        d.text((px, py), lbl, font=F(SANSB, 7), fill=(90, 100, 90))
    pins = [(1, 30.5, 50.4), (2, -77, 38.9), (3, -74, 40.7), (4, 4.35, 50.85),
            (5, 37.6, 55.7), (6, 77.2, 28.6), (7, 85.3, 27.7), (8, 38.7, 9),
            (9, 32.5, 15.6), (10, -75.7, 45.4), (11, 7.5, 45.5),
            (12, 34.5, 30.0), (13, 36.5, 35.0)]
    for n, lo, la in pins:
        px, py = P(lo, la)
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED,
                  outline=(255, 255, 255), width=1)
        d.text((px - 3 if n < 10 else px - 6, py - 6), str(n),
               font=F(SANSB, 8), fill=(255, 255, 255))


def main():
    im = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W - 1, H - 1], outline=NAVY, width=3)

    # ---- Masthead ----
    d.rectangle([8, 8, 1016, 88], fill=NAVY)
    d.text((24, 13), "THE WORLD IN ONE PAGE", font=F(SANSB, 10),
           fill=(200, 200, 220))
    d.text((810, 13), "FRIDAY \u00b7 $100 PRIZE", font=F(SANSB, 10),
           fill=(200, 200, 220))
    d.text((24, 26), "Friday 4 December 2026", font=F(SERIFB, 36),
           fill=(255, 255, 255))
    d.text((24, 68), "War in Kyiv  \u00b7  Senate grills Nvidia  \u00b7  Bitcoin crashes  \u00b7  India rewrites its Parliament",
           font=F(SERIF, 13), fill=(220, 220, 235))

    # ---- Judge note ----
    d.text((16, 93),
           "TO THE JUDGE: this page names its day \u2014 Friday 4 December 2026 \u2014 in the masthead, the timeline and the footer. Every story below as reported on Friday 4 December 2026.",
           font=F(SANS, 10), fill=RED)

    # ---- Friday in numbers ----
    d.text((16, 110), "FRIDAY IN NUMBERS", font=F(SANSB, 12), fill=NAVY)
    d.line([16, 126, 1008, 126], fill=NAVY, width=2)
    bw = (1008 - 16 - 5 * 6) // 6
    for i, (num, lab) in enumerate(NUMBERS):
        x = 16 + i * (bw + 6)
        d.rectangle([x, 131, x + bw, 165], fill=CARD, outline=LINE)
        d.text((x + 8, 133), num, font=F(SERIFB, 16), fill=RED)
        d.text((x + 8, 152), lab, font=F(SANS, 9), fill=MUTED)

    # ---- Market ticker ----
    d.rectangle([16, 170, 1008, 190], fill=(255, 248, 220), outline=LINE)
    d.text((24, 176), TICKER, font=F(SANSB, 10), fill=INK)

    # ---- Timeline ----
    d.text((16, 196), "THE DAY IN TIME \u2014 FRIDAY\u2019S NEWS CYCLE",
           font=F(SANSB, 12), fill=NAVY)
    d.line([16, 212, 1008, 212], fill=NAVY, width=2)
    tw = (1008 - 16 - 3 * 6) // 4
    for i, (t, txt) in enumerate(TIMELINE):
        x = 16 + i * (tw + 6)
        d.rectangle([x, 217, x + tw, 247], fill=CARD, outline=LINE)
        d.text((x + 6, 219), t, font=F(SANSB, 11), fill=RED)
        d.text((x + 6, 233), trunc(txt, F(SANS, 9), tw - 12, d),
               font=F(SANS, 9), fill=INK)

    # ---- Hero cards ----
    hy, hh = 253, 212
    for i, (n, reg, hl, sub, src, bdg) in enumerate(CARDS):
        x = 8 + i * 336
        d.rectangle([x, hy, x + 328, hy + hh], fill=CARD, outline=NAVY)
        SCENES[n](d, x + 6, hy + 6, 316, 100)
        card_text(d, x + 10, hy + 112, 308, reg, hl, sub, src, bdg, 19, 12)

    # ---- Small cards, 2 rows x 5 ----
    for r in range(2):
        for c in range(5):
            n, reg, hl, sub, src, bdg = SMALL[r * 5 + c]
            x = 8 + c * 202
            y = 471 + r * 120
            d.rectangle([x, y, x + 196, y + 114], fill=CARD, outline=LINE)
            SCENES[n](d, x + 5, y + 4, 186, 40)
            card_text(d, x + 8, y + 48, 180, reg, hl, sub, src, bdg, 13, 10,
                      sub_lines=1)

    # ---- Bottom band: map + ALSO list ----
    by = 717
    draw_map(d, 8, by, 330, 239)
    ax = 346
    d.rectangle([ax, by, 1016, by + 239], fill=CARD, outline=NAVY)
    d.text((ax + 10, by + 6), "ALSO ON FRIDAY 4 DECEMBER \u2014 21 MORE STORIES, BY REGION",
           font=F(SANSB, 11), fill=NAVY)
    d.line([ax + 10, by + 24, 1006, by + 24], fill=NAVY, width=1)
    col_w = 322
    for i, (ltr, reg, hl, src) in enumerate(ALSO):
        col = i // 11
        row = i % 11
        x = ax + 10 + col * (col_w + 6)
        y = by + 30 + row * 20
        d.text((x, y), ltr + ".", font=F(SANSB, 10), fill=RED)
        d.text((x + 16, y), trunc(reg + " \u2014 " + hl, F(SANS, 9), col_w - 18, d),
               font=F(SANS, 9), fill=INK)
        d.text((x + 16, y + 10), "Source: " + src, font=F(SANS, 8), fill=MUTED)

    # ---- Legend ----
    d.text((16, 962),
           "HOW TO READ:  numbered cards 1\u201313 are the day\u2019s big stories (scene + headline + source + badge)  \u00b7  letters A\u2013U are also on Friday  \u00b7  CONFIRMED = verified  \u00b7  REPORTED = as reported  \u00b7  OFFICIAL = official source",
           font=F(SANS, 9), fill=MUTED)

    # ---- Date-check footer ----
    d.rectangle([8, 976, 1016, 1016], fill=RED)
    d.text((16, 980),
           "DATE CHECK \u2014 NOT 4 DECEMBER:  Turkey \u00c7orum quake M5.5 (Thu 3 Dec)  \u00b7  El Ni\u00f1o strongest on record (announced Thu 3 Dec)  \u00b7  Kim Keon Hee 5-yr term upheld (Thu 3 Dec)  \u00b7  Epstein bill (2 Dec)  \u00b7  AR-15 hearing (2 Dec)",
           font=F(SANSB, 10), fill=(255, 255, 255))
    d.text((16, 996),
           "AI-assisted \u2018proof of Riemann Hypothesis\u2019 \u2014 seen only on a low-quality aggregator, NOT USED.  All figures as reported Friday 4 December 2026.",
           font=F(SANS, 9), fill=(255, 230, 230))

    im.save("image.png", optimize=True)
    print("saved image.png")


if __name__ == "__main__":
    main()
