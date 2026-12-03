#!/usr/bin/env python3
"""NEW original characters for "দুই বউয়ের জন্য দুইটা মুরগি".

Style rules absorbed from the reference library docs (flat SVG, no neck,
black pupils, #332f30 ink, 440x640 figures) — NO assets copied.

Outputs:
  design/turnaround_sheet.svg   — 6 leads × 4 views
  design/expressions_sheet.svg  — 6 leads × 6 expressions (bust)
"""
from __future__ import annotations

import math
from pathlib import Path

INK = "#332f30"
SW = 2.5
OUT = Path(__file__).resolve().parent

# ----------------------------------------------------------------------------
# palette / character specs
# ----------------------------------------------------------------------------
CHARS = [
    dict(
        id="hasna",
        name="হাসনা বেগম · Hasna",
        role="দাদী — matriarch",
        skin="#a9714c", shade="#8d5a3c",
        hair="#d9d5cd", hair_dark="#c3bdb3",
        outfit="#f2ead8", accent="#a83b32", lower="#efe6d2",
        kind="sari_old",
        wrinkles=True, lashes=False, blush=True,
        brow="#9a958e", mustache=False, child=False,
        veil=None, bun="grey",
    ),
    dict(
        id="jahanara",
        name="জাহানারা · Jahanara",
        role="বড় চাচি — elder daughter-in-law",
        skin="#c68a5e", shade="#a86f49",
        hair="#26211e", hair_dark="#191512",
        outfit="#7d3a4a", accent="#c9a45c", lower="#7d3a4a",
        kind="sari_veil",
        wrinkles=False, lashes=True, blush=True,
        brow="#26211e", mustache=False, child=False,
        veil="#7d3a4a", bun=None,
    ),
    dict(
        id="salma",
        name="সালমা · Salma",
        role="ছোট চাচি / মা — mother",
        skin="#c98d60", shade="#a86f49",
        hair="#26211e", hair_dark="#191512",
        outfit="#5e8b7e", accent="#f2ead8", lower="#5e8b7e",
        kind="sari_simple",
        wrinkles=False, lashes=True, blush=True,
        brow="#26211e", mustache=False, child=False,
        veil=None, bun="black",
    ),
    dict(
        id="jamal",
        name="জামাল · Jamal",
        role="বড় চাচা — elder brother",
        skin="#b57a52", shade="#96633f",
        hair="#26211e", hair_dark="#191512",
        outfit="#ece5d3", accent="#d9cfb9", lower="#4a4a52",
        kind="panjabi",
        wrinkles=False, lashes=False, blush=False,
        brow="#26211e", mustache=True, child=False,
        veil=None, bun=None,
    ),
    dict(
        id="kamal",
        name="কামাল · Kamal",
        role="ছোট চাচা / বাবা — father",
        skin="#bc8256", shade="#9d6844",
        hair="#26211e", hair_dark="#191512",
        outfit="#6b8fa3", accent="#5c7f92", lower="#5c5346",
        kind="shirt",
        wrinkles=False, lashes=False, blush=False,
        brow="#26211e", mustache=True, child=False,
        veil=None, bun=None,
    ),
    dict(
        id="ami",
        name="আমি (ছোট) · Ami",
        role="ছোট কথক — narrator, age 6",
        skin="#d29a6e", shade="#b57d52",
        hair="#26211e", hair_dark="#191512",
        outfit="#d9a441", accent="#c08a2e", lower="#7a5c43",
        kind="boy",
        wrinkles=False, lashes=False, blush=True,
        brow="#26211e", mustache=False, child=True,
        veil=None, bun=None,
    ),
]

VIEWS = ["সামনে · front", "তিন-চতুর্থাংশ · ¾", "পাশ · profile", "পেছন · back"]
EXPRS = [
    ("neutral", "নিরপেক্ষ"),
    ("joy", "আনন্দ"),
    ("anger", "রাগ"),
    ("sad", "কষ্ট"),
    ("surprise", "বিস্ময়"),
    ("love", "স্নেহ"),
]


# ----------------------------------------------------------------------------
# tiny helpers
# ----------------------------------------------------------------------------
def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def ell(cx, cy, rx, ry, fill, stroke=INK, sw=SW, extra=""):
    return (
        f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'
    )


def path(d, fill, stroke=INK, sw=SW, extra=""):
    return (
        f'<path d="{d}" fill="{fill}" stroke="{stroke}" '
        f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
    )


def line(d, stroke=INK, sw=1.6, extra=""):
    return (
        f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{sw}" '
        f'stroke-linecap="round" {extra}/>'
    )


def ground_shadow(cx=220, y=596, rx=70, ry=10, op=0.14):
    return f'<ellipse cx="{cx}" cy="{y}" rx="{rx}" ry="{ry}" fill="#332f30" opacity="{op}"/>'


# ----------------------------------------------------------------------------
# face features
# ----------------------------------------------------------------------------
CURRENT_SKIN = "#c98d60"


