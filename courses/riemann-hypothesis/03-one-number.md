# Lesson 3. One number for all primes

[← Counting points on curves](02-curves.md) · [Course page](README.md) · [Next: Too many primes →](04-too-many-primes.md)

*You need: determinants and congruences. Everything in this lesson is proved here.*

For whole numbers, "vanishing at $`p`$" becomes "divisible by $`p`$", and the degree becomes the size. A whole number $`n\ne0`$ that is divisible by $`p^r`$ for every prime $`p\le M`$ is at least as large as the product of these prime powers. Taking logarithms,

```math
r\sum_{p\le M}\log p\;\le\;\log|n| .
```

| | Curves over $`\mathbf F_Q`$ | Whole numbers |
|---|---|---|
| What we count | points | primes $`p\le M`$, each with weight $`\log p`$ |
| The tool | a polynomial $`f\ne0`$ | a whole number $`n\ne0`$ |
| Vanishing $`r`$ times | $`(t-a)^r`$ divides $`f`$ | $`p^r`$ divides $`n`$ |
| What bounds it | the degree of $`f`$ | $`\log\lvert n\rvert`$ |
| Conclusion | $`rN\le\deg f`$ | $`r\sum\log p\le\log\lvert n\rvert`$ |

## One number divisible by every prime

Over $`\mathbf F_Q`$, one polynomial vanished at every point. Over the whole numbers, $`a^p-a`$ is divisible by $`p`$ by Fermat's little theorem, but it is a different number for each $`p`$. Is there one number, built without knowing the primes, that is divisible by all of them?

Choose different whole numbers $`y_0,y_1,\dots,y_M`$ and let

```math
n=\det\begin{pmatrix}1&y_0&y_0^2&\cdots&y_0^M\\1&y_1&y_1^2&\cdots&y_1^M\\\vdots&\vdots&\vdots&&\vdots\\1&y_M&y_M^2&\cdots&y_M^M\end{pmatrix}=\prod_{i<j}(y_j-y_i).
```

The second equality is the Vandermonde formula (Exercise 2).

> **Proposition 3.1 (Proved here).** $`n\ne0`$, and every prime $`p\le M`$ divides $`n`$.

*Proof.* The factors $`y_j-y_i`$ are not 0. For a prime $`p\le M`$, the matrix has a column of $`y`$ and a column of $`y^p`$, and these agree modulo $`p`$ by Fermat's little theorem. So, modulo $`p`$, the matrix has two equal columns, and the determinant is divisible by $`p`$. ∎

The columns of $`y`$ and $`y^p`$ play the part that $`t`$ and $`t^Q`$ played on the line: two different things that agree at what we count.

How large is $`n`$? With $`y_i=i`$, every difference is at most $`M`$, and there are $`d=M(M+1)/2`$ of them, so $`\log n\le d\log M`$. The inequality above, with $`r=1`$, then gives

```math
\sum_{p\le M}\log p\le d\log M,
```

which is about $`\frac12M^2\log M`$. The truth is about $`M`$. The number is divisible by every prime, but it is far too large for that to tell us much.

## Counting with multiplicity

The fix is to notice that $`n`$ is divisible by many factors of each prime.

> **Lemma 3.2 (Proved here).** Let $`p`$ be a prime and $`1\le j\le M`$. Write $`j=kp+s`$ with $`0\le s<p`$. If column $`j`$ is replaced by the column of the numbers $`y^s(y^p-y)^k`$, the determinant does not change, and every entry of the new column is divisible by $`p^k`$.

*Proof.* The polynomial $`Y^s(Y^p-Y)^k`$ equals $`Y^j`$ plus a combination of lower powers of $`Y`$. So the new column is the old column $`j`$ plus a combination of the columns to its left. Adding multiples of other columns does not change a determinant. If we replace the columns from right to left, the columns to the left are still the original ones. Finally, $`y^p-y`$ is divisible by $`p`$, so $`(y^p-y)^k`$ is divisible by $`p^k`$. ∎

