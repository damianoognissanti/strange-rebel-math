# Lesson 2. Counting points on curves

[← The hypothesis](01-the-hypothesis.md) · [Course page](README.md) · [Next: One number for all primes →](03-one-number.md)

*You need: polynomials and congruences. Finite fields are explained. The method is proved here on the simplest curve. The general theorems are cited.*

In one world, the analogue of the Riemann hypothesis has been a theorem since the 1940s. OpenAI's proof copies a method from that world, so we visit it first.

## Finite fields

The whole numbers modulo a prime $`p`$ form a field, written $`\mathbf F_p`$. You can add, subtract and multiply, and divide by anything that is not 0. More generally, there is a field $`\mathbf F_Q`$ with $`Q`$ elements whenever $`Q`$ is a power of a prime $`p`$, and $`p=0`$ in it (Cited).

> **Lemma 2.1 (Proved here).** (a) $`a^Q=a`$ for every $`a`$ in $`\mathbf F_Q`$. (b) If $`r`$ is a power of $`p`$, then $`(a+b)^r=a^r+b^r`$ whenever $`a`$ and $`b`$ are elements of $`\mathbf F_Q`$, or polynomials with coefficients in $`\mathbf F_Q`$.

*Proof.* (a) The nonzero elements form a group with $`Q-1`$ elements under multiplication, so $`a^{Q-1}=1`$ when $`a\ne0`$, by Lagrange's theorem. Multiply by $`a`$. For $`a=0`$ both sides are 0.

(b) For $`r=p`$, expand by the binomial theorem. Every binomial coefficient $`\binom{p}{i}`$ with $`0<i<p`$ is divisible by $`p`$, since $`p`$ divides $`p!`$ but not $`i!\,(p-i)!`$. So these terms are 0. For $`r=p^k`$, apply this $`k`$ times. ∎

For $`Q=p`$, part (a) is Fermat's little theorem. The map $`a\mapsto a^p`$ is called *Frobenius*.

## Curves and their hypothesis

Take a prime $`p>3`$ and whole numbers $`a,b`$ such that $`p`$ does not divide $`4a^3+27b^2`$. The solutions of

```math
y^2=x^3+ax+b
```

in $`\mathbf F_p`$, together with one extra point at infinity, form an *elliptic curve*. Let $`N`$ be the number of its points. For each $`x`$ there are two values of $`y`$, one or none, depending on whether $`x^3+ax+b`$ is a nonzero square, zero, or not a square. About half of the nonzero numbers are squares, so one expects $`N`$ to be close to $`p+1`$.

For example, take $`y^2=x^3+1`$ over $`\mathbf F_5`$. For $`x=0,1,2,3,4`$, the values of $`x^3+1`$ are $`1,2,4,3,0`$. The squares modulo 5 are 0, 1 and 4. So $`x=0`$ and $`x=2`$ give two points each, $`x=4`$ gives one, and together with the point at infinity, $`N=6`$.

> **Theorem 2.2 (Hasse, 1930s. Cited).** $`|N-(p+1)|\le2\sqrt p`$.

![For every prime p from 5 to 113, dots show each value of p + 1 − N that occurs for some elliptic curve. All lie between the curves ± 2√p.](figures/hasse.svg)

The figure shows every elliptic curve over $`\mathbf F_p`$ for the primes $`5\le p\le113`$. Max Deuring showed in 1941 that every whole number between $`-2\sqrt p`$ and $`2\sqrt p`$ occurs (Cited). The check script confirms both facts for $`p\le61`$.

Why call this a Riemann hypothesis? The curve has a zeta function too. Its numerator is $`1-(p+1-N)T+pT^2`$, where $`T=p^{-s}`$ (Cited). By Exercise 6, Hasse's bound says exactly that the zeros of this zeta function lie on the line $`\mathrm{Re}\,s=1/2`$. André Weil proved the analogue for all curves over finite fields in the 1940s: a curve of genus $`g`$ over $`\mathbf F_Q`$ has $`Q+1`$ points, up to an error of at most $`2g\sqrt Q`$ (Cited).

## Stepanov's idea