def draw_eye(cx, cy, open_=1.0, look=0.0, female=False, child=False, side="both"):
    """White sclera + black pupil + skin lid. open_: 0 closed .. 1 wide."""
    g = []
    rx = 15 if not child else 17
    ry = (16 if not child else 18) * max(open_, 0.08)
    if open_ < 0.15:
        # closed / blink line
        g.append(line(f"M{cx - rx:.1f} {cy:.1f} Q{cx} {cy + 4:.1f} {cx + rx:.1f} {cy:.1f}", sw=2.0))
        return "".join(g)
    g.append(ell(cx, cy, rx, ry, "#ffffff"))
    pr = 7.2 if not child else 8.0
    g.append(f'<circle cx="{cx + look:.1f}" cy="{cy + 1:.1f}" r="{pr}" fill="#141110" stroke="none"/>')
    # upper lid (skin)
    lid_h = ry * 0.45
    g.append(
        path(
            f"M{cx - rx - 1:.1f} {cy - ry * 0.2:.1f} Q{cx:.1f} {cy - ry - lid_h:.1f} "
            f"{cx + rx + 1:.1f} {cy - ry * 0.2:.1f} Q{cx:.1f} {cy - ry * 0.55:.1f} "
            f"{cx - rx - 1:.1f} {cy - ry * 0.2:.1f} Z",
            CURRENT_SKIN,
            sw=1.2,
        )
    )
    if female:
        # lashes outer corner
        sgn = 1 if cx >= 220 else -1
        ox = cx + sgn * rx
        g.append(line(f"M{ox:.1f} {cy - ry * 0.5:.1f} l{sgn * 5} -4", sw=1.5))
        g.append(line(f"M{ox - sgn * 2:.1f} {cy - ry * 0.85:.1f} l{sgn * 5} -3", sw=1.5))
    if side == "one":
        pass
    return "".join(g)


def draw_brow(cx, cy, mood="neutral", color="#26211e", wide=20):
    if mood == "anger":
        if cx < 220:
            d = f"M{cx - wide:.1f} {cy - 9:.1f} Q{cx:.1f} {cy + 6:.1f} {cx + wide:.1f} {cy - 3:.1f}"
        else:
            d = f"M{cx - wide:.1f} {cy - 3:.1f} Q{cx:.1f} {cy + 6:.1f} {cx + wide:.1f} {cy - 9:.1f}"
    elif mood == "sad":
        if cx < 220:
            d = f"M{cx - wide:.1f} {cy + 2:.1f} Q{cx:.1f} {cy - 6:.1f} {cx + wide:.1f} {cy - 8:.1f}"
        else:
            d = f"M{cx - wide:.1f} {cy - 8:.1f} Q{cx:.1f} {cy - 6:.1f} {cx + wide:.1f} {cy + 2:.1f}"
    elif mood == "surprise":
        d = f"M{cx - wide:.1f} {cy - 4:.1f} Q{cx:.1f} {cy - 12:.1f} {cx + wide:.1f} {cy - 4:.1f}"
    elif mood == "love":
        if cx < 220:
            d = f"M{cx - wide:.1f} {cy - 4:.1f} Q{cx:.1f} {cy - 2:.1f} {cx + wide:.1f} {cy - 7:.1f}"
        else:
            d = f"M{cx - wide:.1f} {cy - 7:.1f} Q{cx:.1f} {cy - 2:.1f} {cx + wide:.1f} {cy - 4:.1f}"
    else:
        d = f"M{cx - wide:.1f} {cy:.1f} Q{cx:.1f} {cy - 5:.1f} {cx + wide:.1f} {cy:.1f}"
    return line(d, stroke=color, sw=2.6)


def draw_mouth(cx, cy, mood="neutral", skin=INK):
    if mood == "joy":
        d = f"M{cx - 16:.1f} {cy - 2:.1f} Q{cx} {cy + 14:.1f} {cx + 16:.1f} {cy - 2:.1f}"
        return path(d, "#8a3b3b", sw=SW)
    if mood == "anger":
        d = f"M{cx - 14:.1f} {cy + 4:.1f} Q{cx} {cy - 6:.1f} {cx + 14:.1f} {cy + 4:.1f}"
        return line(d, sw=2.4)
    if mood == "sad":
        d = f"M{cx - 13:.1f} {cy + 6:.1f} Q{cx} {cy - 6:.1f} {cx + 13:.1f} {cy + 6:.1f}"
        return line(d, sw=2.4)
    if mood == "surprise":
        return ell(cx, cy + 2, 9, 11, "#8a3b3b")
    if mood == "love":
        d = f"M{cx - 14:.1f} {cy - 1:.1f} Q{cx - 4} {cy + 10:.1f} {cx} {cy + 3:.1f} Q{cx + 4} {cy + 10:.1f} {cx + 14:.1f} {cy - 1:.1f}"
        return path(d, "#8a3b3b", sw=SW)
    # neutral — gentle closed smile
    d = f"M{cx - 12:.1f} {cy:.1f} Q{cx} {cy + 7:.1f} {cx + 12:.1f} {cy:.1f}"
    return line(d, sw=2.4)


def draw_nose(cx, cy, view="front"):
    if view == "profile":
        return ""  # drawn in silhouette
    if view == "tp":
        return line(f"M{cx + 8:.1f} {cy - 4:.1f} Q{cx + 13:.1f} {cy + 4:.1f} {cx + 7:.1f} {cy + 7:.1f}", sw=2.0)
    return line(f"M{cx - 1:.1f} {cy - 5:.1f} Q{cx + 7:.1f} {cy + 3:.1f} {cx - 2:.1f} {cy + 6:.1f}", sw=2.0)


def draw_wrinkles(cx, cy, level=1.0):
    g = []
    # forehead
    g.append(line(f"M{cx - 26:.1f} {cy - 46:.1f} Q{cx} {cy - 52:.1f} {cx + 26:.1f} {cy - 46:.1f}", sw=1.3))
    if level > 0.5:
        # crow feet
        for sgn in (-1, 1):
            ex = cx + sgn * 40
            g.append(line(f"M{ex:.1f} {cy - 6:.1f} l{sgn * 7} -4", sw=1.2))
            g.append(line(f"M{ex:.1f} {cy - 1:.1f} l{sgn * 8} 1", sw=1.2))
        # nasolabial
        for sgn in (-1, 1):
            g.append(
                line(
                    f"M{cx + sgn * 14:.1f} {cy + 10:.1f} Q{cx + sgn * 20:.1f} {cy + 20:.1f} {cx + sgn * 16:.1f} {cy + 28:.1f}",
                    sw=1.3,
                )
            )
    return "".join(g)


