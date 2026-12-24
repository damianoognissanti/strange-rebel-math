#!/usr/bin/env python3
"""Draws every figure in this course as SVG. Needs only Python 3.8 or later.

    python3 figures/make_figures.py

It takes a few seconds. Change a number here and run the script again.
Do not edit the SVG files by hand.
"""
import cmath
import math
import re
from bisect import bisect_right
from fractions import Fraction
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent

PAPER, EDGE = "#FCF9F2", "#E4DCCB"
INK, MUTED, FAINT = "#1D2733", "#5B6673", "#B9C0C6"
TEAL, RED, GOLD = "#0B7A75", "#C8441B", "#9A6410"
TEAL_L, RED_L, GOLD_L = "#D9EDEA", "#FBE3D8", "#F6E9CC"
SERIF = "Georgia, 'Times New Roman', serif"
SANS = "'Helvetica Neue', Helvetica, Arial, sans-serif"
LOG = math.log


class Fig:
    def __init__(self, w, h, title, desc):
        self.w, self.h, self.o = w, h, []
        self.head = (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
            f'width="{w}" height="{h}" role="img" aria-labelledby="t d">'
            f"<title id=\"t\">{escape(title)}</title><desc id=\"d\">{escape(desc)}</desc>"
            f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="14" fill="{PAPER}" stroke="{EDGE}" stroke-width="1.5"/>'
        )

    def add(self, s):
        self.o.append(s)

    def line(self, a, b, c=INK, w=2, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"{d}/>')

    def poly(self, pts, fill="none", c=INK, w=2, dash=None, close=True, opacity=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        o = f' fill-opacity="{opacity}"' if opacity is not None else ""
        tag = "polygon" if close else "polyline"
        p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        self.add(f'<{tag} points="{p}" fill="{fill}"{o} stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"{d}/>')

    def rect(self, x, y, w, h, fill="none", c=INK, sw=1.5, rx=6):
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{c}" stroke-width="{sw}"/>')

    def dot(self, p, r=6, fill=INK, c="none", w=0):
        self.add(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="{w}"/>')

    def text(self, x, y, s, size=16, c=INK, anchor="middle", font=SANS, weight="normal", style="normal", rot=None):
        r = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot else ""
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-size="{size}" fill="{c}" text-anchor="{anchor}" font-weight="{weight}" font-style="{style}"{r}>{escape(s)}</text>')

    def rich(self, x, y, s, size=16, c=INK, anchor="middle", font=SANS, style="normal", weight="normal"):
        """Text where ^{...} is raised and _{...} is lowered."""
        out = ""
        for part in re.split(r"([\^_]\{[^}]*\})", s):
            if part[:2] in ("^{", "_{"):
                dy = -size * 0.36 if part[0] == "^" else size * 0.22
                out += (f'<tspan dy="{dy:.1f}" font-size="{size * 0.7:.1f}">{escape(part[2:-1])}</tspan>'
                        f'<tspan dy="{-dy:.1f}">\u200b</tspan>')
            else:
                out += escape(part)
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-size="{size}" fill="{c}" text-anchor="{anchor}" font-style="{style}" font-weight="{weight}">{out}</text>')

    def site(self, p, name, r=15, fill=INK, size=None):
        self.dot(p, r, fill)
        self.text(p[0], p[1] + r * 0.36, name, size or r * 1.05, "#FFFFFF", font=SERIF, style="italic")

    def arrow(self, a, b, c=MUTED, w=2, head=9):
        t = math.atan2(b[1] - a[1], b[0] - a[0])
        self.line(a, (b[0] - head * 0.8 * math.cos(t), b[1] - head * 0.8 * math.sin(t)), c, w)
        tri = [b] + [(b[0] - head * math.cos(t + s), b[1] - head * math.sin(t + s)) for s in (0.45, -0.45)]
        self.poly(tri, fill=c, c=c, w=1)

    def box(self, cx, y, w, h, a, b, fill="#FFFFFF", c=INK):
        self.rect(cx - w / 2, y, w, h, fill, c, 2, 9)
        self.rich(cx, y + h / 2 - 4, a, 15.5, INK, weight="bold")
        self.rich(cx, y + h / 2 + 16, b, 13.5, MUTED)

    def save(self, name):
        (HERE / name).write_text(self.head + "\n" + "\n".join(self.o) + "\n</svg>\n", encoding="utf-8")
        print("wrote", name)


def sieve(n):
    flags = bytearray([1]) * (n + 1)
    flags[0] = flags[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if flags[i]:
            flags[i * i :: i] = bytes(len(range(i * i, n + 1, i)))
    return [i for i, f in enumerate(flags) if f]


PRIMES = sieve(1_000_000)

BERNOULLI = [Fraction(1, 6), Fraction(-1, 30), Fraction(1, 42), Fraction(-1, 30), Fraction(5, 66),
             Fraction(-691, 2730), Fraction(7, 6), Fraction(-3617, 510), Fraction(43867, 798),
             Fraction(-174611, 330)]


def zeta(s, terms=60):
    s = complex(s)
    total = sum(n ** -s for n in range(1, terms))
    total += terms ** (1 - s) / (s - 1) + terms ** -s / 2
    rising, fact = s, 2
    for k, b in enumerate(BERNOULLI, start=1):
        if k > 1:
            rising *= (s + 2 * k - 3) * (s + 2 * k - 2)
            fact *= (2 * k - 1) * (2 * k)
        total += float(b) / fact * rising * terms ** (-s - 2 * k + 1)
    return total


def hardy_z(t):
    th = (t / 2 * LOG(t / (2 * math.pi)) - t / 2 - math.pi / 8
          + 1 / (48 * t) + 7 / (5760 * t ** 3) + 31 / (80640 * t ** 5))
    return (cmath.exp(1j * th) * zeta(complex(0.5, t))).real


def zeros_up_to(top, step=0.05):
    found, t, z = [], 10.0, hardy_z(10.0)
    while t < top:
        t2 = min(t + step, top)
        z2 = hardy_z(t2)
        if z * z2 < 0:
            a, b, za = t, t2, z
            for _ in range(45):
                c = (a + b) / 2
                zc = hardy_z(c)
                if za * zc <= 0:
                    b = c
                else:
                    a, za = c, zc
            found.append((a + b) / 2)
        t, z = t2, z2
    return found


ZEROS = zeros_up_to(100.0)


def waves():
    f = Fig(760, 420, "The primes as waves",
            "A staircase shows psi(x), the weighted count of prime powers up to x, for x up to 30. "
            "A smooth curve, x minus the waves from the 29 pairs of zeros below height 100, follows the steps.")
    x0, x1, y0, y1, xmax, ymax = 80, 720, 360, 80, 31, 32

    def P(x, y):
        return x0 + (x1 - x0) * x / xmax, y0 - (y0 - y1) * y / ymax

    f.line(P(0, 0), P(xmax, 0), MUTED, 1.5)
    f.line(P(0, 0), P(0, ymax), MUTED, 1.5)
    for t in range(5, 31, 5):
        f.line(P(t, 0), (P(t, 0)[0], y0 + 6), MUTED, 1.5)
        f.text(P(t, 0)[0], y0 + 24, str(t), 14, MUTED)
    for t in (10, 20, 30):
        f.line(P(0, t), (x0 - 6, P(0, t)[1]), MUTED, 1.5)
        f.text(x0 - 12, P(0, t)[1] + 5, str(t), 14, MUTED, "end")
    f.text(x1, y0 + 24, "x", 16, MUTED, font=SERIF, style="italic")
    f.line(P(0, 0), P(xmax, xmax), FAINT, 1.5, "6 6")

    stairs, level = [P(0, 0)], 0.0
    for n in range(2, xmax + 1):
        p = next((q for q in PRIMES if q <= n and n % q == 0), None)
        if p is not None and p ** round(LOG(n) / LOG(p)) == n:
            stairs += [P(n, level)]
            level += LOG(p)
            stairs += [P(n, level)]
    stairs.append(P(xmax, level))
    f.poly(stairs, c=INK, w=2.5, close=False)

    def approx(x):
        s = x - LOG(2 * math.pi) - 0.5 * LOG(1 - x ** -2)
        for g in ZEROS:
            rho = complex(0.5, g)
            s -= 2 * (x ** rho / rho).real
        return s

    smooth = [P(x, max(-1.0, min(ymax, approx(x)))) for x in (1.6 + i * (xmax - 1.6) / 1400 for i in range(1401))]
    f.poly(smooth, c=TEAL, w=2, close=False)

    lx, ly = 105, 108
    f.line((lx, ly), (lx + 34, ly), INK, 2.5)
    f.rich(lx + 46, ly + 5, "ψ(x), the weighted count of prime powers up to x", 14.5, INK, "start")
    f.line((lx, ly + 26), (lx + 34, ly + 26), TEAL, 2.5)
    f.text(lx + 46, ly + 31, "x minus the waves from the 29 pairs of zeros below height 100", 14.5, INK, "start")
    f.line((lx, ly + 52), (lx + 34, ly + 52), FAINT, 1.5, "6 6")
    f.text(lx + 46, ly + 57, "the straight line y = x", 14.5, INK, "start")
    f.text(30, 44, "The primes as waves", 19, anchor="start", weight="bold")
    f.save("waves.svg")


def zeros_figure():
    f = Fig(760, 440, "Zeros of the zeta function",
            "The critical strip between real part 0 and 1, with the critical line at real part one half. "
            "The first five zeros above the axis and their mirror images lie on the line. "
            "The pole at 1 and the trivial zero at -2 are marked. Four hollow points show how zeros off the line would come in groups of four.")
    ox, oy, sx, sy = 300, 215, 120, 5.2

    def P(re, im):
        return ox + sx * re, oy - sy * im

    f.rect(P(0, 0)[0], 30, sx, 372, TEAL_L, "none", 0, 0)
    f.line((40, oy), (510, oy), MUTED, 1.5)
    f.line((ox, 26), (ox, 406), MUTED, 1.5)
    f.line(P(0.5, 35)[0:2], P(0.5, -35)[0:2], TEAL, 2, "6 5")
    for im in (10, 20, 30, -10, -20, -30):
        f.line((ox - 5, P(0, im)[1]), (ox + 5, P(0, im)[1]), MUTED, 1.5)
        f.text(ox - 10, P(0, im)[1] + 5, f"{im}i" if im > 0 else f"−{-im}i", 13, MUTED, "end")
    for re, lab in ((-2, "−2"), (1, "1")):
        f.line((P(re, 0)[0], oy - 5), (P(re, 0)[0], oy + 5), MUTED, 1.5)
    f.text(P(-2, 0)[0], oy + 26, "−2", 14, MUTED)
    f.text(P(1, 0)[0] + 12, oy + 22, "1", 14, MUTED)
    f.text(ox - 8, oy + 22, "0", 14, MUTED, "end")
    for g in ZEROS[:5]:
        f.dot(P(0.5, g), 5.5, TEAL)
        f.dot(P(0.5, -g), 5.5, TEAL)
    f.dot(P(-2, 0), 6, INK)
    x, y = P(1, 0)
    f.line((x - 7, y - 7), (x + 7, y + 7), RED, 3)
    f.line((x - 7, y + 7), (x + 7, y - 7), RED, 3)
    for re in (0.82, 0.18):
        for im in (27, -27):
            f.dot(P(re, im), 6.5, PAPER, RED, 2.5)
    f.text(P(0.5, 0)[0], 426, "critical strip", 13.5, TEAL)

    lx = 540
    f.text(lx, 60, "Zeros of the zeta function", 17, anchor="start", weight="bold")
    f.dot((lx + 8, 96), 5.5, TEAL)
    f.text(lx + 24, 101, "zeros on the line Re s = ½", 14, INK, "start")
    f.text(lx + 24, 120, "(the first five above the axis,", 13, MUTED, "start")
    f.text(lx + 24, 137, "and their mirror images)", 13, MUTED, "start")
    f.dot((lx + 8, 172), 6.5, PAPER, RED, 2.5)
    f.text(lx + 24, 177, "a zero off the line would", 14, INK, "start")
    f.text(lx + 24, 196, "come with three partners", 14, INK, "start")
    f.line((lx + 1, 223), (lx + 15, 237), RED, 3)
    f.line((lx + 1, 237), (lx + 15, 223), RED, 3)
    f.text(lx + 24, 235, "the pole at s = 1", 14, INK, "start")
    f.dot((lx + 8, 268), 6, INK)
    f.text(lx + 24, 273, "a trivial zero", 14, INK, "start")
    f.text(lx, 330, "The real direction is stretched:", 13, MUTED, "start")
    f.text(lx, 348, "the strip is only 1 wide.", 13, MUTED, "start")
    f.save("zeros.svg")


def hasse():
    f = Fig(760, 440, "Points on elliptic curves",
            "For every prime p from 5 to 113, dots show every value of p + 1 - N that occurs among the elliptic curves "
            "y^2 = x^3 + ax + b over the field with p elements. All lie between the curves minus and plus 2 times the square root of p.")
    x0, x1, yc, sy, pmax = 80, 720, 225, 7.2, 120

    def P(p, t):
        return x0 + (x1 - x0) * p / pmax, yc - sy * t

    f.line(P(0, 0), P(pmax, 0), FAINT, 1.2)
    f.line((x0, P(0, 24)[1]), (x0, P(0, -24)[1]), MUTED, 1.5)
    f.line((x0, P(0, -24)[1]), (x1, P(0, -24)[1]), MUTED, 1.5)
    for t in (-20, -10, 0, 10, 20):
        f.line((x0 - 6, P(0, t)[1]), (x0, P(0, t)[1]), MUTED, 1.5)
        f.text(x0 - 10, P(0, t)[1] + 5, f"{t}".replace("-", "−"), 13, MUTED, "end")
    for p in range(20, 101, 20):
        f.line((P(p, 0)[0], P(0, -24)[1]), (P(p, 0)[0], P(0, -24)[1] + 6), MUTED, 1.5)
        f.text(P(p, 0)[0], P(0, -24)[1] + 23, str(p), 13, MUTED)
    f.text(x1, P(0, -24)[1] + 23, "p", 15, MUTED, "end", SERIF, style="italic")
    f.text(30, 232, "p + 1 − N", 14, MUTED, rot=-90)
    for sign in (1, -1):
        f.poly([P(p, sign * 2 * math.sqrt(p)) for p in [i / 4 for i in range(0, 4 * pmax + 1)]], c=RED, w=2.5, close=False)
    for p in PRIMES:
        if p < 5:
            continue
        if p > 113:
            break
        sq = [0] * p
        for y in range(p):
            sq[y * y % p] += 1
        traces = set()
        for a in range(p):
            fa = [(x * x * x + a * x) % p for x in range(p)]
            for b in range(p):
                if (4 * a ** 3 + 27 * b * b) % p:
                    traces.add(p + 1 - (1 + sum(sq[(v + b) % p] for v in fa)))
        for t in sorted(traces):
            f.dot(P(p, t), 2.2, INK)
    f.text(30, 40, "Every curve stays within 2√p of p + 1", 18, anchor="start", weight="bold")
    f.line((100, 360), (130, 360), RED, 2.5)
    f.text(138, 365, "± 2√p, Hasse's bound", 14, INK, "start")
    f.dot((115, 384), 3, INK)
    f.text(138, 389, "a value that occurs for some curve", 14, INK, "start")
    f.save("hasse.svg")


def mertens():
    f = Fig(760, 390, "Mertens's bound",
            "On a logarithmic scale for M from 10 to one million: the bound log M + 4 log 2 proved in lesson 3, "
            "the function log M, and the true sum of (log p)/p over primes up to M, which stays about 1.33 below log M.")
    x0, x1, y0, y1, ymax = 90, 700, 330, 60, 17.0

    def P(M, v):
        return x0 + (x1 - x0) * (math.log10(M) - 1) / 5, y0 - (y0 - y1) * v / ymax

    f.line(P(10, 0), P(10 ** 6, 0), MUTED, 1.5)
    f.line(P(10, 0), P(10, ymax), MUTED, 1.5)
    for k, lab in zip(range(1, 7), ("10", "100", "1,000", "10^{4}", "10^{5}", "10^{6}")):
        x = P(10 ** k, 0)[0]
        f.line((x, y0), (x, y0 + 6), MUTED, 1.5)
        f.rich(x, y0 + 24, lab, 14, MUTED)
    for v in (5, 10, 15):
        f.line((x0 - 6, P(10, v)[1]), (x0, P(10, v)[1]), MUTED, 1.5)
        f.text(x0 - 10, P(10, v)[1] + 5, str(v), 14, MUTED, "end")
    f.text(x1 + 28, y0 + 24, "M", 15, MUTED, "start", SERIF, style="italic")
    cum, s = [], 0.0
    for p in PRIMES:
        s += LOG(p) / p
        cum.append(s)
    grid = [10 ** (1 + 5 * i / 300) for i in range(301)]
    f.poly([P(M, LOG(M) + 4 * LOG(2)) for M in grid], c=RED, w=2.5, dash="8 6", close=False)
    f.poly([P(M, LOG(M)) for M in grid], c=MUTED, w=2, close=False)
    f.poly([P(M, cum[bisect_right(PRIMES, M) - 1]) for M in grid], c=TEAL, w=3, close=False)
    f.text(30, 40, "A classical bound from one determinant", 18, anchor="start", weight="bold")
    f.rich(P(10 ** 6, 0)[0] - 4, P(10 ** 6, LOG(10 ** 6) + 4 * LOG(2))[1] - 12, "log M + 4 log 2, proved in this lesson", 14, RED, "end")
    f.text(P(10 ** 6, 0)[0] + 6, P(10 ** 6, LOG(10 ** 6))[1] + 5, "log M", 14, MUTED, "start")
    f.rich(P(10 ** 3.9, 0)[0], P(10 ** 3.9, cum[bisect_right(PRIMES, 10 ** 3.9) - 1])[1] + 34, "the true sum of (log p)/p over p ≤ M", 14, TEAL, "start")
    f.save("mertens.svg")


def excess():
    f = Fig(760, 450, "A set with too many primes",
            "A wave on a logarithmic axis marked x, qx, q squared x and so on. Below, the range from x to qx is cut into six pieces. "
            "Each piece is moved by a power of q to a place where the wave is positive. The moved pieces form the set E.")
    x0, L, base, amp = 70, 135, 128, 42
    period, phase = 0.83 * L, 0.2 * L

    def wave(u):
        return math.cos(2 * math.pi * (u - phase) / period)

    f.text(30, 40, "Collecting the ranges with too many primes", 18, anchor="start", weight="bold")
    f.line((x0, base), (x0 + 4 * L, base), FAINT, 1.2, "5 5")
    pts = [(x0 + u, base - amp * wave(u)) for u in range(0, 4 * L + 1, 2)]
    f.poly(pts, c=GOLD, w=2.5, close=False)
    f.text(x0 + 4 * L + 12, base - 30, "more primes", 13.5, GOLD, "start")
    f.text(x0 + 4 * L + 12, base + 38, "fewer primes", 13.5, GOLD, "start")
    f.text(x0 + 4 * L + 12, base + 4, "average", 13.5, MUTED, "start")
    ay = 210
    f.line((x0 - 10, ay), (x0 + 4 * L + 10, ay), MUTED, 2)
    for k, lab in enumerate(("x", "qx", "q^{2}x", "q^{3}x", "q^{4}x")):
        f.line((x0 + k * L, ay - 6), (x0 + k * L, ay + 6), MUTED, 2)
        f.rich(x0 + k * L, ay + 26, lab, 15, MUTED, font=SERIF, style="italic")
    f.text(x0 + 4 * L, ay - 14, "logarithmic scale", 13.5, MUTED, "end")
    n, w, r1, r2 = 6, L / 6, 290, 360
    for i in range(n):
        a = i * w
        k = max(range(4), key=lambda k: sum(wave(a + k * L + t * w / 10) for t in range(11)))
        f.rect(x0 + a + 1.5, r1, w - 3, 14, FAINT, "none", 0, 3)
        f.rect(x0 + a + k * L + 1.5, r2, w - 3, 14, TEAL, "none", 0, 3)
        f.arrow((x0 + a + w / 2, r1 + 17), (x0 + a + k * L + w / 2, r2 - 3), MUTED, 1.4, 7)
    f.text(x0, r1 - 10, "the range (x, qx], cut into pieces", 14, INK, "start")
    f.rich(x0, r2 + 42, "the set E: each piece moved by a power of q to where the wave is positive", 14, TEAL, "start")
    f.text(x0, r2 + 64, "It still has logarithmic length log q.", 14, MUTED, "start")
    f.save("excess.svg")


def digits():
    f = Fig(760, 340, "Splitting a digit",
            "Three rows of boxes. y consists of the digit v followed by u, the last m digits. "
            "w has the digit v minus b to the power m followed by u. z has b to the power m followed by zeros. y equals w plus z.")
    f.text(30, 40, "y = w + z", 19, anchor="start", weight="bold", font=SERIF, style="italic")
    x0, dv, du = 110, 92, 300
    rows = ((95, "y", "v", GOLD_L, "u, the last m digits", "#FFFFFF"),
            (175, "w", "v − b^{m}", TEAL_L, "u", "#FFFFFF"),
            (255, "z", "b^{m}", RED_L, "0 0 0 … 0", "#FFFFFF"))
    for y, name, first, col, rest, col2 in rows:
        f.text(x0 - 26, y + 27, name, 22, INK, "end", SERIF, style="italic")
        f.rect(x0, y, dv, 40, col, INK, 1.5, 4)
        f.rect(x0 + dv, y, du, 40, col2, INK, 1.5, 4)
        f.rich(x0 + dv / 2, y + 26, first, 16, INK, font=SERIF, style="italic")
        f.rich(x0 + dv + du / 2, y + 26, rest, 15, INK if name != "z" else FAINT)
    f.rich(x0 + dv / 2, 86, "digit m", 13, MUTED)
    f.rich(x0 + dv + du / 2, 86, "digits 0 to m − 1", 13, MUTED)
    nx = x0 + dv + du + 26
    f.rich(nx, 120, "y = u + q^{m}v", 15, INK, "start", SERIF, style="italic")
    f.rich(nx, 190, "Modulo q^{m+1}, w shows u and", 14.5, INK, "start")
    f.rich(nx, 210, "c = v − b, but v can still be", 14.5, INK, "start")
    f.rich(nx, 230, "any digit.", 14.5, INK, "start")
    f.rich(nx, 272, "z = q^{m}b^{m} = (qb)^{m},", 15, INK, "start", SERIF, style="italic")
    f.rich(nx, 292, "an m-th power.", 14.5, INK, "start")
    f.save("digits.svg")


def two_points():
    f = Fig(760, 300, "Together or apart",
            "Left: the labels w and z sit together at one point, opposite the row index i. One local map can add w + z. "
            "Right: w and z sit at two different points. Each local map sees only one of them.")
    f.text(190, 42, "w and z at one point", 17, weight="bold")
    f.text(570, 42, "w and z at two points", 17, weight="bold")
    f.line((380, 26), (380, 278), EDGE, 1.5)
    a, b = (95, 140), (285, 140)
    f.line(a, b, TEAL, 6)
    f.site(a, "i", 17)
    f.dot(b, 25, INK)
    f.text(b[0], b[1] + 6, "w, z", 16, "#FFFFFF", font=SERIF, style="italic")
    f.text(190, 212, "One local map can turn the label", 14.5)
    f.rich(190, 233, "(w, z) into (w, z, w + z).", 14.5, INK, font=SERIF, style="italic")
    f.text(190, 260, "Appending y = w + z is free.", 14.5, TEAL, weight="bold")
    i, w, z = (465, 170), (570, 80), (675, 170)
    f.line(i, w, TEAL, 6)
    f.line(i, z, TEAL, 6)
    f.line(w, z, FAINT, 1.5, "4 6")
    f.site(i, "i", 17)
    f.site(w, "w", 17)
    f.site(z, "z", 17)
    f.text(570, 233, "Each local map sees only w or only z.", 14.5)
    f.text(570, 260, "Appending w + z has a price.", 14.5, RED, weight="bold")
    f.save("two-points.svg")


def triangle(cx, base_y, side):
    h = side * math.sqrt(3) / 2
    return (cx - side / 2, base_y), (cx + side / 2, base_y), (cx, base_y - h)


def matmul():
    f = Fig(760, 350, "Multiplying matrices with prices",
            "Left: R coordinatewise products, one index shared by the three corners X, Y and XY, with price three halves log R. "
            "Right: multiplying s by s matrices, three wires i, j and k along the sides, with price 3 log s. An arrow labelled local maps goes from left to right.")
    f.text(190, 40, "R products of numbers", 17, weight="bold")
    f.text(570, 40, "Multiplying s × s matrices", 17, weight="bold")
    x, y, w = triangle(190, 230, 170)
    f.poly((x, y, w), fill=RED_L, c=RED, w=4)
    for p, n in ((x, "X"), (y, "Y"), (w, "XY")):
        f.site(p, n, 18, size=15 if n == "XY" else None)
    f.text(190, 278, "one index with R values at all three", 14)
    f.text(190, 312, "price  (3/2) log R", 17, RED, weight="bold")
    x, y, w = triangle(570, 230, 170)
    for p, q in ((x, y), (y, w), (w, x)):
        f.line(p, q, TEAL, 6)
    f.text(570, 252, "j", 17, TEAL, font=SERIF, style="italic")
    f.text(518, 160, "i", 17, TEAL, font=SERIF, style="italic")
    f.text(622, 160, "k", 17, TEAL, font=SERIF, style="italic")
    for p, n in ((x, "X"), (y, "Y"), (w, "XY")):
        f.site(p, n, 18, size=15 if n == "XY" else None)
    f.text(570, 278, "three wires with s values each", 14)
    f.text(570, 312, "price  3 log s", 17, TEAL, weight="bold")
    f.arrow((320, 165), (440, 165), MUTED, 2.5, 11)
    f.text(380, 152, "local maps", 14, MUTED)
    f.save("matmul.svg")


def proof_map():
    f = Fig(760, 540, "The map of the proof",
            "Six boxes and a conclusion. A zero off the line leads to too many primes, counted m times, and then to the arithmetic bound. "
            "Pieces moved by powers of q lead to extra digits that stay independent, and then to the geometric construction. "
            "Both bounds apply to the same tensor, and as A grows they contradict each other.")
    W, H = 330, 66
    f.box(190, 30, W, H, "A zero off the line", "if the hypothesis fails", RED_L, RED)
    f.box(570, 30, W, H, "Pieces moved by powers of q", "lesson 4")
    f.box(190, 150, W, H, "Too many primes, counted m times", "lessons 4 and 5")
    f.box(570, 150, W, H, "Extra digits that stay independent", "lesson 5")
    f.box(190, 270, W, H, "Arithmetic bound", "e(T) ≤ o(1) for every admissible T", TEAL_L, TEAL)
    f.box(570, 270, W, H, "Geometric construction", "e(T) ≥ cA − o(A) for one admissible T", GOLD_L, GOLD)
    f.text(190, 360, "uses the product formula for tensors", 13.5, MUTED)
    f.text(570, 360, "uses arithmetic tensor geometry", 13.5, MUTED)
    f.box(380, 420, 560, 74, "The same T, and A → ∞", "a contradiction, so every zero lies on the line", "#FFFFFF", INK)
    f.arrow((355, 63), (404, 63))
    f.arrow((190, 96), (190, 149))
    f.arrow((570, 96), (570, 149))
    f.arrow((190, 216), (190, 269))
    f.arrow((570, 216), (570, 269))
    f.arrow((190, 372), (300, 419))
    f.arrow((570, 372), (460, 419))
    f.save("proof-map.svg")


if __name__ == "__main__":
    for draw in (waves, zeros_figure, hasse, mertens, excess, digits, two_points, matmul, proof_map):
        draw()