Taking the factors out of each column, we find that $`p`$ divides $`n`$ at least $`\sum_{j=1}^{M}\lfloor j/p\rfloor`$ times. The same number $`n`$ works for every prime at once. Only the column operations depend on $`p`$.

> **Theorem 3.3 (Proved here).** If $`y_0,\dots,y_M`$ are different whole numbers between 0 and $`H`$, then
>
> ```math
> \sum_{p\le M}\Big(\sum_{j=1}^{M}\Big\lfloor\frac jp\Big\rfloor\Big)\log p\;\le\;\log n\;\le\;d\log H .
> ```

*Proof.* The left inequality follows from Lemma 3.2, used for every prime $`p\le M`$. The right one holds because each of the $`d`$ factors $`|y_j-y_i|`$ is at most $`H`$. ∎

Now divide by $`d`$. Since $`1+2+\cdots+M=d`$, the coefficient of $`\log p`$ is close to $`1/p`$, and we get a bound for $`\sum(\log p)/p`$.

## A classical bound from one determinant

One more fact is needed: Chebyshev's bound for the product of the primes.

> **Lemma 3.4 (Chebyshev's bound, with Erdős's proof. Proved here).** The product of the primes up to $`n`$ is less than $`4^n`$. In other words, $`\theta(n)=\sum_{p\le n}\log p<n\log4`$.

*Proof.* By induction on $`n`$. The product is 1 for $`n=1`$ and 2 for $`n=2`$. If $`n>2`$ is even, then $`n`$ is not prime, so the product is the same as for $`n-1`$. If $`n=2m+1`$ is odd, every prime $`p`$ with $`m+2\le p\le2m+1`$ divides

```math
\binom{2m+1}{m}=\frac{(2m+1)!}{m!\,(m+1)!},
```

since it divides the numerator but not the denominator. This binomial coefficient equals $`\binom{2m+1}{m+1}`$, and the two together are at most the sum of all the binomial coefficients, which is $`2^{2m+1}`$. So $`\binom{2m+1}{m}\le4^m`$. By induction, the product of the primes up to $`m+1`$ is less than $`4^{m+1}`$, so the product of the primes up to $`2m+1`$ is less than $`4^{m+1}\cdot4^m=4^{2m+1}`$. ∎