def draw_blush(cx, cy, skin_shade, female=True, child=False):
    if not (female or child):
        return ""
    op = 0.35
    return (
        f'<ellipse cx="{cx - 34:.1f}" cy="{cy + 14:.1f}" rx="10" ry="6" fill="{skin_shade}" opacity="{op}"/>'
        f'<ellipse cx="{cx + 34:.1f}" cy="{cy + 14:.1f}" rx="10" ry="6" fill="{skin_shade}" opacity="{op}"/>'
    )


def draw_tears(cx, cy):
    # larger, clearer tears rolling below each eye
    return (
        f'<path d="M{cx - 32:.1f} {cy + 14:.1f} q-5 12 0 18 q5 -6 0 -18" fill="#7eb8d8" stroke="{INK}" stroke-width="1.4"/>'
        f'<path d="M{cx + 32:.1f} {cy + 14:.1f} q-5 12 0 18 q5 -6 0 -18" fill="#7eb8d8" stroke="{INK}" stroke-width="1.4"/>'
        f'<ellipse cx="{cx - 30:.1f}" cy="{cy + 36:.1f}" rx="4" ry="5" fill="#7eb8d8" stroke="{INK}" stroke-width="1.2"/>'
        f'<ellipse cx="{cx + 34:.1f}" cy="{cy + 36:.1f}" rx="4" ry="5" fill="#7eb8d8" stroke="{INK}" stroke-width="1.2"/>'
    )


# ----------------------------------------------------------------------------
# hair / head by view
# ----------------------------------------------------------------------------
def hair_front(ch, view):
    """Return svg for hair/veil around an already-drawn face ellipse.
    Face ellipse: cx=220 cy=175 rx=78 ry=80 (front)."""
    g = []
    skin, shade = ch["skin"], ch["shade"]
    hair, hair_d = ch["hair"], ch["hair_dark"]
    kind = ch["kind"]
    cx, cy = 220, 175

    if ch["veil"]:
        v = ch["veil"]
        # veil hood framing face (front)
        g.append(
            path(
                f"M132 200 Q126 90 220 82 Q314 90 308 200 "
                f"Q300 150 276 128 Q250 108 220 106 Q190 108 164 128 Q140 150 132 200 Z",
                v,
            )
        )
        # veil sides down to shoulders
        g.append(path(f"M132 190 Q124 250 138 300 L170 292 Q156 240 158 196 Z", v))
        g.append(path(f"M308 190 Q316 250 302 300 L270 292 Q284 240 282 196 Z", v))
        # accent trim
        g.append(line(f"M140 210 Q220 250 300 210", stroke=ch["accent"], sw=3))
        return "".join(g)

    if kind == "sari_old":  # hasna grey pulled back — smooth cap, no ball on top
        g.append(
            path(
                f"M140 196 Q136 96 220 90 Q304 96 300 196 "
                f"Q288 140 250 124 Q220 114 190 124 Q152 140 140 196 Z",
                hair,
            )
        )
        # side part line
        g.append(line(f"M186 108 Q200 124 196 140", stroke=hair_d, sw=2))
        # soft volume at back edge (side/profile only)
        if view == "profile":
            g.append(ell(cx - 62, cy - 40, 26, 34, hair_d))
        return "".join(g)

    if kind == "sari_simple" and ch["bun"] == "black":  # salma
        g.append(
            path(
                f"M138 196 Q134 94 220 88 Q306 94 302 196 "
                f"Q294 148 268 126 Q244 110 220 110 Q196 110 172 126 Q146 148 138 196 Z",
                hair,
            )
        )
        g.append(ell(220, 96, 30, 22, hair))
        g.append(ell(220, 96, 30, 22, "none"))
        # center part
        g.append(line(f"M220 92 L220 112", stroke=hair_d, sw=2))
        # small flower (gajra)
        g.append(ell(246, 98, 7, 7, "#f5f0e6", sw=1.5))
        g.append(ell(246, 98, 2.5, 2.5, "#e8c84a", sw=0))
        return "".join(g)

    if ch["child"]:  # ami messy
        g.append(
            path(
                f"M136 190 Q130 92 220 84 Q310 92 304 190 "
                f"Q296 150 286 138 Q276 150 268 136 Q258 120 248 132 "
                f"Q236 116 224 130 Q210 114 198 130 Q186 118 174 134 "
                f"Q162 128 152 142 Q142 156 136 190 Z",
                hair,
            )
        )
        # tuft
        g.append(path("M246 92 Q258 76 268 84 Q258 88 252 96 Z", hair))
        return "".join(g)

    # men short hair
    g.append(
        path(
            f"M142 188 Q138 98 220 92 Q302 98 298 188 "
            f"Q290 146 264 128 Q236 114 204 124 Q170 136 154 160 Q146 172 142 188 Z",
            hair,
        )
    )
    if ch["mustache"]:
        pass  # drawn with face
    return "".join(g)


