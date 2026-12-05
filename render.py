#!/usr/bin/env python3
"""Render THE WORLD TODAY — one-page newspaper front page, 1024x1024.

Deterministic: Pillow only, no network, no clock, no randomness.
All facts are fixed strings in this file. Run: python3 render.py
Writes entry.png next to this script.
"""

import os
from PIL import Image, ImageDraw, ImageFont

W = 1024
H = 1024
M = 24
CW = 976
RX = 1000

CREAM = (247, 242, 231)
PAPER = (252, 249, 240)
INK = (22, 30, 46)
NAVY = (18, 38, 74)
NAVY_DARK = (12, 26, 54)
RED = (178, 34, 34)
RED_DARK = (140, 22, 22)
GOLD = (201, 162, 39)
GOLD_DARK = (176, 132, 22)
GREEN = (34, 110, 60)
SKY = (214, 226, 235)
LAND = (206, 198, 178)
GREY = (110, 112, 116)
LIGHT_GREY = (225, 222, 212)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = FONT_DIR + "/DejaVuSerif-Bold.ttf"
SERIF = FONT_DIR + "/DejaVuSerif.ttf"
SANS_B = FONT_DIR + "/DejaVuSans-Bold.ttf"
SANS = FONT_DIR + "/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def text_w(draw, s, f):
    box = draw.textbbox((0, 0), s, font=f)
    return box[2] - box[0]


def wrap(draw, s, f, width):
    words = s.split(" ")
    lines = []
    cur = ""
    for w in words:
        trial = w if cur == "" else cur + " " + w
        if text_w(draw, trial, f) <= width or cur == "":
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur != "":
        lines.append(cur)
    return lines


def fit_lines(draw, s, f, width, max_lines):
    lines = wrap(draw, s, f, width)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        last = lines[-1]
        while len(last) > 0 and text_w(draw, last + "…", f) > width:
            last = last[:-1]
        lines[-1] = last + "…"
    return lines


def draw_lines(draw, lines, x, y, f, fill, lh):
    for ln in lines:
        draw.text((x, y), ln, font=f, fill=fill)
        y += lh
    return y


