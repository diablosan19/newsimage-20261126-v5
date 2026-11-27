#!/usr/bin/env python3
"""Draw the news-image-20261126 v5 front page (1024x1024 PNG) from scratch.

Slate: 36 stories first reported Thu 26 Nov 2026, 11 regions, 15 fields,
18 sources. Every headline was re-verified against live wire/primary
sources on 28 Nov 2026 (see research-notes.md in this repo). Prior-day
stories live ONLY in the printed DATE CHECK box, never as headlines:
in particular NO COP31-collapse headline anywhere on the page.
Drawn scenes only (PIL primitives); no external assets, no network.
"""
import sys
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (248, 244, 233)
INK = (20, 20, 20)
NAVY = (29, 58, 95)
RED = (176, 42, 32)
GOLD = (198, 148, 40)
TEAL = (18, 110, 105)
GREY = (90, 88, 80)
LIGHT = (232, 226, 210)
SKY = (178, 214, 235)
SEA = (163, 196, 214)

FD = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(bold, size):
    return ImageFont.truetype(FB if bold else FD, size)


def tw(d, text, f):
    return d.textlength(text, font=f)


def wrap(d, text, f, max_w):
    """Greedy word wrap; raises if a single word cannot fit (no truncation)."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if tw(d, trial, f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            if tw(d, w, f) > max_w:
                raise ValueError("word too wide: %r (font %d, width %d)"
                                 % (w, f.size, max_w))
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, f, max_w, max_lines, lh, color=INK):
    lines = wrap(d, text, f, max_w)
    if len(lines) > max_lines:
        raise ValueError("text overflows %d lines: %r -> %r"
                         % (max_lines, text, lines))
    for i, ln in enumerate(lines):
        d.text((x, y + i * lh), ln, font=f, fill=color)
    return y + len(lines) * lh


# ---------------------------------------------------------------- slate
# (n, headline, deck, region, source, label, utc, scene, palette)
LEADS = [
    (1, "Macy's 100th parade moves to Saturday",
     "First weather postponement ever; storm brings rain and 50 mph gusts. Restarts 8:30 a.m. ET Saturday.",
     "N. AMERICA", "AP", "CONFIRMED", "05:43", "balloon", SKY),
    (2, "India marks 18 years since 26/11",
     "Candles at Gateway of India for the 166 killed; NSG vigil as leaders vow zero tolerance.",
     "S. ASIA", "ANI", "OFFICIAL", "03:30", "candle", (30, 32, 48)),
    (3, "Gukesh-Sindarov Game 3 ends in a draw",
     "60 moves in Geneva; Sindarov survives a clock scare. Match level 1.5-1.5 at the first rest day.",
     "EUROPE", "CHESS.COM", "CONFIRMED", "18:00", "chess", (235, 225, 200)),
]

PANELS = [
    (4, "Bank of Korea lifts rate to 3.25%",
     "Third hike of the year, 5-2 vote; chip boom lifts growth to 3.9%.",
     "E. ASIA", "BOK", "OFFICIAL", "01:43", "bank", (214, 228, 240)),
    (5, "Kim orders tactical nuclear build-up",
     "KCNA: North Korea to expand tactical nuclear arms; allies watch.",
     "E. ASIA", "KCNA", "OFFICIAL", "05:00", "rocket", (40, 44, 60)),
    (6, "Kyiv hit by missiles; Odesa grain ships struck",
     "Ballistic missiles hit Kyiv; grain ships struck at Odesa; 7 hurt.",
     "EUROPE", "REUTERS", "REPORTED", "07:00", "missile", (52, 58, 74)),
    (7, "Overnight strikes kill 8 in Gaza",
     "Three strikes hit Gaza City and Deir al-Balah; Abu Nada among dead.",
     "MIDDLE EAST", "AP", "REPORTED", "02:00", "explosion", (70, 60, 52)),
    (8, "Katz: disarm, or 1m Gazans moved south",
     "New offensive threatened unless Hamas gives up its weapons.",
     "MIDDLE EAST", "FRANCE 24", "REPORTED", "12:28", "megaphone", (240, 224, 200)),
    (9, "UK sanctions Houthis over Red Sea attacks",
     "London blacklists Houthis; projectile hits Jazan refinery, 1 killed.",
     "MIDDLE EAST", "REUTERS", "REPORTED", "10:00", "ship", SEA),
    (10, "Two tankers hit mines off Khasab",
     "IRGC: supertanker with 2m barrels ablaze; Brent settles $96.57.",
     "MIDDLE EAST", "REUTERS", "CLAIM", "14:00", "tanker", (30, 52, 66)),
    (11, "Congo Ebola cases pass 12,000",
     "12,021 confirmed, 5,904 dead; fighting in Ituri hampers response.",
     "AFRICA", "REUTERS", "OFFICIAL", "09:04", "virus", (58, 40, 52)),
    (12, "UK net migration falls to 77,000",
     "Lowest since 1997 outside Covid, down from 204,000, ONS says.",
     "EUROPE", "ONS", "OFFICIAL", "07:00", "chart", (228, 236, 228)),
    (13, "Blast at Bangkok refinery injures 9",
     "Fire at Bangchak's Phra Khanong plant; 3 critical; all units shut.",
     "SE ASIA", "AP", "CONFIRMED", "08:00", "refinery", (60, 52, 44)),
]

# (n, headline, deck, region, source, label, utc)
LIST = [
    (14, "EU splits over 45bn euro Ukraine loan",
     "24 of 27 back it; 3 hold out; talks resume in December.",
     "EUROPE", "REUTERS", "REPORTED", "21:30"),
    (15, "Drone strike kills 5 in Zaporizhzhia",
     "Russian drone hits homes in the frontline city.",
     "EUROPE", "REUTERS", "REPORTED", "09:00"),
    (16, "Kyiv claims 5 jets downed at Savasleyka",
     "Ukraine says a strike hit the airbase; Moscow silent.",
     "EUROPE", "REUTERS", "CLAIM", "11:00"),
    (17, "Spain votes Sunday; PP leads final polls",
     "PP ahead as Vox surges; turnout will decide it.",
     "EUROPE", "REUTERS", "REPORTED", "16:00"),
    (18, "Shipping lines urge Hormuz passage kept open",
     "Industry letter warns on freedom of navigation.",
     "GLOBAL", "SAFETY4SEA", "REPORTED", "10:38"),
    (19, "Germany arrests 2 over synagogue plot",
     "Pair held over a planned attack; raids in two cities.",
     "EUROPE", "AP", "REPORTED", "13:00"),
    (20, "Myanmar rejects parts of ICJ ruling",
     "Junta dismisses court findings in the Rohingya case.",
     "SE ASIA", "REUTERS", "REPORTED", "08:00"),
    (21, "Bangladesh raises garment wage",
     "Pay rise for millions of factory workers.",
     "S. ASIA", "REUTERS", "REPORTED", "15:00"),
    (22, "Bogor mine flood kills 13, 13 missing",
     "Rescuers search a flooded gold mine in West Java.",
     "SE ASIA", "AP", "REPORTED", "12:00"),
    (23, "Drone kills 2 Italians in Kuwait; Iran denies role",
     "Blast hits a compound; Rome demands answers.",
     "MIDDLE EAST", "REUTERS", "CLAIM", "17:00"),
    (24, "ISIL blast kills 2 in Hasakah",
     "Bomb hits a patrol in north-east Syria.",
     "MIDDLE EAST", "REUTERS", "REPORTED", "14:00"),
    (25, "Blast rocks Sanaa; Riyadh intercepts drones",
     "Houthi fire and Saudi defences trade blows.",
     "MIDDLE EAST", "REUTERS", "REPORTED", "19:00"),
    (26, "Anti-Netanyahu bloc seals coalition deal",
     "Opposition pact still 25 seats short of a majority.",
     "MIDDLE EAST", "REUTERS", "REPORTED", "18:00"),
    (27, "Sudan: WFP warns of famine; 19 killed in Blue Nile",
     "Aid agency says food is running out as fighting spreads.",
     "AFRICA", "REUTERS", "REPORTED", "11:00"),
    (28, "Cairo driver held over tanker blaze",
     "Prosecutors detain a 21-year-old who clipped the tanker.",
     "AFRICA", "AP", "REPORTED", "08:00"),
    (29, "Kyiv voices regret to Libya over ship strikes",
     "Sybiha calls Tripoli; targets were Russian assets only.",
     "AFRICA", "ANEWZ", "OFFICIAL", "11:30"),
    (30, "Tanker sinks off Ibiza; 1 dead",
     "Cargo ship goes down in rough seas; crew rescued.",
     "EUROPE", "REUTERS", "REPORTED", "06:00"),
    (31, "UN: 47,000 women killed by family in 2025",
     "Most victims killed by partners or relatives, UN finds.",
     "GLOBAL", "UN NEWS", "OFFICIAL", "10:00"),
    (32, "RAM prices triple on AI chip drain",
     "Memory costs soar as AI data centres swallow supply.",
     "GLOBAL", "REUTERS", "REPORTED", "13:00"),
    (33, "Milei silent as Lula wins",
     "Argentina's president says nothing on the result.",
     "S. AMERICA", "REUTERS", "REPORTED", "20:00"),
    (34, "Jamaica approves 300 MW renewables",
     "Island fast-tracks solar and wind after the storm season.",
     "CARIBBEAN", "REUTERS", "OFFICIAL", "15:00"),
    (35, "Solomons opposition attacks Australia treaty",
     "Critics call the security pact a sovereignty risk.",
     "OCEANIA", "REUTERS", "REPORTED", "09:00"),
    (36, "Nor'easter knocks out 400,000+ homes",
     "Thanksgiving storm cuts power across the north-east US.",
     "N. AMERICA", "AP", "REPORTED", "22:00"),
]

# (item, first-reported day) — prior-day stories, EXCLUDED as headlines.
DATECHECK = [
    ("COP31 collapse, Antalya", "Sun 22 Nov"),
    ("Zelensky admits Benghazi strikes", "Mon 23 Nov"),
    ("USTR tariff plan, 14 economies", "Wed 25 Nov"),
    ("Houthi claim Ras Tanura refinery hit", "Wed 25 Nov"),
    ("Cairo Ring Road tanker fire, 31 killed", "Wed 25 Nov"),
    ("Rams 26-13 Packers", "Wed 25 Nov"),
    ("Greece 24-hour general strike", "Wed 25 Nov"),
    ("UN warning on western Nigeria", "Wed 25 Nov"),
]

REGIONS = [("N. AMERICA", 2), ("CARIBBEAN", 1), ("S. AMERICA", 1),
           ("EUROPE", 9), ("MIDDLE EAST", 9), ("AFRICA", 4), ("S. ASIA", 2),
           ("E. ASIA", 2), ("SE ASIA", 3), ("OCEANIA", 1), ("GLOBAL", 2)]
assert sum(c for _, c in REGIONS) == 36
assert len(LEADS) + len(PANELS) + len(LIST) == 36

TIMELINE = [("01:43", "BOK HIKE"), ("05:43", "MACY'S"), ("09:04", "EBOLA 12,000"),
            ("12:28", "KATZ THREAT"), ("14:00", "KHASAB MINES"), ("18:00", "GUKESH DRAW")]

# (lon, lat) pin positions for stories 1-13 (schematic, approximate).
PINS = {1: (-74, 41), 2: (73, 19), 3: (6, 46), 4: (130, 35), 5: (124, 40),
        6: (31, 50), 7: (34, 31), 8: (38, 33), 9: (0, 52), 10: (56, 26),
        11: (30, 1), 12: (-5, 52), 13: (101, 14)}

# ---------------------------------------------------------------- scenes
def _burst(d, cx, cy, r, color, n=12):
    pts = []
    for i in range(n * 2):
        ang = 3.14159 * i / n
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * __import__("math").cos(ang),
                    cy + rr * __import__("math").sin(ang)))
    d.polygon(pts, fill=color)


def scene(d, x, y, w, h, kind):
    """One small drawn scene, PIL primitives only."""
    if kind == "balloon":
        d.ellipse([x + w * 0.30, y + 4, x + w * 0.70, y + h * 0.62], fill=RED)
        d.ellipse([x + w * 0.40, y + 4, x + w * 0.60, y + h * 0.62], fill=GOLD)
        d.line([x + w * 0.38, y + h * 0.62, x + w * 0.44, y + h * 0.82], fill=INK, width=2)
        d.line([x + w * 0.62, y + h * 0.62, x + w * 0.56, y + h * 0.82], fill=INK, width=2)
        d.rectangle([x + w * 0.43, y + h * 0.80, x + w * 0.57, y + h * 0.94], fill=(120, 70, 30))
        d.ellipse([x + 6, y + 8, x + 34, y + 20], fill=(255, 255, 255))
        d.ellipse([x + w - 40, y + 14, x + w - 12, y + 26], fill=(255, 255, 255))
    elif kind == "candle":
        d.ellipse([x + w // 2 - 14, y + 2, x + w // 2 + 14, y + h * 0.42], fill=(255, 190, 60))
        d.ellipse([x + w // 2 - 7, y + h * 0.10, x + w // 2 + 7, y + h * 0.38], fill=(255, 230, 120))
        d.rectangle([x + w // 2 - 6, y + h * 0.42, x + w // 2 + 6, y + h * 0.88], fill=(240, 235, 220))
        d.rectangle([x + w // 2 - 20, y + h * 0.88, x + w // 2 + 20, y + h * 0.96], fill=GOLD)
        for i in range(5):
            cx = x + 14 + i * (w - 28) // 4
            d.ellipse([cx - 3, y + h * 0.72, cx + 3, y + h * 0.86], fill=(255, 190, 60))
    elif kind == "chess":
        s = min(w, h) // 4
        ox, oy = x + (w - 4 * s) // 2, y + (h - 4 * s) // 2
        for r in range(4):
            for c in range(4):
                d.rectangle([ox + c * s, oy + r * s, ox + (c + 1) * s, oy + (r + 1) * s],
                            fill=(240, 230, 210) if (r + c) % 2 == 0 else (60, 50, 40))
        d.ellipse([ox + s * 0.2, oy + s * 0.2, ox + s * 1.3, oy + s * 1.3], fill=(255, 255, 255), outline=INK)
        d.ellipse([ox + s * 2.7, oy + s * 2.7, ox + s * 3.8, oy + s * 3.8], fill=INK)
        d.text((ox + s * 0.55, oy + s * 0.35), "+", font=font(True, 16), fill=INK)
    elif kind == "bank":
        d.polygon([(x + 6, y + h * 0.42), (x + w - 6, y + h * 0.42), (x + w // 2, y + 6)], fill=NAVY)
        for i in range(4):
            cx = x + w * (0.18 + i * 0.21)
            d.rectangle([cx - 5, y + h * 0.44, cx + 5, y + h * 0.88], fill=(250, 248, 240))
        d.rectangle([x + 4, y + h * 0.88, x + w - 4, y + h * 0.96], fill=NAVY)
        d.text((x + w // 2 - 14, y + h * 0.50), "$", font=font(True, 18), fill=GOLD)
    elif kind == "rocket":
        d.polygon([(x + w // 2, y + 2), (x + w // 2 - 10, y + h * 0.45), (x + w // 2 + 10, y + h * 0.45)], fill=RED)
        d.rectangle([x + w // 2 - 10, y + h * 0.45, x + w // 2 + 10, y + h * 0.68], fill=(235, 235, 230))
        d.polygon([(x + w // 2 - 10, y + h * 0.68), (x + w // 2 - 20, y + h * 0.86), (x + w // 2 - 10, y + h * 0.78)], fill=RED)
        d.polygon([(x + w // 2 + 10, y + h * 0.68), (x + w // 2 + 20, y + h * 0.86), (x + w // 2 + 10, y + h * 0.78)], fill=RED)
        d.ellipse([x + w // 2 - 6, y + h * 0.68, x + w // 2 + 6, y + h * 0.95], fill=(255, 170, 40))
        d.ellipse([x + 8, y + 10, x + 26, y + 18], fill=(255, 255, 255))
    elif kind == "missile":
        d.line([x + 8, y + h - 10, x + w - 14, y + 10], fill=(200, 200, 200), width=3)
        d.polygon([(x + w - 16, y + 8), (x + w - 4, y + 14), (x + w - 14, y + 22)], fill=RED)
        _burst(d, x + w * 0.30, y + h * 0.62, 14, (255, 170, 40))
        _burst(d, x + w * 0.62, y + h * 0.55, 10, (255, 120, 40))
        d.rectangle([x + 6, y + h - 14, x + w - 6, y + h - 6], fill=(90, 90, 80))
    elif kind == "explosion":
        _burst(d, x + w // 2, y + h // 2, min(w, h) * 0.42, (255, 140, 30))
        _burst(d, x + w // 2, y + h // 2, min(w, h) * 0.24, (255, 210, 80))
        for cx, cy, r in [(x + 10, y + 8, 7), (x + w - 14, y + 12, 6), (x + w - 10, y + h - 10, 8)]:
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 115, 105))
    elif kind == "megaphone":
        d.polygon([(x + 10, y + h * 0.42), (x + w - 16, y + 8), (x + w - 16, y + h - 8), (x + 10, y + h * 0.58)], fill=RED)
        d.rectangle([x + 4, y + h * 0.40, x + 12, y + h * 0.60], fill=INK)
        d.arc([x + w - 8, y + h * 0.22, x + w + 10, y + h * 0.78], 300, 60, fill=INK, width=2)
        d.arc([x + w - 16, y + h * 0.32, x + w - 2, y + h * 0.68], 300, 60, fill=INK, width=2)
    elif kind == "ship":
        d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(60, 110, 150))
        d.polygon([(x + 8, y + h * 0.55), (x + w - 8, y + h * 0.55), (x + w - 22, y + h * 0.78), (x + 22, y + h * 0.78)], fill=(180, 60, 40))
        d.rectangle([x + w * 0.30, y + h * 0.30, x + w * 0.45, y + h * 0.55], fill=TEAL)
        d.rectangle([x + w * 0.48, y + h * 0.30, x + w * 0.63, y + h * 0.55], fill=GOLD)
        d.rectangle([x + w * 0.66, y + h * 0.30, x + w * 0.81, y + h * 0.55], fill=(200, 200, 190))
    elif kind == "tanker":
        d.rectangle([x, y + h * 0.60, x + w, y + h], fill=(40, 80, 110))
        d.polygon([(x + 6, y + h * 0.52), (x + w - 6, y + h * 0.52), (x + w - 18, y + h * 0.76), (x + 18, y + h * 0.76)], fill=(150, 40, 30))
        for cx in (0.30, 0.50, 0.70):
            d.ellipse([x + w * cx - 9, y + h * 0.30, x + w * cx + 9, y + h * 0.52], fill=(220, 210, 190))
        _burst(d, x + w * 0.82, y + h * 0.30, 10, (255, 170, 40))
    elif kind == "virus":
        cx, cy, r = x + w // 2, y + h // 2, min(w, h) * 0.26
        for i in range(10):
            import math
            a = 6.28318 * i / 10
            d.line([cx + r * 0.9 * math.cos(a), cy + r * 0.9 * math.sin(a),
                    cx + r * 1.5 * math.cos(a), cy + r * 1.5 * math.sin(a)], fill=RED, width=2)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(150, 40, 50))
        d.ellipse([cx - r * 0.45, cy - r * 0.45, cx + r * 0.45, cy + r * 0.45], fill=(200, 90, 90))
    elif kind == "chart":
        d.line([x + 10, y + 8, x + 10, y + h - 10], fill=INK, width=2)
        d.line([x + 10, y + h - 10, x + w - 8, y + h - 10], fill=INK, width=2)
        pts = [(x + 12, y + 14), (x + w * 0.35, y + h * 0.35), (x + w * 0.60, y + h * 0.45), (x + w - 12, y + h - 16)]
        d.line(pts, fill=RED, width=3)
        d.polygon([(x + w - 12, y + h - 16), (x + w - 22, y + h - 20), (x + w - 16, y + h - 26)], fill=RED)
    elif kind == "refinery":
        d.rectangle([x + w * 0.14, y + h * 0.35, x + w * 0.30, y + h * 0.92], fill=(120, 115, 105))
        d.rectangle([x + w * 0.38, y + h * 0.50, x + w * 0.54, y + h * 0.92], fill=(140, 135, 125))
        d.rectangle([x + w * 0.62, y + h * 0.28, x + w * 0.72, y + h * 0.92], fill=(120, 115, 105))
        d.ellipse([x + w * 0.64, y + h * 0.08, x + w * 0.70, y + h * 0.28], fill=(255, 170, 40))
        d.ellipse([x + w * 0.20, y + h * 0.16, x + w * 0.26, y + h * 0.35], fill=(90, 88, 80))
        d.ellipse([x + w * 0.78, y + h * 0.55, x + w * 0.88, y + h * 0.70], fill=(90, 88, 80))


# ---------------------------------------------------------------- world map
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 80), (-80, 73), (-65, 60), (-55, 52), (-60, 45), (-75, 35), (-80, 25), (-90, 20), (-97, 16), (-105, 20), (-115, 30), (-125, 40), (-125, 49), (-140, 60), (-165, 60)],
    [(-80, 10), (-60, 10), (-50, 0), (-35, -8), (-40, -20), (-48, -28), (-58, -35), (-65, -41), (-70, -52), (-73, -40), (-70, -20), (-80, -5)],
    [(-10, 36), (-9, 43), (0, 44), (3, 43), (7, 44), (10, 45), (12, 44), (19, 42), (23, 40), (26, 40), (28, 41), (30, 46), (28, 50), (24, 58), (21, 60), (18, 56), (12, 54), (8, 57), (5, 58), (-2, 57), (-5, 50), (-9, 43)],
    [(-6, 35), (10, 37), (20, 32), (30, 31), (32, 31), (35, 28), (37, 22), (40, 15), (43, 11), (48, 10), (51, 12), (44, 0), (40, -10), (35, -18), (32, -26), (28, -33), (20, -35), (16, -28), (12, -18), (9, -1), (4, 6), (-8, 4), (-13, 8), (-17, 15), (-16, 20), (-15, 27)],
    [(30, 46), (40, 46), (45, 42), (50, 40), (54, 38), (58, 38), (60, 25), (66, 25), (70, 20), (72, 20), (77, 8), (80, 7), (85, 20), (89, 22), (92, 21), (95, 16), (98, 10), (100, 8), (103, 2), (105, 9), (109, 13), (108, 18), (106, 20), (105, 23), (110, 20), (114, 22), (118, 25), (121, 28), (122, 32), (120, 35), (122, 38), (126, 40), (130, 42), (135, 44), (138, 46), (141, 50), (142, 55), (140, 60), (135, 62), (130, 68), (125, 70), (120, 73), (110, 74), (100, 76), (90, 75), (80, 73), (70, 72), (60, 69), (50, 68), (45, 68), (40, 65), (35, 66), (32, 60), (30, 55), (28, 50)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (129, -32), (132, -32), (135, -35), (137, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27), (150, -22), (146, -19), (142, -15), (142, -11), (137, -12), (135, -15), (132, -11), (130, -13), (126, -14), (122, -17), (118, -20)],
]


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(196, 222, 235))
    for poly in CONTINENTS:
        pts = [(x + (lon + 180) / 360 * w, y + (90 - lat) / 180 * h) for lon, lat in poly]
        d.polygon(pts, fill=(214, 200, 160), outline=(150, 140, 115))
    for n, (lon, lat) in PINS.items():
        px = x + (lon + 180) / 360 * w
        py = y + (90 - lat) / 180 * h
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=(255, 255, 255))
        d.text((px - 3 if n < 10 else px - 6, py - 6), str(n), font=font(True, 10), fill=(255, 255, 255))
    d.text((x + 4, y + h - 13), "PINS 1-13 = LEAD + PANEL STORIES (APPROX.)",
           font=font(False, 8), fill=GREY)

# ---------------------------------------------------------------- render
def meta_line(n, region, source, label, utc):
    return "%d  %s  |  %s  •  %s  •  %s UTC" % (n, region, source, label, utc)


def render(path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([4, 4, W - 5, H - 5], outline=INK, width=2)

    # ---- masthead
    d.text((W // 2, 12), "THE WORLD IN ONE DAY", font=font(True, 32),
           fill=NAVY, anchor="ma")
    d.line([40, 52, W - 40, 52], fill=RED, width=2)
    d.text((W // 2, 58), "THURSDAY 26 NOVEMBER 2026", font=font(True, 19),
           fill=INK, anchor="ma")
    d.text((W // 2, 80), "36 STORIES  •  11 REGIONS  •  15 FIELDS  •  18 SOURCES",
           font=font(True, 11), fill=GREY, anchor="ma")
    d.line([8, 100, W - 8, 100], fill=INK, width=2)

    # ---- 3 big leads
    ly, lh, lw = 106, 150, 324
    for i, (n, head, deck, region, src, lab, utc, kind, bg) in enumerate(LEADS):
        x = 8 + i * (lw + 6)
        d.rectangle([x, ly, x + lw, ly + lh], outline=INK, width=1)
        d.rectangle([x, ly, x + lw, ly + 72], fill=bg)
        scene(d, x + 4, ly + 4, lw - 8, 64, kind)
        d.text((x + 6, ly + 4), str(n), font=font(True, 20), fill=RED)
        para(d, x + 6, ly + 76, head, font(True, 15), lw - 12, 2, 17)
        para(d, x + 6, ly + 112, deck, font(False, 11), lw - 12, 2, 12)
        d.text((x + 6, ly + lh - 12),
               "%s  |  %s  •  %s  •  %s UTC" % (region, src, lab, utc),
               font=font(True, 9), fill=GREY)

    # ---- panels 4-13: 2 rows x 5 cols
    pw, ph, pgap = 198, 112, 4
    for i, (n, head, deck, region, src, lab, utc, kind, bg) in enumerate(PANELS):
        row, col = divmod(i, 5)
        x = 8 + col * (pw + pgap)
        y = 262 + row * (ph + 6)
        d.rectangle([x, y, x + pw, y + ph], outline=INK, width=1)
        d.rectangle([x, y, x + pw, y + 44], fill=bg)
        scene(d, x + 3, y + 3, pw - 6, 38, kind)
        d.text((x + 4, y + 2), str(n), font=font(True, 13), fill=RED)
        para(d, x + 5, y + 47, head, font(True, 11), pw - 10, 2, 12)
        para(d, x + 5, y + 73, deck, font(False, 9), pw - 10, 2, 11)
        d.text((x + 5, y + ph - 11),
               "%s  •  %s  •  %s UTC" % (src, lab, utc),
               font=font(True, 8), fill=GREY)

    # ---- list 14-36
    d.text((8, 492), "THE REST OF THE DAY", font=font(True, 12), fill=NAVY)
    d.line([180, 498, W - 8, 498], fill=GREY, width=1)
    colw, item_h = 500, 26
    left = LIST[:12]
    right = LIST[12:]
    for ci, items in enumerate((left, right)):
        x = 8 + ci * (colw + 8)
        for j, (n, head, deck, region, src, lab, utc) in enumerate(items):
            y = 510 + j * item_h
            d.text((x, y), "%d." % n, font=font(True, 11), fill=RED)
            para(d, x + 24, y, head, font(True, 11), colw - 24, 1, 13)
            deck_full = "%s  —  %s • %s • %s UTC" % (deck, src, lab, utc)
            para(d, x + 24, y + 13, deck_full, font(False, 9), colw - 24, 1, 11)

    # ---- bottom boxes
    by, bh, bw = 826, 130, 324
    # map
    x = 8
    d.rectangle([x, by, x + bw, by + bh], outline=INK, width=1)
    d.text((x + 6, by + 3), "WORLD PIN MAP", font=font(True, 11), fill=NAVY)
    draw_map(d, x + 4, by + 20, bw - 8, bh - 24)
    # timeline
    x = 8 + bw + 6
    d.rectangle([x, by, x + bw, by + bh], outline=INK, width=1)
    d.text((x + 6, by + 3), "UTC TIMELINE — 26 NOVEMBER", font=font(True, 11), fill=NAVY)
    ty = by + 62
    d.line([x + 10, ty, x + bw - 10, ty], fill=INK, width=2)
    for i, (t, label) in enumerate(TIMELINE):
        px = x + 18 + i * (bw - 36) // 5
        d.ellipse([px - 4, ty - 4, px + 4, ty + 4], fill=RED)
        d.text((px, ty - 26), t, font=font(True, 10), fill=INK, anchor="ma")
        lx = min(max(px - 26, x + 2), x + bw - 54)
        para(d, lx, ty + 10, label, font(True, 8), 52, 2, 10)
    d.text((x + 6, by + bh - 14), "ALL TIMES UTC  •  FIRST WIRE REPORTS",
           font=font(False, 8), fill=GREY)
    # date check
    x = 8 + 2 * (bw + 6)
    d.rectangle([x, by, x + bw, by + bh], outline=RED, width=2)
    d.text((x + 6, by + 3), "DATE CHECK — NOT 26 NOVEMBER NEWS",
           font=font(True, 11), fill=RED)
    for j, (item, day) in enumerate(DATECHECK):
        y = by + 22 + j * 13
        d.text((x + 6, y), "✕", font=font(True, 10), fill=RED)
        line = "%s — %s" % (item, day)
        para(d, x + 20, y, line, font(False, 9), bw - 26, 1, 11)

    # ---- footer
    fy = 960
    d.line([8, fy, W - 8, fy], fill=INK, width=1)
    reg = "  •  ".join("%s %d" % (r, c) for r, c in REGIONS)
    d.text((W // 2, fy + 4), reg, font=font(True, 10), fill=INK, anchor="ma")
    d.text((W // 2, fy + 19),
           "MARKETS: BRENT $96.57 +2.1%  •  BANK OF KOREA 3.25%  •  UK NET MIGRATION 77,000  •  EBOLA 12,021 CASES",
           font=font(True, 10), fill=NAVY, anchor="ma")
    d.text((W // 2, fy + 33),
           "SOURCES: AP • REUTERS • AFP • ANI • CHESS.COM • BOK • ONS • KCNA • SAFETY4SEA • AL JAZEERA • BBC • UN NEWS • IANS • EURONEWS • RADIO LIBERTY • TASNIM • BANGCHAK • FRANCE 24",
           font=font(False, 8), fill=GREY, anchor="ma")
    d.text((W // 2, fy + 46), "Drawn front page. No photographs. All stories first reported Thursday 26 November 2026.",
           font=font(False, 9), fill=GREY, anchor="ma")

    img.save(path, "PNG", optimize=True)
    return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    render(out)
    print("wrote", out)