def hair_back(ch):
    g = []
    hair, hair_d = ch["hair"], ch["hair_dark"]
    if ch["veil"]:
        v = ch["veil"]
        # SOLID veil drape down the back — no hollow arch
        g.append(
            path(
                f"M134 214 Q128 96 220 88 Q312 96 306 214 "
                f"Q312 280 302 344 L138 344 Q128 280 134 214 Z",
                v,
            )
        )
        g.append(line(f"M148 300 Q220 326 292 300", stroke=ch["accent"], sw=3))
        # veil hood seam
        g.append(line(f"M156 210 Q220 236 284 210", stroke=ch["accent"], sw=2.2))
        return "".join(g)
    # hair mass to nape/shoulders only — compact, not down to waist
    g.append(
        path(
            f"M148 208 Q142 102 220 94 Q298 102 292 208 "
            f"Q296 252 286 286 L154 286 Q144 252 148 208 Z",
            hair,
        )
    )
    if ch["bun"]:
        g.append(ell(220, 272, 26, 20, hair_d))
        g.append(line(f"M200 268 Q220 278 240 268", stroke=hair, sw=3))
    if ch["child"]:
        g.append(path("M180 280 Q190 298 202 288 Q212 302 224 290 Q234 304 246 290 Q254 300 262 284 Z", hair))
    return "".join(g)


# ----------------------------------------------------------------------------
# body
# ----------------------------------------------------------------------------
def draw_body(ch, view="front"):
    """Body below head. Ground y=590. Shoulders y≈250."""
    g = []
    skin, shade = ch["skin"], ch["shade"]
    outfit, accent, lower = ch["outfit"], ch["accent"], ch["lower"]
    kind = ch["kind"]
    child = ch["child"]
    # slight view width factors
    if view == "profile":
        sx = 0.72
    elif view == "tp":
        sx = 0.92
    else:
        sx = 1.0
    cx = 220

    def X(x):  # scale x around center
        return cx + (x - cx) * sx

    # heights
    y_sh = 248
    y_hip = 430
    y_hem = 548 if not child else 500
    y_foot = 575

    if kind in ("sari_old", "sari_simple", "sari_veil"):
        # torso+skirt as one sari silhouette
        left, right = X(168), X(272)
        hem_l, hem_r = X(150), X(290)
        if child:
            hem_l, hem_r = X(158), X(282)
        # main drape
        g.append(
            path(
                f"M{left:.1f} {y_sh + 8} Q{X(160):.1f} {y_sh} {X(176):.1f} {y_sh - 4} "
                f"L{X(264):.1f} {y_sh - 4} Q{X(280):.1f} {y_sh} {right:.1f} {y_sh + 8} "
                f"Q{X(286):.1f} 340 {X(288):.1f} 430 "
                f"Q{X(292):.1f} 500 {hem_r:.1f} {y_hem} "
                f"L{hem_l:.1f} {y_hem} "
                f"Q{X(148):.1f} 500 {X(152):.1f} 430 "
                f"Q{X(154):.1f} 340 {left:.1f} {y_sh + 8} Z",
                outfit,
            )
        )
        # blouse / shoulder yoke
        g.append(
            path(
                f"M{X(172):.1f} {y_sh + 4} Q{X(176):.1f} {y_sh - 6} {X(200):.1f} {y_sh - 8} "
                f"L{X(240):.1f} {y_sh - 8} Q{X(264):.1f} {y_sh - 6} {X(268):.1f} {y_sh + 4} "
                f"Q{X(250):.1f} {y_sh + 26} {X(220):.1f} {y_sh + 28} "
                f"Q{X(190):.1f} {y_sh + 26} {X(172):.1f} {y_sh + 4} Z",
                accent if kind != "sari_veil" else outfit,
            )
        )
        # pallu / drape diagonal (left shoulder to right hip)
        if view != "back":
            pallu_fill = accent if kind != "sari_old" else "#e9dfc4"
            g.append(
                path(
                    f"M{X(186):.1f} {y_sh - 6} Q{X(200):.1f} {y_sh + 60} {X(230):.1f} 360 "
                    f"Q{X(258):.1f} 430 {X(268):.1f} 470 "
                    f"L{X(288):.1f} 462 Q{X(276):.1f} 400 {X(252):.1f} 330 "
                    f"Q{X(228):.1f} 260 {X(214):.1f} {y_sh - 8} Z",
                    pallu_fill,
                )
            )
            if kind == "sari_old":
                g.append(
                    line(
                        f"M{X(214):.1f} {y_sh - 6} Q{X(230):.1f} 300 {X(256):.1f} 370 "
                        f"Q{X(274):.1f} 430 {X(282):.1f} 466",
                        stroke="#a83b32",
                        sw=3.2,
                    )
                )
            # border stripe on hem
            g.append(
                line(
                    f"M{hem_l + 4:.1f} {y_hem - 8:.1f} L{hem_r - 4:.1f} {y_hem - 8:.1f}",
                    stroke=accent if kind != "sari_old" else "#a83b32",
                    sw=4,
                )
            )
        else:
            # back: veil-like fall or plain
            g.append(
                line(
                    f"M{hem_l + 4:.1f} {y_hem - 8:.1f} L{hem_r - 4:.1f} {y_hem - 8:.1f}",
                    stroke=accent if kind != "sari_old" else "#a83b32",
                    sw=4,
                )
            )
        # feet
        g.append(foot_pair(X, y_hem, y_foot, skin, view, child))
        # arms — sleeves + forearms
        g.extend(arms_sari(ch, view, X, y_sh, skin, shade, outfit))
        return "".join(g)

    if kind in ("panjabi", "shirt"):
        # long tunic
        top = y_sh - 6
        bot = 452
        g.append(
            path(
                f"M{X(166):.1f} {top + 10} Q{X(168):.1f} {top - 4} {X(190):.1f} {top - 8} "
                f"L{X(250):.1f} {top - 8} Q{X(272):.1f} {top - 4} {X(274):.1f} {top + 10} "
                f"L{X(280):.1f} {bot - 30} Q{X(282):.1f} {bot} {X(270):.1f} {bot} "
                f"L{X(170):.1f} {bot} Q{X(158):.1f} {bot} {X(160):.1f} {bot - 30} Z",
                outfit,
            )
        )
        # placket
        g.append(line(f"M{X(220):.1f} {top - 6:.1f} L{X(220):.1f} {bot - 40:.1f}", stroke=accent, sw=2.2))
        for by in (top + 30, top + 60, top + 90):
            g.append(f'<circle cx="{X(220):.1f}" cy="{by}" r="3" fill="{accent}" stroke="{INK}" stroke-width="1.2"/>')
        # collar
        g.append(
            path(
                f"M{X(198):.1f} {top - 6} L{X(220):.1f} {top + 14} L{X(242):.1f} {top - 6}",
                outfit,
            )
        )
        # pyjama legs
        for sgn in (-1, 1):
            lx = cx + sgn * 26 * sx
            g.append(
                path(
                    f"M{lx - 20 * sx:.1f} {bot - 6} L{lx + 16 * sx:.1f} {bot - 6} "
                    f"L{lx + 14 * sx:.1f} {y_foot - 14} L{lx - 16 * sx:.1f} {y_foot - 14} Z",
                    lower,
                )
            )
        g.append(foot_pair(X, y_foot - 14, y_foot, skin, view, child, shoes=True))
        g.extend(arms_men(ch, view, X, top, skin, shade, outfit))
        return "".join(g)

    if kind == "boy":
        top = y_sh - 4
        bot = 400
        g.append(
            path(
                f"M{X(170):.1f} {top + 8} Q{X(172):.1f} {top - 6} {X(194):.1f} {top - 10} "
                f"L{X(246):.1f} {top - 10} Q{X(268):.1f} {top - 6} {X(270):.1f} {top + 8} "
                f"L{X(274):.1f} {bot} L{X(166):.1f} {bot} Z",
                outfit,
            )
        )
        # shorts
        g.append(
            path(
                f"M{X(166):.1f} {bot - 8} L{X(274):.1f} {bot - 8} L{X(270):.1f} {bot + 46} "
                f"L{X(232):.1f} {bot + 46} L{X(220):.1f} {bot + 16} L{X(208):.1f} {bot + 46} "
                f"L{X(170):.1f} {bot + 46} Z",
                lower,
            )
        )
        # bare legs
        for sgn in (-1, 1):
            lx = cx + sgn * 24 * sx
            g.append(
                path(
                    f"M{lx - 14 * sx:.1f} {bot + 44} L{lx + 12 * sx:.1f} {bot + 44} "
                    f"L{lx + 11 * sx:.1f} {y_foot - 12} L{lx - 12 * sx:.1f} {y_foot - 12} Z",
                    skin,
                )
            )
        g.append(foot_pair(X, y_foot - 12, y_foot, skin, view, child))
        g.extend(arms_boy(ch, view, X, top, skin, shade, outfit))
        return "".join(g)

    raise ValueError(kind)


