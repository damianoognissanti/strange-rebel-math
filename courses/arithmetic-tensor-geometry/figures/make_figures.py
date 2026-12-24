#!/usr/bin/env python3
"""Draws every figure in this course as SVG. Needs only Python 3.8 or later.

    python3 figures/make_figures.py

The banner for the front page is written to ../../assets/banner.svg.
Change a number here and run the script again. Do not edit the SVG files by hand.
"""
import re
from html import escape
from math import atan2, cos, degrees, hypot, pi, sin, sqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parents[2] / "assets"

PAPER, EDGE = "#FCF9F2", "#E4DCCB"
INK, MUTED, FAINT = "#1D2733", "#5B6673", "#B9C0C6"
TEAL, RED, GOLD = "#0B7A75", "#C8441B", "#9A6410"
TEAL_L, RED_L, GOLD_L = "#D9EDEA", "#FBE3D8", "#F6E9CC"
SERIF = "Georgia, 'Times New Roman', serif"
SANS = "'Helvetica Neue', Helvetica, Arial, sans-serif"


class Fig:
    def __init__(self, w, h, title, desc, bg=PAPER, edge=EDGE):
        self.w, self.h, self.o = w, h, []
        self.head = (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
            f'width="{w}" height="{h}" role="img" aria-labelledby="t d">'
            f"<title id=\"t\">{escape(title)}</title><desc id=\"d\">{escape(desc)}</desc>"
            f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="14" fill="{bg}" stroke="{edge}" stroke-width="1.5"/>'
        )

    def add(self, s):
        self.o.append(s)

    def line(self, a, b, c=INK, w=2, dash=None, cap="round"):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{c}" stroke-width="{w}" stroke-linecap="{cap}"{d}/>')

    def poly(self, pts, fill="none", c=INK, w=2, dash=None, close=True):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        tag = "polygon" if close else "polyline"
        p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        self.add(f'<{tag} points="{p}" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"{d}/>')

    def rect(self, x, y, w, h, fill="none", c=INK, sw=1.5, rx=6):
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{c}" stroke-width="{sw}"/>')

    def dot(self, p, r=6, fill=INK, c="none", w=0):
        self.add(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="{w}"/>')

    def text(self, x, y, s, size=16, c=INK, anchor="middle", font=SANS, weight="normal", style="normal", rot=None):
        r = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot else ""
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-size="{size}" fill="{c}" text-anchor="{anchor}" font-weight="{weight}" font-style="{style}"{r}>{escape(s)}</text>')

    def rich(self, x, y, s, size=16, c=INK, anchor="middle", font=SANS, style="normal"):
        """Text where ^{...} is raised."""
        out = ""
        for part in re.split(r"(\^\{[^}]*\})", s):
            if part.startswith("^{"):
                out += f'<tspan dy="{-size * 0.36:.1f}" font-size="{size * 0.7:.1f}">{escape(part[2:-1])}</tspan><tspan dy="{size * 0.36:.1f}">\u200b</tspan>'
            else:
                out += escape(part)
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-size="{size}" fill="{c}" text-anchor="{anchor}" font-style="{style}">{out}</text>')

    def math(self, x, y, s, size=18, c=INK, anchor="middle", weight="normal"):
        self.text(x, y, s, size, c, anchor, SERIF, weight, "italic")

    def site(self, p, name, r=15, fill=INK):
        self.dot(p, r, fill)
        self.text(p[0], p[1] + r * 0.36, name, r * 1.05, "#FFFFFF", font=SERIF, style="italic")

    def arrow(self, a, b, c=MUTED, w=2, head=9):
        t = atan2(b[1] - a[1], b[0] - a[0])
        self.line(a, (b[0] - head * 0.8 * cos(t), b[1] - head * 0.8 * sin(t)), c, w)
        tri = [b] + [(b[0] - head * cos(t + s), b[1] - head * sin(t + s)) for s in (0.45, -0.45)]
        self.poly(tri, fill=c, c=c, w=1)

    def save(self, path):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(self.head + "\n" + "\n".join(self.o) + "\n</svg>\n", encoding="utf-8")
        print("wrote", path.name)


def triangle(cx, base_y, side):
    h = side * sqrt(3) / 2
    return (cx - side / 2, base_y), (cx + side / 2, base_y), (cx, base_y - h)


def mid(a, b, t=0.5):
    return a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t


def wire():
    f = Fig(760, 290, "A wire", "Two sites X and Y joined by a wire that carries one shared index, next to the four by four identity matrix that describes it.")
    f.text(30, 38, "A wire: two sites share one index", 19, anchor="start", weight="bold")
    a, b = (90, 150), (330, 150)
    f.line(a, b, TEAL, 7)
    f.site(a, "X", 19)
    f.site(b, "Y", 19)
    f.math(210, 132, "the same j", 19, TEAL)
    f.line((90, 196), (330, 196), MUTED, 1.5)
    for x in (90, 330):
        f.line((x, 189), (x, 203), MUTED, 1.5)
    f.text(210, 220, "length", 15, MUTED)
    f.text(210, 262, "price = length × number of bits", 17, INK, weight="bold")
    x0, y0, s = 500, 76, 40
    for i in range(4):
        for j in range(4):
            on = i == j
            f.rect(x0 + j * s, y0 + i * s, s, s, TEAL if on else "#FFFFFF", EDGE, 1.2, 3)
            f.text(x0 + j * s + s / 2, y0 + i * s + s / 2 + 6, "1" if on else "0", 17, "#FFFFFF" if on else FAINT, weight="bold" if on else "normal")
    f.text(x0 + 2 * s, y0 - 12, "what Y sees", 14, MUTED)
    f.text(x0 - 14, y0 + 2 * s, "what X sees", 14, MUTED, rot=-90)
    f.text(x0 + 2 * s, 262, "four values = 2 bits", 15, MUTED)
    f.save(HERE / "wire.svg")


def three_ways():
    f = Fig(760, 330, "Sharing one bit between three sites", "Three panels on a unit triangle. Two wires cost 2 per bit. Three wires with a trick approach 3/2. Half the perimeter is 3/2.")
    side, base = 150, 236
    for i, (head, foot, col) in enumerate((
        ("Two wires", "2 per bit", INK),
        ("Three wires and a trick", "close to 3/2 per bit", TEAL),
        ("The price", "half the perimeter = 3/2", RED),
    )):
        cx = 130 + 250 * i
        x, y, w = triangle(cx, base, side)
        f.text(cx, 42, head, 18, weight="bold")
        if i == 0:
            f.poly((x, y, w), c=FAINT, w=1.5, dash="4 6")
            f.line(x, w, INK, 7)
            f.line(w, y, INK, 7)
        elif i == 1:
            for p, q in ((x, y), (y, w), (w, x)):
                f.line(p, q, TEAL, 7)
        else:
            f.poly((x, y, w), fill=RED_L, c=FAINT, w=2)
            f.poly((x, w, mid(w, y)), c=RED, w=7, close=False)
        for p, n in ((x, "X"), (y, "Y"), (w, "W")):
            f.site(p, n, 15)
        f.text(cx, 290, foot, 17, col, weight="bold")
    for x in (255, 505):
        f.line((x, 30), (x, 300), EDGE, 1.5)
    f.save(HERE / "three-ways.svg")


def prices():
    f = Fig(760, 250, "Prices of one shared bit", "Five arrangements of sites with the price of one shared bit: segment 1, three on a line 1, unit triangle 3/2, triangle with a site in the middle 3/2, unit square 2.")
    s, base = 96, 150
    data = []
    cx = 82
    data.append((cx, [(cx - s / 2, base), (cx + s / 2, base)], None, "1", "two sites"))
    cx = 231
    data.append((cx, [(cx - s / 2, base), (cx + s / 2, base)], (cx - 8, base), "1", "a stop on the way"))
    cx = 380
    data.append((cx, list(triangle(cx, base, s)), None, "3/2", "unit triangle"))
    cx = 529
    t = list(triangle(cx, base, s))
    data.append((cx, t, (cx, base - s * sqrt(3) / 6), "3/2", "a site inside"))
    cx = 678
    data.append((cx, [(cx - s / 2, base), (cx + s / 2, base), (cx + s / 2, base - s), (cx - s / 2, base - s)], None, "2", "unit square"))
    for cx, pts, extra, price, label in data:
        if len(pts) > 2:
            f.poly(pts, fill=TEAL_L, c=TEAL, w=4)
        else:
            f.line(pts[0], pts[1], TEAL, 5)
        for p in pts:
            f.dot(p, 7.5, INK)
        if extra:
            f.dot(extra, 7.5, GOLD)
        f.text(cx, 200, price, 26, INK, font=SERIF, weight="bold")
        f.text(cx, 226, label, 15, MUTED)
    f.save(HERE / "prices.svg")


def progression():
    f = Fig(760, 420, "The progression trick", "Three wires carry the numbers u, v and t around a triangle. Each site keeps only pairs whose difference is allowed. Together the rules leave exactly the evenly spaced triples.")
    f.text(30, 38, "Three wires, three local rules", 19, anchor="start", weight="bold")
    x, y, w = triangle(380, 262, 190)
    for p, q in ((x, y), (y, w), (w, x)):
        f.line(p, q, TEAL, 6)
    for p, n in ((x, "X"), (y, "Y"), (w, "W")):
        f.site(p, n, 17)
    f.math(mid(x, w)[0] - 20, mid(x, w)[1], "u", 23, TEAL)
    f.math(mid(w, y)[0] + 20, mid(w, y)[1], "v", 23, TEAL)
    f.math(380, 288, "t", 23, TEAL)
    f.text(418, 88, "W sees u and v.", 15, INK, "start")
    f.text(418, 110, "Keeps them if v − u is in M.", 15, RED, "start")
    f.text(506, 240, "Y sees v and t.", 15, INK, "start")
    f.text(506, 262, "Keeps them if t − v is in M.", 15, RED, "start")
    f.text(254, 240, "X sees u and t.", 15, INK, "end")
    f.text(254, 262, "Keeps them if (t − u)/2 is in M.", 15, RED, "end")
    ly = 350
    f.line((130, ly), (630, ly), MUTED, 2)
    xs = (220, 380, 540)
    for px, n, v in zip(xs, "uvt", ("x", "x + m", "x + 2m")):
        f.dot((px, ly), 9, TEAL)
        f.math(px, ly - 18, n, 20, TEAL)
        f.math(px, ly + 32, v, 18)
    for a in (0, 1):
        f.math((xs[a] + xs[a + 1]) / 2, ly - 12, "m", 18, MUTED)
    f.text(380, 406, "What survives: evenly spaced triples. Each site can read off both x and m.", 15, INK)
    f.save(HERE / "progression.svg")


def random_line():
    f = Fig(760, 370, "A random line", "Left: a line that separates the sites crosses the boundary of their hull exactly twice. Right: the lines in one direction that separate the sites fill a strip as wide as the shadow of the hull.")
    f.text(30, 38, "In and out: two crossings", 18, anchor="start", weight="bold")
    f.text(400, 38, "One direction: count by the shadow", 18, anchor="start", weight="bold")
    shape = [(0, 60), (70, -20), (170, 0), (200, 90), (90, 140)]
    inner = [(45, 70), (130, 80)]
    ox, oy = 80, 120
    P = [(ox + a, oy + b) for a, b in shape]
    f.poly(P, fill=TEAL_L, c=TEAL, w=4)
    for p in P + [(ox + a, oy + b) for a, b in inner]:
        f.dot(p, 7, INK)

    def cross(a, b):
        hits = []
        for p, q in zip(P, P[1:] + P[:1]):
            d = (b[0] - a[0]) * (q[1] - p[1]) - (b[1] - a[1]) * (q[0] - p[0])
            if abs(d) < 1e-9:
                continue
            s = ((p[0] - a[0]) * (b[1] - a[1]) - (p[1] - a[1]) * (b[0] - a[0])) / d
            if 0 <= s <= 1:
                hits.append((p[0] + s * (q[0] - p[0]), p[1] + s * (q[1] - p[1])))
        return hits

    a, b = (110, 300), (230, 70)
    f.line(a, b, RED, 3)
    hits = cross(a, b)
    assert len(hits) == 2, hits
    for h in hits:
        f.dot(h, 8, "#FFFFFF", RED, 3)
    f.line((40, 232), (120, 300), FAINT, 2.5, "6 6")
    f.text(180, 336, "Splits the sites: crosses the boundary twice.", 14, INK)
    f.line((375, 60), (375, 340), EDGE, 1.5)
    ox2, oy2 = 470, 100
    P2 = [(ox2 + a, oy2 + b) for a, b in shape]
    lo, hi = min(p[0] for p in P2), max(p[0] for p in P2)
    for i in range(9):
        x = lo + (hi - lo) * (i + 0.5) / 9
        f.line((x, 62), (x, 268), RED, 1.4, "3 5")
    for x in (lo - 36, lo - 14, hi + 14, hi + 36):
        f.line((x, 62), (x, 268), FAINT, 1.4, "3 5")
    f.poly(P2, fill=TEAL_L, c=TEAL, w=4)
    for p in P2 + [(ox2 + a, oy2 + b) for a, b in inner]:
        f.dot(p, 7, INK)
    f.line((lo, 288), (hi, 288), INK, 5)
    for x in (lo, hi):
        f.line((x, 278), (x, 298), INK, 2)
    f.text((lo + hi) / 2, 316, "width of the shadow", 15, INK, weight="bold")
    f.text((lo + hi) / 2, 340, "Red lines split the sites. Grey lines miss them.", 14, MUTED)
    f.save(HERE / "random-line.svg")


def two_errors():
    f = Fig(760, 420, "Two kinds of error", "Top: multiples of 2^q are far apart, so a number that is both divisible by 2^q and smaller than 2^q is zero. Bottom: the two by two identity written as a rank-one matrix plus a matrix divisible by 8 plus a small matrix.")
    f.text(30, 38, "Two kinds of error", 19, anchor="start", weight="bold")
    ly = 112
    f.line((60, ly), (700, ly), MUTED, 2)
    f.rect(350, ly - 15, 60, 30, RED_L, RED, 1.5, 8)
    for x, s in ((140, "−2^{q}"), (380, "0"), (620, "2^{q}")):
        f.line((x, ly - 20), (x, ly + 20), TEAL, 4)
        f.rich(x, ly + 44, s, 19, TEAL, font=SERIF, style="italic")
    f.text(380, 78, "small error", 15, RED, weight="bold")
    f.text(620, 78, "divisible error", 15, TEAL, weight="bold")
    f.text(140, 78, "divisible error", 15, TEAL, weight="bold")
    f.rich(380, 186, "A whole number that is divisible by 2^{q} and smaller than 2^{q} in size must be 0.", 15.5)
    f.line((40, 208), (720, 208), EDGE, 1.5)

    def matrix(cx, cy, m, w, c):
        s_h = 38
        for i in range(2):
            for j in range(2):
                f.text(cx + (j - 0.5) * w, cy + (i - 0.5) * s_h + 7, m[i][j], 20, c, font=SERIF)
        hw, hh = w + 4, s_h + 2
        for sgn in (-1, 1):
            x = cx + sgn * hw
            f.poly([(x - sgn * 8, cy - hh), (x, cy - hh), (x, cy + hh), (x - sgn * 8, cy + hh)], c=INK, w=2, close=False)

    cy = 292
    f.text(30, 236, "Used together, they can fool rank (here q = 3)", 17, anchor="start", weight="bold")
    matrix(92, cy, (("1", "0"), ("0", "1")), 34, INK)
    f.text(154, cy + 7, "=", 24)
    matrix(256, cy, (("65", "8"), ("8.125", "1")), 66, GOLD)
    f.text(350, cy + 7, "+", 24)
    matrix(443, cy, (("−64", "−8"), ("−8", "0")), 58, TEAL)
    f.text(530, cy + 7, "+", 24)
    matrix(638, cy, (("0", "0"), ("−0.125", "0")), 72, RED)
    for x, a, b, c in ((92, "the identity", "rank 2", INK), (256, "the fake", "rank 1", GOLD), (443, "divisible", "by 8", TEAL), (638, "small", "at most 1/8", RED)):
        f.text(x, 366, a, 16, c, weight="bold")
        f.text(x, 388, b, 15, MUTED)
    f.save(HERE / "two-errors.svg")


def cuts_fooled():
    f = Fig(760, 372, "Two tensors that every cut confuses", "Left: one index shared by all three sites. Right: a sum of three tensors, each a single wire. They have the same rank across every cut but different prices.")
    f.text(190, 42, "D: one index for all three", 18, weight="bold")
    f.text(570, 42, "U: a sum of three single wires", 18, weight="bold")
    f.line((380, 26), (380, 346), EDGE, 1.5)
    x, y, w = triangle(190, 196, 140)
    f.poly((x, y, w), fill=RED_L, c=RED, w=4)
    for p, n in ((x, "X"), (y, "Y"), (w, "W")):
        f.site(p, n, 15)
    for i, cx in enumerate((455, 570, 685)):
        x, y, w = triangle(cx, 176, 74)
        f.poly((x, y, w), c=FAINT, w=1.3, dash="3 5")
        p, q = ((x, y), (y, w), (w, x))[i]
        f.line(p, q, TEAL, 6)
        for r in (x, y, w):
            f.dot(r, 7.5, INK if r in (p, q) else FAINT)
        if i < 2:
            f.text(cx + 57, 156, "+", 24)
    f.text(190, 252, "rank across every cut:  d", 16)
    f.text(570, 252, "rank across every cut:  d", 16)
    f.text(190, 300, "price for d = 1024", 15, MUTED)
    f.text(570, 300, "price for d = 1024", 15, MUTED)
    f.text(190, 330, "15", 26, RED, font=SERIF, weight="bold")
    f.text(570, 330, "at most 12.4", 26, TEAL, font=SERIF, weight="bold")
    f.save(HERE / "cuts-fooled.svg")


def two_places():
    f = Fig(760, 392, "One matrix at two places", "The same matrix with entries in Z[sqrt 2]. At the first place it hardly moves the unit square. At the second it stretches the square to a sliver close to a line.")
    f.text(180, 40, "Place 1:  √2 = 1.414…", 18, weight="bold")
    f.text(550, 40, "Place 2:  √2 = −1.414…", 18, weight="bold")
    f.line((340, 26), (340, 366), EDGE, 1.5)

    def shear(ox, oy, s, k, col, light):
        sq = [(0, 0), (1, 0), (1, 1), (0, 1)]
        f.poly([(ox + a * s, oy - b * s) for a, b in sq], c=FAINT, w=2, dash="5 5")
        im = [(a + k * b, b) for a, b in sq]
        f.poly([(ox + a * s, oy - b * s) for a, b in im], fill=light, c=col, w=4)
        for i in range(1, 4):
            t = i / 4
            f.line((ox + k * t * s, oy - t * s), (ox + (1 + k * t) * s, oy - t * s), col, 1)
            f.line((ox + t * s, oy), (ox + (t + k) * s, oy - s), col, 1)

    shear(108, 236, 140, 3 - 2 * sqrt(2), TEAL, TEAL_L)
    shear(392, 178, 46, 3 + 2 * sqrt(2), RED, RED_L)
    f.math(180, 276, "u = 3 − 2√2 = 0.17…", 18, TEAL)
    f.math(550, 276, "u becomes 3 + 2√2 = 5.83…", 18, RED)
    f.text(180, 312, "almost the identity", 17, INK, weight="bold")
    f.text(550, 312, "the square is becoming a line:", 17, INK, weight="bold")
    f.text(550, 334, "almost rank one", 17, INK, weight="bold")
    f.text(180, 360, "dashed: the unit square before", 14, MUTED)
    f.text(550, 360, "same matrix, other root of x² = 2", 14, MUTED)
    f.save(HERE / "two-places.svg")


def course_map():
    f = Fig(760, 640, "From tensors to Birch and Swinnerton-Dyer", "A chart of papers. Strassen and Bryant-Tupper lead to Euclidean tensor geometry, then arithmetic tensor geometry, then the papers used in the proof of the rank conjecture.")

    def box(cx, y, w, h, a, b, fill="#FFFFFF", c=INK, tc=INK):
        f.rect(cx - w / 2, y, w, h, fill, c, 2, 9)
        f.text(cx, y + h / 2 - 5, a, 15.5, tc, weight="bold")
        f.text(cx, y + h / 2 + 15, b, 13.5, MUTED)

    H = 56
    box(200, 26, 300, H, "Strassen, 1986–1991", "the asymptotic spectrum of tensors", GOLD_L, GOLD)
    box(560, 26, 300, H, "Bryant and Tupper, 2014", "diversities: measuring groups of points", GOLD_L, GOLD)
    box(380, 126, 430, H, "Euclidean tensor geometry, 24 Nov 2026", "prices exist, and a wire costs its length")
    box(380, 226, 430, H + 8, "Arithmetic tensor geometry, 11 Dec 2026", "the price survives two kinds of error", TEAL_L, TEAL)
    f.text(608, 254, "this course", 15, TEAL, "start", weight="bold")
    f.text(608, 273, "stops here", 15, TEAL, "start", weight="bold")
    box(160, 346, 262, H, "Extended Riemann hypothesis", "11 Dec 2026")
    box(380 + 60, 346, 214, H, "Adelic comparison", "14 Dec 2026")
    box(655, 346, 170, H, "abc, Schanuel, …", "11 Dec 2026")
    box(205, 456, 330, H, "Riemann hypothesis for elliptic curves", "and symmetric powers, 19 Dec 2026")
    box(560, 456, 330, H, "Finiteness of Tate–Shafarevich groups", "19 Dec 2026")
    box(380, 560, 430, H, "Birch and Swinnerton-Dyer, rank part", "19 Dec 2026", RED_L, RED)
    f.arrow((200, 82), (310, 125))
    f.arrow((560, 82), (450, 125))
    f.arrow((380, 182), (380, 225))
    f.arrow((290, 290), (180, 345))
    f.arrow((400, 290), (432, 345))
    f.arrow((520, 290), (640, 345))
    f.arrow((165, 402), (185, 455))
    f.arrow((400, 402), (285, 455))
    f.arrow((480, 402), (540, 455))
    f.arrow((225, 512), (310, 559))
    f.arrow((540, 512), (450, 559))
    f.save(HERE / "map.svg")


def banner():
    dark = "#16202B"
    f = Fig(1200, 320, "Strange Rebel Math", "AI-discovered mathematics, explained to humans.", dark, dark)
    pts = [(842, 238), (906, 92), (1010, 196), (1088, 66), (1142, 232), (980, 270)]
    wires = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (2, 5), (1, 3), (2, 4), (0, 2)]
    f.poly((pts[1], pts[2], pts[3]), fill="#0B7A75", c="none", w=0)
    f.poly((pts[0], pts[2], pts[5]), fill="#8E3416", c="none", w=0)
    for i, j in wires:
        f.line(pts[i], pts[j], "#5F7385", 2.5)
    for i, j in ((1, 2), (2, 3), (3, 1)):
        f.line(pts[i], pts[j], "#5CC9BF", 5)
    for i, j in ((0, 2), (2, 5), (5, 0)):
        f.line(pts[i], pts[j], "#F08A5D", 5)
    for p in pts:
        f.dot(p, 10, "#FCF9F2")
    f.text(70, 146, "Strange Rebel Math", 66, "#FCF9F2", "start", SERIF, "bold")
    f.text(72, 204, "AI-discovered mathematics, explained to humans", 27, "#C9D3DB", "start")
    f.save(ASSETS / "banner.svg")


if __name__ == "__main__":
    for draw in (wire, three_ways, prices, progression, random_line, two_errors, cuts_fooled, two_places, course_map, banner):
        draw()
