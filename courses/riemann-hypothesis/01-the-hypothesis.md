# Lesson 1. The hypothesis

[Course page](README.md) · [Next: Counting points on curves →](02-curves.md)

*You need: series and complex numbers. The Euler product is proved here. The rest of the lesson is cited.*

How many primes are there up to $`x`$?

| $`x`$ | 10 | 100 | 1,000 | 10,000 | 100,000 | 1,000,000 |
|---|---:|---:|---:|---:|---:|---:|
| Primes up to $`x`$ | 4 | 25 | 168 | 1,229 | 9,592 | 78,498 |

The primes thin out slowly and irregularly. The Riemann hypothesis is a precise statement about how irregular they can be.

## A better way to count

Give each prime $`p`$ the weight $`\log p`$, and count its powers $`p^2,p^3,\dots`$ with the same weight. This gives Chebyshev's function

```math
\psi(x)=\sum_{p^k\le x}\log p .
```

In this course, $`\log`$ is the natural logarithm. The prime powers up to 10 are 2, 3, 4, 5, 7, 8 and 9, so

```math
\psi(10)=3\log2+2\log3+\log5+\log7=\log2520\approx7.83 .
```

On a large scale, $`\psi(x)`$ behaves very regularly.

> **The prime number theorem (Cited. Hadamard and de la Vallée Poussin, 1896).** $`\psi(x)/x\to1`$ as $`x\to\infty`$.

So $`\psi(x)`$ is close to $`x`$. The question is how close.

## The zeta function

For complex $`s`$ with $`\mathrm{Re}\,s>1`$, put

```math
\zeta(s)=\sum_{n=1}^{\infty}\frac{1}{n^s}=1+\frac{1}{2^s}+\frac{1}{3^s}+\cdots
```

The series converges, because $`|n^{-s}|=n^{-\mathrm{Re}\,s}`$. Euler discovered that it knows about the primes.

> **Theorem 1.1 (Euler, Proved here).** For $`\mathrm{Re}\,s>1`$,
>
> ```math
> \zeta(s)=\prod_{p}\frac{1}{1-p^{-s}},
> ```
>
> where the product runs over all primes.

*Proof.* Each factor is a geometric series, $`1/(1-p^{-s})=1+p^{-s}+p^{-2s}+\cdots`$, which converges absolutely. Multiply the factors for the primes up to $`P`$. Each term of the product has the form $`n^{-s}`$, where $`n`$ is a product of primes up to $`P`$. By unique factorization, each such $`n`$ appears exactly once. So the product is the sum of $`n^{-s}`$ over all $`n`$ whose prime factors are at most $`P`$.

These $`n`$ include every $`n\le P`$. So the product differs from $`\zeta(s)`$ by a sum over some of the $`n>P`$, which is at most $`\sum_{n>P}n^{-\mathrm{Re}\,s}`$ in absolute value. That tail tends to 0 as $`P\to\infty`$. ∎

In 1859 Riemann showed that $`\zeta(s)`$ extends to every complex $`s\ne1`$ (Cited). It has a pole at $`s=1`$, and zeros at $`-2,-4,-6,\dots`$, which are called the trivial zeros. All the other zeros lie in the *critical strip* $`0<\mathrm{Re}\,s<1`$, placed symmetrically about the real axis and about the *critical line* $`\mathrm{Re}\,s=1/2`$ (Cited).

> **The Riemann hypothesis.** Every zero of $`\zeta`$ in the strip $`0<\mathrm{Re}\,s<1`$ has real part $`1/2`$.

![The critical strip with the first zeros on the line Re s = 1/2, the pole at 1, the trivial zero at −2, and four hollow points showing how zeros off the line would come in groups of four](figures/zeros.svg)

The first zeros are $`1/2\pm14.1347\ldots i`$, $`1/2\pm21.0220\ldots i`$ and $`1/2\pm25.0108\ldots i`$. The check script finds all 29 zeros with imaginary part between 0 and 100, and all lie on the line. Computers have checked far more. In 2021 David Platt and Timothy Trudgian showed that every zero up to height $`3\cdot10^{12}`$ lies on the line (Cited).

## From the zeros to the primes

> **The explicit formula (Cited. Von Mangoldt, 1895).** For $`x>1`$ that is not a prime power,
>
> ```math
> \psi(x)=x-\sum_{\rho}\frac{x^{\rho}}{\rho}-\log2\pi-\frac12\log\left(1-x^{-2}\right).
> ```
>
> The sum runs over the zeros $`\rho`$ in the critical strip, in order of increasing $`|\mathrm{Im}\,\rho|`$.

