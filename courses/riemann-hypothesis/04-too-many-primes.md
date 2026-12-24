# Lesson 4. Too many primes

[← One number for all primes](03-one-number.md) · [Course page](README.md) · [Next: Counting each prime many times →](05-multiplicity.md)

*You need: lessons 1 and 3, and logarithms. The bookkeeping is proved here. The link to the zeros is cited.*

Mertens's bound looks at all the primes up to $`M`$ at once. A zero off the line would show up differently: as too many primes in certain ranges. This lesson describes the ranges that the paper uses.

## Lengths on a logarithmic scale

The *logarithmic length* of an interval $`(a,b]`$ is

```math
\log\frac ba=\int_a^b\frac{dt}{t}.
```

Multiplying both ends by the same number does not change it. For example, $`(10,20]`$ and $`(10^6,2\cdot10^6]`$ both have logarithmic length $`\log2`$.

Restricted to such an interval, the weighted count of lesson 3 is about the logarithmic length.

> **Theorem 4.1 (Cited. A form of the prime number theorem).** For every fixed $`q>1`$,
>
> ```math
> \sum_{x<p\le qx}\frac{\log p}{p}=\log q+o(1)\qquad\text{as }x\to\infty .
> ```
>
> If the Riemann hypothesis holds, the error is $`O(x^{-1/2+\varepsilon})`$ for every $`\varepsilon>0`$.

Here $`o(1)`$ stands for something that tends to 0. The check script gives these values for $`q=2`$:

| $`x`$ | $`\sum_{x<p\le2x}(\log p)/p`$ | Minus $`\log2`$ | $`x^{-1/2}`$ |
|---:|---:|---:|---:|
| 1,000 | 0.68376 | −0.00939 | 0.03162 |
| 10,000 | 0.68663 | −0.00652 | 0.01000 |
| 100,000 | 0.69173 | −0.00141 | 0.00316 |
| 1,000,000 | 0.69329 | +0.00015 | 0.00100 |

## What a zero off the line would do (Picture)

By the explicit formula of lesson 1, a zero $`\beta+i\gamma`$ with $`\beta>1/2`$ adds a wave of relative size about $`x^{\beta-1}`$ to this sum. For large $`x`$ that is far more than $`x^{-1/2}`$. The wave oscillates in $`\log x`$, so it is positive in some ranges and negative in others. In the positive ranges there are too many primes, by more than the hypothesis allows.

## A set with too many primes

The paper collects the positive parts of the wave into one set.

1. Cut $`(x,qx]`$ into short pieces.
2. Move each piece by a power of $`q`$, that is, multiply both its ends by $`q^k`$ for some whole number $`k`$. Its logarithmic length stays the same.
3. For each piece, choose the power where the wave is positive.

![A wave on a logarithmic axis marked x, qx, q²x and so on. The range from x to qx is cut into six pieces, and each piece is moved by a power of q to a place where the wave is positive](figures/excess.svg)

The result is a set $`E`$ of logarithmic length $`\log q`$ on which the weighted count of primes is more than $`\log q`$. The moved pieces never overlap (Exercise 2).

The paper makes two refinements (Picture). To isolate the effect of a single pair of zeros, it smooths the count on the logarithmic scale with a bell curve, which suppresses the zeros high up the line. And it chooses the pieces at random, with probabilities given by the smoothing, so that the excess survives when the whole set is stretched by any factor from a fixed range. Different parts of the proof look at the set at different scales.

> **Theorem 4.2 (Cited. The paper's theorem "One interval of dilations", roughly, for the rational numbers).** Suppose the Riemann hypothesis fails. Then there is a small $`\delta>0`$ with the following property. Let $`q`$ be a large fixed prime. For arbitrarily large $`X`$, there are a power $`m`$ of $`q`$ of size about $`X^{1/2-\delta}`$ and a set $`E`$ of logarithmic length at most $`\log q`$ such that
>
> ```math
> \sum_{p\in(X/s)E}\frac{p-1}{p^2}\log p\;\ge\;\log q+m^{-1+\xi}
> ```
>
> for every $`s`$ in an interval of fixed logarithmic length. Here $`(X/s)E`$ is the set $`E`$ multiplied by $`X/s`$, and $`\xi=\delta/1000`$. If the Riemann hypothesis holds, no such excess is possible.

The weight $`(p-1)/p^2=1/p-1/p^2`$ is the one that the proof produces. The difference from $`1/p`$ does not matter here (Exercise 5).

The excess is tiny, about $`1/m`$. To see it, the proof has to count every prime about $`m`$ times. That is the next lesson.

## Exercises

**1.** Show that multiplying both ends of an interval by $`c>0`$ does not change its logarithmic length.

<details><summary>Solution</summary>

$`\log(cb/ca)=\log(b/a)`$. Or substitute $`t=cu`$ in the integral: $`dt/t=du/u`$.

</details>

**2.** Show that the pieces of $`(x,qx]`$, after each has been moved by some power of $`q`$, never overlap.

<details><summary>Solution</summary>

Take logarithms. The pieces become disjoint pieces of $`(\log x,\log x+\log q]`$, and moving by $`q^k`$ adds $`k\log q`$. Two different pieces stay different modulo $`\log q`$, whatever powers they are moved by, so they cannot overlap.

</details>

**3.** In the table, compare the difference from $`\log2`$ with $`x^{-1/2}`$. What would a zero with real part $`3/4`$ change at $`x=10^{12}`$?

<details><summary>Solution</summary>

In the table the difference stays below $`x^{-1/2}`$. A zero with real part $`3/4`$ would add a wave of relative size about $`x^{-1/4}=10^{-3}`$, while $`x^{-1/2}=10^{-6}`$. The wave would be a thousand times larger.

</details>

**4.** If every piece is moved by a power $`q^k`$ with $`0\le k\le K`$, where can the set $`E`$ lie?

<details><summary>Solution</summary>

In $`(x,q^{K+1}x]`$.

</details>

**5.** Show that replacing $`1/p`$ by $`(p-1)/p^2`$ changes the sum over $`(x,qx]`$ by less than $`\sum_{n>x}(\log n)/n^2`$, which tends to 0.

<details><summary>Solution</summary>

The change is $`\sum_{x<p\le qx}(\log p)/p^2`$, a part of the convergent sum $`\sum_n(\log n)/n^2`$ over $`n>x`$. The tail of a convergent sum tends to 0. The check script finds about $`5\cdot10^{-7}`$ for $`(10^6,2\cdot10^6]`$.

</details>

---

**Stopping here, or stuck?** [Tell us how it went.](../../../../issues/new?template=reader-report.yml) Your answer is how we find out whether AI can teach this.

[Next: Counting each prime many times →](05-multiplicity.md)
