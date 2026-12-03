#!/usr/bin/env python3
"""Stage/background designs v2 — richer colors + denser props for
"দুই বউয়ের জন্য দুইটা মুরগি".

Color theme & density matched to real Bangladeshi references + the
reference atlas's prop density (shelves, jars, shutters, rugs, foliage) —
all geometry original SVG.

Outputs design/stage_atlas.svg — 8 stages (approval gate 2, revision 1).
"""
from __future__ import annotations

import math
import random
from pathlib import Path

INK = "#332f30"
SW = 2.5
OUT = Path(__file__).resolve().parent

# ---- richer palette (real-photo inspired) ---------------------------------
SKY = "#a8d0e4"
SKY_HI = "#c8e6f2"
GROUND = "#c9a570"
GROUND_D = "#b08a55"
DIRT = "#d8b888"
TIN = "#7f8f9a"
TIN_D = "#6a7a85"
TIN_L = "#93a4ae"
RUST = "#a8705a"
MUD = "#c4925e"
MUD_D = "#a87545"
CREAM = "#f5e0c0"
CREAM_D = "#e8cfa8"
PEACH = "#f2d9b0"
TEAL = "#3d7a7a"
TEAL_D = "#2f6363"
TEAL_L = "#5a9a96"
MAROON = "#8b3a3a"
MAROON_D = "#6e2c2c"
GOLD = "#d4a843"
WOOD = "#6b4f3a"
WOOD_L = "#8a6a4a"
WOOD_D = "#543c2c"
GREEN = "#4f8f3f"
GREEN_D = "#37682c"
GREEN_L = "#6aad4f"
PALM = "#3f7a3f"
CLAY = "#b5654a"
CLAY_D = "#984f3c"
CLAY_L = "#c97a5c"
RUG_RED = "#a84838"
RUG_CREAM = "#f0e2c0"
BLUE_WALL = "#7a9aaa"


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


def g(items):
    return "".join(items)


# ---- vegetation ------------------------------------------------------------
def tree(x, y, s=1.0, kind="mango"):
    out = [path(f"M{x - 7 * s} {y} L{x - 5 * s} {y - 55 * s} L{x + 5 * s} {y - 55 * s} L{x + 7 * s} {y} Z", WOOD_D)]
    if kind == "palm":
        out.append(line(f"M{x} {y} L{x} {y - 90 * s}", stroke=WOOD_D, sw=5 * s))
        for a in (-70, -40, -10, 20, 50, 80):
            ax = x + math.cos(math.radians(a)) * 48 * s
            ay = y - 90 * s + math.sin(math.radians(a)) * 22 * s
            out.append(path(
                f"M{x} {y - 90 * s} Q{(x + ax) / 2} {ay - 16 * s} {ax} {ay} "
                f"Q{(x + ax) / 2} {ay + 10 * s} {x} {y - 86 * s} Z",
                PALM if a % 40 else GREEN_D, sw=1.8))
    else:
        out.append(ell(x, y - 75 * s, 46 * s, 38 * s, GREEN))
        out.append(ell(x - 32 * s, y - 58 * s, 30 * s, 24 * s, GREEN_D, stroke="none"))
        out.append(ell(x + 34 * s, y - 60 * s, 28 * s, 22 * s, GREEN_D, stroke="none"))
        out.append(ell(x - 10 * s, y - 95 * s, 30 * s, 22 * s, GREEN_L, stroke="none"))
        out.append(ell(x + 18 * s, y - 88 * s, 24 * s, 18 * s, GREEN, stroke="none"))
        # fruit dots
        for fx, fy in ((x - 16, y - 70), (x + 12, y - 78), (x + 26, y - 62)):
            out.append(ell(fx, fy, 3.5, 3.5, "#e8c84a", sw=1))
    return "".join(out)


def bush(x, y, s=1.0):
    out = [
        ell(x, y - 14 * s, 30 * s, 18 * s, GREEN_D, stroke="none"),
        ell(x - 18 * s, y - 10 * s, 20 * s, 14 * s, GREEN, stroke="none"),
        ell(x + 18 * s, y - 10 * s, 20 * s, 14 * s, GREEN, stroke="none"),
        ell(x, y - 24 * s, 22 * s, 14 * s, GREEN_L, stroke="none"),
    ]
    out.append(ell(x, y - 12 * s, 30 * s, 16 * s, "none", sw=2))
    return "".join(out)


def grass_tuft(x, y, s=1.0):
    out = []
    for dx, dy, h in ((-8, 0, 18), (0, 0, 24), (8, 0, 16), (4, -2, 20)):
        out.append(line(f"M{x + dx * s} {y} Q{x + dx * s + 3} {y - h * s * 0.6} {x + dx * s + 5} {y - h * s}",
                        stroke=GREEN_D, sw=2.2 * s))
    return "".join(out)


def palm_small(x, y, s=0.7):
    return tree(x, y, s=s, kind="palm")


def foliage_corner(x, y, w, h, flip=False):
    """Dense foreground foliage for depth (bottom corners)."""
    out = []
    rng = random.Random(int(x * 7 + y))
    for i in range(14):
        px = x + rng.random() * w
        py = y + rng.random() * h
        r = 14 + rng.random() * 22
        col = (GREEN, GREEN_D, GREEN_L, PALM)[i % 4]
        out.append(ell(px, py, r, r * 0.75, col, stroke="none", extra='opacity="0.92"'))
    # outline cluster
    out.append(ell(x + w * 0.4, y + h * 0.5, w * 0.5, h * 0.55, "none", sw=2.2))
    return "".join(out)


# ---- building parts --------------------------------------------------------
def sky(w=640, h=360):
    return (
        rect(0, 0, w, h, SKY, stroke="none") +
        rect(0, 0, w, 90, SKY_HI, stroke="none")
    )


def ground(y=250, w=640, h=360, color=GROUND):
    out = [rect(0, y, w, h - y, color, stroke="none"),
           line(f"M0 {y} L{w} {y}", sw=2.2)]
    rng = random.Random(3)
    for _ in range(6):
        px, py = rng.random() * w, y + 20 + rng.random() * (h - y - 30)
        out.append(ell(px, py, 30 + rng.random() * 40, 8 + rng.random() * 6,
                       GROUND_D, stroke="none", extra='opacity="0.5"'))
    return "".join(out)


