#!/usr/bin/env python3
"""Stage/background designs for "দুই বউয়ের জন্য দুইটা মুরগি".

Flat Bangladeshi homestead vocabulary (tin roof, clay stove, charpai,
veranda posts) — researched via references; all SVG original.

Outputs design/stage_atlas.svg — 8 stages for approval gate 2.
"""
from __future__ import annotations

from pathlib import Path

INK = "#332f30"
SW = 2.5
OUT = Path(__file__).resolve().parent

# shared palette
SKY = "#bcd7e4"
SKY_DEEP = "#9fc4d6"
GROUND = "#d2c19a"
GROUND_D = "#c3b088"
TIN = "#8fa0a8"
TIN_D = "#7a8c95"
TIN_L = "#a3b3ba"
MUD = "#c4a574"
MUD_D = "#b08a5c"
PLASTER = "#ead9b8"
WOOD = "#6b4f3a"
WOOD_L = "#8a6a4a"
GREEN = "#5f9450"
GREEN_D = "#477a3d"
CLAY = "#b5654a"
CLAY_D = "#984f3c"
CREAM = "#f2ead8"
TEAL = "#5e8b7e"
MAROON = "#7d3a4a"
GOLD = "#c9a45c"


def path(d, fill, stroke=INK, sw=SW, extra=""):
    return (
        f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" '
        f'stroke-linecap="round" stroke-linejoin="round" {extra}/>'
    )


def rect(x, y, w, h, fill, stroke=INK, sw=SW, rx=0, extra=""):
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
        f'stroke="{stroke}" stroke-width="{sw}" {extra}/>'
    )


def ell(cx, cy, rx, ry, fill, stroke=INK, sw=SW, extra=""):
    return (
        f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" '
        f'stroke="{stroke}" stroke-width="{sw}" {extra}/>'
    )


def line(d, stroke=INK, sw=1.6, extra=""):
    return (
        f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{sw}" '
        f'stroke-linecap="round" {extra}/>'
    )


# ----------------------------------------------------------------------------
# shared building blocks (640×360 stage space)
# ----------------------------------------------------------------------------
def sky(w=640, h=360, deep=False):
    c = SKY_DEEP if deep else SKY
    return rect(0, 0, w, h, c, stroke="none")


def ground(y=250, w=640, h=360):
    g = [rect(0, y, w, h - y, GROUND, stroke="none")]
    g.append(line(f"M0 {y} L{w} {y}", stroke=INK, sw=2))
    # dirt patches
    g.append(ell(120, y + 40, 50, 12, GROUND_D, stroke="none"))
    g.append(ell(480, y + 55, 60, 14, GROUND_D, stroke="none"))
    return "".join(g)


def tree(x, y, s=1.0):
    """Simple mango/neem tree."""
    g = []
    g.append(path(f"M{x - 6 * s} {y} L{x - 4 * s} {y - 50 * s} L{x + 4 * s} {y - 50 * s} L{x + 6 * s} {y} Z", WOOD))
    g.append(ell(x, y - 70 * s, 42 * s, 36 * s, GREEN))
    g.append(ell(x - 28 * s, y - 55 * s, 26 * s, 22 * s, GREEN_D, stroke="none"))
    g.append(ell(x + 30 * s, y - 58 * s, 24 * s, 20 * s, GREEN_D, stroke="none"))
    g.append(ell(x, y - 88 * s, 30 * s, 22 * s, GREEN, stroke="none"))
    return "".join(g)


def bamboo_fence(x0, x1, y):
    g = []
    x = x0
    while x <= x1:
        g.append(rect(x, y - 36, 6, 36, WOOD_L, sw=1.8, rx=2))
        x += 18
    g.append(line(f"M{x0} {y - 28} L{x1} {y - 28}", stroke=WOOD, sw=3))
    g.append(line(f"M{x0} {y - 12} L{x1} {y - 12}", stroke=WOOD, sw=3))
    return "".join(g)