def centered(draw, s, cx, y, f, fill):
    draw.text((cx - text_w(draw, s, f) // 2, y), s, font=f, fill=fill)


def rule(draw, x0, x1, y, fill, width=2):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def badge(draw, x, y, label, bg):
    f = font(SANS_B, 10)
    w = text_w(draw, label, f) + 14
    h = 18
    draw.rounded_rectangle([x, y, x + w, y + h], radius=4, fill=bg)
    draw.text((x + 7, y + 3), label, font=f, fill=(255, 255, 255))
    return w


def draw_kyiv_scene(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(38, 52, 78))
    # distant skyline
    for bx, bw, bh in [(0, 42, 62), (46, 30, 84), (80, 52, 56), (136, 34, 92),
                       (174, 44, 66), (222, 36, 88), (262, 40, 60)]:
        draw.rectangle([x + bx, y + h - bh, x + bx + bw, y + h],
                       fill=(24, 34, 56))
    # windows
    for wx in range(x + 8, x + w - 8, 14):
        for wy in range(y + h - 78, y + h - 8, 14):
            draw.rectangle([wx, wy, wx + 5, wy + 6], fill=(214, 178, 84))
    # smoke columns
    for sx, sy, sr in [(x + 60, y + 28, 26), (x + 88, y + 18, 32),
                       (x + 230, y + 34, 24), (x + 252, y + 22, 28)]:
        draw.ellipse([sx - sr, sy - sr // 2, sx + sr, sy + sr // 2],
                     fill=(150, 152, 156))
    # missile trails: bright diagonal streaks
    for tx, ty in [(x + 70, y + 6), (x + 150, y + 2), (x + 240, y + 10)]:
        draw.line([(tx, ty), (tx - 34, ty + 52)], fill=(255, 176, 66), width=4)
        draw.ellipse([tx - 4, ty - 4, tx + 4, ty + 4], fill=(255, 240, 200))
    # fire glow at impact
    for fx in [x + 52, x + 236]:
        draw.polygon([(fx, y + h - 30), (fx - 12, y + h), (fx + 12, y + h)],
                     fill=(226, 96, 32))


def draw_beijing_scene(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(196, 214, 232))
    # sun
    draw.ellipse([x + w - 52, y + 12, x + w - 20, y + 44], fill=(240, 200, 90))
    # Great Hall: stepped base, red body, golden roof
    draw.rectangle([x + 34, y + h - 26, x + w - 34, y + h - 18], fill=(120, 120, 120))
    draw.rectangle([x + 44, y + h - 52, x + w - 44, y + h - 26], fill=(150, 28, 28))
    # columns
    for cx in range(x + 56, x + w - 56, 26):
        draw.rectangle([cx, y + h - 50, cx + 8, y + h - 28], fill=(245, 240, 220))
    # roof: wide golden trapezoid + ridge
    draw.polygon([(x + 30, y + h - 52), (x + w - 30, y + h - 52),
                  (x + w - 58, y + h - 78), (x + 58, y + h - 78)],
                 fill=(201, 162, 39))
    draw.rectangle([x + 58, y + h - 82, x + w - 58, y + h - 78], fill=(176, 132, 22))
    # flag poles with red flags
    for fx in [x + 14, x + w - 18]:
        draw.line([(fx, y + h - 78), (fx, y + h - 12)], fill=(60, 60, 60), width=3)
        draw.polygon([(fx, y + h - 78), (fx + 22, y + h - 72), (fx, y + h - 64)],
                     fill=(178, 34, 34))


def draw_bitcoin_scene(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(238, 232, 214))
    # falling chart grid
    for gy in range(y + 16, y + h - 8, 24):
        draw.line([(x + 12, gy), (x + w - 12, gy)], fill=(210, 204, 188), width=1)
    # big gold coin
    cx, cy, r = x + 78, y + 72, 52
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD)
    draw.ellipse([cx - r + 6, cy - r + 6, cx + r - 6, cy + r - 6],
                 outline=(255, 255, 255), width=2)
    bf = font(SERIF_B, 64)
    draw.text((cx - text_w(draw, "B", bf) // 2, cy - 36), "B", font=bf,
              fill=(255, 255, 255))
    # falling red line with arrow
    pts = [(x + 130, y + 18), (x + 168, y + 44), (x + 196, y + 38),
           (x + 232, y + 74), (x + 262, y + 66), (x + 296, y + 108)]
    draw.line(pts, fill=RED, width=5, joint="curve")
    draw.polygon([(x + 296, y + 108), (x + 282, y + 100), (x + 292, y + 92)],
                 fill=RED)
    # small red down tag
    tag = "-13.6%"
    tf = font(SANS_B, 15)
    tw = text_w(draw, tag, tf)
    draw.rectangle([x + w - tw - 18, y + h - 28, x + w - 8, y + h - 8], fill=RED)
    draw.text((x + w - tw - 13, y + h - 26), tag, font=tf, fill=(255, 255, 255))


def project(lon, lat, mx, my, mw, mh):
    px = mx + (lon + 170.0) / 360.0 * mw
    py = my + (75.0 - lat) / 130.0 * mh
    if px < mx:
        px = mx
    if px > mx + mw:
        px = mx + mw
    if py < my:
        py = my
    if py > my + mh:
        py = my + mh
    return (px, py)


CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-85, 70), (-75, 62),
     (-60, 55), (-55, 47), (-70, 42), (-75, 35), (-80, 32), (-85, 30),
     (-90, 21), (-95, 18), (-105, 20), (-115, 28), (-125, 40), (-125, 48),
     (-140, 60), (-155, 58), (-165, 60)],
    # South America
    [(-80, 10), (-60, 8), (-50, 0), (-35, -5), (-40, -20), (-50, -30),
     (-60, -38), (-70, -50), (-73, -40), (-70, -20), (-80, -5)],
    # Europe
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (23, 60), (30, 60), (30, 70), (25, 71), (18, 69),
     (12, 65), (5, 60), (5, 58), (-5, 50), (-10, 43)],
    # Africa
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28),
     (43, 12), (51, 11), (48, 0), (40, -10), (35, -20), (30, -30),
     (20, -35), (15, -27), (12, -18), (9, -1), (9, 4), (-8, 5), (-15, 12)],
    # Asia
    [(30, 70), (40, 68), (60, 70), (70, 72), (90, 75), (110, 76),
     (130, 72), (150, 70), (170, 66), (178, 65), (170, 60), (160, 55),
     (155, 50), (145, 45), (140, 40), (135, 35), (130, 33), (127, 35),
     (122, 38), (120, 30), (115, 22), (108, 18), (105, 10), (100, 8),
     (95, 15), (90, 22), (85, 20), (80, 13), (77, 8), (75, 20), (70, 25),
     (65, 25), (60, 25), (57, 26), (52, 28), (50, 30), (48, 30), (44, 29),
     (40, 32), (36, 36), (30, 36), (30, 42), (28, 45), (30, 50), (30, 55)],
    # Australia
    [(114, -22), (114, -30), (120, -34), (130, -32), (140, -38), (150, -37),
     (153, -27), (146, -19), (142, -11), (135, -12), (130, -13), (126, -14),
     (122, -17), (118, -20)],
]

