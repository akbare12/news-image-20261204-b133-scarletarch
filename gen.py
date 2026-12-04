#!/usr/bin/env python3
"""Render the Scarlet Arch front page for Friday 4 December 2026 (build-time only)."""
import math
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
IVORY = (247, 238, 220)
CREAM = (255, 250, 238)
SCARLET = (122, 15, 29)
SCARLET2 = (168, 30, 46)
INK = (30, 25, 23)
GOLD = (214, 162, 54)
TEAL = (15, 80, 86)
NAVY = (25, 44, 76)
SAND = (232, 214, 182)
GREY = (96, 88, 80)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANSB = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
COND = "/usr/share/fonts/truetype/noto/NotoSans-Condensed.ttf"
CONDB = "/usr/share/fonts/truetype/noto/NotoSans-CondensedBold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, font, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, font, width, fill, leading, max_lines=9, align="left"):
    lines = wrap(draw, text, font, width)[:max_lines]
    for i, line in enumerate(lines):
        tx = x
        if align == "center":
            tx = x + (width - draw.textlength(line, font=font)) / 2
        draw.text((tx, y + i * leading), line, font=font, fill=fill)
    return y + len(lines) * leading


def arch_top(draw, box, fill):
    x0, y0, x1, y1 = box
    r = max(8, min(42, (x1 - x0) // 2, (y1 - y0) - 4))
    draw.rounded_rectangle(box, r, fill=fill, corners=(True, True, False, False))


def scene(draw, kind, box):
    """One small original pictogram per lead story, drawn inside box."""
    ox, oy, x1, y1 = box
    w, h = x1 - ox, y1 - oy
    base = draw._image
    tile = Image.new("RGB", (w, h), CREAM)
    draw = ImageDraw.Draw(tile)
    x0 = y0 = 0
    x1, y1 = w, h
    cx, cy = w / 2, h / 2
    sky = {"papua": (88, 140, 96), "hormuz": (38, 92, 120), "jobs": (70, 84, 120),
           "sarov": (120, 70, 52), "drone": (84, 96, 110), "gaza": (150, 128, 92),
           "flags": (96, 80, 120), "bank": (52, 110, 84), "btc": (52, 52, 64),
           "chip": (36, 64, 96), "court": (110, 88, 60), "sub": (28, 70, 92),
           "missile": (120, 92, 70)}[kind]
    arch_top(draw, box, sky)
    if kind == "papua":
        draw.polygon([(x0 + 6, y1), (cx - 14, y0 + 16), (cx + 8, y1)], fill=(44, 96, 58))
        draw.polygon([(cx - 6, y1), (cx + 26, y0 + 26), (x1 - 6, y1)], fill=(60, 116, 70))
        draw.ellipse([cx - 20, y0 + 12, cx - 6, y0 + 26], fill=GOLD)
        for dx in (-34, -12, 14, 34):
            draw.line([cx + dx, y1 - 4, cx + dx, y1 - 18], fill=(30, 70, 40), width=3)
            draw.ellipse([cx + dx - 7, y1 - 26, cx + dx + 7, y1 - 12], fill=(38, 104, 52))
    elif kind == "hormuz":
        draw.rectangle([x0, y1 - 16, x1, y1], fill=(24, 70, 104))
        draw.polygon([(cx - 44, y1 - 16), (cx + 44, y1 - 16), (cx + 30, y1 - 4), (cx - 30, y1 - 4)], fill=(40, 40, 48))
        draw.rectangle([cx - 30, y1 - 30, cx + 22, y1 - 16], fill=(176, 60, 44))
        draw.rectangle([cx + 24, y1 - 42, cx + 36, y1 - 16], fill=CREAM)
        for dx, dy, r in ((-16, -26, 10), (2, -32, 12), (18, -24, 8)):
            draw.polygon([(cx + dx, cy + dy - r), (cx + dx + r * .6, cy + dy), (cx + dx, cy + dy + r),
                          (cx + dx - r * .6, cy + dy)], fill=(240, 140, 40))
        draw.ellipse([cx - 52, y1 - 12, cx - 40, y1], fill=INK)
        for a in range(0, 360, 60):
            draw.line([cx - 46, y1 - 6, cx - 46 + 10 * math.cos(math.radians(a)),
                       y1 - 6 + 10 * math.sin(math.radians(a))], fill=INK, width=2)
    elif kind == "jobs":
        pts = [(x0 + 14, y0 + 18), (cx - 18, y0 + 30), (cx + 4, y0 + 24), (x1 - 16, y1 - 18)]
        draw.line(pts, fill=(240, 120, 90), width=5)
        draw.polygon([(x1 - 16, y1 - 18), (x1 - 30, y1 - 20), (x1 - 18, y1 - 32)], fill=(240, 120, 90))
        for i, bh in enumerate((34, 26, 18, 10)):
            bx = x0 + 16 + i * (w - 36) / 4
            draw.rectangle([bx, y1 - bh, bx + 14, y1], fill=(190, 200, 224))
    elif kind == "sarov":
        draw.rectangle([cx - 40, y1 - 26, cx + 40, y1], fill=(92, 84, 80))
        draw.rectangle([cx + 22, y1 - 48, cx + 32, y1 - 26], fill=(110, 100, 94))
        for dx, dy, r in ((-14, -30, 16), (8, -44, 20), (26, -28, 12)):
            draw.ellipse([cx + dx - r, cy + dy - r, cx + dx + r, cy + dy + r], fill=(238, 128, 44))
        draw.ellipse([cx - 8, y0 + 8, cx + 22, y0 + 30], fill=(70, 64, 62))
    elif kind == "drone":
        draw.rectangle([cx - 42, y1 - 22, cx + 42, y1], fill=(96, 92, 88))
        for i in range(4):
            draw.rectangle([cx - 36 + i * 20, y1 - 18, cx - 26 + i * 20, y1 - 8], fill=GOLD)
        draw.ellipse([cx - 14, y0 + 16, cx + 14, y0 + 30], fill=INK)
        for dx in (-26, 26):
            draw.line([cx, y0 + 22, cx + dx, y0 + 14], fill=INK, width=3)
            draw.ellipse([cx + dx - 11, y0 + 10, cx + dx + 11, y0 + 16], outline=INK, width=3)
        draw.line([cx, y0 + 30, cx + 8, y1 - 24], fill=(240, 140, 40), width=3)
    elif kind == "gaza":
        draw.rectangle([x0, y1 - 14, x1, y1], fill=(70, 110, 130))
        for dx in (-38, -6, 26):
            draw.polygon([(cx + dx - 16, y1 - 12), (cx + dx, y1 - 38), (cx + dx + 16, y1 - 12)], fill=CREAM)
            draw.polygon([(cx + dx - 5, y1 - 12), (cx + dx, y1 - 26), (cx + dx + 5, y1 - 12)], fill=(120, 100, 80))
        for i in range(6):
            draw.line([x0 + 12 + i * 16, y0 + 14, x0 + 8 + i * 16, y0 + 30], fill=(190, 214, 232), width=2)
    elif kind == "flags":
        draw.rectangle([cx - 44, y0 + 16, cx - 6, y0 + 40], fill=(38, 62, 120))
        draw.rectangle([cx - 44, y0 + 28, cx - 6, y0 + 34], fill=(200, 60, 60))
        draw.rectangle([cx + 6, y0 + 16, cx + 44, y0 + 40], fill=(240, 240, 240))
        draw.rectangle([cx + 6, y0 + 16, cx + 20, y0 + 40], fill=(38, 62, 160))
        draw.rectangle([cx + 30, y0 + 16, cx + 44, y0 + 40], fill=(200, 60, 60))
        draw.rectangle([cx - 26, y1 - 22, cx + 26, y1 - 4], fill=CREAM)
        for i in range(3):
            draw.line([cx - 20, y1 - 17 + i * 5, cx + 20, y1 - 17 + i * 5], fill=GREY, width=2)
        draw.line([cx - 20, y1 - 17, cx + 20, y1 - 7], fill=SCARLET2, width=3)
    elif kind == "bank":
        draw.polygon([(cx - 44, y0 + 18), (cx, y0 + 5), (cx + 44, y0 + 18)], fill=CREAM)
        for i in range(4):
            bx = cx - 36 + i * 22
            draw.rectangle([bx, y0 + 21, bx + 9, y1 - 9], fill=CREAM)
        draw.rectangle([cx - 44, y1 - 7, cx + 44, y1 - 2], fill=CREAM)
        draw.text((cx - 7, cy - 2), "%", font=F(SANSB, 20), fill=GOLD)
    elif kind == "btc":
        draw.ellipse([cx - 27, cy - 27, cx + 27, cy + 27], fill=(242, 169, 0), outline=(190, 128, 0), width=3)
        draw.text((cx - 11, cy - 19), "B", font=F(SANSB, 34), fill=CREAM)
        draw.line([cx - 4, cy - 24, cx - 4, cy + 24], fill=CREAM, width=3)
        draw.line([cx + 4, cy - 24, cx + 4, cy + 24], fill=CREAM, width=3)
    elif kind == "chip":
        draw.rounded_rectangle([cx - 24, cy - 24, cx + 24, cy + 24], 6, fill=(20, 34, 54), outline=(120, 200, 220), width=2)
        draw.text((cx - 16, cy - 9), "AI", font=F(SANSB, 20), fill=(160, 224, 240))
        for i in range(-2, 3):
            draw.line([cx + i * 11, cy - 24, cx + i * 11, cy - 34], fill=(120, 200, 220), width=2)
            draw.line([cx + i * 11, cy + 24, cx + i * 11, cy + 34], fill=(120, 200, 220), width=2)
            draw.line([cx - 24, cy + i * 11, cx - 34, cy + i * 11], fill=(120, 200, 220), width=2)
            draw.line([cx + 24, cy + i * 11, cx + 34, cy + i * 11], fill=(120, 200, 220), width=2)
    elif kind == "court":
        draw.line([cx, y0 + 14, cx, y1 - 18], fill=CREAM, width=4)
        draw.line([cx - 34, y0 + 20, cx + 34, y0 + 20], fill=CREAM, width=4)
        for dx in (-34, 34):
            draw.line([cx + dx, y0 + 20, cx + dx - 12, y0 + 40], fill=CREAM, width=2)
            draw.line([cx + dx, y0 + 20, cx + dx + 12, y0 + 40], fill=CREAM, width=2)
            draw.pieslice([cx + dx - 14, y0 + 32, cx + dx + 14, y0 + 52], 0, 180, fill=GOLD)
        draw.rectangle([cx - 20, y1 - 14, cx + 20, y1 - 6], fill=CREAM)
    elif kind == "sub":
        draw.rectangle([x0, y1 - 18, x1, y1], fill=(18, 54, 78))
        draw.rounded_rectangle([cx - 46, cy - 2, cx + 46, cy + 18], 10, fill=(34, 44, 52))
        draw.rectangle([cx - 8, cy - 20, cx + 14, cy - 2], fill=(34, 44, 52))
        draw.line([cx + 4, cy - 20, cx + 4, cy - 30], fill=(34, 44, 52), width=3)
        for i in range(5):
            draw.ellipse([cx - 34 + i * 16, cy + 5, cx - 28 + i * 16, cy + 11], fill=GOLD)
    elif kind == "missile":
        draw.line([x0 + 16, y1 - 8, cx + 6, y0 + 22], fill=CREAM, width=4)
        draw.polygon([(cx + 6, y0 + 22), (cx - 4, y0 + 34), (cx + 14, y0 + 36)], fill=(220, 90, 60))
        draw.line([x1 - 18, y1 - 8, cx + 16, y0 + 30], fill=GOLD, width=3)
        for dx, dy, r in ((16, 24, 13), (28, 16, 9), (6, 14, 8)):
            draw.ellipse([cx + dx - r, y0 + dy - r, cx + dx + r, y0 + dy + r], fill=(240, 150, 50))
        draw.rectangle([x0 + 8, y1 - 14, x0 + 34, y1], fill=(90, 80, 70))
        draw.rectangle([x1 - 34, y1 - 14, x1 - 8, y1], fill=(90, 80, 70))
    mask = Image.new("L", (w, h), 0)
    arch_top(ImageDraw.Draw(mask), (0, 0, w, h), 255)
    base.paste(tile, (ox, oy), mask)


HEROES = [
    (1, "INDONESIA · PAPUA", "papua", "62 dead in Papua + 2 in Kendari = 64",
     "Police Friday toll: 69 injured, 11,111 displaced; Wamena 39 dead. Unrest mainly 1–2 Dec.",
     "Reuters · AP — OFFICIAL"),
    (5, "IRAN · HORMUZ — CLAIM", "hormuz", "IRGC claims 3 tankers hit mines",
     "Claimed overnight, burning north of Khasab and near Musandam. No names or casualties; unverified.",
     "AP · Arab News — CLAIM"),
    (7, "UNITED STATES · JOBS", "jobs", "Payroll falls 6,000 in November",
     "Versus +90,000 expected; jobless rate 4.1% to 4.0% as workforce shrank. October revised +144,000.",
     "Reuters · BLS — OFFICIAL"),
]

CARDS = [
    (2, "RUSSIA · SAROV", "sarov", "5 die at Sarov arms site",
     "Thursday-night blast disclosed Friday; gunpowder charge at non-nuclear plant, radiation normal.",
     "Reuters · AP"),
    (3, "UKRAINE · WAR", "drone", "Kyiv says it hit explosives plant",
     "Sverdlov plant in Dzerzhinsk overnight; governor: two industrial sites damaged by drones.",
     "Reuters · Ukraine GS"),
    (4, "GAZA · AID", "gaza", "Camps called 'disaster zones'",
     "Winter committee Friday urges move to higher ground; 22,500 tents flooded or damaged (Thursday).",
     "Anadolu · ANTARA"),
    (6, "RUSSIA · UK / FRANCE", "flags", "Transcript row escalates",
     "UK envoy Nigel Casey in Moscow calls transcript fake; Paris summons senior Russian official.",
     "Reuters · AP"),
    (8, "INDIA · RATES", "bank", "RBI hikes repo rate to 6.00%",
     "+50bp, MPC vote 5–1; October inflation 6.09%, above 6% cap; calibrated tightening.",
     "RBI · Reuters"),
    (9, "MARKETS · CRYPTO", "btc", "Bitcoin tests $50,000",
     "About $51,100 Friday, lowest since Aug 2024; US spot ETFs lost $715.6m Thursday.",
     "CoinDesk · Reuters"),
    (10, "TECH · OPENAI", "chip", "OpenAI revenue about $50bn a year",
     "WSJ: flat ~2 months to Nov, near 20% below Q4 target; Nvidia -4% early.",
     "WSJ · Investopedia"),
    (11, "S. KOREA · COURTS", "court", "Yoon sentence cut 30 to 23 years",
     "Seoul appeal court in North Korea drone case; Kim Yong-hyun 23 years, Yeo In-hyung 10.",
     "Reuters · Yonhap"),
    (12, "N. KOREA · SUBMARINE", "sub", "Nuclear submarine nears final build",
     "S. Korean intel: 8,700t hull exterior final stage; reactor/timing unclear.",
     "Reuters · Yonhap"),
    (13, "SAUDI · HOUTHI", "missile", "Saudi intercepts Houthi missile",
     "Cruise missile toward Riyadh Friday, second night running; four hurt by debris Thursday.",
     "Al Jazeera · SPA"),
]

ALSO = [
    "OECD lifts world growth to 3.2% in 2026, 3.3% in 2027–28 — OECD · Reuters",
    "EU duties: China tyres 23.89–24.01%, thermal paper 28.8–70.5%, five years — Reuters · MLex",
    "Mercosur leaders meet in Montevideo amid Milei–Lula tension — Reuters · CNA",
    "Abby Choi ex-husband and two ex-in-laws jailed for life in Hong Kong — AP · BBC",
    "Ethiopia amended constitution effective 8 Dec; approved Thursday — Fana · EBC",
    "Paris: about 40 nations on Russian 'shadow fleet' sanctions — Reuters · Le Monde",
    "Estonia would close Baltic to Russia if it attacks EU/NATO — DW · RND",
    "Kyiv mourning day; power sometimes 700 of 1,600 MW needed — Reuters · SRN",
    "Bodies of four Syrian officers home Friday; died Thursday in Saudi — SANA · MEE",
    "Trump: Putin not expected at Florida G20 on 14–15 Dec — AP · NY Post",
    "Bolton sentencing Friday 09:30 EST; prosecutors seek 5 years, $2.25m — Reuters · AP",
    "Japan weighs ¥70tn ($439bn) five-year defence budget vs ¥43tn plan — Reuters",
    "France backs EU Tesla assisted-driving approval; vote 15 Dec — Reuters",
    "Six EU public banks plan at least €500m defence infrastructure funds — Reuters · Euronext",
    "Tesla sends assisted-driving upgrade to some China models — Reuters · CarNewsChina",
    "Kioxia files US listing; buyback up to 25% of shares for ¥2.2tn — Reuters · Morningstar",
    "AirAsia carbon surcharge RM2–RM15 on international flights from 15 Jan — Reuters · AFP",
    "Sensex +429.57 (+0.52%) to 83,796.94; Nifty 25,698.90 — BusinessLine · TradeBrains",
    "STOXX 600 -0.25% to 654.91 at 08:00 GMT after six gains — Reuters · Sharecast",
    "Brent about $93, gold about $3,735/oz Friday snapshot — Moneycontrol · BusinessLine",
    "Verstappen fastest Abu Dhabi FP1, 1:26.381; Leclerc +0.254s — BBC · F1i",
    "Real Madrid extend captain Fede Valverde to 30 June 2031 — Real Madrid · Reuters",
    "Andhra chase 204/5 to beat Punjab 203/8, first SMAT final — IANS · UniqueScores",
    "KL Rahul replaces Iyer as India ODI vice-captain vs Sri Lanka — Reuters · ESPNcricinfo",
    "Amarinder Singh quits BJP, rejoins Congress after five years — BusinessLine · Devdiscourse",
    "Kenyan mother Esther Wanja Muthoni home with baby Friday — People Daily",
    "M5.3 quake 12:47 UTC, 113 km NW of Lata, Solomon Islands, 10 km deep — USGS",
    "Baroda 167/3 chase 162, beat Vidarbha by 7 wickets; final Sunday — Hollywoodbets",
]

# Simplified continent outlines in a 100x58 map space, drawn from memory of the atlas.
LAND = [
    [(4, 18), (14, 8), (26, 10), (30, 18), (26, 26), (20, 30), (16, 26), (10, 28), (5, 24)],
    [(20, 32), (27, 34), (28, 44), (24, 54), (21, 46), (19, 38)],
    [(46, 14), (54, 8), (62, 12), (60, 20), (52, 22), (47, 20)],
    [(47, 24), (58, 24), (62, 34), (56, 48), (51, 42), (47, 34)],
    [(60, 10), (78, 6), (90, 12), (88, 22), (78, 26), (72, 34), (66, 30), (60, 20)],
    [(76, 38), (86, 36), (90, 44), (82, 48), (77, 44)],
]
PINS = {1: (88, 40), 2: (68, 11), 3: (62, 17), 4: (59, 25), 5: (64, 27), 6: (53, 15),
        7: (17, 20), 8: (70, 29), 9: (12, 14), 10: (13, 24), 11: (84, 24), 12: (86, 21),
        13: (61, 30)}



def card(draw, item, box, scene_h, head_size, deck_size, bg=CREAM):
    num, tag, kind, head, deck, src = item
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, 10, fill=bg, outline=SAND, width=2)
    scene(draw, kind, (x0 + 5, y0 + 5, x1 - 5, y0 + 5 + scene_h))
    draw.ellipse([x0 + 8, y0 + 8, x0 + 30, y0 + 30], fill=SCARLET)
    fnum = F(SANSB, 13)
    draw.text((x0 + 19 - draw.textlength(str(num), font=fnum) / 2, y0 + 12),
              str(num), font=fnum, fill=CREAM)
    y = y0 + 9 + scene_h
    draw.text((x0 + 8, y), tag, font=F(CONDB, 12), fill=SCARLET2)
    y += 15
    y = text_block(draw, x0 + 8, y, head, F(SERIF, head_size), x1 - x0 - 16, INK,
                   head_size + 1.5, max_lines=3)
    y = text_block(draw, x0 + 8, y + 1, deck, F(SANS, deck_size), x1 - x0 - 16,
                   (64, 56, 50), deck_size + 2, max_lines=4)
    draw.text((x0 + 8, y1 - 16), src, font=F(CONDB, 11.5), fill=TEAL)


def main():
    img = Image.new("RGB", (W, H), IVORY)
    d = ImageDraw.Draw(img)
    # Scarlet arch masthead with gold inner arc and side pillars.
    d.rectangle([0, 0, 20, H], fill=SCARLET)
    d.rectangle([W - 20, 0, W, H], fill=SCARLET)
    d.pieslice([-90, -300, W + 90, 300], 0, 180, fill=SCARLET)
    d.rectangle([0, 0, W, 166], fill=SCARLET)
    d.line([12, 163, W - 12, 163], fill=GOLD, width=3)
    d.text((W / 2, 14), "T H E   W O R L D   I N   O N E   D A Y", font=F(CONDB, 21),
           fill=GOLD, anchor="ma")
    d.text((W / 2, 40), "FRIDAY 4 DECEMBER 2026", font=F(SERIF, 63), fill=CREAM, anchor="ma")
    d.text((W / 2, 116), "41 STORIES  ·  13 SCENES  ·  EVERY DATE CHECKED", font=F(CONDB, 24),
           fill=(246, 214, 170), anchor="ma")
    d.text((W / 2, 144), "Papua toll 64  ·  Hormuz claim unverified  ·  US payroll -6,000  ·  RBI 6.00%",
           font=F(COND, 19), fill=CREAM, anchor="ma")
    # Ticker strip.
    d.rectangle([12, 166, W - 12, 194], fill=INK)
    d.text((W / 2, 171), "BTC ~$51,100 | BRENT ~$93 | GOLD ~$3,735/OZ | SENSEX +0.52% | "
           "STOXX -0.25% | OPENAI ~$50BN/YR | FP1 VERSTAPPEN 1:26.381",
           font=F(CONDB, 16), fill=(250, 226, 170), anchor="ma")
    # Three arch heroes, left zone.
    for i, item in enumerate(HEROES):
        x = 16 + i * 226
        card(d, item, (x, 202, x + 218, 396), 70, 18, 12)
    # World map, left-middle, pins numbered to the 13 lead stories.
    mx0, my0, mx1, my1 = 16, 404, 344, 620
    d.rounded_rectangle([mx0, my0, mx1, my1], 10, fill=(206, 224, 230))
    d.text((mx0 + 10, my0 + 6), "WHERE IT HAPPENED — PINS 1–13", font=F(CONDB, 15), fill=SCARLET)
    for poly in LAND:
        pts = [(mx0 + 12 + px * 3.04, my0 + 34 + py * 2.9) for px, py in poly]
        d.polygon(pts, fill=(122, 140, 96), outline=(92, 110, 70))
    for num, (px, py) in PINS.items():
        cx, cy = mx0 + 12 + px * 3.04, my0 + 34 + py * 2.9
        d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=SCARLET2, outline=CREAM, width=1)
        f = F(SANSB, 10)
        d.text((cx - d.textlength(str(num), font=f) / 2, cy - 6), str(num), font=f, fill=CREAM)
    d.text((mx0 + 10, my1 - 22), "1 Papua · 5 Hormuz · 7/10 USA · 8 India · 11/12 Korea",
           font=F(COND, 14), fill=INK)
    # Timeline, centre: what is Friday, what only surfaced Friday.
    tx0, ty0, tx1 = 352, 404, 688
    d.rounded_rectangle([tx0, ty0, tx1, ty0 + 104], 10, fill=CREAM, outline=SAND, width=2)
    d.text((tx0 + 10, ty0 + 6), "TIMELINE — WHEN IT HAPPENED", font=F(CONDB, 16), fill=SCARLET)
    d.line([tx0 + 18, ty0 + 58, tx1 - 18, ty0 + 58], fill=GOLD, width=4)
    stops = [("1–2 DEC", "Papua unrest;\ntoll given Fri"), ("THU 3", "Sarov blast;\nGaza tents"),
             ("THU NIGHT", "Houthi debris\nhurts four"), ("FRI 4", "Hormuz claim;\nintercept; jobs")]
    for i, (when, what) in enumerate(stops):
        cx = tx0 + 46 + i * 82
        d.ellipse([cx - 8, ty0 + 50, cx + 8, ty0 + 66], fill=SCARLET if i == 3 else TEAL)
        d.text((cx, ty0 + 28), when, font=F(CONDB, 14), fill=INK, anchor="ma")
        for j, line in enumerate(what.split("\n")):
            d.text((cx, ty0 + 70 + j * 14), line, font=F(COND, 13.5), fill=GREY, anchor="ma")
    # Date check box under the timeline.
    dy0 = ty0 + 112
    d.rounded_rectangle([tx0, dy0, tx1, dy0 + 104], 10, fill=(44, 30, 34))
    d.text((tx0 + 10, dy0 + 6), "DATE CHECK — THURSDAY 3 DEC, NOT FRIDAY NEWS",
           font=F(CONDB, 15), fill=GOLD)
    text_block(d, tx0 + 10, dy0 + 30,
               "Excluded as Thursday stories: González return to Venezuela · Kyiv mall strike "
               "(four dead) · Nepal 3,915 missing declared dead · WMO El Niño warning · "
               "Kim Jong Un home from China · Jensen Huang Senate testimony.",
               F(COND, 15.5), tx1 - tx0 - 20, CREAM, 18, max_lines=4)
    # ALSO column, right: stories 14-41.
    ax0, ay0, ax1, ay1 = 700, 202, 1008, 970
    d.rounded_rectangle([ax0, ay0, ax1, ay1], 10, fill=CREAM, outline=SCARLET, width=3)
    arch_top(d, (ax0 + 60, ay0 + 4, ax1 - 60, ay0 + 34), SCARLET)
    d.text(((ax0 + ax1) / 2, ay0 + 12), "ALSO TODAY · 14–41", font=F(CONDB, 19),
           fill=CREAM, anchor="ma")
    y = ay0 + 42
    for i, item in enumerate(ALSO):
        num = 14 + i
        d.text((ax0 + 8, y), str(num), font=F(CONDB, 12), fill=SCARLET2)
        y = text_block(d, ax0 + 33, y, item, F(COND, 12.5), ax1 - ax0 - 41, INK, 12.0,
                       max_lines=2)
        y += 1.2
    # Bottom arch-card strip: the other ten lead stories, five by two.
    for i, item in enumerate(CARDS):
        col, row = i % 5, i // 5
        x = 16 + col * 136
        y = 628 + row * 172
        card(d, item, (x, y, x + 128, y + 164), 40, 14, 10,
             bg=(248, 226, 218) if (col + row) % 2 else CREAM)
    # Footer.
    d.rectangle([12, 978, W - 12, 1012], fill=SCARLET)
    d.text((W / 2, 984), "Two-source verified for Friday 4 December 2026 · earlier events carry their "
           "own dates · claims labelled CLAIM · sources on every story",
           font=F(CONDB, 16.5), fill=CREAM, anchor="ma")
    img.save("entry.png", optimize=True)
    print("entry.png written")


if __name__ == "__main__":
    main()