Each zero contributes a wave. Write $`\rho=\beta+i\gamma`$. Then $`x^{\rho}=x^{\beta}e^{i\gamma\log x}`$, so $`\rho`$ and $`\bar\rho`$ together give a real wave that oscillates in $`\log x`$ with frequency $`\gamma`$. Its size is $`2x^{\beta}/|\rho|`$.

![ψ(x) as a staircase for x up to 30, and a smooth curve built from x minus the waves of the 29 pairs of zeros below height 100, which follows the steps](figures/waves.svg)

If every zero has $`\beta=1/2`$, every wave has size about $`\sqrt x`$. A zero with $`\beta>1/2`$ would produce a wave of size about $`x^{\beta}`$, and for large $`x`$ that wave would dominate all the others.

> **Theorem 1.2 (Cited).** The Riemann hypothesis holds if and only if $`\psi(x)=x+O(x^{1/2+\varepsilon})`$ for every $`\varepsilon>0`$.

Here $`O(f(x))`$ stands for something that is at most a constant times $`f(x)`$ in absolute value. So the hypothesis says that the weighted count of primes up to $`x`$ never strays much further than $`\sqrt x`$ from $`x`$. A zero off the line would give too many primes in some ranges and too few in others. OpenAI's proof shows that too many primes would lead to a contradiction.

## Exercises

**1.** Show that $`e^{\psi(n)}`$ is the least common multiple of $`1,2,\dots,n`$. Check it for $`n=10`$.

<details><summary>Solution</summary>

The least common multiple contains each prime $`p`$ to the highest power $`p^k\le n`$. The powers $`p,p^2,\dots,p^k`$ are exactly the powers of $`p`$ that $`\psi(n)`$ counts, so $`p`$ contributes $`k\log p`$ to $`\psi(n)`$ and $`p^k`$ to the least common multiple. For $`n=10`$ the least common multiple is $`2520=2^3\cdot3^2\cdot5\cdot7`$.

</details>

**2.** Multiply out $`(1+2^{-s}+4^{-s}+\cdots)(1+3^{-s}+9^{-s}+\cdots)`$. Which terms $`n^{-s}`$ appear, and which are missing?

<details><summary>Solution</summary>

Every $`n=2^a3^b`$ appears exactly once: 1, 2, 3, 4, 6, 8, 9, 12, … The numbers with any other prime factor are missing, such as 5, 7 and 10.

</details>

**3.** Use the Euler product to show that there are infinitely many primes.

<details><summary>Solution</summary>

If there were only finitely many primes, the product $`\prod_p(1-p^{-s})^{-1}`$ would have finitely many factors. As $`s\to1`$ from above, it would tend to the finite number $`\prod_p(1-1/p)^{-1}`$. But for every $`N`$, $`\zeta(s)\ge\sum_{n\le N}n^{-s}`$, which tends to $`1+\frac12+\cdots+\frac1N`$. That can be made as large as we like.

</details>

**4.** A zero with real part $`3/4`$ would give a wave of size about $`x^{3/4}`$. How much larger than $`\sqrt x`$ is that when $`x=10^{20}`$?

<details><summary>Solution</summary>

$`x^{3/4}/x^{1/2}=x^{1/4}=10^5`$, so a hundred thousand times larger.

</details>

**5.** Let $`\pi(x)`$ be the number of primes up to $`x`$. Show that $`\psi(x)\le\pi(x)\log x`$.

<details><summary>Solution</summary>

A prime $`p\le x`$ contributes $`\log p`$ for each power $`p^k\le x`$. There are at most $`\log x/\log p`$ such powers, so $`p`$ contributes at most $`\log x`$ in total.

</details>

**6.** (Harder) Show that $`\sum_p1/p`$ diverges. Take logarithms in the Euler product for real $`s>1`$, and let $`s\to1`$.

<details><summary>Solution</summary>

For real $`s>1`$,

```math
\log\zeta(s)=\sum_p\sum_{k\ge1}\frac{p^{-ks}}{k}\le\sum_pp^{-s}+\sum_p\sum_{k\ge2}p^{-k}=\sum_pp^{-s}+\sum_p\frac{1}{p(p-1)} .
```

The last sum is at most $`\sum_{n\ge2}\frac{1}{n(n-1)}=1`$. As $`s\to1`$, $`\zeta(s)\to\infty`$, so $`\sum_pp^{-s}\to\infty`$. Since $`p^{-s}<1/p`$, the sum $`\sum_p1/p`$ diverges.

</details>

---

**Stopping here, or stuck?** [Tell us how it went.](../../../../issues/new?template=reader-report.yml) Your answer is how we find out whether AI can teach this.

[Next: Counting points on curves →](02-curves.md)
