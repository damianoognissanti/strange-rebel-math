#!/usr/bin/env python3
"""Checks the numbers and examples used in the crash course.

Needs only Python 3.8 or later, no packages:

    python3 check/check.py

Ranks are computed with exact fractions. Integrals are numerical.
A passing run checks the examples. It does not check the proofs.
"""
from fractions import Fraction
from itertools import product
from math import cos, hypot, log2, pi, sin, sqrt
import random
import sys

failures = 0


def check(name, ok, note=""):
    global failures
    if not ok:
        failures += 1
    print(("ok    " if ok else "FAIL  ") + name + (("   " + note) if note else ""))


def rank(rows):
    """Exact rank of a matrix given as a list of rows."""
    m = [[Fraction(x) for x in row] for row in rows]
    r = 0
    for c in range(len(m[0]) if m else 0):
        p = next((i for i in range(r, len(m)) if m[i][c] != 0), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        for i in range(r + 1, len(m)):
            if m[i][c] != 0:
                f = m[i][c] / m[r][c]
                m[i] = [a - f * b for a, b in zip(m[i], m[r])]
        r += 1
        if r == len(m):
            break
    return r


# --- Lessons 2 and 3: prices ----------------------------------------------

def hull(points):
    pts = sorted(set(points))
    if len(pts) <= 2:
        return pts

    def half(seq):
        out = []
        for p in seq:
            while len(out) > 1 and (
                (out[-1][0] - out[-2][0]) * (p[1] - out[-2][1])
                - (out[-1][1] - out[-2][1]) * (p[0] - out[-2][0])
            ) <= 0:
                out.pop()
            out.append(p)
        return out

    lower, upper = half(pts), half(pts[::-1])
    return lower[:-1] + upper[:-1]


def price(points):
    """Half the perimeter of the convex hull. A segment counts there and back."""
    h = hull(points)
    if len(h) < 2:
        return 0.0
    return sum(hypot(a[0] - b[0], a[1] - b[1]) for a, b in zip(h, h[1:] + h[:1])) / 2


def average_width(points, steps=20000):
    """Half the integral of the projected width over all directions."""
    total = 0.0
    for i in range(steps):
        t = pi * (i + 0.5) / steps
        v = [x * cos(t) + y * sin(t) for x, y in points]
        total += max(v) - min(v)
    return total * (pi / steps) / 2


print("Lessons 2 and 3: half the perimeter = what a random line sees")
H = sqrt(3) / 2
shapes = {
    "segment of length 1": ([(0, 0), (1, 0)], 1),
    "three sites on a line": ([(0, 0), (0.4, 0), (1, 0)], 1),
    "unit triangle": ([(0, 0), (1, 0), (0.5, H)], 1.5),
    "unit triangle + centre": ([(0, 0), (1, 0), (0.5, H), (0.5, H / 3)], 1.5),
    "unit square": ([(0, 0), (1, 0), (1, 1), (0, 1)], 2),
    "3-4-5 triangle": ([(0, 0), (4, 0), (0, 3)], 6),
}
for name, (pts, want) in shapes.items():
    a, b = price(pts), average_width(pts)
    check(name, abs(a - want) < 1e-12 and abs(a - b) < 1e-6, f"price {a:.4f}, by random lines {b:.4f}")


# --- Lesson 2: the progression trick --------------------------------------

def spaced_set(k):
    """Numbers below 3^k whose base-3 digits are all 0 or 1."""
    s = [0]
    for i in range(k):
        s += [x + 3 ** i for x in s]
    return sorted(s)


print("\nLesson 2: the progression trick")
for k in (1, 2, 3):
    M, N = spaced_set(k), 2 * 3 ** k
    S = set(M)
    no_ap = all(not (a != b and (a + b) % 2 == 0 and (a + b) // 2 in S) for a in M for b in M)
    kept = [
        (u, v, t)
        for u, v, t in product(range(N), repeat=3)
        if v - u in S and t - v in S and (t - u) % 2 == 0 and (t - u) // 2 in S
    ]
    good = all(v - u == t - v for u, v, t in kept)
    pairs_ok = all(len({f(x) for x in kept}) == len(kept)
                   for f in (lambda x: x[:2], lambda x: x[1:], lambda x: (x[0], x[2])))
    count = sum(N - 2 * m for m in M)
    check(f"k={k}: only progressions survive, every site can read the label",
          no_ap and good and pairs_ok and len(kept) == count, f"N={N}, labels={count}")

print("      k      N        labels   price per shared bit (unit triangle)")
for k in (1, 2, 4, 8, 16, 64):
    M_size, N = 2 ** k, 2 * 3 ** k
    labels = sum(N - 2 * m for m in spaced_set(k)) if k <= 16 else None
    if labels is None:      # the average of the set is (3^k - 1)/4
        labels = M_size * N - 2 * M_size * (3 ** k - 1) // 4
    print(f"     {k:2d} {N if k <= 16 else '2*3^64':>9} {labels if k <= 16 else 'about 6^64':>13}   {3 * log2(N) / log2(labels):.4f}")
print(f"      limit for this set: 3/(1+log_3 2) = {3 / (1 + log2(2) / log2(3)):.4f};  with Behrend's sets: 1.5")


# --- Lesson 4: the rank theorem -------------------------------------------

def bound(r, eps, q, b):
    lam = log2(1 + eps / sqrt(1 - eps * eps))
    return (1 - eps * eps) * r * (q - lam) / (q + b)


print("\nLesson 4: the identity disguised as a rank-one matrix")
for k in (1, 2, 3, 6, 10):
    t = Fraction(2) ** k
    Z = [[t * t + 1, t], [t + 1 / t, Fraction(1)]]
    G = [[-t * t, -t], [-t, Fraction(0)]]
    L = [[Fraction(0), Fraction(0)], [-1 / t, Fraction(0)]]
    total = [[Z[i][j] + G[i][j] + L[i][j] for j in range(2)] for i in range(2)]
    eps = float(1 / t) / sqrt(2)
    lower = bound(2, eps, k, k)
    check(f"k={k}: Z+G+L is the identity and rank Z = 1",
          total == [[1, 0], [0, 1]] and rank(Z) == 1
          and all(x % (2 ** k) == 0 for row in G for x in row) and lower <= 1,
          f"theorem says rank >= {lower:.4f}")

random.seed(1)
tested = tight = 0
for _ in range(60000):
    r, q, b = random.randint(2, 4), random.randint(1, 3), random.randint(0, 3)
    R = random.randint(1, r)
    A = [[Fraction(random.randint(-6, 6)) for _ in range(R)] for _ in range(r)]
    B = [[Fraction(random.randint(-6, 6), 2 ** b) for _ in range(r)] for _ in range(R)]
    Z = [[sum(A[i][k] * B[k][j] for k in range(R)) for j in range(r)] for i in range(r)]
    err = Fraction(0)
    for i in range(r):
        for j in range(r):
            d = (1 if i == j else 0) - Z[i][j]
            g = round(d / 2 ** q) * 2 ** q
            err += (d - g) ** 2
    eps = sqrt(err / r)
    if eps >= 1:
        continue
    tested += 1
    if rank(Z) < bound(r, eps, q, b) - 1e-9:
        tight = -1
        break
check("random matrices never beat the bound", tight == 0 and tested > 500, f"{tested} cases with error below 1")
print(f"      r=1000, q=10, b=0, eps=0.1: rank >= {bound(1000, .1, 10, 0):.1f}")
print(f"      r=1000, q=10, b=10, eps=0.1: rank >= {bound(1000, .1, 10, 10):.1f}")


# --- Lesson 5: what cuts cannot see ---------------------------------------

def flatten(T, d, site):
    others = [s for s in range(3) if s != site]
    rows = []
    for i in range(d):
        row = []
        for j, k in product(range(d), repeat=2):
            idx = [0, 0, 0]
            idx[site], idx[others[0]], idx[others[1]] = i, j, k
            row.append(T.get(tuple(idx), 0))
        rows.append(row)
    return rows


print("\nLesson 5: same rank across every cut, different price")
for d in (2, 3, 4, 5, 6):
    D = {(j, j, j): 1 for j in range(d)}
    U = {}
    for j in range(1, d):
        for idx in ((0, j, j), (j, 0, j), (j, j, 0)):
            U[idx] = 1
    rD = [rank(flatten(D, d, s)) for s in range(3)]
    rU = [rank(flatten(U, d, s)) for s in range(3)]
    check(f"d={d}: cut ranks of D and U", rD == rU == [d] * 3, f"{rD} and {rU}")
d = 1024
print(f"      d={d}: price of D = {1.5 * log2(d):.2f}, price of U <= {log2(d - 1) + 1.5 * log2(3):.2f}")

for d in (2, 3, 5):
    left = [[int(i == j) for j in range(d)] + [0] for i in range(d)] + [[0] * d + [1]]
    check(f"d={d}: direct sum of two neighbouring wires has rank d+1 across each gap", rank(left) == d + 1)


# --- Lesson 6: two places --------------------------------------------------

print("\nLesson 6: nearly the identity at one place, nearly rank one at the other")
ok = True
for n in (1, 2, 4, 8, 16):
    a, b = 1, 0                      # a + b*sqrt(2) = (sqrt(2) - 1)^n
    for _ in range(n):
        a, b = -a + 2 * b, a - b
    norm = a * a - 2 * b * b
    u = (sqrt(2) - 1) ** n
    v = (sqrt(2) + 1) ** n
    ok = ok and abs(norm) == 1 and abs(abs(a - b * sqrt(2)) - v) < 1e-6 * v
    eps, Q, m = u / sqrt(2), log2(v), log2(sqrt(1 + v * v))
    lam = log2(1 + eps / sqrt(1 - eps * eps))
    lower = (1 - eps * eps) * 2 * (Q - 1 - lam) / (Q + m)
    ok = ok and lower <= 1
    print(f"      n={n:2d}: {a:+d}{b:+d}*sqrt2, u={u:.2e}, conjugate {v:.2e}, rank >= {lower:.3f} (true value 1)")
check("norms are +1 or -1 and the bound never exceeds the true rank", ok)

print("\n" + ("All checks passed." if failures == 0 else f"{failures} check(s) FAILED."))
sys.exit(1 if failures else 0)