How can one prove such a bound? In 1969 Sergei Stepanov found a method, and the paper copies it. It starts from a fact about polynomials.

> **Lemma 2.3 (Proved here).** A polynomial that is not 0 has at most as many roots as its degree, even when each root is counted with its multiplicity.

*Proof.* If $`a`$ is a root of multiplicity $`k`$, then $`(t-a)^k`$ divides the polynomial. For different roots these factors have no common factor, so their product divides the polynomial too. Compare the degrees. ∎

So, to show that there are at most so many points, build a polynomial that is not 0, vanishes $`r`$ times at every point, and has degree $`D`$. Then $`r\cdot N\le D`$.

**The simplest curve: the line.** Its points over $`\mathbf F_Q`$ are the $`Q`$ elements of the field. By Lemma 2.1, the polynomial $`t^Q-t`$ vanishes at all of them, and its degree is $`Q`$, so there are at most $`Q`$ points. Here is where $`t^Q-t`$ comes from, in a form that the paper also uses: $`t`$ and $`t^Q`$ are different polynomials that take the same value at every point of $`\mathbf F_Q`$. Their difference vanishes at all the points.

**Multiplicity.** Raising $`t^Q-t`$ to the power $`r`$ makes every point a root of multiplicity $`r`$. But the degree grows $`r`$ times as well, so $`r\cdot N\le r\cdot Q`$ says nothing new. Multiplicity helps only if it costs less degree than that.

**Bombieri's trick.** Let $`r`$ be a power of $`p`$, and $`Q=r^2`$. Look for polynomials $`u_i`$ of degree less than $`r`$ and $`v_i`$ of degree at most $`r`$ such that

```math
\sum_iu_i^r\,v_i=0 .
```

Then put

```math
f=\sum_iu_i^r\,v_i^Q .
```

> **Proposition 2.4 (Proved here).** The polynomial $`f`$ vanishes at every point of $`\mathbf F_Q`$, it is an $`r`$-th power, and its degree is at most $`r(r-1)+rQ`$.

*Proof.* At a point $`a`$ of $`\mathbf F_Q`$, the value $`v_i(a)`$ lies in $`\mathbf F_Q`$, so $`v_i(a)^Q=v_i(a)`$ by Lemma 2.1(a). Hence $`f(a)=\sum_iu_i(a)^rv_i(a)=0`$. Next, $`v_i^Q=(v_i^r)^r`$, so Lemma 2.1(b) gives

```math
f=\sum_i\big(u_iv_i^r\big)^r=\Big(\sum_iu_iv_i^r\Big)^r .
```

Finally, $`u_i^r`$ has degree at most $`r(r-1)`$ and $`v_i^Q`$ has degree at most $`rQ`$. ∎

So $`f`$ vanishes $`r`$ times at every point: if $`f=g^r`$ and $`f(a)=0`$, then $`g(a)=0`$, so $`(t-a)^r`$ divides $`f`$. The multiplicity comes from Frobenius, not from extra degree.

On the line, $`u_1=t,\ v_1=1,\ u_2=1,\ v_2=-t^r`$ is a solution. It gives $`f=(t-t^Q)^r`$ (Exercise 4). On the line, the method returns our first polynomial, raised to the power $`r`$.

**On other curves**, the same steps work with functions on the curve in place of polynomials, and the degree becomes the order of the pole at a point at infinity. Counting dimensions with the Riemann–Roch theorem shows that there is a solution that is not 0, and that $`f\ne0`$.

> **Theorem 2.5 (Bombieri, 1973, following Stepanov. Cited).** Let $`C`$ be a smooth projective curve of genus $`g`$ over $`\mathbf F_Q`$, where $`Q=r^2`$, $`r`$ is a power of $`p`$, and $`r>(g+1)^2`$. Then $`C`$ has at most $`Q+(2g+1)\sqrt Q`$ points over $`\mathbf F_Q`$.

An elliptic curve has genus 1. For it, the obvious function $`x^Q-x`$ only gives $`N\le2Q+1`$ (Exercise 5), while Theorem 2.5 gives $`N\le Q+3\sqrt Q`$.

Two ingredients carry over to the primes:

1. **One function vanishes at every point we count**, because two different functions, $`v`$ and $`v^Q`$, agree there.
2. **It is automatically an $`r`$-th power**, so it vanishes $`r`$ times at little cost.

Lesson 3 finds the first ingredient for whole numbers, and lesson 5 the second.

## Exercises

**1.** Count the points on $`y^2=x^3+1`$ over $`\mathbf F_7`$, and check Hasse's bound.

<details><summary>Solution</summary>

For $`x=0,1,\dots,6`$, the values of $`x^3+1`$ modulo 7 are $`1,2,2,0,2,0,0`$. The squares modulo 7 are 0, 1, 2 and 4. So $`x=0,1,2,4`$ give two points each, and $`x=3,5,6`$ give one each. With the point at infinity, $`N=8+3+1=12`$. Then $`|N-(p+1)|=4\le2\sqrt7\approx5.29`$.

</details>

**2.** Show that $`(a+b)^p\equiv a^p+b^p`$ modulo $`p`$ for whole numbers $`a,b`$. Use it to prove Fermat's little theorem, $`a^p\equiv a`$, by induction on $`a`$.

<details><summary>Solution</summary>

The first part is the proof of Lemma 2.1(b). For the second, $`0^p=0`$, and if $`a^p\equiv a`$, then $`(a+1)^p\equiv a^p+1\equiv a+1`$.

</details>

**3.** Show that $`t^p-t=\prod_{a\in\mathbf F_p}(t-a)`$ as polynomials over $`\mathbf F_p`$.

<details><summary>Solution</summary>

Every $`a`$ in $`\mathbf F_p`$ is a root of $`t^p-t`$ by Fermat's little theorem. These are $`p`$ different roots, so by the proof of Lemma 2.3 their product divides $`t^p-t`$. Both sides have degree $`p`$ and leading coefficient 1, so they are equal.

</details>

**4.** Check that $`u_1=t,\ v_1=1,\ u_2=1,\ v_2=-t^r`$ satisfies $`\sum_iu_i^rv_i=0`$, and show that $`f=(t-t^Q)^r`$.

<details><summary>Solution</summary>

$`\sum_iu_i^rv_i=t^r-t^r=0`$. Then $`f=t^r+(-t^r)^Q=t^r-t^{rQ}`$. When $`p`$ is odd, $`Q`$ and $`r`$ are odd, and Lemma 2.1(b) gives $`(t-t^Q)^r=t^r+(-t^Q)^r=t^r-t^{rQ}`$. When $`p=2`$, signs do not matter, since $`-1=1`$.

</details>

**5.** Show directly that an elliptic curve over $`\mathbf F_p`$ has at most $`2p+1`$ points. Why can the function $`x^p-x`$, which vanishes at every point except the one at infinity, not give a better bound?

<details><summary>Solution</summary>

There are $`p`$ values of $`x`$, each with at most two values of $`y`$, and one point at infinity. The function $`x^p-x`$ only sees the value of $`x`$, and each value of $`x`$ belongs to up to two points. So its zeros bound the number of values of $`x`$, not the number of points.

</details>

**6.** Show that the two roots $`T`$ of $`1-aT+pT^2`$ satisfy $`|T|=1/\sqrt p`$ exactly when $`|a|\le2\sqrt p`$. With $`T=p^{-s}`$, this says $`\mathrm{Re}\,s=1/2`$.

<details><summary>Solution</summary>

The product of the two roots is $`1/p`$. If $`a^2\le4p`$, the roots are complex conjugates, or a double real root, so $`|T|^2=T\bar T=1/p`$. If $`a^2>4p`$, the roots are real and different, and since their product is $`1/p`$, one of them has $`|T|<1/\sqrt p`$. Finally, $`|p^{-s}|=p^{-\mathrm{Re}\,s}`$, which equals $`p^{-1/2}`$ exactly when $`\mathrm{Re}\,s=1/2`$.

</details>

---

**Stopping here, or stuck?** [Tell us how it went.](../../../../issues/new?template=reader-report.yml) Your answer is how we find out whether AI can teach this.

[Next: One number for all primes →](03-one-number.md)