def tin_roof(x, y, w, h=52, rusty=True):
    out = [path(f"M{x} {y + h} L{x + 20} {y} L{x + w - 20} {y} L{x + w} {y + h} Z", TIN)]
    n = max(5, int(w // 24))
    for i in range(1, n):
        t = i / n
        x0 = x + 20 + t * (w - 40)
        x1 = x + t * w
        out.append(line(f"M{x0} {y + 3} L{x1} {y + h - 2}", stroke=TIN_D, sw=1.4))
    if rusty:
        rng = random.Random(int(x + w))
        for _ in range(max(3, w // 80)):
            px = x + 20 + rng.random() * (w - 40)
            py = y + 8 + rng.random() * (h - 16)
            out.append(ell(px, py, 10 + rng.random() * 14, 5 + rng.random() * 5,
                           RUST, stroke="none", extra='opacity="0.45"'))
    # ridge cap
    out.append(rect(x + 14, y - 5, w - 28, 10, TIN_D, sw=2, rx=3))
    out.append(line(f"M{x} {y + h} L{x + w} {y + h}", sw=2.4))
    return "".join(out)


def shutter_window(x, y, w, h, frame=TEAL, slats=True, open_=False):
    out = [rect(x, y, w, h, "#c8e0ea", sw=2, rx=1)]
    out.append(rect(x - 5, y - 5, w + 10, h + 10, frame, sw=2.5, rx=2))
    if slats:
        # brown shutter panel (half open)
        sh = h * 0.55 if open_ else h
        out.append(rect(x, y, w, sh, WOOD_L, sw=1.8))
        rows = max(3, int(sh // 10))
        for i in range(rows):
            yy = y + 4 + i * (sh - 6) / rows
            out.append(line(f"M{x + 2} {yy} L{x + w - 2} {yy}", stroke=WOOD_D, sw=1.3))
    # glass cross when partially open
    if open_:
        out.append(line(f"M{x + w / 2} {y + h * 0.55} L{x + w / 2} {y + h}", sw=1.6))
        out.append(line(f"M{x} {y + h * 0.78} L{x + w} {y + h * 0.78}", sw=1.6))
    return "".join(out)


def plain_window(x, y, w, h, frame=TEAL, bars=True, glow=None):
    fill = glow or "#d8eef5"
    out = [rect(x, y, w, h, fill, sw=2, rx=1)]
    out.append(rect(x - 5, y - 5, w + 10, h + 10, frame, sw=2.5, rx=2))
    if bars:
        out.append(line(f"M{x + w / 2} {y} L{x + w / 2} {y + h}", sw=1.8))
        out.append(line(f"M{x} {y + h / 2} L{x + w} {y + h / 2}", sw=1.8))
    return "".join(out)


def tin_wall(x, y, w, h, door=None, window=None, band=None):
    out = [rect(x, y, w, h, TIN_L, rx=1)]
    n = max(4, int(w // 20))
    for i in range(1, n):
        xi = x + i * w / n
        out.append(line(f"M{xi} {y + 2} L{xi} {y + h - 2}", stroke=TIN_D, sw=1.3))
    if band:
        out.append(rect(x, y + h * 0.15, w, 14, band, sw=1.5))
    if window:
        wx, wy, ww, wh = window
        out.append(shutter_window(x + wx, y + wy, ww, wh))
    if door:
        dx, dy, dw, dh = door
        out.append(rect(x + dx, y + dy, dw, dh, TEAL_D, rx=2))
        out.append(line(f"M{x + dx + dw / 2} {y + dy + 3} L{x + dx + dw / 2} {y + dy + dh - 3}",
                        stroke=TEAL, sw=2))
        out.append(rect(x + dx + 6, y + dy + 8, dw - 12, dh * 0.3, "#2a4f4f", sw=1.4, rx=1))
        out.append(ell(x + dx + dw / 2 - 7, y + dy + dh / 2 + 6, 3, 3, GOLD, sw=1))
    return "".join(out)


def plaster_wall(x, y, w, h, base=CREAM, band=None):
    out = [rect(x, y, w, h, base, stroke="none")]
    out.append(rect(x, y, w, 16, band or CREAM_D, stroke="none"))
    out.append(line(f"M{x} {y + 16} L{x + w} {y + 16}", stroke=INK, sw=1.6))
    out.append(rect(x, y, w, h, "none", sw=0))
    # subtle plaster spots
    rng = random.Random(int(x + y + w))
    for _ in range(5):
        px = x + rng.random() * w
        py = y + 30 + rng.random() * (h - 50)
        out.append(ell(px, py, 16 + rng.random() * 20, 8 + rng.random() * 8,
                       CREAM_D, stroke="none", extra='opacity="0.4"'))
    return "".join(out)


def brick_base(x, y, w, h=28):
    out = [rect(x, y, w, h, "#a85c48", sw=1.8)]
    rows = 2
    for r in range(1, rows):
        yy = y + r * h / rows
        out.append(line(f"M{x} {yy} L{x + w} {yy}", stroke="#8a4838", sw=1.4))
    cols = max(4, w // 40)
    for c in range(cols):
        xx = x + c * w / cols + (w / cols / 2 if c % 2 else 0)
        if x < xx < x + w:
            out.append(line(f"M{xx} {y} L{xx} {y + h}", stroke="#8a4838", sw=1.2))
    return "".join(out)


def bamboo_fence(x0, x1, y, h=40):
    out = []
    x = x0
    while x <= x1:
        out.append(rect(x, y - h, 7, h, "#c9a86a", sw=1.6, rx=2))
        out.append(line(f"M{x + 1} {y - h + 6} L{x + 5} {y - h + 6}", stroke="#a8884a", sw=1))
        x += 16
    out.append(line(f"M{x0} {y - h + 8} L{x1} {y - h + 8}", stroke=WOOD, sw=3))
    out.append(line(f"M{x0} {y - 14} L{x1} {y - 14}", stroke=WOOD, sw=3))
    return "".join(out)


def clothesline(x0, x1, y, sag=14):
    out = [line(f"M{x0} {y} Q{(x0 + x1) / 2} {y + sag} {x1} {y}", stroke="#7a756c", sw=2)]
    # sari
    sx = x0 + (x1 - x0) * 0.18
    out.append(path(f"M{sx} {y + 4} L{sx + 44} {y + 7} L{sx + 40} {y + 78} L{sx + 5} {y + 74} Z", MAROON))
    out.append(line(f"M{sx + 5} {y + 68} L{sx + 40} {y + 72}", stroke=GOLD, sw=3.5))
    out.append(line(f"M{sx + 6} {y + 14} L{sx + 42} {y + 17}", stroke=GOLD, sw=2))
    # lungi / cloth
    cx = x0 + (x1 - x0) * 0.55
    out.append(path(f"M{cx} {y + 6} L{cx + 50} {y + 4} L{cx + 52} {y + 64} L{cx + 2} {y + 66} Z", TEAL))
    for i in range(1, 4):
        yy = y + 8 + i * 14
        out.append(line(f"M{cx + 2} {yy} L{cx + 51} {yy - 1}", stroke=TEAL_D, sw=1.4))
    # small towel
    tx = x0 + (x1 - x0) * 0.85
    out.append(path(f"M{tx} {y + 4} L{tx + 28} {y + 5} L{tx + 27} {y + 42} L{tx + 1} {y + 41} Z", GOLD))
    return "".join(out)


# ---- props -----------------------------------------------------------------
def shelf_with_jars(x, y, w, n=5):
    out = [rect(x, y, w, 10, WOOD_L, sw=2)]
    out.append(line(f"M{x + 6} {y + 10} L{x + 6} {y + 22}", sw=2.5))
    out.append(line(f"M{x + w - 6} {y + 10} L{x + w - 6} {y + 22}", sw=2.5))
    rng = random.Random(int(x + w))
    jar_cols = ["#c97a5c", "#5a9a96", "#d4a843", "#8b3a3a", "#7a9aaa", "#b5654a"]
    lid_cols = [MAROON, TEAL, GOLD, WOOD_D, MAROON, TEAL]
    step = w / (n + 0.5)
    for i in range(n):
        jx = x + step * (i + 0.5)
        jw = 14 + rng.random() * 8
        jh = 22 + rng.random() * 14
        col = jar_cols[i % len(jar_cols)]
        # jar body
        out.append(path(
            f"M{jx - jw / 2} {y - jh + 6} Q{jx - jw / 2 - 3} {y - 4} {jx} {y - 2} "
            f"Q{jx + jw / 2 + 3} {y - 4} {jx + jw / 2} {y - jh + 6} "
            f"Q{jx} {y - jh} {jx - jw / 2} {y - jh + 6} Z", col))
        out.append(rect(jx - jw / 2 - 2, y - jh, jw + 4, 8, lid_cols[i % len(lid_cols)], sw=1.6, rx=2))
        # label
        out.append(rect(jx - 6, y - jh * 0.55, 12, 8, RUG_CREAM, sw=1, rx=1))
    return "".join(out)


def rug(x, y, w, h, base=RUG_CREAM, border=RUG_RED):
    out = [rect(x, y, w, h, base, rx=3)]
    out.append(rect(x + 5, y + 5, w - 10, h - 10, "none", sw=2))
    out.append(rect(x + 10, y + 10, w - 20, h - 20, "none", border, sw=3.5))
    # diamond motifs
    cols = max(3, int(w // 50))
    for i in range(cols):
        cx = x + 20 + i * (w - 40) / max(1, cols - 1)
        cy = y + h / 2
        s = min(10, h * 0.2)
        out.append(path(f"M{cx} {cy - s} L{cx + s} {cy} L{cx} {cy + s} L{cx - s} {cy} Z",
                        "none", border, 2))
    return "".join(out)


def mat_plain(x, y, w, h):
    out = [rect(x, y, w, h, "#e0c98a", rx=3)]
    for i in range(1, 7):
        yy = y + i * h / 7
        out.append(line(f"M{x} {yy} L{x + w} {yy}", stroke="#c9b06a", sw=1.2))
    out.append(rect(x, y, w, h, "none", rx=3, sw=2))
    return "".join(out)


def mat_rice(x, y, w=190, h=72):
    out = [mat_plain(x, y, w, h)]
    rng = random.Random(11)
    for _ in range(55):
        rx = x + 8 + rng.random() * (w - 16)
        ry = y + 6 + rng.random() * (h - 12)
        out.append(ell(rx, ry, 3.2, 1.7, "#faf5e6", sw=0.8))
    return "".join(out)


def clay_jug(x, y, s=1.0, col=CLAY):
    out = [path(
        f"M{x - 17 * s} {y - 10 * s} Q{x - 24 * s} {y + 12 * s} {x} {y + 16 * s} "
        f"Q{x + 24 * s} {y + 12 * s} {x + 17 * s} {y - 10 * s} "
        f"Q{x + 11 * s} {y - 20 * s} {x} {y - 20 * s} Q{x - 11 * s} {y - 20 * s} {x - 17 * s} {y - 10 * s} Z", col)]
    out.append(ell(x, y - 20 * s, 10 * s, 4.5 * s, CLAY_D))
    out.append(line(f"M{x - 20 * s} {y + 2 * s} Q{x} {y + 12 * s} {x + 20 * s} {y + 2 * s}",
                    stroke=CLAY_D, sw=2))
    return "".join(out)


def pot_stack(x, y, s=1.0):
    out = [clay_jug(x, y, s=1.1 * s)]
    out.append(clay_jug(x + 30 * s, y + 4 * s, s=0.8 * s, col=CLAY_L))
    out.append(clay_jug(x - 26 * s, y + 6 * s, s=0.65 * s, col="#c98a5c"))
    return "".join(out)


def handi(x, y, s=1.0, big=True):
    w = 48 * s if big else 34 * s
    h = 44 * s if big else 32 * s
    out = [path(
        f"M{x - w * 0.55} {y - h * 0.7} Q{x - w} {y - h * 0.2} {x - w * 0.75} {y} "
        f"Q{x} {y + h * 0.3} {x + w * 0.75} {y} "
        f"Q{x + w} {y - h * 0.2} {x + w * 0.55} {y - h * 0.7} Z", CLAY)]
    out.append(ell(x, y - h * 0.72, w * 0.55, h * 0.16, CLAY_D))
    out.append(ell(x, y - h * 0.72, w * 0.34, h * 0.09, "#3a2e28", sw=1.5))
    out.append(line(f"M{x - w * 0.85} {y - h * 0.12} Q{x} {y + h * 0.14} {x + w * 0.85} {y - h * 0.12}",
                    stroke=CLAY_D, sw=2.5))
    # handles
    out.append(line(f"M{x - w * 0.7} {y - h * 0.35} q{-8} {6} {-4} {14}", stroke=CLAY_D, sw=3))
    out.append(line(f"M{x + w * 0.7} {y - h * 0.35} q{8} {6} {4} {14}", stroke=CLAY_D, sw=3))
    return "".join(out)


def clay_stove(x, y, s=1.0):
    out = [ell(x, y, 54 * s, 22 * s, MUD_D, sw=2)]
    out.append(path(
        f"M{x - 54 * s} {y} Q{x - 50 * s} {y - 36 * s} {x} {y - 38 * s} "
        f"Q{x + 50 * s} {y - 36 * s} {x + 54 * s} {y} "
        f"Q{x + 30 * s} {y + 13 * s} {x} {y + 13 * s} "
        f"Q{x - 30 * s} {y + 13 * s} {x - 54 * s} {y} Z", MUD))
    out.append(path(
        f"M{x - 24 * s} {y - 4 * s} Q{x} {y + 10 * s} {x + 24 * s} {y - 4 * s} "
        f"Q{x} {y - 16 * s} {x - 24 * s} {y - 4 * s} Z", "#3a2e28"))
    for ang in (-42, 0, 42):
        px = x + math.sin(math.radians(ang)) * 36 * s
        py = y - 32 * s + (1 - math.cos(math.radians(ang))) * 6 * s
        out.append(path(f"M{px - 8 * s} {py + 9 * s} L{px} {py - 11 * s} L{px + 8 * s} {py + 9 * s} Z", MUD_D))
    return "".join(out)


def fire_glow(x, y, s=1.0):
    return (ell(x, y, 40 * s, 24 * s, "#f0a050", stroke="none", extra='opacity="0.55"') +
            ell(x, y - 4 * s, 22 * s, 15 * s, "#f5d080", stroke="none", extra='opacity="0.75"'))


def smoke(x, y, s=1.0):
    return line(
        f"M{x} {y} Q{x - 12 * s} {y - 26 * s} {x + 4 * s} {y - 48 * s} "
        f"Q{x + 18 * s} {y - 68 * s} {x + 2 * s} {y - 92 * s}",
        stroke="#a8a8a8", sw=6 * s, extra='opacity="0.4"')


def charpai(x, y, s=1.0):
    w, h = 150 * s, 52 * s
    out = [rect(x - w / 2, y - h, w, h * 0.55, WOOD_L, rx=4)]
    # weave pattern
    for i in range(1, 7):
        xi = x - w / 2 + i * w / 7
        out.append(line(f"M{xi} {y - h} L{xi} {y - h * 0.45}", stroke="#d4b57a", sw=2.2))
    for i in range(1, 3):
        yi = y - h + i * h * 0.55 / 3
        out.append(line(f"M{x - w / 2} {yi} L{x + w / 2} {yi}", stroke="#d4b57a", sw=2.2))
    # blanket folded on cot
    out.append(rect(x - w * 0.3, y - h - 8, w * 0.35, 14, MAROON, sw=1.8, rx=2))
    out.append(line(f"M{x - w * 0.3} {y - h - 1} L{x + w * 0.05} {y - h - 1}", stroke=GOLD, sw=2))
    for sx in (-1, 1):
        lx = x + sx * (w / 2 - 8 * s)
        out.append(line(f"M{lx} {y - h * 0.45} L{lx} {y}", sw=3.8))
        out.append(line(f"M{lx - 7 * s} {y} L{lx + 7 * s} {y}", sw=3))
    return "".join(out)


def almirah(x, y, s=1.0):
    w, h = 74 * s, 128 * s
    out = [rect(x - w / 2, y - h, w, h, "#4f7f8f", rx=3)]
    out.append(line(f"M{x} {y - h + 4} L{x} {y - 4}", sw=2.2))
    out.append(rect(x - w / 2 + 6, y - h + 8, w - 12, h * 0.32, "#6a9aaa", sw=1.5, rx=2))
    # mirror reflection stripe
    out.append(path(f"M{x - w / 2 + 10} {y - h + 14} L{x - w / 2 + 22} {y - h + 14} "
                    f"L{x - w / 2 + 10} {y - h + 40} Z", "#b8d8e0", sw=1))
    out.append(ell(x - 9, y - h * 0.45, 3.5, 3.5, GOLD, sw=1.2))
    out.append(ell(x + 9, y - h * 0.45, 3.5, 3.5, GOLD, sw=1.2))
    # legs
    out.append(line(f"M{x - w / 2 + 6} {y} L{x - w / 2 + 6} {y + 8}", sw=3))
    out.append(line(f"M{x + w / 2 - 6} {y} L{x + w / 2 - 6} {y + 8}", sw=3))
    return "".join(out)


def wall_clock(x, y, s=1.0):
    out = [ell(x, y, 24 * s, 24 * s, RUG_CREAM)]
    out.append(ell(x, y, 24 * s, 24 * s, "none", sw=2.8))
    out.append(ell(x, y, 18 * s, 18 * s, "none", sw=1.2))
    out.append(line(f"M{x} {y} L{x} {y - 11 * s}", sw=2.2))
    out.append(line(f"M{x} {y} L{x + 9 * s} {y + 5 * s}", sw=2.2))
    out.append(ell(x, y, 2.5 * s, 2.5 * s, INK, sw=0))
    return "".join(out)


def photo_frame(x, y, s=1.0):
    out = [rect(x - 18 * s, y - 22 * s, 36 * s, 44 * s, WOOD, rx=2)]
    out.append(rect(x - 12 * s, y - 16 * s, 24 * s, 32 * s, "#c5d5c0", sw=1.5))
    out.append(ell(x, y - 4 * s, 6.5 * s, 7.5 * s, "#a9714c", sw=1.2))
    out.append(path(f"M{x - 10 * s} {y + 13 * s} Q{x} {y + 2 * s} {x + 10 * s} {y + 13 * s} Z",
                    "#5a7f8a", sw=1.2))
    # gold inner edge
    out.append(rect(x - 15 * s, y - 19 * s, 30 * s, 38 * s, "none", stroke=GOLD, sw=1.2))
    return "".join(out)


def calendar(x, y, s=1.0):
    out = [rect(x - 28 * s, y - 34 * s, 56 * s, 68 * s, RUG_CREAM, rx=2)]
    out.append(rect(x - 28 * s, y - 34 * s, 56 * s, 20 * s, MAROON, rx=2))
    # bangla-ish header mark
    out.append(line(f"M{x - 16 * s} {y - 24 * s} L{x + 16 * s} {y - 24 * s}", stroke=RUG_CREAM, sw=2.5))
    # date grid
    for r in range(3):
        for c in range(4):
            out.append(rect(x - 20 * s + c * 11 * s, y - 8 * s + r * 12 * s, 8 * s, 8 * s,
                            "none", stroke="#8a857c", sw=1))
    out.append(line(f"M{x - 24 * s} {y + 26 * s} L{x + 24 * s} {y + 26 * s}", stroke=INK, sw=1.4))
    return "".join(out)


def hanging_pot_rack(x, y, n=3):
    out = [line(f"M{x - 60} {y} L{x + 60} {y}", stroke=WOOD_D, sw=4)]
    for i in range(n):
        px = x - 40 + i * 40
        out.append(line(f"M{px} {y} L{px} {y + 16}", stroke="#7a756c", sw=1.8))
        out.append(path(f"M{px - 14} {y + 16} Q{px} {y + 40} {px + 14} {y + 16} Z", TIN_L))
        out.append(ell(px, y + 16, 14, 5, TIN_D, sw=1.5))
    return "".join(out)


def basket(x, y, s=1.0):
    out = [path(f"M{x - 26 * s} {y - 8 * s} Q{x - 30 * s} {y + 16 * s} {x} {y + 18 * s} "
                f"Q{x + 30 * s} {y + 16 * s} {x + 26 * s} {y - 8 * s} Z", "#c9a86a")]
    for i in range(1, 4):
        yy = y - 8 * s + i * 7 * s
        out.append(line(f"M{x - 27 * s} {yy} Q{x} {yy + 5 * s} {x + 27 * s} {yy}",
                        stroke="#a8884a", sw=1.4))
    out.append(ell(x, y - 8 * s, 26 * s, 8 * s, "#d4b57a", sw=1.8))
    return "".join(out)


def chicken(x, y, s=1.0, color="#e8dcc0"):
    out = [ell(x, y - 14 * s, 18 * s, 13 * s, color)]
    out.append(ell(x + 14 * s, y - 26 * s, 8.5 * s, 8.5 * s, color))
    out.append(path(f"M{x + 12 * s} {y - 34 * s} L{x + 15 * s} {y - 41 * s} L{x + 18 * s} {y - 34 * s} Z",
                    "#c0392b"))
    out.append(path(f"M{x + 22 * s} {y - 26 * s} L{x + 29 * s} {y - 24 * s} L{x + 22 * s} {y - 22 * s} Z",
                    GOLD))
    out.append(f'<circle cx="{x + 16 * s}" cy="{y - 27 * s}" r="{1.8 * s}" fill="{INK}"/>')
    out.append(line(f"M{x - 4 * s} {y - 4 * s} L{x - 5 * s} {y + 5 * s}", sw=2))
    out.append(line(f"M{x + 6 * s} {y - 4 * s} L{x + 7 * s} {y + 5 * s}", sw=2))
    out.append(path(f"M{x - 16 * s} {y - 18 * s} Q{x - 30 * s} {y - 30 * s} {x - 22 * s} {y - 6 * s} Z",
                    color))
    # wing line
    out.append(line(f"M{x - 6 * s} {y - 16 * s} Q{x + 4 * s} {y - 10 * s} {x + 10 * s} {y - 16 * s}",
                    stroke="#c9b89a", sw=1.4))
    return "".join(out)


def sewing_machine(x, y, s=1.0):
    out = [rect(x - 76 * s, y - 12 * s, 152 * s, 14 * s, WOOD_L, rx=3)]
    out.append(rect(x - 76 * s, y - 12 * s, 152 * s, 5, "#a8885a", sw=0, rx=2))
    out.append(line(f"M{x - 64 * s} {y + 2} L{x - 58 * s} {y + 44 * s}", sw=4.5))
    out.append(line(f"M{x + 64 * s} {y + 2} L{x + 58 * s} {y + 44 * s}", sw=4.5))
    out.append(line(f"M{x - 70 * s} {y + 20 * s} L{x + 70 * s} {y + 20 * s}", sw=3))
    # machine
    out.append(path(
        f"M{x - 42 * s} {y - 12 * s} L{x - 42 * s} {y - 50 * s} "
        f"Q{x - 42 * s} {y - 62 * s} {x - 10 * s} {y - 62 * s} "
        f"L{x + 32 * s} {y - 62 * s} Q{x + 50 * s} {y - 62 * s} {x + 50 * s} {y - 46 * s} "
        f"L{x + 50 * s} {y - 30 * s} L{x + 22 * s} {y - 30 * s} "
        f"L{x + 22 * s} {y - 42 * s} L{x - 10 * s} {y - 42 * s} "
        f"L{x - 10 * s} {y - 12 * s} Z", "#2c2a28"))
    # gold decals
    out.append(line(f"M{x - 36 * s} {y - 50 * s} L{x - 14 * s} {y - 50 * s}", stroke=GOLD, sw=2))
    out.append(line(f"M{x - 36 * s} {y - 44 * s} L{x - 20 * s} {y - 44 * s}", stroke=GOLD, sw=1.5))
    out.append(ell(x + 56 * s, y - 48 * s, 13 * s, 13 * s, "#4a4644"))
    out.append(ell(x + 56 * s, y - 48 * s, 4.5 * s, 4.5 * s, GOLD, sw=1.2))
    # fabric under needle
    out.append(rect(x + 4 * s, y - 18 * s, 40 * s, 8 * s, TEAL, sw=1.5, rx=1))
    # thread spool
    out.append(rect(x - 6 * s, y - 76 * s, 13 * s, 16 * s, "#c0392b", sw=1.6, rx=2))
    out.append(line(f"M{x - 0 * s} {y - 60 * s} L{x + 10 * s} {y - 40 * s}", stroke="#e8e0d0", sw=1))
    return "".join(out)


def hospital_bed(x, y, s=1.0):
    w = 170 * s
    out = [rect(x - w / 2, y - 38 * s, w, 20 * s, "#d8e8ec", rx=4)]
    out.append(rect(x - w / 2, y - 54 * s, 32 * s, 22 * s, RUG_CREAM, rx=4))
    # blanket
    out.append(path(f"M{x - w / 2 + 30 * s} {y - 38 * s} L{x + w / 2} {y - 38 * s} "
                    f"L{x + w / 2} {y - 18 * s} L{x - w / 2 + 30 * s} {y - 18 * s} Z",
                    "#8fb8c4"))
    out.append(line(f"M{x - w / 2 + 50 * s} {y - 30 * s} L{x + w / 2 - 10 * s} {y - 30 * s}",
                    stroke="#6a9aaa", sw=2))
    # frame
    out.append(line(f"M{x - w / 2} {y - 18 * s} L{x - w / 2} {y + 20 * s}", sw=4.5))
    out.append(line(f"M{x + w / 2} {y - 18 * s} L{x + w / 2} {y + 20 * s}", sw=4.5))
    out.append(line(f"M{x - w / 2} {y + 20 * s} L{x + w / 2} {y + 20 * s}", sw=4.5))
    out.append(line(f"M{x - w / 2} {y - 38 * s} L{x - w / 2} {y - 66 * s}", sw=4.5))
    out.append(line(f"M{x - w / 2 - 10 * s} {y - 66 * s} L{x - w / 2 + 10 * s} {y - 66 * s}", sw=4.5))
    # wheels
    out.append(ell(x - w / 2 + 8 * s, y + 26 * s, 6 * s, 6 * s, "#5a5a5a"))
    out.append(ell(x + w / 2 - 8 * s, y + 26 * s, 6 * s, 6 * s, "#5a5a5a"))
    return "".join(out)


def iv_stand(x, y, s=1.0):
    out = [line(f"M{x} {y} L{x} {y - 120 * s}", sw=3.2)]
    out.append(line(f"M{x - 16 * s} {y} L{x + 16 * s} {y}", sw=3.2))
    out.append(ell(x, y - 128 * s, 13 * s, 17 * s, "#c8e8f0"))
    out.append(rect(x - 5 * s, y - 134 * s, 10 * s, 8 * s, "#9ac8d8", sw=1.4, rx=1))
    out.append(line(f"M{x} {y - 111 * s} L{x} {y - 74 * s}", stroke="#7eb8d8", sw=1.6))
    out.append(ell(x, y - 74 * s, 4 * s, 5 * s, "#7eb8d8", sw=1.2))
    return "".join(out)


def lamp_glow(x, y, r=80):
    return ell(x, y, r, r * 0.7, "#f5e6b0", stroke="none", extra='opacity="0.38"')


def scale_hanging(x, y):
    out = [line(f"M{x} {y - 96} L{x} {y - 42}", sw=2.2)]
    out.append(ell(x, y - 102, 7, 7, GOLD, sw=1.6))
    out.append(line(f"M{x - 54} {y - 42} L{x + 54} {y - 42}", sw=3.2))
    out.append(ell(x, y - 42, 6.5, 6.5, INK, sw=1))
    for sx in (-1, 1):
        px = x + sx * 50
        out.append(line(f"M{px} {y - 42} L{px} {y - 18}", sw=1.6))
        out.append(path(f"M{px - 24} {y - 18} Q{px} {y - 2} {px + 24} {y - 18} Z", TIN_L))
        out.append(line(f"M{px - 24} {y - 18} L{px + 24} {y - 18}", sw=1.6))
    return "".join(out)


def cage(x, y, w, h):
    out = [rect(x, y, w, h, "none", sw=2.4, rx=3)]
    for i in range(1, 6):
        out.append(line(f"M{x + i * w / 6} {y} L{x + i * w / 6} {y + h}", stroke=INK, sw=1.5))
    for j in range(1, 3):
        out.append(line(f"M{x} {y + j * h / 3} L{x + w} {y + j * h / 3}", stroke=INK, sw=1.5))
    out.append(rect(x, y, w, h, "none", sw=2.4, rx=3))
    return "".join(out)


def wall_shelf_kitchen(x, y, w):
    """Double shelf with jars + plates (reference-style density)."""
    out = [rect(x, y, w, 11, WOOD_L, sw=2)]
    out.append(rect(x, y + 46, w, 11, WOOD_L, sw=2))
    # brackets
    for bx in (x + 8, x + w - 8):
        out.append(line(f"M{bx} {y + 11} L{bx} {y + 24}", sw=2.5))
        out.append(line(f"M{bx} {y + 57} L{bx} {y + 68}", sw=2.5))
    out.append(shelf_with_jars(x + 4, y, w - 8, n=5))
    # plates on lower shelf
    n = max(3, w // 50)
    for i in range(n):
        px = x + 24 + i * (w - 48) / max(1, n - 1)
        out.append(ell(px, y + 42, 16, 7, RUG_CREAM, sw=1.6))
        out.append(ell(px, y + 40, 10, 4, "#e8d8b0", sw=1))
    return "".join(out)


def floor_stove_area(x, y):
    """Stove + fire + pots cluster for kitchen floor."""
    out = [fire_glow(x, y + 4, s=1.1)]
    out.append(clay_stove(x, y + 8, s=1.15))
    out.append(handi(x, y - 28, s=1.15, big=True))
    out.append(smoke(x + 8, y - 70, s=1.1))
    out.append(clay_stove(x + 120, y + 18, s=0.72))
    out.append(handi(x + 120, y - 4, s=0.7, big=False))
    out.append(line(f"M{x - 60} {y + 34} L{x - 18} {y + 42}", stroke=WOOD, sw=6))
    out.append(line(f"M{x - 55} {y + 44} L{x - 12} {y + 36}", stroke=WOOD_L, sw=5))
    return "".join(out)


# ---- stages ----------------------------------------------------------------
def stage_kitchen_eid():
    out = [rect(0, 0, 640, 360, "none", stroke="none")]
    # mud wall + plaster band + brick base
    out.append(plaster_wall(0, 0, 640, 250, base=MUD, band=MUD_D))
    out.append(rect(0, 0, 640, 36, "#a87545", stroke="none"))
    out.append(line("M0 36 L640 36", sw=1.8))
    out.append(brick_base(0, 222, 640, 30))
    out.append(rect(0, 250, 640, 110, "#b89568", stroke="none"))
    out.append(line("M0 250 L640 250", sw=2.2))
    # window + light shaft
    out.append(plain_window(448, 56, 110, 92, frame=TEAL, glow="#e8f6fa"))
    out.append(path("M448 148 L558 148 L520 250 L410 250 Z", fill="#f5ecc8",
                    stroke="none", extra='opacity="0.32"'))
    # shutter accent
    out.append(rect(443, 51, 120, 10, TEAL_D, sw=2, rx=2))
    # double shelf with jars + plates (density!)
    out.append(wall_shelf_kitchen(36, 58, 240))
    # hanging pot rack
    out.append(hanging_pot_rack(330, 48, n=3))
    # calendar + photo on wall
    out.append(calendar(590, 90, s=0.75))
    out.append(photo_frame(400, 90, s=0.8))
    # floor mat
    out.append(rug(48, 286, 210, 56))
    # stove cluster (THE motif)
    out.append(floor_stove_area(430, 300))
    # pot stack + jug + basket
    out.append(pot_stack(40, 330, s=0.85))
    out.append(clay_jug(290, 330, s=1.0))
    out.append(basket(340, 336, s=0.8))
    # water filter / jar corner
    out.append(clay_jug(610, 336, s=1.2, col="#5a9a96"))
    # broom leaning
    out.append(line("M620 250 L632 160", stroke="#c9a86a", sw=4))
    out.append(path("M626 165 Q636 140 644 158 Q636 170 628 176 Z", "#d4b57a", sw=1.6))
    # floor shadow
    out.append(line("M0 356 L640 356", stroke=MUD_D, sw=3))
    return "".join(out)


def stage_courtyard_rice():
    out = [sky()]
    # layered trees
    out.append(tree(70, 252, s=1.35))
    out.append(tree(590, 246, s=1.55))
    out.append(palm_small(500, 250, s=0.85))
    out.append(bush(30, 258, s=0.9))
    out.append(bush(620, 256, s=1.0))
    out.append(ground(248))
    # tin house with rusty roof + teal door + shutter window
    out.append(tin_roof(80, 92, 400, h=56))
    out.append(tin_wall(100, 148, 360, 100, door=(36, 18, 74, 82), window=(170, 22, 76, 56)))
    out.append(brick_base(100, 236, 360, 14))
    out.append(rect(90, 244, 380, 14, MUD_D, rx=2))
    # side lean-to extension
    out.append(tin_roof(460, 150, 130, h=34, rusty=False))
    out.append(rect(470, 184, 110, 62, TIN_L, sw=2))
    out.append(line("M480 184 L480 246", stroke=TIN_D, sw=1.4))
    out.append(line("M510 184 L510 246", stroke=TIN_D, sw=1.4))
    out.append(line("M540 184 L540 246", stroke=TIN_D, sw=1.4))
    # clothesline
    out.append(line("M130 64 L130 150", stroke=WOOD_L, sw=3.5))
    out.append(line("M430 64 L430 150", stroke=WOOD_L, sw=3.5))
    out.append(clothesline(130, 430, 64))
    # bamboo fence
    out.append(bamboo_fence(470, 630, 258, h=42))
    # rice mat (hero prop)
    out.append(mat_rice(280, 278, 210, 78))
    # pots cluster near door
    out.append(pot_stack(125, 310, s=0.9))
    out.append(basket(220, 330, s=0.85))
    # hens pecking (life!)
    out.append(chicken(520, 320, s=0.8, color="#e8dcc0"))
    out.append(chicken(560, 332, s=0.65, color="#c4784a"))
    # sun + birds
    out.append(ell(560, 46, 30, 30, "#f5e6a0", sw=2.2))
    for bx, by in ((180, 50), (210, 62), (240, 48)):
        out.append(line(f"M{bx - 9} {by} Q{bx} {by - 9} {bx + 9} {by}", sw=2))
    # foreground grass
    out.append(grass_tuft(40, 350, s=1.1))
    out.append(grass_tuft(600, 348, s=1.2))
    return "".join(out)


def stage_veranda_day():
    out = [rect(0, 0, 640, 360, "none", stroke="none")]
    # plaster walls with color band
    out.append(plaster_wall(0, 0, 640, 258, base=PEACH, band="#e0c090"))
    # tiled floor hint
    out.append(rect(0, 258, 640, 102, "#c9a570", stroke="none"))
    out.append(line("M0 258 L640 258", sw=2.5))
    for i in range(0, 640, 64):
        out.append(line(f"M{i} 258 L{i - 20} 360", stroke="#b8956a", sw=1.2))
    for yy in (290, 324):
        out.append(line(f"M0 {yy} L640 {yy}", stroke="#b8956a", sw=1.2))
    # roof beam + posts
    out.append(rect(36, 26, 568, 20, WOOD, rx=2))
    out.append(rect(36, 26, 568, 6, WOOD_D, sw=0, rx=2))
    for px in (74, 566):
        out.append(rect(px - 13, 44, 26, 214, WOOD_L, rx=3))
        out.append(rect(px - 19, 40, 38, 15, WOOD, rx=2))
        out.append(rect(px - 13, 140, 26, 10, WOOD_D, sw=1.4))
    # shutter window (teal) + plain window
    out.append(shutter_window(128, 96, 124, 96, frame=TEAL, open_=True))
    # door to interior (rich wood)
    out.append(rect(408, 86, 104, 172, TEAL_D, rx=2))
    out.append(rect(414, 92, 92, 74, "#2a4f4f", sw=1.6, rx=1))
    out.append(rect(414, 172, 92, 80, "#2a4f4f", sw=1.6, rx=1))
    out.append(line("M460 92 L460 252", stroke=TEAL, sw=2))
    out.append(ell(446, 170, 4, 4, GOLD, sw=1.2))
    out.append(ell(474, 170, 4, 4, GOLD, sw=1.2))
    # wall items cluster
    out.append(calendar(290, 116, s=0.9))
    out.append(wall_clock(360, 112, s=0.95))
    out.append(photo_frame(548, 124, s=1.0))
    out.append(photo_frame(596, 130, s=0.75))
    # hanging shelf with small items
    out.append(rect(250, 170, 120, 9, WOOD_L, sw=1.8))
    out.append(basket(275, 168, s=0.45))
    out.append(clay_jug(320, 166, s=0.5, col=TEAL_L))
    out.append(rect(348, 154, 18, 14, MAROON, sw=1.4, rx=2))
    # charpai with blanket
    out.append(charpai(240, 312, s=1.2))
    # rug under front
    out.append(rug(400, 296, 160, 50))
    # jugs + plant
    out.append(clay_jug(575, 330, s=1.15))
    out.append(path("M88 328 L100 292 L144 292 L156 328 Z", CLAY))
    out.append(bush(122, 292, s=0.7))
    out.append(basket(190, 340, s=0.7))
    # cat sleeping? small hen
    out.append(chicken(480, 344, s=0.7, color="#f0e6d0"))
    return "".join(out)


def stage_dining_evening():
    out = [rect(0, 0, 640, 360, "none", stroke="none")]
    # warm dim interior
    out.append(rect(0, 0, 640, 250, "#8a6a48", stroke="none"))
    out.append(rect(0, 0, 640, 54, "#7a5c3e", stroke="none"))
    out.append(line("M0 54 L640 54", sw=1.8))
    # window night with moon
    out.append(plain_window(478, 54, 116, 88, frame=TEAL_D, glow="#3d5a6e"))
    out.append(ell(566, 76, 15, 15, "#f5e6a0", sw=1.8))
    out.append(ell(560, 72, 13, 13, "#3d5a6e", stroke="none"))  # crescent bite
    out.append(f'<circle cx="568" cy="74" r="13" fill="#f5e6a0" stroke="{INK}" stroke-width="1.6"/>')
    out.append(ell(562, 70, 11, 11, "#3d5a6e", stroke="none", extra='opacity="0.0"'))
    # stars
    for sx, sy in ((500, 64), (520, 90), (545, 110)):
        out.append(f'<circle cx="{sx}" cy="{sy}" r="2" fill="#f5e6a0"/>')
    # floor + big rug
    out.append(rect(0, 250, 640, 110, "#9a7a52", stroke="none"))
    out.append(line("M0 250 L640 250", sw=2.5))
    out.append(rug(50, 268, 540, 80, base="#d4b888", border=MAROON))
    # hanging lamp + glow
    out.append(line("M320 0 L320 74", sw=2.2))
    out.append(path("M296 74 Q320 108 344 74 Z", GOLD))
    out.append(ell(320, 82, 9, 6, "#f5e6a0", sw=1.6))
    out.append(lamp_glow(320, 250, r=170))
    # closed door (Jahanara) with frame
    out.append(rect(56, 48, 96, 158, WOOD, rx=2))
    out.append(rect(62, 54, 84, 66, WOOD_L, sw=1.6, rx=1))
    out.append(rect(62, 128, 84, 72, WOOD_L, sw=1.6, rx=1))
    out.append(line("M104 54 L104 200", stroke=WOOD_D, sw=2))
    out.append(ell(94, 128, 4, 4, GOLD, sw=1.2))
    out.append(rect(50, 42, 108, 170, "none", sw=3))
    # calendar beside door
    out.append(calendar(180, 100, s=0.7))
    # TWO handis — big & small (story motif)
    out.append(handi(240, 308, s=1.35, big=True))
    out.append(handi(410, 318, s=0.9, big=False))
    # plates with food
    for px, py in ((155, 326), (330, 330), (500, 322)):
        out.append(ell(px, py, 32, 13, RUG_CREAM))
        out.append(ell(px, py - 2, 19, 8, "#e8d8b0", sw=1.2))
        out.append(ell(px, py - 3, 8, 4, "#c97a5c", sw=1))  # food bit
    # small bowl of rice
    out.append(ell(560, 336, 22, 10, RUG_CREAM))
    out.append(ell(560, 333, 14, 6, "#faf5e6", sw=1.2))
    # stool + jug
    out.append(rect(524, 268, 54, 12, WOOD_L, rx=2))
    out.append(line("M532 280 L532 306", sw=3.2))
    out.append(line("M570 280 L570 306", sw=3.2))
    out.append(clay_jug(48, 330, s=1.0))
    return "".join(out)


def stage_sewing_room():
    out = [rect(0, 0, 640, 360, "none", stroke="none")]
    out.append(plaster_wall(0, 0, 640, 268, base="#e8d4a8", band="#d4b888"))
    out.append(rect(0, 268, 640, 92, "#a8885c", stroke="none"))
    out.append(line("M0 268 L640 268", sw=2.5))
    # floor boards
    for i in range(0, 640, 72):
        out.append(line(f"M{i} 268 L{i - 12} 360", stroke="#96784e", sw=1.2))
    # big window + curtain + light
    out.append(plain_window(344, 64, 164, 126, frame=TEAL, glow="#eaf6fa"))
    out.append(path("M344 190 L508 190 L570 360 L282 360 Z", fill="#f5ecc8",
                    stroke="none", extra='opacity="0.30"'))
    # maroon curtain
    out.append(path("M334 58 Q320 140 338 208 L368 206 Q352 134 362 58 Z", MAROON))
    out.append(path("M334 58 Q320 140 338 208", stroke=MAROON_D, sw=2, fill="none"))
    out.append(line("M330 56 L372 56", stroke=GOLD, sw=3))
    # curtain rod
    out.append(line("M320 54 L530 54", stroke=WOOD_D, sw=3.5))
    out.append(ell(320, 54, 5, 5, GOLD, sw=1.4))
    out.append(ell(530, 54, 5, 5, GOLD, sw=1.4))
    # sewing machine (hero prop)
    out.append(sewing_machine(248, 248, s=1.1))
    # stool for Jahanara
    out.append(rect(300, 262, 50, 11, WOOD_L, rx=2))
    out.append(line("M308 273 L308 306", sw=3.2))
    out.append(line("M342 273 L342 306", sw=3.2))
    # bed with folded quilt
    out.append(rect(36, 248, 136, 42, TEAL, rx=4))
    out.append(rect(36, 248, 136, 15, TEAL_D, rx=4))
    out.append(rect(46, 232, 54, 24, RUG_CREAM, rx=4))
    out.append(rect(46, 228, 54, 10, MAROON, rx=3))
    out.append(line("M36 290 L36 324", sw=4.5))
    out.append(line("M172 290 L172 324", sw=4.5))
    out.append(line("M36 324 L172 324", sw=4.5))
    # almirah + basket + jug
    out.append(almirah(582, 304, s=1.05))
    out.append(basket(500, 336, s=0.85))
    out.append(clay_jug(455, 332, s=0.95))
    # wall: photo + clock + small shelf
    out.append(photo_frame(118, 104, s=1.0))
    out.append(wall_clock(214, 98, s=0.85))
    out.append(rect(70, 150, 90, 9, WOOD_L, sw=1.8))
    out.append(rect(78, 136, 16, 14, GOLD, sw=1.4, rx=2))
    out.append(clay_jug(115, 148, s=0.45, col=TEAL_L))
    out.append(rect(136, 138, 14, 12, MAROON, sw=1.4, rx=2))
    # thread basket near machine
    out.append(basket(180, 330, s=0.6))
    out.append(ell(180, 322, 8, 5, "#c0392b", sw=1.4))
    return "".join(out)


def stage_hospital_day():
    out = [rect(0, 0, 640, 360, "none", stroke="none")]
    out.append(rect(0, 0, 640, 276, "#cadcde", stroke="none"))
    out.append(rect(0, 0, 640, 52, "#b8ccd2", stroke="none"))
    out.append(line("M0 52 L640 52", sw=1.8))
    # teal dado band (hospital wall style)
    out.append(rect(0, 196, 640, 34, "#8fb8b0", stroke="none"))
    out.append(line("M0 196 L640 196", sw=1.8))
    out.append(line("M0 230 L640 230", sw=1.8))
    # floor
    out.append(rect(0, 276, 640, 84, "#a8bcc2", stroke="none"))
    out.append(line("M0 276 L640 276", sw=2.5))
    for i in range(0, 640, 80):
        out.append(line(f"M{i} 276 L{i} 360", stroke="#96aeb6", sw=1.2))
    # big window + curtain + light
    out.append(plain_window(398, 64, 176, 132, frame="#6a9aaa", glow="#e8f4f8"))
    out.append(path("M398 196 L574 196 L610 276 L360 276 Z", fill="#f5ecc8",
                    stroke="none", extra='opacity="0.28"'))
    out.append(line("M376 56 L596 56", stroke="#5a7f8a", sw=3))
    out.append(path("M382 58 Q370 130 386 204 L414 202 Q400 130 410 58 Z", "#8fb8c4"))
    out.append(path("M560 58 Q574 130 560 204 L536 202 Q550 130 544 58 Z", "#8fb8c4"))
    # bed + patient
    out.append(hospital_bed(236, 268, s=1.25))
    out.append(path("M176 232 Q236 206 300 232 L300 248 L176 248 Z", "#c5d8de"))
    out.append(ell(196, 228, 16, 12, "#d8e8ec", sw=1.6))  # pillow bulge
    # IV stand
    out.append(iv_stand(104, 306, s=1.15))
    # side table with medicine
    out.append(rect(330, 246, 64, 12, "#c8d5d8", rx=2))
    out.append(line("M338 258 L338 300", sw=3.5))
    out.append(line("M386 258 L386 300", sw=3.5))
    out.append(rect(348, 232, 14, 14, "#c0392b", sw=1.5, rx=2))  # medicine box
    out.append(rect(366, 236, 12, 10, RUG_CREAM, sw=1.4, rx=1))
    # chair for Salma
    out.append(rect(444, 248, 58, 12, WOOD_L, rx=2))
    out.append(line("M452 260 L452 308", sw=3.5))
    out.append(line("M494 260 L494 308", sw=3.5))
    out.append(line("M452 248 L452 214", sw=3.5))
    out.append(line("M452 214 L504 214", sw=3.5))
    out.append(line("M452 230 L504 230", sw=3))
    # wall clock + cabinet with cross
    out.append(wall_clock(114, 96, s=0.95))
    out.append(rect(524, 240, 96, 54, "#c8d5d8", rx=3))
    out.append(line("M572 240 L572 294", sw=2))
    out.append(rect(546, 252, 22, 22, "none", sw=2))
    out.append(line("M557 255 L557 271", stroke="#c0392b", sw=3.5))
    out.append(line("M549 263 L565 263", stroke="#c0392b", sw=3.5))
    # notice board
    out.append(rect(200, 70, 90, 64, RUG_CREAM, sw=2, rx=2))
    out.append(rect(200, 70, 90, 16, TEAL, sw=0, rx=2))
    for i in range(3):
        out.append(line(f"M210 {98 + i * 12} L280 {98 + i * 12}", stroke="#8a857c", sw=1.6))
    # floor plant
    out.append(path("M40 330 L48 302 L84 302 L92 330 Z", CLAY))
    out.append(bush(66, 302, s=0.65))
    return "".join(out)


def stage_village_lane():
    out = [sky()]
    out.append(tree(56, 244, s=1.45))
    out.append(tree(604, 238, s=1.6))
    out.append(palm_small(520, 248, s=0.9))
    out.append(palm_small(120, 250, s=0.7))
    out.append(bush(20, 256, s=0.9))
    out.append(bush(630, 254, s=1.0))
    out.append(ground(246))
    # winding path
    out.append(path("M190 360 Q290 290 336 246 Q384 290 470 360 Z", "#c9a570", sw=2.2))
    out.append(path("M230 360 Q300 300 336 260 Q376 300 430 360 Z", "#d8b888", sw=1.5))
    # LEFT house (ours) — bigger, teal door
    out.append(tin_roof(30, 114, 250, h=50))
    out.append(tin_wall(46, 164, 218, 84, door=(18, 14, 60, 70), window=(120, 16, 58, 46)))
    out.append(brick_base(46, 240, 218, 12))
    # RIGHT house (brothers') — set farther, smaller
    out.append(tin_roof(424, 138, 176, h=38, rusty=True))
    out.append(tin_wall(436, 176, 152, 70, door=(36, 10, 48, 60), window=(100, 12, 40, 36)))
    out.append(brick_base(436, 238, 152, 10))
    # bamboo clump between houses
    for i, bx in enumerate((320, 340, 360, 378)):
        out.append(line(f"M{bx} 246 L{bx + (i - 1.5) * 7} 148", stroke=GREEN_D, sw=3.2))
        out.append(path(f"M{bx + (i - 1.5) * 7} 148 q-18 -22 -4 -40 q16 14 8 40", GREEN, sw=1.6))
        out.append(path(f"M{bx + (i - 1.5) * 7} 156 q16 -18 28 -8 q-12 14 -24 14", GREEN_L, sw=1.4))
    # fences
    out.append(bamboo_fence(268, 318, 250, h=36))
    out.append(bamboo_fence(388, 430, 252, h=34))
    # household details: water pump left, pots right
    out.append(line("M86 250 L86 210", stroke=TEAL_D, sw=4))
    out.append(line("M86 210 L110 210", stroke=TEAL_D, sw=4))
    out.append(line("M110 210 L110 230", stroke=TEAL_D, sw=3))
    out.append(rect(78, 246, 36, 10, "#8fb8b0", sw=1.8, rx=2))
    out.append(pot_stack(470, 256, s=0.55))
    # birds
    for bx, by in ((200, 56), (232, 70), (262, 54)):
        out.append(line(f"M{bx - 9} {by} Q{bx} {by - 9} {bx + 9} {by}", sw=2))
    # laundry on right house line
    out.append(line("M440 200 L560 196", stroke="#7a756c", sw=1.8))
    out.append(path("M470 197 L500 196 L501 228 L471 229 Z", MAROON, sw=1.6))
    out.append(path("M520 196 L548 196 L549 222 L521 223 Z", GOLD, sw=1.6))
    # foreground grass
    out.append(grass_tuft(30, 352, s=1.2))
    out.append(grass_tuft(610, 350, s=1.3))
    out.append(grass_tuft(330, 354, s=0.9))
    return "".join(out)


def stage_market_chicken():
    out = [sky()]
    out.append(ground(232))
    # background stall wall with goods
    out.append(rect(64, 128, 512, 118, CREAM, sw=2))
    # goods shelves behind counter
    out.append(rect(80, 140, 200, 10, WOOD_L, sw=1.8))
    out.append(shelf_with_jars(84, 140, 192, n=6))
    out.append(rect(300, 140, 160, 10, WOOD_L, sw=1.8))
    # stacked egg trays / boxes
    for i in range(3):
        out.append(rect(310 + i * 8, 120 - i * 0, 70, 18, "#d4b57a", sw=1.6, rx=2))
    out.append(rect(390, 118, 56, 32, "#c97a5c", sw=1.8, rx=2))
    out.append(line("M398 130 L438 130", stroke=MAROON, sw=2))
    out.append(rect(470, 148, 90, 90, "#e8d8b0", sw=2, rx=2))
    for i in range(3):
        out.append(rect(478, 156 + i * 28, 74, 20, (TEAL, GOLD, MAROON)[i], sw=1.5, rx=2))
    # awning
    out.append(path("M50 72 L590 72 L624 128 L26 128 Z", MAROON))
    out.append(path("M50 72 L590 72 L594 88 L46 88 Z", GOLD, sw=2))
    # scallop edge
    for i in range(12):
        sx = 40 + i * 50
        out.append(path(f"M{sx} 128 q25 16 50 0", MAROON, sw=2))
    # posts
    out.append(line("M64 128 L64 308", stroke=WOOD, sw=6))
    out.append(line("M576 128 L576 308", stroke=WOOD, sw=6))
    # counter
    out.append(rect(64, 246, 512, 26, WOOD_L, sw=2.2))
    out.append(rect(64, 246, 512, 8, "#a8885a", sw=0))
    out.append(rect(64, 272, 512, 36, "#8a6a4a", sw=2))
    # hanging scale (hero)
    out.append(scale_hanging(176, 230))
    # cages on/behind counter
    out.append(cage(270, 176, 140, 70))
    out.append(chicken(304, 236, s=0.9, color="#e8dcc0"))
    out.append(chicken(356, 238, s=0.8, color="#c4784a"))
    out.append(cage(430, 186, 118, 60))
    out.append(chicken(466, 236, s=0.75, color="#f0e6d0"))
    # TWO equal chickens on counter (ending motif)
    out.append(chicken(130, 270, s=1.05, color="#e8dcc0"))
    out.append(chicken(236, 270, s=1.05, color="#e8dcc0"))
    # weight box + coins
    out.append(rect(500, 252, 46, 22, TIN_L, rx=2))
    out.append(ell(523, 252, 16, 7, GOLD, sw=1.6))
    out.append(ell(548, 264, 6, 6, GOLD, sw=1.4))
    # vendor stool + sack
    out.append(rect(84, 296, 48, 11, WOOD_L, rx=2))
    out.append(line("M92 307 L92 334", sw=3.2))
    out.append(line("M124 307 L124 334", sw=3.2))
    out.append(path("M560 336 Q548 300 570 296 Q594 300 584 336 Z", "#c9a86a", sw=2))
    out.append(line("M566 304 Q570 298 576 304", stroke="#a8884a", sw=2))
    # foreground: grass + stray feathers
    out.append(grass_tuft(30, 352, s=1.2))
    out.append(grass_tuft(614, 350, s=1.1))
    out.append(ell(300, 344, 8, 3, "#f5f0e6", sw=1, extra='transform="rotate(-20 300 344)"'))
    out.append(ell(420, 350, 7, 3, "#f5f0e6", sw=1, extra='transform="rotate(15 420 350)"'))
    return "".join(out)


STAGES = [
    ("S1 · kitchen_eid", "ঈদ রান্নাঘর — চুলা, বড়+ছোট হাঁড়ি, ডাবের তাক", stage_kitchen_eid),
    ("S2 · courtyard_rice", "উঠান — চাল শুকানো, কাপড় শুকানো, মুরগি", stage_courtyard_rice),
    ("S3 · veranda_day", "বারান্দা — খাট, জানালা shutter, দরজা, ক্যালেন্ডার", stage_veranda_day),
    ("S4 · dining_evening", "সন্ধ্যার খাবার — দুই হাঁড়ি, বন্ধ দরজা, চাঁদ", stage_dining_evening),
    ("S5 · sewing_room", "সেলাই ঘর — machine, আলমারি, পালঙ্ক (বড় চাচি)", stage_sewing_room),
    ("S6 · hospital_day", "হাসপাতাল — বেড, IV, রক্তদান ফ্ল্যাশব্যাক", stage_hospital_day),
    ("S7 · village_lane", "গ্রামের গলি — দুই বাড়ি, বাঁশ, পাম্প", stage_village_lane),
    ("S8 · market_chicken", "বাজার — স্কেল, খাঁচা, দুইটা সমান মুরগি", stage_market_chicken),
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
        f"stage atlas v2 — অনুমোদনের জন্য (gate 2 · revision: richer color + density)</text>",
        f'<text x="40" y="78" fill="#cfc4b0" font-size="17">'
        f"৮টা কী-স্টেজ · real-reference color theme · ঘন prop · flat SVG · ৬৪০×৩৬০</text>",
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