def foot_pair(X, y_top, y_bot, skin, view, child, shoes=False):
    g = []
    if view == "profile":
        # one foot visible, pointing right
        g.append(
            path(
                f"M{X(206):.1f} {y_top} L{X(238):.1f} {y_top} "
                f"Q{X(252):.1f} {y_bot - 6} {X(256):.1f} {y_bot} "
                f"L{X(204):.1f} {y_bot} Z",
                "#6c5038" if shoes else skin,
            )
        )
        if shoes:
            g.append(line(f"M{X(206):.1f} {y_bot - 4:.1f} L{X(254):.1f} {y_bot - 4:.1f}", sw=1.5))
        return "".join(g)
    for sgn in (-1, 1):
        bx = 200 if sgn < 0 else 240
        g.append(
            path(
                f"M{X(bx - 16):.1f} {y_top} L{X(bx + 16):.1f} {y_top} "
                f"Q{X(bx + 18):.1f} {y_bot - 4} {X(bx + 14):.1f} {y_bot} "
                f"L{X(bx - 16):.1f} {y_bot} Z",
                "#6c5038" if shoes else skin,
            )
        )
        if shoes:
            g.append(line(f"M{X(bx - 14):.1f} {y_bot - 3:.1f} L{X(bx + 16):.1f} {y_bot - 3:.1f}", sw=1.4))
    return "".join(g)


def arms_sari(ch, view, X, y_sh, skin, shade, outfit):
    g = []
    sleeve = outfit if ch["kind"] != "sari_old" else "#f2ead8"
    sleeve = ch["outfit"]
    # short blouse sleeves + bare forearms
    for sgn in (-1, 1):
        if view == "profile" and sgn < 0:
            continue
        sx0 = X(170) if sgn < 0 else X(270)
        # upper arm (sleeve)
        g.append(
            path(
                f"M{sx0:.1f} {y_sh + 2} L{sx0 + sgn * 4:.1f} {y_sh + 60} "
                f"L{sx0 + sgn * 22:.1f} {y_sh + 58} L{sx0 + sgn * 20:.1f} {y_sh + 2} Z",
                sleeve,
            )
        )
        # forearm
        fx = sx0 + sgn * 12
        g.append(
            path(
                f"M{fx - 9:.1f} {y_sh + 58} L{fx + 9:.1f} {y_sh + 58} "
                f"L{fx + 7:.1f} {y_sh + 150} L{fx - 7:.1f} {y_sh + 150} Z",
                skin,
            )
        )
        # hand oval
        g.append(ell(fx, y_sh + 162, 11, 14, skin))
    if view == "front" or view == "tp":
        pass
    return "".join(g)


