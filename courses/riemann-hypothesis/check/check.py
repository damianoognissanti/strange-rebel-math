#!/usr/bin/env python3
"""Checks the numbers and examples in the crash course on the Riemann hypothesis.

Needs only Python 3.8 or later, no packages:

    python3 check/check.py

It takes a few seconds. A passing run checks the examples. It does not check the proofs.
"""
import cmath
import math
import sys
from bisect import bisect_right
from fractions import Fraction

failures = 0
LOG = math.log


def check(name, ok, note=""):
    global failures
    if not ok:
        failures += 1
    print(("ok    " if ok else "FAIL  ") + name + (("   " + note) if note else ""))


def sieve(n):
    flags = bytearray([1]) * (n + 1)
    flags[0] = flags[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if flags[i]:
            flags[i * i :: i] = bytes(len(range(i * i, n + 1, i)))
    return [i for i, f in enumerate(flags) if f]


PRIMES = sieve(2_000_000)


def primes_between(a, b):
    """The primes p with a < p <= b."""
    return PRIMES[bisect_right(PRIMES, a):bisect_right(PRIMES, b)]


def rank(rows):
    """Exact rank of a matrix given as a list of rows."""
    m = [[Fraction(x) for x in row] for row in rows]
    r = 0
    for c in range(len(m[0]) if m else 0):
        piv = next((i for i in range(r, len(m)) if m[i][c] != 0), None)
        if piv is None:
            continue
        m[r], m[piv] = m[piv], m[r]
        for i in range(r + 1, len(m)):
            if m[i][c] != 0:
                f = m[i][c] / m[r][c]
                m[i] = [a - f * b for a, b in zip(m[i], m[r])]
        r += 1
        if r == len(m):
            break
    return r


def det(rows):
    """Exact determinant of a matrix of whole numbers (Bareiss)."""
    m = [list(row) for row in rows]
    n, sign, prev = len(m), 1, 1
    for k in range(n - 1):
        if m[k][k] == 0:
            swap = next((i for i in range(k + 1, n) if m[i][k] != 0), None)
            if swap is None:
                return 0
            m[k], m[swap] = m[swap], m[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                m[i][j] = (m[i][j] * m[k][k] - m[i][k] * m[k][j]) // prev
        prev = m[k][k]
    return sign * m[n - 1][n - 1]


def vp(n, p):
    """How many times p divides n."""
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


# --- Lesson 1 ----------------------------------------------------------------

print("Lesson 1: the hypothesis")
want = {10: 4, 100: 25, 1000: 168, 10 ** 4: 1229, 10 ** 5: 9592, 10 ** 6: 78498}
check("number of primes up to 10, 100, ..., 10^6", {x: bisect_right(PRIMES, x) for x in want} == want)


def psi(x):
    total = 0.0
    for p in PRIMES:
        if p > x:
            break
        pk = p
        while pk <= x:
            total += LOG(p)
            pk *= p
    return total


lcm, ok = 1, True
for n in range(1, 61):
    lcm = lcm * n // math.gcd(lcm, n)
    ok = ok and abs(LOG(lcm) - psi(n)) < 1e-9
check("e^psi(n) is the least common multiple of 1, ..., n (n <= 60)", ok, f"psi(10) = {psi(10):.4f} = log 2520")

product = 1.0
for p in PRIMES:
    if p > 10 ** 5:
        break
    product /= 1 - p ** -2
check("Euler product over p <= 10^5 for zeta(2)", abs(product - math.pi ** 2 / 6) < 1e-5,
      f"{product:.7f} against pi^2/6 = {math.pi ** 2 / 6:.7f}")

BERNOULLI = [Fraction(1, 6), Fraction(-1, 30), Fraction(1, 42), Fraction(-1, 30), Fraction(5, 66),
             Fraction(-691, 2730), Fraction(7, 6), Fraction(-3617, 510), Fraction(43867, 798),
             Fraction(-174611, 330)]


def zeta(s, terms=60):
    """The Riemann zeta function by Euler-Maclaurin summation, for s != 1 and |Im s| <= 150."""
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


def theta(t):
    """The Riemann-Siegel theta function, good for t >= 10."""
    return (t / 2 * LOG(t / (2 * math.pi)) - t / 2 - math.pi / 8
            + 1 / (48 * t) + 7 / (5760 * t ** 3) + 31 / (80640 * t ** 5))


def hardy_z(t):
    """Real for real t. Its sign changes are the zeros on the line Re s = 1/2."""
    return cmath.exp(1j * theta(t)) * zeta(complex(0.5, t))


def zeros_up_to(top, step=0.05):
    found, t, z = [], 10.0, hardy_z(10.0).real
    while t < top:
        t2 = min(t + step, top)
        z2 = hardy_z(t2).real
        if z * z2 < 0:
            a, b, za = t, t2, z
            for _ in range(45):
                c = (a + b) / 2
                zc = hardy_z(c).real
                if za * zc <= 0:
                    b = c
                else:
                    a, za = c, zc
            found.append((a + b) / 2)
        t, z = t2, z2
    return found


check("zeta(2) by Euler-Maclaurin summation is pi^2/6", abs(zeta(2) - math.pi ** 2 / 6) < 1e-12)
check("Z(t) is real, as it should be", all(abs(hardy_z(t).imag) < 1e-8 for t in (15.0, 40.0, 77.7, 99.0)))
ZEROS = zeros_up_to(100.0)
check("29 zeros with imaginary part between 0 and 100", len(ZEROS) == 29,
      "first three: " + ", ".join(f"{z:.6f}" for z in ZEROS[:3]))
check("the first zero is 1/2 + 14.134725141734...i", abs(ZEROS[0] - 14.134725141734693) < 1e-8)


# --- Lesson 2 ----------------------------------------------------------------

print("\nLesson 2: counting points on curves")
ok = all(pow(a + b, p, p) == (pow(a, p, p) + pow(b, p, p)) % p
         for p in (2, 3, 5, 7, 11, 13) for a in range(p) for b in range(p))
check("(a + b)^p = a^p + b^p modulo p", ok)


def pmul(f, g, p):
    """Product of polynomials with coefficients modulo p, lowest degree first."""
    h = [0] * (len(f) + len(g) - 1)
    for i, a in enumerate(f):
        if a:
            for j, b in enumerate(g):
                h[i + j] = (h[i + j] + a * b) % p
    return h


def ppow(f, e, p):
    out = [1]
    for _ in range(e):
        out = pmul(out, f, p)
    return out


def trim(f):
    f = list(f)
    while len(f) > 1 and f[-1] == 0:
        f.pop()
    return f


ok = True
for p in (2, 3, 5, 7, 11):
    prod = [1]
    for a in range(p):
        prod = pmul(prod, [(-a) % p, 1], p)
    target = [0] * (p + 1)
    target[1], target[p] = (-1) % p, 1
    ok = ok and prod == target
check("t^p - t is the product of t - a over all a in F_p", ok)

ok = True
for p in (2, 3, 5):
    r, Q = p, p * p
    line = [0] * (Q + 1)
    line[1], line[Q] = 1, (-1) % p                    # t - t^Q
    minus_tr = [0] * (r + 1)
    minus_tr[r] = (-1) % p                             # -t^r
    f = ppow(minus_tr, Q, p)                           # u_2^r v_2^Q with u_2 = 1, v_2 = -t^r
    f[r] = (f[r] + 1) % p                              # plus u_1^r v_1^Q with u_1 = t, v_1 = 1
    ok = ok and trim(f) == trim(ppow(line, r, p))
check("on the line, Bombieri's recipe gives (t - t^Q)^r", ok)


def squares_mod(p):
    count = [0] * p
    for y in range(p):
        count[y * y % p] += 1
    return count


def count_points(a, b, p):
    sq = squares_mod(p)
    return 1 + sum(sq[(x ** 3 + a * x + b) % p] for x in range(p))


check("y^2 = x^3 + 1 has 6 points over F_5 and 12 over F_7", count_points(0, 1, 5) == 6 and count_points(0, 1, 7) == 12)

ok_h = ok_d = True
for p in PRIMES:
    if p < 5:
        continue
    if p > 61:
        break
    sq, traces = squares_mod(p), set()
    for a in range(p):
        fa = [(x * x * x + a * x) % p for x in range(p)]
        for b in range(p):
            if (4 * a ** 3 + 27 * b * b) % p:
                traces.add(p + 1 - (1 + sum(sq[(v + b) % p] for v in fa)))
    bound = 2 * math.sqrt(p)
    ok_h = ok_h and all(abs(t) <= bound for t in traces)
    ok_d = ok_d and traces == set(range(-int(bound), int(bound) + 1))
check("Hasse: |p + 1 - N| <= 2 sqrt(p) for every curve, 5 <= p <= 61", ok_h)
check("Deuring: every whole number in that range occurs", ok_d)

ok = True
for p, a in ((7, -4), (13, 7), (101, 20)):
    for T in ((a + cmath.sqrt(a * a - 4 * p)) / (2 * p), (a - cmath.sqrt(a * a - 4 * p)) / (2 * p)):
        ok = ok and abs(abs(T) - p ** -0.5) < 1e-12 and abs(1 - a * T + p * T * T) < 1e-12
check("roots of 1 - aT + pT^2 have |T| = 1/sqrt(p) when |a| <= 2 sqrt(p)", ok)


# --- Lesson 3 ----------------------------------------------------------------

print("\nLesson 3: one number for all primes")
ok = True
for M in range(1, 13):
    n = 1
    for j in range(M + 1):
        for i in range(j):
            n *= j - i
    ok = ok and n == math.prod(math.factorial(j) for j in range(1, M + 1))
    for p in PRIMES:
        if p > M:
            break
        ok = ok and vp(n, p) >= sum(j // p for j in range(1, M + 1))
check("y = 0, ..., M: n = 1! 2! ... M!, and p divides it at least sum [j/p] times (M <= 12)", ok)
check("y = 0, ..., 4 gives n = 288 = 2^5 3^2", math.prod(math.factorial(j) for j in range(1, 5)) == 288 == 2 ** 5 * 3 ** 2)

M, p = 8, 3
V = [[i ** j for j in range(M + 1)] for i in range(M + 1)]
W = [[i ** (j % p) * (i ** p - i) ** (j // p) for j in range(M + 1)] for i in range(M + 1)]
check("the column change keeps the determinant and makes column j divisible by p^[j/p]",
      all(W[i][j] % p ** (j // p) == 0 for i in range(M + 1) for j in range(M + 1))
      and det(V) == det(W) == math.prod(math.factorial(j) for j in range(1, M + 1)))

theta_sum = mertens = 0.0
ok_c = ok_m = True
for p in PRIMES:
    if p > 10 ** 6:
        break
    theta_sum += LOG(p)
    mertens += LOG(p) / p
    ok_c = ok_c and theta_sum < p * LOG(4)
    ok_m = ok_m and mertens < LOG(p) + 4 * LOG(2)
check("Chebyshev: the sum of log p over p <= n is less than n log 4 (n <= 10^6)", ok_c)
check("Mertens: the sum of (log p)/p over p <= M is less than log M + 4 log 2 (M <= 10^6)", ok_m)
print("         M        sum     log M   difference")
for M in (10, 100, 1000, 10 ** 4, 10 ** 5, 10 ** 6):
    s = sum(LOG(p) / p for p in PRIMES[:bisect_right(PRIMES, M)])
    print(f"   {M:>7}   {s:8.3f}   {LOG(M):7.3f}   {s - LOG(M):8.3f}")


# --- Lesson 4 ----------------------------------------------------------------

print("\nLesson 4: too many primes")
print("         x   sum over (x, 2x]   minus log 2    x^(-1/2)")
for x in (10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6):
    s = sum(LOG(p) / p for p in primes_between(x, 2 * x))
    print(f"   {x:>7}   {s:16.5f}   {s - LOG(2):+11.5f}   {x ** -0.5:9.5f}")
check("the sum over (10^6, 2*10^6] is within 0.01 of log 2", abs(s - LOG(2)) < 0.01)
tail = sum(LOG(p) / p ** 2 for p in primes_between(10 ** 6, 2 * 10 ** 6))
check("weights (p - 1)/p^2 instead of 1/p change that sum very little", tail < 1e-5, f"by {tail:.1e}")


# --- Lesson 5 ----------------------------------------------------------------

print("\nLesson 5: counting each prime many times")
ok = all(pow(b, q ** k, q) == b % q for q in (2, 3, 5, 7) for k in (1, 2, 3) for b in range(60))
check("b^m = b modulo q when m is a power of q, but 2^6 is not 2 modulo 3", ok and pow(2, 6, 3) == 1)


def label_ranks(q, m, reveal_v):
    rows = [(u, v, b) for u in range(q ** m) for v in range(q) for b in range(q)]

    def c(u, v, b):
        return v if reveal_v else (v - b) % q

    return (len({u for u, v, b in rows}),
            len({(u, c(u, v, b)) for u, v, b in rows}),
            len({(u, c(u, v, b), u + q ** m * v) for u, v, b in rows}))


ok = True
for q, m in ((2, 1), (2, 2), (3, 1), (3, 2), (5, 1)):
    ok = ok and label_ranks(q, m, True) == (q ** m, q ** (m + 1), q ** (m + 1))
    ok = ok and label_ranks(q, m, False) == (q ** m, q ** (m + 1), q ** (m + 2))
check("the table of ranks for the labels u, (u, c) and (u, c, y)", ok)

q, m = 2, 1
rows = [(u, v, b) for u in range(q ** m) for v in range(q) for b in range(q)]
labels = sorted({(u, (v - b) % q, u + q ** m * v) for u, v, b in rows})
matrix = [[int((u, (v - b) % q, u + q ** m * v) == lab) for lab in labels] for u, v, b in rows]
check("the rank of a label matrix is the number of different labels", rank(matrix) == len(labels) == 8)

q, m = 3, 9
check("w = u + q^m (v - b^m) is u + q^m c modulo q^(m+1) (q = 3, m = 9)",
      all((q ** m * (v - b ** m) - q ** m * ((v - b) % q)) % q ** (m + 1) == 0 for v in range(q) for b in range(q)))
print(f"      m = 10^6, excess 10^-5, q = 3: contradiction when A < {10 ** 6 * 1e-5 / LOG(3):.2f}")


# --- Lesson 6 ----------------------------------------------------------------

print("\nLesson 6: where the tensors come in")
ok = True
for p in (2, 3, 5, 7, 11):
    U = [[1, 1], [1, 1 + p]]
    rows = [U[0], [U[1][0] - U[0][0], U[1][1] - U[0][1]]]
    ok = ok and [[r[0], r[1] - r[0]] for r in rows] == [[1, 0], [0, p]]
check("[[1, 1], [1, 1 + p]] becomes diag(1, p) by whole-number row and column operations", ok)

ok = True
for n in range(1, 1001):
    prod, rest = Fraction(n), n
    for p in PRIMES:
        if p * p > rest:
            break
        if rest % p == 0:
            k = vp(rest, p)
            prod /= p ** k
            rest //= p ** k
    if rest > 1:
        prod /= rest
    ok = ok and prod == 1
check("product formula: |n| times the product of all |n|_p is 1 (n <= 1000)", ok)


def matmul_cut(s):
    """The matrix multiplication tensor, with the corner of X cut off from the other two."""
    return [[int(j2 == j and k2 == k and i2 == i)
             for j2 in range(s) for k in range(s) for k2 in range(s) for i2 in range(s)]
            for i in range(s) for j in range(s)]


check("cutting off X: the matrix multiplication tensor has cut rank s^2 (s = 2, 3)",
      rank(matmul_cut(2)) == 4 and rank(matmul_cut(3)) == 9)


# --- Lesson 7 ----------------------------------------------------------------

print("\nLesson 7: the map of the proof")


def mul2(f, g):
    h = {}
    for (a1, b1), c1 in f.items():
        for (a2, b2), c2 in g.items():
            h[(a1 + a2, b1 + b2)] = h.get((a1 + a2, b1 + b2), 0) + c1 * c2
    return h


ok = True
for p in (2, 3, 5, 7):
    F = {(0, 0): 1, (1, 0): p, (2, 0): 1}
    F_xy = {(i, i): c for (i, _), c in F.items()}
    ok = ok and mul2(F, F)[(2, 0)] == 2 + p * p
    mixed = mul2(F_xy, F)
    ok = ok and (mixed[(2, 0)], mixed[(2, 1)], mixed[(2, 2)]) == (1, p * p, 1)
check("F = 1 + pX + X^2: X^2 in F^2 has 2 + p^2, and X^2 Y in F(XY) F(X) has p^2", ok)

print("\n" + ("All checks passed." if failures == 0 else f"{failures} check(s) FAILED."))
sys.exit(1 if failures else 0)