PINS = [
    (1, 30.5, 50.5), (2, 116.4, 39.9), (3, -87.6, 41.8), (4, 56.5, 26.5),
    (5, 37.6, 55.8), (6, 141.0, -4.0), (7, -77.0, 38.9), (8, 139.7, 35.7),
    (9, 30.5, 50.5), (10, 127.5, 40.0), (11, 19.0, 52.0),
]

# Pin 9 shares Kyiv with pin 1: draw it offset in the North Sea with a
# thin leader line back to the true Kyiv point.
PIN9_DISPLAY = (12.0, 58.0)

NUMBERS = [
    ("2", "killed in Kyiv"),
    ("62", "dead in Papua riots"),
    ("$45,600", "Bitcoin price"),
    ("-13.6%", "Bitcoin day drop"),
    ("72.66tn", "won — Seoul defence budget"),
    ("3", "tankers mined in Hormuz"),
]

HEROES = [
    ("BALLISTIC STRIKES HIT KYIV FOR FOURTH STRAIGHT DAY",
     "Two killed, 11 wounded as Russian missiles hit the capital on Friday evening",
     "Reuters", "CONFIRMED", GREEN, draw_kyiv_scene),
    ("KIM CLOSES FIRST STATE VISIT TO BEIJING",
     "Summit with Xi on 1 Dec; Seoul answers with record 72.66tn-won defence budget",
     "AP", "OFFICIAL", NAVY, draw_beijing_scene),
    ("BITCOIN CRASHES BELOW $50,000",
     "Down 13.6% to $45,600, lowest since 2024, on quantum-computing fears",
     "Reuters", "REPORTED", RED, draw_bitcoin_scene),
]

GRID = [
    ("THREE MORE TANKERS HIT BY MINES IN HORMUZ",
     "Strait of Hormuz attacks overnight; shipping on alert", "Reuters"),
    ("RUSSIA SUMMONS UK AND FRENCH ENVOYS",
     "Moscow protests over disputed call transcript", "Reuters"),
    ("PAPUA RIOTS KILL AT LEAST 62",
     "Thousands displaced as unrest spreads", "Police via Reuters"),
    ("TRUMP DEFENDS NVIDIA CHIEF AFTER SENATE GRILLING",
     "Huang admitted Nvidia chips were smuggled into China", "AP"),
    ("MARKETS: NIKKEI -2.7%, FTSE +0.46%",
     "US stocks fall as Bitcoin rout rattles investors", "Reuters"),
    ("GERMAN EMBASSY IN KYIV DAMAGED",
     "Hit in the 2 Dec strike on the capital", "Reuters"),
    ("N. KOREA SUBMARINE HULL NEARS COMPLETION",
     "Nuclear submarine in final stage of construction", "DIA via Reuters"),
    ("RUBIO WARNS OF SPILLOVER RISK",
     "Missiles land in Poland as war widens", "Reuters"),
]