def arms_men(ch, view, X, top, skin, shade, outfit):
    g = []
    for sgn in (-1, 1):
        if view == "profile" and sgn < 0:
            continue
        sx0 = X(168) if sgn < 0 else X(272)
        # long sleeve down to wrist (~hip height)
        g.append(
            path(
                f"M{sx0:.1f} {top + 4} L{sx0 + sgn * 8:.1f} {top + 158} "
                f"L{sx0 + sgn * 30:.1f} {top + 154} L{sx0 + sgn * 24:.1f} {top + 4} Z",
                outfit,
            )
        )
        # hand at sleeve end
        hx = sx0 + sgn * 19
        g.append(ell(hx, top + 174, 12, 15, skin))
    return "".join(g)


def arms_boy(ch, view, X, top, skin, shade, outfit):
    g = []
    for sgn in (-1, 1):
        if view == "profile" and sgn < 0:
            continue
        sx0 = X(170) if sgn < 0 else X(270)
        g.append(
            path(
                f"M{sx0:.1f} {top + 4} L{sx0 + sgn * 5:.1f} {top + 50} "
                f"L{sx0 + sgn * 24:.1f} {top + 48} L{sx0 + sgn * 20:.1f} {top + 4} Z",
                outfit,
            )
        )
        fx = sx0 + sgn * 13
        g.append(path(f"M{fx - 8:.1f} {top + 48} L{fx + 8:.1f} {top + 48} L{fx + 6:.1f} {top + 112} L{fx - 6:.1f} {top + 112} Z", skin))
        g.append(ell(fx, top + 124, 10, 13, skin))
    return "".join(g)


# ----------------------------------------------------------------------------
# head assembly
# ----------------------------------------------------------------------------
def draw_head(ch, view="front", expr="neutral"):
    g = []
    skin, shade = ch["skin"], ch["shade"]
    cx, cy = 220, 175
    rx, ry = 78, 80
    if ch["child"]:
        rx, ry = 84, 84
        cy = 170

    mood = expr

    # ears first (behind face edge)
    if view != "back":
        if view == "profile":
            g.append(ell(220 - 30, cy + 10, 16, 22, skin))
        elif view == "tp":
            g.append(ell(cx - 55, cy + 8, 14, 20, skin))
            g.append(ell(cx + 62, cy + 8, 12, 18, skin))
        else:
            g.append(ell(cx - rx - 6, cy + 8, 16, 22, skin))
            g.append(ell(cx + rx + 6, cy + 8, 16, 22, skin))

    if view == "back":
        g.append(hair_back(ch))
        return "".join(g)

    if view == "profile":
        # silhouette with nose bump
        d = (
            f"M{cx - 20} {cy - ry} "
            f"Q{cx + 50} {cy - ry + 4} {cx + 62} {cy - 10} "
            f"Q{cx + 66} {cy + 6} {cx + 74} {cy + 14} "  # nose tip
            f"Q{cx + 64} {cy + 20} {cx + 60} {cy + 26} "
            f"Q{cx + 64} {cy + 44} {cx + 46} {cy + 58} "  # lips/chin
            f"Q{cx + 20} {cy + ry + 6} {cx - 24} {cy + ry - 4} "
            f"Q{cx - 56} {cy + ry - 30} {cx - 58} {cy + 10} "
            f"Q{cx - 58} {cy - 50} {cx - 20} {cy - ry} Z"
        )
        g.append(path(d, skin))
        # single eye (near side = right of face toward front direction)
        eye_x, eye_y = cx + 22, cy - 8
        g.append(draw_eye(eye_x, eye_y, open_=1.0 if mood != "sad" else 0.55,
                          female=ch["lashes"], child=ch["child"]))
        # replace skin lid placeholder color
        g.append(draw_brow(eye_x, eye_y - 34, mood if mood in ("anger", "sad", "surprise") else "neutral", ch["brow"], 18))
        # nose line on silhouette already; mouth at front edge
        g.append(draw_mouth(cx + 52, cy + 34, mood))
        if ch["mustache"]:
            g.append(path(f"M{cx + 34} {cy + 26} Q{cx + 52} {cy + 20} {cx + 66} {cy + 28} Q{cx + 52} {cy + 34} {cx + 34} {cy + 30} Z", ch["hair"]))
        if ch["wrinkles"]:
            g.append(line(f"M{cx + 30} {cy - 34} Q{cx + 46} {cy - 38} {cx + 56} {cy - 32}", sw=1.3))
            g.append(line(f"M{cx + 34} {cy + 48} Q{cx + 46} {cy + 52} {cx + 54} {cy + 46}", sw=1.3))
        if mood in ("sad", "love") and ch["lashes"]:
            g.append(f'<path d="M{cx + 30} {cy + 14} q-2 6 0 9 q2 -3 0 -9" fill="#7eb8d8" stroke="{INK}" stroke-width="1"/>')
        # hair/veil on top
        g.append(hair_front(ch, view))
        # cheek blush
        if ch["blush"] or ch["child"]:
            g.append(f'<ellipse cx="{cx + 30}" cy="{cy + 18}" rx="9" ry="6" fill="{shade}" opacity="0.35"/>')
        return "".join(g)

    # front / three-quarter share face ellipse
    dx = 0
    if view == "tp":
        dx = 18  # features shift toward viewer-left character's right
    g.append(ell(cx, cy, rx, ry, skin))

    # eyes
    eye_y = cy - 6
    if view == "tp":
        # near eye larger, far eye slightly compressed toward edge
        g.append(draw_eye(cx - 34 + dx, eye_y, 1.0 if mood != "sad" else 0.5,
                          female=ch["lashes"], child=ch["child"]))
        g.append(draw_eye(cx + 30 + dx, eye_y, 0.92 if mood != "sad" else 0.45,
                          female=ch["lashes"], child=ch["child"]))
        g.append(draw_brow(cx - 34 + dx, eye_y - 36, mood, ch["brow"], 20))
        g.append(draw_brow(cx + 30 + dx, eye_y - 36, mood, ch["brow"], 18))
    else:
        # wide-open for surprise; elderly slightly smaller lids
        open_ = 1.0
        if mood == "surprise":
            open_ = 1.35
        elif mood == "sad":
            open_ = 0.55
        elif mood == "love":
            open_ = 0.85
        elif mood == "anger":
            open_ = 0.8
        if ch["wrinkles"] and mood not in ("surprise", "sad"):
            open_ *= 0.82
        g.append(draw_eye(cx - 34, eye_y, open_, female=ch["lashes"], child=ch["child"]))
        g.append(draw_eye(cx + 34, eye_y, open_, female=ch["lashes"], child=ch["child"]))
        bm = mood if mood in ("anger", "sad", "surprise", "love") else "neutral"
        g.append(draw_brow(cx - 34, eye_y - 38, bm, ch["brow"], 21))
        g.append(draw_brow(cx + 34, eye_y - 38, bm, ch["brow"], 21))

    # nose
    g.append(draw_nose(cx + dx, cy + 14, view))
    # mouth
    g.append(draw_mouth(cx + dx, cy + 44, mood))
    # mustache
    if ch["mustache"]:
        mx = cx + dx
        g.append(
            path(
                f"M{mx - 24} {cy + 34} Q{mx - 10} {cy + 28} {mx} {cy + 32} "
                f"Q{mx + 10} {cy + 28} {mx + 24} {cy + 34} "
                f"Q{mx + 10} {cy + 42} {mx} {cy + 38} Q{mx - 10} {cy + 42} {mx - 24} {cy + 34} Z",
                ch["hair"],
            )
        )
    # wrinkles
    if ch["wrinkles"] and mood != "surprise":
        g.append(draw_wrinkles(cx + dx, cy + 10, 1.0))
    elif ch["wrinkles"]:
        g.append(draw_wrinkles(cx + dx, cy + 10, 0.4))
    # blush
    if (ch["blush"] or ch["child"]) and mood not in ("anger",):
        g.append(draw_blush(cx + dx, cy + 16, shade, ch["lashes"], ch["child"]))
    # tears
    if mood == "sad" and ch["lashes"]:
        g.append(draw_tears(cx + dx, cy - 6))
    # hair / veil on top (after face)
    g.append(hair_front(ch, view))
    return "".join(g)