> **Corollary 3.5 (Mertens's bound. Proved here).** For every $`M\ge2`$,
>
> ```math
> \sum_{p\le M}\frac{\log p}{p}<\log M+4\log2 .
> ```

*Proof.* Take $`y_i=i`$ and $`H=M`$ in Theorem 3.3. Since $`\lfloor j/p\rfloor>j/p-1`$, the inner sum is more than $`d/p-M`$. So

```math
\sum_{p\le M}\Big(\frac dp-M\Big)\log p<d\log M .
```

Divide by $`d=M(M+1)/2`$, and use Lemma 3.4 in the last step:

```math
\sum_{p\le M}\frac{\log p}{p}<\log M+\frac{2\,\theta(M)}{M+1}<\log M+2\log4 .
```

Since $`2\log4=4\log2`$, this is the claim. ∎

| $`M`$ | $`\sum_{p\le M}(\log p)/p`$ | $`\log M`$ | Difference |
|---:|---:|---:|---:|
| 10 | 1.313 | 2.303 | −0.990 |
| 100 | 3.369 | 4.605 | −1.236 |
| 1,000 | 5.610 | 6.908 | −1.298 |
| 10,000 | 7.891 | 9.210 | −1.319 |
| 100,000 | 10.184 | 11.513 | −1.329 |
| 1,000,000 | 12.484 | 13.816 | −1.332 |

![On a logarithmic scale for M up to a million: the bound log M + 4 log 2, the function log M, and the true sum, which stays about 1.33 below log M](figures/mertens.svg)

The constant $`4\log2`$ is far from the truth, but the main term is right: the sum grows like $`\log M`$. Mertens proved in 1874 that the difference stays bounded, and with the prime number theorem one can show that it tends to about $`-1.33`$ (Cited).

This is exactly where the paper starts. To see the Riemann hypothesis, one has to see far smaller effects: an excess of primes in a single range. That is the subject of the next two lessons.

## Exercises

**1.** Take $`y=0,1,2,3,4`$. Show that $`n=288=2^5\cdot3^2`$, and compare with the lower bound $`\sum_j\lfloor j/p\rfloor`$ for $`p=2`$ and $`p=3`$.

<details><summary>Solution</summary>

The differences $`j-i`$ with $`i<j\le4`$ multiply to $`1\cdot(2\cdot1)\cdot(3\cdot2\cdot1)\cdot(4\cdot3\cdot2\cdot1)=1\cdot2\cdot6\cdot24=288`$. For $`p=2`$, the lower bound is $`0+1+1+2=4`$, and in fact $`2^5`$ divides $`n`$. For $`p=3`$, it is $`0+0+1+1=2`$, which is exact.

</details>

**2.** Prove the Vandermonde formula.

<details><summary>Solution</summary>

Regard the determinant as a polynomial in $`y_M`$. It has degree $`M`$, and its leading coefficient is the same determinant for $`y_0,\dots,y_{M-1}`$. It vanishes when $`y_M`$ equals any of $`y_0,\dots,y_{M-1}`$, since two rows are then equal. So it equals its leading coefficient times $`\prod_{i<M}(y_M-y_i)`$. Induction on $`M`$ finishes the proof.

</details>

**3.** Raising $`n`$ to the power $`m`$ makes it divisible $`m`$ times as often by each prime. Why does that not improve the bound?

<details><summary>Solution</summary>

Both sides grow by the same factor: $`n^m`$ is divisible by $`p^{mk}`$ when $`n`$ is divisible by $`p^k`$, and $`\log|n^m|=m\log|n|`$. Dividing by $`m`$ gives back the old inequality. The same thing happened for $`(t^Q-t)^r`$ in lesson 2.

</details>

**4.** For a fixed prime $`p`$, show that $`\frac1d\sum_{j=1}^{M}\lfloor j/p\rfloor`$ lies between $`\frac1p-\frac{2}{M+1}`$ and $`\frac1p`$.

<details><summary>Solution</summary>

Since $`j/p-1<\lfloor j/p\rfloor\le j/p`$, the sum lies between $`d/p-M`$ and $`d/p`$. Divide by $`d=M(M+1)/2`$ and note that $`M/d=2/(M+1)`$.

</details>

**5.** In the proof of Lemma 3.4, why does every prime $`p`$ with $`m+2\le p\le2m+1`$ divide $`\binom{2m+1}{m}`$?

<details><summary>Solution</summary>

$`p`$ is one of the factors of $`(2m+1)!`$. Every factor of $`m!`$ and of $`(m+1)!`$ is at most $`m+1<p`$, and a prime that divides a product of smaller positive numbers must divide one of them. So $`p`$ does not divide the denominator.

</details>

**6.** (Harder) The exact power of $`p`$ in $`n=1!\,2!\cdots M!`$ is $`\sum_{j\le M}v_p(j!)`$, where Legendre's formula gives $`v_p(j!)=\lfloor j/p\rfloor+\lfloor j/p^2\rfloor+\cdots`$. What does Lemma 3.2 miss, and does it matter for Corollary 3.5?

<details><summary>Solution</summary>

Lemma 3.2 only finds the first term, $`\lfloor j/p\rfloor`$. The other terms add at most $`j/(p(p-1))`$ for each $`j`$. Divided by $`d`$ and weighted by $`\log p`$, they add up to a bounded amount, because $`\sum_p\log p/(p(p-1))`$ converges. So they could only improve the constant in Corollary 3.5, not the main term $`\log M`$.

</details>

---

**Stopping here, or stuck?** [Tell us how it went.](../../../../issues/new?template=reader-report.yml) Your answer is how we find out whether AI can teach this.

[Next: Too many primes →](04-too-many-primes.md)