BRIEFS = [
    "Kyiv hit for fourth straight day — Reuters",
    "Two killed, 11 wounded in Kyiv — Reuters",
    "Kim ends first state visit to Beijing — AP",
    "Seoul defence budget 72.66tn won — AP",
    "Bitcoin below $50,000 — Reuters",
    "Three tankers mined in Hormuz — Reuters",
    "Russia summons UK, French envoys — Reuters",
    "Papua riots kill at least 62 — Police via Reuters",
    "Huang admits chips smuggled to China — AP",
    "Nikkei falls 2.7% — Reuters",
    "German embassy damaged in Kyiv — Reuters",
    "N. Korea submarine hull in final stage — DIA via Reuters",
]


def render():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # ---- Masthead ----
    title_f = font(SERIF_B, 62)
    centered(d, "THE WORLD TODAY", W // 2, 26, title_f, NAVY)
    rule(d, M, RX, 98, NAVY, 3)
    date_f = font(SANS_B, 13)
    d.text((M, 106), "SATURDAY, 5 DECEMBER 2026", font=date_f, fill=INK)
    right = "WORLD NEWS IN ONE PAGE — EDITION 339"
    d.text((RX - text_w(d, right, date_f), 106), right, font=date_f, fill=INK)
    rule(d, M, RX, 128, NAVY, 2)

    # ---- Saturday in numbers ----
    label_f = font(SANS_B, 14)
    d.text((M, 136), "SATURDAY IN NUMBERS", font=label_f, fill=RED)
    cell_w = (CW - 5 * 8) // 6
    cell_h = 62
    cy = 156
    val_f = font(SANS_B, 20)
    lab_f = font(SANS, 10)
    for i, (val, lab) in enumerate(NUMBERS):
        cx = M + i * (cell_w + 8)
        d.rectangle([cx, cy, cx + cell_w, cy + cell_h], fill=PAPER,
                    outline=NAVY, width=1)
        vw = text_w(d, val, val_f)
        d.text((cx + (cell_w - vw) // 2, cy + 6), val, font=val_f, fill=NAVY)
        for j, ln in enumerate(fit_lines(d, lab, lab_f, cell_w - 12, 2)):
            d.text((cx + 6, cy + 34 + j * 12), ln, font=lab_f, fill=INK)

    # ---- Heroes ----
    d.text((M, 226), "TOP STORIES", font=label_f, fill=RED)
    hero_w = (CW - 2 * 10) // 3
    hero_h = 260
    hy = 246
    head_f = font(SANS_B, 15)
    deck_f = font(SANS, 11)
    src_f = font(SANS, 10)
    for i, (head, deck, src, status, bg, scene) in enumerate(HEROES):
        hx = M + i * (hero_w + 10)
        d.rectangle([hx, hy, hx + hero_w, hy + hero_h], fill=PAPER,
                    outline=NAVY, width=1)
        scene(d, hx + 1, hy + 1, hero_w - 2, 138)
        rule(d, hx + 1, hx + hero_w - 1, hy + 140, NAVY, 1)
        inner = hero_w - 16
        hlines = fit_lines(d, head, head_f, inner, 3)
        y = draw_lines(d, hlines, hx + 8, hy + 148, head_f, INK, 18)
        dlines = fit_lines(d, deck, deck_f, inner, 2)
        draw_lines(d, dlines, hx + 8, y + 4, deck_f, INK, 14)
        by = hy + hero_h - 24
        d.text((hx + 8, by + 2), "Source: " + src, font=src_f, fill=GREY)
        bw = text_w(d, status, font(SANS_B, 10)) + 14
        badge(d, hx + hero_w - 8 - bw, by, status, bg)

    # ---- World map ----
    d.text((M, 514), "WORLD MAP — STORIES 1–11", font=label_f, fill=RED)
    mx, my, mw, mh = M, 534, CW, 124
    d.rectangle([mx, my, mx + mw, my + mh], fill=SKY, outline=NAVY, width=1)
    for poly in CONTINENTS:
        pts = [project(lon, lat, mx, my, mw, mh) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=NAVY)
    pin_f = font(SANS_B, 9)
    for num, lon, lat in PINS:
        if num == 9:
            tx, ty = project(lon, lat, mx, my, mw, mh)
            px, py = project(PIN9_DISPLAY[0], PIN9_DISPLAY[1], mx, my, mw, mh)
            d.line([(tx, ty), (px, py)], fill=GREY, width=1)
        else:
            px, py = project(lon, lat, mx, my, mw, mh)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED,
                  outline=(255, 255, 255), width=2)
        s = str(num)
        d.text((px - text_w(d, s, pin_f) // 2, py - 6), s, font=pin_f,
               fill=(255, 255, 255))
    leg_f = font(SANS, 10)
    legend = ("1 Kyiv  ·  2 Beijing  ·  3 Bitcoin (US markets)  ·  4 Hormuz  ·  "
              "5 Moscow  ·  6 Papua  ·  7 Washington  ·  8 Tokyo  ·  9 Kyiv  ·  "
              "10 N. Korea  ·  11 Poland")
    d.text((M, 662), legend, font=leg_f, fill=INK)

    # ---- Grid of 8 stories ----
    d.text((M, 680), "MORE TOP STORIES", font=label_f, fill=RED)
    card_w = (CW - 3 * 8) // 4
    card_h = 76
    ghead_f = font(SANS_B, 11)
    gfact_f = font(SANS, 10)
    gsrc_f = font(SANS, 9)
    for i, (head, fact, src) in enumerate(GRID):
        gx = M + (i % 4) * (card_w + 8)
        gy = 698 + (i // 4) * (card_h + 8)
        d.rectangle([gx, gy, gx + card_w, gy + card_h], fill=PAPER,
                    outline=NAVY, width=1)
        inner = card_w - 12
        hlines = fit_lines(d, head, ghead_f, inner, 3)
        y = draw_lines(d, hlines, gx + 6, gy + 5, ghead_f, INK, 13)
        flines = fit_lines(d, fact, gfact_f, inner, 2)
        draw_lines(d, flines, gx + 6, y + 2, gfact_f, INK, 12)
        d.text((gx + 6, gy + card_h - 14), "Source: " + src, font=gsrc_f,
               fill=GREY)

    # ---- In brief ----
    d.text((M, 864), "IN BRIEF", font=label_f, fill=RED)
    brief_f = font(SANS, 10)
    col_w = (CW - 16) // 2
    for i, b in enumerate(BRIEFS):
        bx = M + (i // 6) * (col_w + 16)
        by = 882 + (i % 6) * 13
        lines = fit_lines(d, b, brief_f, col_w - 12, 1)
        d.text((bx + 10, by), lines[0], font=brief_f, fill=INK)
        d.rectangle([bx, by + 3, bx + 5, by + 8], fill=RED)

    # ---- Market strip ----
    my2 = 964
    d.rectangle([M, my2, RX, my2 + 22], fill=RED)
    strip = "MARKETS:  NIKKEI -2.7%   ·   FTSE +0.46%   ·   US STOCKS FALL   ·   BITCOIN $45,600 (-13.6%)"
    sf = font(SANS_B, 12)
    d.text((M + 10, my2 + 4), strip, font=sf, fill=(255, 255, 255))

    # ---- Footer ----
    ff = font(SANS, 9)
    foot1 = "Sources: Reuters · AP · Police via Reuters · DIA via Reuters. All figures as reported on Friday 5 December 2026."
    foot2 = "The World Today is a one-page summary of 5 December world news. Story numbers match the map above."
    d.text((M, 992), foot1, font=ff, fill=GREY)
    d.text((M, 1005), foot2, font=ff, fill=GREY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG")
    return out


if __name__ == "__main__":
    print(render())