def draw_character(ch, view="front", expr="neutral"):
    global CURRENT_SKIN
    CURRENT_SKIN = ch["skin"]
    parts = [ground_shadow()]
    parts.append(draw_body(ch, view))
    parts.append(draw_head(ch, view, expr))
    return "".join(parts)


# ----------------------------------------------------------------------------
# sheets
# ----------------------------------------------------------------------------
def turnaround_sheet():
    cell_w, cell_h = 470, 680
    margin_l, margin_t = 40, 150
    row_h = 700
    width = margin_l * 2 + cell_w * 4
    height = margin_t + row_h * len(CHARS) + 40
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" font-family="Noto Sans Bengali, Noto Sans, sans-serif">',
        f'<rect width="{width}" height="{height}" fill="#f7f2e7"/>',
        f'<rect width="{width}" height="100" fill="#3a3230"/>',
        f'<text x="{margin_l}" y="46" fill="#f7f2e7" font-size="30" font-weight="700">'
        f"নতুন চরিত্র · turnaround — অনুমোদনের জন্য</text>",
        f'<text x="{margin_l}" y="80" fill="#cfc4b0" font-size="18">'
        f"৬ জন প্রধান চরিত্র · সমতল SVG · কোনো asset কপি করা হয়নি · 440×640 construction</text>",
        # column headers
        "",
    ]
    for i, v in enumerate(VIEWS):
        x = margin_l + i * cell_w + cell_w // 2
        svg.append(
            f'<text x="{x}" y="130" fill="#5a5148" font-size="17" text-anchor="middle" '
            f'font-weight="600">{esc(v)}</text>'
        )
    for r, ch in enumerate(CHARS):
        y0 = margin_t + r * row_h
        # row card
        svg.append(
            f'<rect x="{margin_l - 10}" y="{y0 - 8}" width="{width - 2 * margin_l + 20}" '
            f'height="{row_h - 20}" rx="14" fill="#fffdf8" stroke="#e5dcc8" stroke-width="2"/>'
        )
        # name block (left, above figures? put on left side vertical strip)
        svg.append(
            f'<text x="{margin_l + 8}" y="{y0 + 24}" fill="#332f30" font-size="20" font-weight="700">'
            f"{esc(ch['name'])}</text>"
        )
        svg.append(
            f'<text x="{margin_l + 8}" y="{y0 + 48}" fill="#7a7166" font-size="15">'
            f"{esc(ch['role'])}</text>"
        )
        for c, v in enumerate(["front", "tp", "profile", "back"]):
            x = margin_l + c * cell_w + (cell_w - 440) // 2
            y = y0 + 56
            # figure cell bg
            svg.append(
                f'<rect x="{margin_l + c * cell_w + 8}" y="{y0 + 56}" width="{cell_w - 16}" '
                f'height="{row_h - 90}" rx="10" fill="#f4efe3"/>'
            )
            svg.append(
                f'<g transform="translate({x},{y}) scale(0.92)">{draw_character(ch, v)}</g>'
            )
    svg.append("</svg>")
    return "\n".join(svg)