def tin_roof(x, y, w, h=48):
    """Corrugated tin roof trapezoid with ridge lines."""
    g = []
    g.append(path(f"M{x} {y + h} L{x + 18} {y} L{x + w - 18} {y} L{x + w} {y + h} Z", TIN))
    # corrugation
    n = max(4, int(w // 28))
    for i in range(1, n):
        t = i / n
        x0 = x + 18 + t * (w - 36)
        x1 = x + t * w
        g.append(line(f"M{x0} {y + 3} L{x1} {y + h - 2}", stroke=TIN_D, sw=1.4))
    g.append(line(f"M{x} {y + h} L{x + w} {y + h}", stroke=INK, sw=2.2))
    return "".join(g)


def tin_wall(x, y, w, h, door=None, window=None):
    """Corrugated tin wall panel with optional door/window openings."""
    g = [rect(x, y, w, h, TIN_L, rx=2)]
    # vertical ribs
    n = max(3, int(w // 22))
    for i in range(1, n):
        xi = x + i * w / n
        g.append(line(f"M{xi} {y + 2} L{xi} {y + h - 2}", stroke=TIN_D, sw=1.3))
    if window:
        wx, wy, ww, wh = window
        g.append(rect(x + wx, y + wy, ww, wh, "#7a9aaa"))
        g.append(line(f"M{x + wx + ww / 2} {y + wy} L{x + wx + ww / 2} {y + wy + wh}", sw=1.6))
        g.append(line(f"M{x + wx} {y + wy + wh / 2} L{x + wx + ww} {y + wy + wh / 2}", sw=1.6))
        g.append(rect(x + wx - 3, y + wy - 3, ww + 6, wh + 6, "none", sw=2))
    if door:
        dx, dy, dw, dh = door
        g.append(rect(x + dx, y + dy, dw, dh, WOOD, rx=2))
        g.append(line(f"M{x + dx + dw / 2} {y + dy + 4} L{x + dx + dw / 2} {y + dy + dh - 4}", stroke=WOOD_L, sw=2))
        g.append(ell(x + dx + dw / 2 - 6, y + dy + dh / 2, 2.5, 2.5, GOLD, sw=1))
    return "".join(g)


def clay_stove(x, y, s=1.0):
    """Mathir chula — round clay stove with three pot prongs."""
    g = []
    g.append(ell(x, y, 52 * s, 22 * s, MUD_D, sw=2))
    g.append(path(f"M{x - 52 * s} {y} Q{x - 48 * s} {y - 34 * s} {x} {y - 36 * s} "
                  f"Q{x + 48 * s} {y - 34 * s} {x + 52 * s} {y} "
                  f"Q{x + 30 * s} {y + 12 * s} {x} {y + 12 * s} "
                  f"Q{x - 30 * s} {y + 12 * s} {x - 52 * s} {y} Z", MUD))
    # opening (fire mouth)
    g.append(path(f"M{x - 22 * s} {y - 4 * s} Q{x} {y + 8 * s} {x + 22 * s} {y - 4 * s} "
                  f"Q{x} {y - 14 * s} {x - 22 * s} {y - 4 * s} Z", "#3a2e28"))
    # three prongs
    for ang in (-40, 0, 40):
        import math
        px = x + math.sin(math.radians(ang)) * 34 * s
        py = y - 30 * s + (1 - math.cos(math.radians(ang))) * 6 * s
        g.append(path(f"M{px - 7 * s} {py + 8 * s} L{px} {py - 10 * s} L{px + 7 * s} {py + 8 * s} Z", MUD_D))
    return "".join(g)


def handi(x, y, s=1.0, big=True):
    """Clay cooking pot."""
    w = 46 * s if big else 32 * s
    h = 42 * s if big else 30 * s
    g = []
    g.append(path(f"M{x - w * 0.55} {y - h * 0.7} Q{x - w} {y - h * 0.2} {x - w * 0.75} {y} "
                  f"Q{x} {y + h * 0.28} {x + w * 0.75} {y} "
                  f"Q{x + w} {y - h * 0.2} {x + w * 0.55} {y - h * 0.7} Z", CLAY))
    # neck rim
    g.append(ell(x, y - h * 0.72, w * 0.55, h * 0.16, CLAY_D))
    g.append(ell(x, y - h * 0.72, w * 0.34, h * 0.09, "#4a3830", sw=1.5))
    # belly stripe
    g.append(line(f"M{x - w * 0.85} {y - h * 0.15} Q{x} {y + h * 0.12} {x + w * 0.85} {y - h * 0.15}",
                  stroke=CLAY_D, sw=2.5))
    return "".join(g)


def charpai(x, y, s=1.0):
    """Woven cot."""
    w, h = 140 * s, 50 * s
    g = [rect(x - w / 2, y - h, w, h * 0.55, WOOD_L, rx=4)]
    # weave
    for i in range(1, 6):
        xi = x - w / 2 + i * w / 6
        g.append(line(f"M{xi} {y - h} L{xi} {y - h * 0.45}", stroke="#d4b57a", sw=2))
    for i in range(1, 3):
        yi = y - h + i * h * 0.55 / 3
        g.append(line(f"M{x - w / 2} {yi} L{x + w / 2} {yi}", stroke="#d4b57a", sw=2))
    # legs
    for sx in (-1, 1):
        lx = x + sx * (w / 2 - 8 * s)
        g.append(line(f"M{lx} {y - h * 0.45} L{lx} {y}", sw=3.5))
        g.append(line(f"M{lx - 6 * s} {y} L{lx + 6 * s} {y}", sw=3))
    return "".join(g)


def almirah(x, y, s=1.0):
    w, h = 70 * s, 120 * s
    g = [rect(x - w / 2, y - h, w, h, "#5a7f8a", rx=3)]
    g.append(line(f"M{x} {y - h + 4} L{x} {y - 4}", stroke=INK, sw=2))
    g.append(ell(x - 8, y - h / 2, 3, 3, GOLD, sw=1.2))
    g.append(ell(x + 8, y - h / 2, 3, 3, GOLD, sw=1.2))
    g.append(rect(x - w / 2 + 6, y - h + 8, w - 12, h * 0.3, "#6f95a0", sw=1.5, rx=2))
    return "".join(g)


def window_frame(x, y, w, h, light="#dceef5", bars=True):
    g = [rect(x, y, w, h, light, rx=2)]
    g.append(rect(x - 4, y - 4, w + 8, h + 8, "none", sw=3))
    if bars:
        g.append(line(f"M{x + w / 2} {y} L{x + w / 2} {y + h}", sw=2))
        g.append(line(f"M{x} {y + h / 2} L{x + w} {y + h / 2}", sw=2))
    return "".join(g)


def mat_rice(x, y, w=180, h=70):
    """Straw mat with rice grains drying."""
    g = [rect(x, y, w, h, "#e0c98a", rx=4)]
    # weave lines
    for i in range(1, 6):
        g.append(line(f"M{x} {y + i * h / 6} L{x + w} {y + i * h / 6}", stroke="#c9b06a", sw=1.2))
    # rice scatter
    import random
    rng = random.Random(7)
    for _ in range(40):
        rx = x + 8 + rng.random() * (w - 16)
        ry = y + 6 + rng.random() * (h - 12)
        g.append(ell(rx, ry, 3, 1.6, "#f7f2e2", sw=0.8))
    g.append(rect(x, y, w, h, "none", rx=4, sw=2))
    return "".join(g)


def clothesline(x0, x1, y):
    g = [line(f"M{x0} {y} Q{(x0 + x1) / 2} {y + 14} {x1} {y}", stroke="#8a857c", sw=2)]
    # sari cloth hanging
    g.append(path(f"M{x0 + 40} {y + 4} L{x0 + 78} {y + 6} L{x0 + 74} {y + 62} L{x0 + 44} {y + 60} Z", MAROON))
    g.append(line(f"M{x0 + 44} {y + 56} L{x0 + 74} {y + 58}", stroke=GOLD, sw=3))
    g.append(path(f"M{x0 + 110} {y + 8} L{x0 + 148} {y + 6} L{x0 + 150} {y + 54} L{x0 + 112} {y + 56} Z", TEAL))
    return "".join(g)


def clay_jug(x, y, s=1.0):
    g = [path(f"M{x - 16 * s} {y - 10 * s} Q{x - 22 * s} {y + 10 * s} {x} {y + 14 * s} "
              f"Q{x + 22 * s} {y + 10 * s} {x + 16 * s} {y - 10 * s} "
              f"Q{x + 10 * s} {y - 18 * s} {x} {y - 18 * s} Q{x - 10 * s} {y - 18 * s} {x - 16 * s} {y - 10 * s} Z", CLAY)]
    g.append(ell(x, y - 18 * s, 9 * s, 4 * s, CLAY_D))
    return "".join(g)


def sewing_machine(x, y, s=1.0):
    """Black hand-crank sewing machine on table."""
    g = [rect(x - 70 * s, y - 12 * s, 140 * s, 14 * s, WOOD_L, rx=3)]  # table
    # legs
    g.append(line(f"M{x - 60 * s} {y + 2} L{x - 55 * s} {y + 40 * s}", sw=4))
    g.append(line(f"M{x + 60 * s} {y + 2} L{x + 55 * s} {y + 40 * s}", sw=4))
    # machine base + arm
    g.append(path(f"M{x - 40 * s} {y - 12 * s} L{x - 40 * s} {y - 46 * s} "
                  f"Q{x - 40 * s} {y - 58 * s} {x - 10 * s} {y - 58 * s} "
                  f"L{x + 30 * s} {y - 58 * s} Q{x + 46 * s} {y - 58 * s} {x + 46 * s} {y - 44 * s} "
                  f"L{x + 46 * s} {y - 30 * s} L{x + 20 * s} {y - 30 * s} "
                  f"L{x + 20 * s} {y - 40 * s} L{x - 10 * s} {y - 40 * s} "
                  f"L{x - 10 * s} {y - 12 * s} Z", "#2c2a28"))
    # wheel
    g.append(ell(x + 52 * s, y - 44 * s, 12 * s, 12 * s, "#4a4644"))
    g.append(ell(x + 52 * s, y - 44 * s, 4 * s, 4 * s, GOLD, sw=1.2))
    return "".join(g)


def hospital_bed(x, y, s=1.0):
    w = 160 * s
    g = [rect(x - w / 2, y - 36 * s, w, 18 * s, "#d8e4e8", rx=4)]  # mattress
    g.append(rect(x - w / 2, y - 50 * s, 28 * s, 20 * s, CREAM, rx=4))  # pillow
    # frame
    g.append(line(f"M{x - w / 2} {y - 18 * s} L{x - w / 2} {y + 18 * s}", sw=4))
    g.append(line(f"M{x + w / 2} {y - 18 * s} L{x + w / 2} {y + 18 * s}", sw=4))
    g.append(line(f"M{x - w / 2} {y + 18 * s} L{x + w / 2} {y + 18 * s}", sw=4))
    g.append(line(f"M{x - w / 2} {y - 36 * s} L{x - w / 2} {y - 60 * s}", sw=4))  # headboard
    g.append(line(f"M{x - w / 2 - 8 * s} {y - 60 * s} L{x - w / 2 + 8 * s} {y - 60 * s}", sw=4))
    return "".join(g)


def iv_stand(x, y, s=1.0):
    g = [line(f"M{x} {y} L{x} {y - 110 * s}", sw=3)]
    g.append(line(f"M{x - 14 * s} {y} L{x + 14 * s} {y}", sw=3))
    g.append(ell(x, y - 118 * s, 12 * s, 16 * s, "#cfe8f0", sw=2))  # drip bag
    g.append(line(f"M{x} {y - 102 * s} L{x} {y - 70 * s}", stroke="#7eb8d8", sw=1.5))
    return "".join(g)


def chicken(x, y, s=1.0, color="#e8dcc0"):
    """Simple standing chicken."""
    g = [ell(x, y - 14 * s, 18 * s, 13 * s, color)]  # body
    g.append(ell(x + 14 * s, y - 26 * s, 8 * s, 8 * s, color))  # head
    # comb
    g.append(path(f"M{x + 12 * s} {y - 34 * s} L{x + 15 * s} {y - 40 * s} L{x + 18 * s} {y - 34 * s} Z", "#c0392b"))
    # beak
    g.append(path(f"M{x + 22 * s} {y - 26 * s} L{x + 28 * s} {y - 24 * s} L{x + 22 * s} {y - 22 * s} Z", GOLD))
    # eye
    g.append(f'<circle cx="{x + 16 * s}" cy="{y - 27 * s}" r="{1.8 * s}" fill="{INK}"/>')
    # legs
    g.append(line(f"M{x - 4 * s} {y - 4 * s} L{x - 4 * s} {y + 4 * s}", sw=2))
    g.append(line(f"M{x + 6 * s} {y - 4 * s} L{x + 6 * s} {y + 4 * s}", sw=2))
    # tail
    g.append(path(f"M{x - 16 * s} {y - 18 * s} Q{x - 28 * s} {y - 28 * s} {x - 22 * s} {y - 8 * s} Z", color))
    return "".join(g)


def lamp_glow(x, y, r=80):
    return (f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * 0.7}" fill="#f5e6b0" opacity="0.35" stroke="none"/>')


def wall_clock(x, y, s=1.0):
    g = [ell(x, y, 22 * s, 22 * s, CREAM)]
    g.append(ell(x, y, 22 * s, 22 * s, "none", sw=2.5))
    g.append(line(f"M{x} {y} L{x} {y - 10 * s}", sw=2))
    g.append(line(f"M{x} {y} L{x + 8 * s} {y + 4 * s}", sw=2))
    return "".join(g)


def photo_frame(x, y, s=1.0):
    g = [rect(x - 16 * s, y - 20 * s, 32 * s, 40 * s, WOOD, rx=2)]
    g.append(rect(x - 11 * s, y - 15 * s, 22 * s, 30 * s, "#c5d5c0", sw=1.5))
    # portrait silhouette
    g.append(ell(x, y - 4 * s, 6 * s, 7 * s, "#a9714c", sw=1.2))
    g.append(path(f"M{x - 9 * s} {y + 12 * s} Q{x} {y + 2 * s} {x + 9 * s} {y + 12 * s} Z", "#5a7f8a", sw=1.2))
    return "".join(g)


def scale_hanging(x, y):
    """Market weighing scale (danga)."""
    g = [line(f"M{x} {y - 90} L{x} {y - 40}", sw=2)]
    g.append(ell(x, y - 96, 6, 6, GOLD, sw=1.5))
    # beam
    g.append(line(f"M{x - 50} {y - 40} L{x + 50} {y - 40}", sw=3))
    g.append(ell(x, y - 40, 6, 6, INK, sw=1))
    # pans
    for sx in (-1, 1):
        px = x + sx * 46
        g.append(line(f"M{px} {y - 40} L{px} {y - 18}", sw=1.5))
        g.append(path(f"M{px - 22} {y - 18} Q{px} {y - 4} {px + 22} {y - 18} Z", TIN_L))
    return "".join(g)


def fire_glow(x, y):
    return (f'<ellipse cx="{x}" cy="{y}" rx="36" ry="22" fill="#f0a050" opacity="0.55" stroke="none"/>'
            f'<ellipse cx="{x}" cy="{y - 4}" rx="20" ry="14" fill="#f5d080" opacity="0.7" stroke="none"/>')


def smoke(x, y, s=1.0):
    return (
        line(f"M{x} {y} Q{x - 10 * s} {y - 24 * s} {x + 4 * s} {y - 44 * s} "
             f"Q{x + 16 * s} {y - 62 * s} {x + 2 * s} {y - 84 * s}",
             stroke="#b0b0b0", sw=5, extra='opacity="0.45"')
    )


# ----------------------------------------------------------------------------
# stages
# ----------------------------------------------------------------------------
def stage_kitchen_eid():
    """Eid kitchen — clay stove, big+small handis, shelves."""
    g = [rect(0, 0, 640, 360, "none", stroke="none")]
    # mud walls + floor
    g.append(rect(0, 0, 640, 250, MUD, stroke="none"))
    g.append(rect(0, 250, 640, 110, "#b99a6e", stroke="none"))
    g.append(line("M0 250 L640 250", sw=2))
    # wall texture strips
    for i in range(0, 640, 80):
        g.append(line(f"M{i} 0 L{i} 250", stroke=MUD_D, sw=1, extra='opacity="0.35"'))
    # window with light
    g.append(window_frame(430, 48, 110, 90, light="#e8f4f8"))
    g.append(f'<path d="M430 138 L540 138 L500 250 L400 250 Z" fill="#f5ecc8" opacity="0.35" stroke="none"/>')
    # shelf with pots
    g.append(rect(40, 70, 220, 12, WOOD_L, sw=2))
    g.append(handi(80, 68, s=0.45, big=False))
    g.append(handi(150, 68, s=0.55, big=True))
    g.append(clay_jug(215, 64, s=0.7))
    # hanging utensils
    g.append(line("M300 30 L300 70", sw=2))
    g.append(ell(300, 82, 14, 12, TIN_L))
    g.append(line("M340 30 L340 60", sw=2))
    g.append(path("M326 60 Q340 90 354 60 Z", TIN_L))
    # floor mat
    g.append(rect(60, 290, 200, 50, "#e0c98a", rx=4))
    for i in range(1, 4):
        g.append(line(f"M60 {290 + i * 12} L260 {290 + i * 12}", stroke="#c9b06a", sw=1.2))
    # stove + handis (THE motif: big & small)
    g.append(fire_glow(420, 300))
    g.append(clay_stove(420, 305, s=1.15))
    g.append(handi(420, 268, s=1.15, big=True))
    g.append(smoke(430, 230, s=1.1))
    # second smaller stove + handi
    g.append(clay_stove(545, 318, s=0.75))
    g.append(handi(545, 292, s=0.7, big=False))
    # wood logs
    g.append(line("M360 330 L400 338", stroke=WOOD, sw=6))
    g.append(line("M365 340 L405 332", stroke=WOOD_L, sw=5))
    # floor shadow line
    g.append(line("M0 355 L640 355", stroke=MUD_D, sw=3))
    return "".join(g)


def stage_courtyard_rice():
    """Courtyard — rice drying, tin house, clothesline (Jahanara works here)."""
    g = [sky()]
    # distant trees
    g.append(tree(80, 250, s=1.3))
    g.append(tree(580, 245, s=1.5))
    g.append(tree(500, 255, s=0.9))
    # ground
    g.append(ground(250))
    # tin house facade (center-left)
    g.append(tin_roof(90, 96, 380, h=54))
    g.append(tin_wall(110, 150, 340, 100, door=(40, 20, 70, 80), window=(160, 24, 70, 52)))
    # veranda step
    g.append(rect(100, 244, 360, 14, MUD_D, rx=2))
    # bamboo fence right
    g.append(bamboo_fence(470, 630, 258))
    # clothesline
    g.append(clothesline(140, 420, 70))
    g.append(line("M140 70 L140 150", stroke=WOOD_L, sw=3))
    g.append(line("M420 70 L420 150", stroke=WOOD_L, sw=3))
    # rice mat in courtyard (the scene prop)
    g.append(mat_rice(300, 280, 200, 74))
    # small pot + jug near door
    g.append(clay_jug(130, 300, s=1.0))
    g.append(clay_jug(165, 306, s=0.7))
    # sun
    g.append(ell(560, 50, 28, 28, "#f5e6a0", sw=2))
    return "".join(g)


def stage_veranda_day():
    """Veranda — charpai, posts, calendar, family home."""
    g = [rect(0, 0, 640, 360, "#e8d9b5", stroke="none")]  # plaster wall
    # upper wall band
    g.append(rect(0, 0, 640, 70, "#dcc9a0", stroke="none"))
    g.append(line("M0 70 L640 70", sw=2))
    # floor
    g.append(rect(0, 260, 640, 100, "#c9b88e", stroke="none"))
    g.append(line("M0 260 L640 260", sw=2.5))
    # posts
    for px in (70, 570):
        g.append(rect(px - 12, 40, 24, 220, WOOD_L, rx=3))
        g.append(rect(px - 18, 36, 36, 14, WOOD, rx=2))
    # roof beam
    g.append(rect(40, 28, 560, 18, WOOD, rx=2))
    # window with bars
    g.append(window_frame(130, 100, 120, 90))
    # door to interior
    g.append(rect(400, 90, 100, 170, WOOD, rx=2))
    g.append(line("M450 94 L450 256", stroke=WOOD_L, sw=2))
    g.append(ell(438, 175, 4, 4, GOLD, sw=1.2))
    g.append(ell(462, 175, 4, 4, GOLD, sw=1.2))
    # wall items: calendar, clock, photo
    g.append(rect(280, 100, 54, 70, CREAM, rx=2))
    g.append(rect(280, 100, 54, 18, MAROON, rx=2))
    g.append(line("M288 130 L326 130", stroke=INK, sw=1.5))
    g.append(line("M288 142 L326 142", stroke=INK, sw=1.5))
    g.append(line("M288 154 L318 154", stroke=INK, sw=1.5))
    g.append(wall_clock(360, 120, s=0.85))
    g.append(photo_frame(540, 130, s=0.9))
    # charpai
    g.append(charpai(250, 310, s=1.15))
    # mat + jug
    g.append(rect(430, 290, 130, 46, "#e0c98a", rx=4))
    g.append(clay_jug(560, 320, s=1.1))
    # plant pot
    g.append(path("M90 320 L100 290 L140 290 L150 320 Z", CLAY))
    g.append(ell(120, 280, 26, 18, GREEN))
    g.append(ell(104, 270, 14, 10, GREEN_D, stroke="none"))
    return "".join(g)


def stage_dining_evening():
    """Evening floor dining — two handis (big & small chicken motif)."""
    g = [rect(0, 0, 640, 360, "#8a7558", stroke="none")]  # warm dim wall
    g.append(rect(0, 0, 640, 60, "#7a6648", stroke="none"))
    # floor mat area
    g.append(rect(40, 200, 560, 140, "#d4c49a", rx=6))
    for i in range(1, 7):
        g.append(line(f"M40 {200 + i * 20} L600 {200 + i * 20}", stroke="#c0ae82", sw=1.2))
    g.append(line("M40 200 L600 200", sw=2.5))
    # window night
    g.append(window_frame(480, 50, 110, 80, light="#3d5a6e"))
    g.append(f'<circle cx="560" cy="70" r="14" fill="#f5e6a0" stroke="{INK}" stroke-width="1.5"/>')
    # lamp glow
    g.append(lamp_glow(320, 240, r=160))
    # hanging lamp
    g.append(line("M320 0 L320 70", sw=2))
    g.append(path("M300 70 Q320 100 340 70 Z", GOLD))
    g.append(ell(320, 78, 8, 5, "#f5e6a0", sw=1.5))
    # TWO handis — big and small (story motif)
    g.append(handI_big := handi(230, 300, s=1.3, big=True))
    g.append(handi(400, 310, s=0.85, big=False))
    # plates
    for px in (150, 320, 480):
        g.append(ell(px, 320, 30, 12, CREAM))
        g.append(ell(px, 318, 18, 7, "#e8dcc0", sw=1.2))
    # closed door (Jahanara's room — story beat)
    g.append(rect(60, 50, 90, 150, WOOD, rx=2))
    g.append(line("M105 54 L105 196", stroke=WOOD_L, sw=2))
    g.append(ell(95, 125, 3.5, 3.5, GOLD, sw=1))
    g.append(rect(60, 50, 90, 150, "none", sw=2.5))
    # small stool
    g.append(rect(520, 280, 50, 12, WOOD_L, rx=2))
    g.append(line("M528 292 L528 316", sw=3))
    g.append(line("M562 292 L562 316", sw=3))
    return "".join(g)


def stage_sewing_room():
    """Jahanara's room — sewing machine at window (emotional scenes)."""
    g = [rect(0, 0, 640, 360, "#d9c9a8", stroke="none")]
    g.append(rect(0, 0, 640, 46, "#cbb891", stroke="none"))
    g.append(line("M0 46 L640 46", sw=2))
    # floor
    g.append(rect(0, 270, 640, 90, "#b89f74", stroke="none"))
    g.append(line("M0 270 L640 270", sw=2.5))
    # big window with light shaft
    g.append(window_frame(340, 70, 160, 120, light="#eaf6fa"))
    g.append(f'<path d="M340 190 L500 190 L560 360 L280 360 Z" fill="#f5ecc8" opacity="0.30" stroke="none"/>')
    # curtain
    g.append(path("M330 66 Q318 140 334 200 L360 198 Q348 130 356 66 Z", MAROON))
    # sewing machine at window (left of it)
    g.append(sewing_machine(250, 250, s=1.05))
    # thread spool on machine
    g.append(rect(275, 188, 12, 16, "#c0392b", sw=1.5, rx=2))
    # bed (left)
    g.append(rect(40, 250, 130, 40, TEAL, rx=4))
    g.append(rect(40, 250, 130, 14, "#4f7a6e", rx=4))
    g.append(rect(48, 236, 50, 22, CREAM, rx=4))
    g.append(line("M40 290 L40 320", sw=4))
    g.append(line("M170 290 L170 320", sw=4))
    g.append(line("M40 320 L170 320", sw=4))
    # almirah right
    g.append(almirah(580, 300, s=1.0))
    # wall: photo + clock
    g.append(photo_frame(120, 110, s=0.95))
    g.append(wall_clock(210, 100, s=0.8))
    # floor jug
    g.append(clay_jug(480, 320, s=1.0))
    return "".join(g)


def stage_hospital_day():
    """Hospital — bed, IV, window (blood donation / operation flashback)."""
    g = [rect(0, 0, 640, 360, "#d5e2e4", stroke="none")]  # pale ward wall
    g.append(rect(0, 0, 640, 50, "#c5d5d8", stroke="none"))
    g.append(line("M0 50 L640 50", sw=2))
    # floor
    g.append(rect(0, 280, 640, 80, "#b8c8cc", stroke="none"))
    g.append(line("M0 280 L640 280", sw=2.5))
    # big window
    g.append(window_frame(400, 70, 170, 130, light="#e8f4f8"))
    g.append(f'<path d="M400 200 L570 200 L600 280 L370 280 Z" fill="#f5ecc8" opacity="0.3" stroke="none"/>')
    # curtain rail + curtain
    g.append(line("M380 60 L590 60", sw=2.5))
    g.append(path("M384 62 Q374 130 388 200 L412 198 Q400 130 408 62 Z", "#8fb8c4"))
    # bed
    g.append(hospital_bed(240, 270, s=1.2))
    # patient lump under blanket
    g.append(path("M180 236 Q240 210 300 236 L300 250 L180 250 Z", "#c5d8de"))
    # IV stand beside bed
    g.append(iv_stand(110, 300, s=1.1))
    # chair (for Salma sitting)
    g.append(rect(430, 250, 56, 12, WOOD_L, rx=2))
    g.append(line("M438 262 L438 306", sw=3.5))
    g.append(line("M478 262 L478 306", sw=3.5))
    g.append(line("M438 250 L438 220", sw=3.5))
    g.append(line("M438 220 L490 220", sw=3.5))
    # wall clock + cabinet
    g.append(wall_clock(120, 100, s=0.9))
    g.append(rect(520, 240, 90, 50, "#c8d5d8", rx=3))
    g.append(line("M565 240 L565 290", sw=2))
    # red cross cabinet mark
    g.append(rect(545, 252, 20, 20, "none", sw=2))
    g.append(line("M555 254 L555 270", stroke="#c0392b", sw=3))
    g.append(line("M547 262 L563 262", stroke="#c0392b", sw=3))
    return "".join(g)


def stage_village_lane():
    """Village lane — houses apart, years passing, quiet distance."""
    g = [sky()]
    g.append(tree(60, 240, s=1.4))
    g.append(tree(600, 235, s=1.6))
    g.append(tree(480, 250, s=0.8))
    g.append(ground(245))
    # path
    g.append(path("M200 360 Q300 280 340 245 Q380 280 460 360 Z", "#c3a97a", sw=2))
    # left house (our home)
    g.append(tin_roof(40, 120, 230, h=46))
    g.append(tin_wall(55, 166, 200, 80, door=(20, 14, 56, 66), window=(120, 18, 54, 42)))
    # right house (brothers' home — farther/smaller)
    g.append(tin_roof(430, 140, 170, h=36))
    g.append(tin_wall(442, 176, 146, 68, door=(40, 12, 46, 56), window=(100, 14, 40, 34)))
    # bamboo clump center-back
    for i, bx in enumerate((330, 348, 366)):
        g.append(line(f"M{bx} 245 L{bx + (i - 1) * 6} 160", stroke=GREEN_D, sw=3))
        g.append(path(f"M{bx + (i - 1) * 6} 160 q-16 -20 -4 -36 q14 12 8 36", GREEN, sw=1.5))
    # fence segment
    g.append(bamboo_fence(260, 320, 250))
    # bird silhouettes
    for bx, by in ((200, 60), (230, 74), (260, 58)):
        g.append(line(f"M{bx - 8} {by} Q{bx} {by - 8} {bx + 8} {by}", stroke=INK, sw=2))
    return "".join(g)


def stage_market_chicken():
    """Market — chicken seller, hanging scale, cages (present-day ending)."""
    g = [sky()]
    g.append(ground(230))
    # awning stall
    g.append(path("M60 80 L580 80 L610 130 L30 130 Z", MAROON))
    g.append(path("M60 80 L580 80 L585 92 L55 92 Z", GOLD, sw=2))
    # posts
    g.append(line("M70 130 L70 300", stroke=WOOD, sw=5))
    g.append(line("M570 130 L570 300", stroke=WOOD, sw=5))
    # back wall / counter
    g.append(rect(70, 130, 500, 110, PLASTER, sw=2))
    g.append(rect(70, 240, 500, 24, WOOD_L, sw=2))  # counter top
    # hanging scale
    g.append(scale_hanging(180, 220))
    # chicken cages (wire)
    def cage(x, y, w, h):
        c = [rect(x, y, w, h, "none", sw=2.2, rx=3)]
        for i in range(1, 5):
            c.append(line(f"M{x + i * w / 5} {y} L{x + i * w / 5} {y + h}", stroke=INK, sw=1.4))
        for j in range(1, 3):
            c.append(line(f"M{x} {y + j * h / 3} L{x + w} {y + j * h / 3}", stroke=INK, sw=1.4))
        return "".join(c)
    g.append(cage(280, 170, 130, 70))
    g.append(chicken(310, 228, s=0.85, color="#e8dcc0"))
    g.append(chicken(360, 230, s=0.75, color="#c4784a"))
    g.append(cage(430, 180, 110, 60))
    g.append(chicken(465, 228, s=0.7, color="#f0e6d0"))
    # TWO equal chickens on counter (ending motif)
    g.append(chicken(140, 268, s=1.0, color="#e8dcc0"))
    g.append(chicken(230, 268, s=1.0, color="#e8dcc0"))
    # weight boxes
    g.append(rect(500, 250, 40, 20, TIN_L, rx=2))
    g.append(ell(520, 250, 14, 6, GOLD, sw=1.5))
    # vendor stool
    g.append(rect(90, 290, 44, 10, WOOD_L, rx=2))
    g.append(line("M98 300 L98 324", sw=3))
    g.append(line("M126 300 L126 324", sw=3))
    # ground shadow strip
    g.append(line("M0 340 L640 340", stroke=GROUND_D, sw=3))
    return "".join(g)


STAGES = [
    ("S1 · kitchen_eid", "ঈদ রান্নাঘর — চুলা, বড়+ছোট হাঁড়ি", stage_kitchen_eid),
    ("S2 · courtyard_rice", "উঠান — চাল শুকানো (বড় চাচি)", stage_courtyard_rice),
    ("S3 · veranda_day", "বারান্দা — খাট, ক্যালেন্ডার, ঘরের সামনে", stage_veranda_day),
    ("S4 · dining_evening", "সন্ধ্যার খাবার — দুই হাঁড়ি, বন্ধ দরজা", stage_dining_evening),
    ("S5 · sewing_room", "সেলাই ঘর — জানালা, সেলাই মেশিন (বড় চাচি)", stage_sewing_room),
    ("S6 · hospital_day", "হাসপাতাল — রক্তদান ফ্ল্যাশব্যাক", stage_hospital_day),
    ("S7 · village_lane", "গ্রামের গলি — দুই বাড়ি আলাদা", stage_village_lane),
    ("S8 · market_chicken", "বাজার — দুইটা সমান মাপের মুরগি", stage_market_chicken),
]


def stage_atlas():
    cols, rows = 2, 4
    tw, th = 640, 360
    pad, label_h = 24, 54
    margin_l, margin_t = 40, 130
    cell_w = tw + pad
    cell_h = th + label_h + pad
    width = margin_l * 2 + cols * cell_w - pad
    height = margin_t + rows * cell_h - pad + 20
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" font-family="Noto Sans Bengali, Noto Sans, sans-serif">',
        f'<rect width="{width}" height="{height}" fill="#f7f2e7"/>',
        f'<rect width="{width}" height="96" fill="#3a3230"/>',
        f'<text x="40" y="44" fill="#f7f2e7" font-size="30" font-weight="700">'
        f"stage atlas — অনুমোদনের জন্য (gate 2)</text>",
        f'<text x="40" y="78" fill="#cfc4b0" font-size="17">'
        f"৮টা কী-স্টেজ · flat Bangladeshi homestead · reference থেকে গবেষণা, সব SVG মৌলিক · ৬৪০×৩৬০</text>",
    ]
    for i, (title, sub, fn) in enumerate(STAGES):
        r, c = divmod(i, cols)
        x = margin_l + c * cell_w
        y = margin_t + r * cell_h
        svg.append(
            f'<rect x="{x - 4}" y="{y - 4}" width="{tw + 8}" height="{th + 8}" rx="10" '
            f'fill="#fffdf8" stroke="#e5dcc8" stroke-width="2"/>'
        )
        svg.append(f'<g transform="translate({x},{y})">{fn()}</g>')
        # clip border
        svg.append(
            f'<rect x="{x}" y="{y}" width="{tw}" height="{th}" fill="none" stroke="{INK}" '
            f'stroke-width="2.5" rx="4"/>'
        )
        svg.append(
            f'<text x="{x}" y="{y + th + 30}" fill="#332f30" font-size="17" font-weight="700">'
            f"{title}</text>"
        )
        svg.append(
            f'<text x="{x}" y="{y + th + 50}" fill="#7a7166" font-size="14">{sub}</text>'
        )
    svg.append("</svg>")
    return "\n".join(svg)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    s = stage_atlas()
    assert "NaN" not in s
    (OUT / "stage_atlas.svg").write_text(s, encoding="utf-8")
    print("wrote", OUT / "stage_atlas.svg", len(s))


if __name__ == "__main__":
    main()