def expressions_sheet():
    cols = 6
    cell_w, cell_h = 300, 340
    margin_l, margin_t = 40, 140
    row_h = 360
    width = margin_l * 2 + cell_w * cols
    height = margin_t + row_h * len(CHARS) + 30
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" font-family="Noto Sans Bengali, Noto Sans, sans-serif">',
        f'<rect width="{width}" height="{height}" fill="#f7f2e7"/>',
        f'<rect width="{width}" height="90" fill="#3a3230"/>',
        f'<text x="{margin_l}" y="42" fill="#f7f2e7" font-size="28" font-weight="700">'
        f"expression sheet — অনুমোদনের জন্য</text>",
        f'<text x="{margin_l}" y="74" fill="#cfc4b0" font-size="17">'
        f"মুখভঙ্গি: নিরপেক্ষ · আনন্দ · রাগ · কষ্ট · বিস্ময় · স্নেহ — কালো pupil, কোনো highlight নেই</text>",
    ]
    # column headers
    for i, (eid, ebn) in enumerate(EXPRS):
        x = margin_l + i * cell_w + cell_w // 2
        svg.append(
            f'<text x="{x}" y="122" fill="#5a5148" font-size="16" text-anchor="middle" '
            f'font-weight="600">{esc(ebn)} · {eid}</text>'
        )
    for r, ch in enumerate(CHARS):
        y0 = margin_t + r * row_h
        svg.append(
            f'<rect x="{margin_l - 10}" y="{y0 - 6}" width="{width - 2 * margin_l + 20}" '
            f'height="{row_h - 16}" rx="14" fill="#fffdf8" stroke="#e5dcc8" stroke-width="2"/>'
        )
        svg.append(
            f'<text x="{margin_l + 8}" y="{y0 + 22}" fill="#332f30" font-size="18" font-weight="700">'
            f"{esc(ch['name'])}</text>"
        )
        for c, (eid, _) in enumerate(EXPRS):
            x = margin_l + c * cell_w + 20
            y = y0 + 36
            svg.append(
                f'<rect x="{margin_l + c * cell_w + 8}" y="{y0 + 34}" width="{cell_w - 16}" '
                f'height="{row_h - 56}" rx="10" fill="#f4efe3"/>'
            )
            # bust: head + shoulders
            bust = bust_svg(ch, eid)
            svg.append(f'<g transform="translate({x},{y}) scale(0.78)">{bust}</g>')
    svg.append("</svg>")
    return "\n".join(svg)


def bust_svg(ch, expr):
    """Head + shoulders crop in 440×400 space."""
    global CURRENT_SKIN
    CURRENT_SKIN = ch["skin"]
    g = [ground_shadow(cx=220, y=378, rx=90, ry=8, op=0.10)]
    # shoulders / upper garment
    skin = ch["skin"]
    if ch["kind"] in ("sari_old", "sari_simple", "sari_veil"):
        g.append(
            path(
                "M60 380 Q70 300 150 278 Q190 268 220 268 Q250 268 290 278 "
                "Q370 300 380 380 Z",
                ch["outfit"],
            )
        )
        # neckline
        g.append(path("M180 274 Q220 306 260 274 Q240 296 220 300 Q200 296 180 274 Z", skin))
        # drape
        g.append(
            path(
                "M170 276 Q190 330 230 372 L268 364 Q230 310 210 270 Z",
                ch["accent"] if ch["kind"] != "sari_old" else "#f7f1e2",
            )
        )
    elif ch["kind"] == "boy":
        g.append(
            path(
                "M70 380 Q80 304 156 282 Q192 272 220 272 Q248 272 284 282 "
                "Q360 304 370 380 Z",
                ch["outfit"],
            )
        )
        g.append(path("M186 276 Q220 302 254 276 Q236 294 220 296 Q204 294 186 276 Z", skin))
    else:
        g.append(
            path(
                "M64 380 Q74 300 154 278 Q192 268 220 268 Q248 268 286 278 "
                "Q366 300 376 380 Z",
                ch["outfit"],
            )
        )
        # collar
        g.append(path("M190 272 L220 306 L250 272 L240 268 L220 290 L200 268 Z", ch["outfit"]))
        g.append(line("M220 290 L220 350", stroke=ch["accent"], sw=2.2))
        if ch["mustache"] is False:
            pass
    # head (front) — shoulders already shaped; no side blobs
    g.append(draw_head(ch, "front", expr))
    return "".join(g)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    t = turnaround_sheet()
    e = expressions_sheet()
    assert "SKINPLACEHOLDER" not in t and "SKINPLACEHOLDER" not in e, "lid placeholder leaked"
    (OUT / "turnaround_sheet.svg").write_text(t, encoding="utf-8")
    (OUT / "expressions_sheet.svg").write_text(e, encoding="utf-8")
    print("wrote", OUT / "turnaround_sheet.svg", len(t))
    print("wrote", OUT / "expressions_sheet.svg", len(e))


if __name__ == "__main__":
    main()
