# Lesson 5. Counting each prime many times

[← Too many primes](04-too-many-primes.md) · [Course page](README.md) · [Next: Where the tensors come in →](06-tensors.md)

*You need: lessons 3 and 4, and linear algebra. Everything in this lesson is proved here.*

## What we would need (Picture)

Go back to Theorem 3.3, divided by $`d`$. On the left, each prime $`p`$ has a weight of about $`(\log p)/p`$. On the right stands $`\log H`$. Suppose we could count each prime in a set like $`E`$ about $`m`$ times, giving it the weight $`m(\log p)/p`$, while keeping the numbers $`y`$ below $`H=q^{m+A}`$. If the primes in $`E`$ have an excess $`\varepsilon`$, as in lesson 4, we would get

```math
m(\log q+\varepsilon)\le(m+A)\log q,\qquad\text{so}\qquad\varepsilon\le\frac{A\log q}{m}.
```

With the excess of lesson 4, $`\varepsilon\ge m^{-1+\xi}`$, this says $`m^{\xi}\le A\log q`$. That is false when $`A`$ grows more slowly than $`m^{\xi}`$. The paper takes $`A`$ to be about $`\sqrt{\log m}`$.

The main terms $`m\log q`$ cancel. The same happens for curves: if a curve over $`\mathbf F_Q`$ has $`Q+\Delta`$ points, Bombieri's argument gives $`r(Q+\Delta)\le rQ+(2g+1)Q`$, so $`\Delta\le(2g+1)\sqrt Q`$.

No determinant like that is known, and two obstacles stand in the way.

- Taking powers does not help, since it multiplies both sides by the same factor (lesson 3, Exercise 3).
- The number must not be 0. In Stepanov's method, the hard part was to show that the auxiliary polynomial is not 0.

The rest of this lesson shows how the paper turns "not 0" into a statement about rank, and how Frobenius at $`q`$ produces a high power, as in Bombieri's trick.

## Not 0 becomes a jump in rank

Take the rows $`(1,y)`$ for $`y=0`$ and $`y=q^m`$. Modulo $`q^m`$ the two rows are equal, so the matrix has rank 1. As whole numbers they differ, and the rank is 2:

```math
\begin{pmatrix}1&0\\1&0\end{pmatrix}\ \text{ modulo }q^m,\qquad\qquad\begin{pmatrix}1&0\\1&q^m\end{pmatrix}\ \text{ as whole numbers.}
```

More generally, let $`y`$ run through all whole numbers $`0\le y<q^{m+A}`$, and take the rows $`(1,y,y^2,\dots)`$ with $`q^{m+A}`$ columns. The rank is $`q^{m+A}`$, by the Vandermonde formula. After each $`y`$ is reduced modulo $`q^m`$, only $`q^m`$ different rows remain. Knowing $`y`$ exactly, rather than modulo $`q^m`$, gains $`A\log q`$ in the logarithm of the rank. In the paper, a gain like this plays the part of "not 0".

## Labels

A simpler matrix has the same ranks. Give every row $`i`$ a *label* $`y(i)`$, and put a single 1 in the column of that label.

> **Lemma 5.1 (Proved here).** The rank of this matrix is the number of different labels. Appending a second label to every row increases the rank exactly when two rows with the same first label have different second labels.

*Proof.* Rows with the same label are equal, and rows with different labels have their 1s in different columns. For the second claim, the new label is the pair, and there are more different pairs than first labels exactly in that case. ∎

Polynomials turn the rows of powers into rows with a single 1, so both matrices have the same rank (Exercise 4).

## Frobenius at q

> **Lemma 5.2 (Proved here).** If $`m`$ is a power of the prime $`q`$, then $`b^m\equiv b`$ modulo $`q`$ for every whole number $`b`$.

*Proof.* By Fermat's little theorem, $`b^q\equiv b`$. Raising to the power $`q`$ again gives $`b^{q^2}\equiv b^q\equiv b`$, and so on. ∎

This is the whole-number shadow of Lemma 2.1: raising a digit to the power $`m`$ does not change it modulo $`q`$.

## Splitting a digit

Write $`y=u+q^mv`$, where $`0\le u<q^m`$ and $`v`$ is a digit, $`0\le v<q`$. Take a second digit $`b`$, chosen independently of $`u`$ and $`v`$, and let $`c`$ be the remainder of $`v-b`$ modulo $`q`$.

> **Proposition 5.3 (Proved here).** Take one row for each triple $`(u,v,b)`$, and label the rows first by $`u`$, then by $`(u,c)`$, then by $`(u,c,y)`$. The ranks are as follows.
>
> | | $`u`$ | $`(u,c)`$ | $`(u,c,y)`$ |
> |---|---:|---:|---:|
> | If $`c`$ were $`v`$ itself | $`q^m`$ | $`q^{m+1}`$ | $`q^{m+1}`$ |
> | With $`c=v-b`$ modulo $`q`$ | $`q^m`$ | $`q^{m+1}`$ | $`q^{m+2}`$ |

*Proof.* Use Lemma 5.1. If $`c=v`$, then $`u`$ and $`c`$ determine $`y`$, so appending $`y`$ changes nothing. If $`c=v-b`$, then for given $`u`$ and $`c`$ every digit $`v`$ is still possible, since $`b`$ can be $`v-c`$. So appending $`y`$ multiplies the number of labels by $`q`$. ∎

In the second row, revealing $`c`$ keeps the jump in rank. Revealing $`b`$ as well would destroy it, since then $`v=b+c`$ modulo $`q`$.

Now the high power. Split $`y`$ into two summands,

```math
y=w+z,\qquad w=u+q^m(v-b^m),\qquad z=q^mb^m=(qb)^m .
```

> **Lemma 5.4 (Proved here).** If $`m`$ is a power of $`q`$, then $`w`$ modulo $`q^{m+1}`$ reveals $`u`$ and $`c`$, and nothing more about $`v`$. The summand $`z`$ is an $`m`$-th power.

*Proof.* By Lemma 5.2, $`v-b^m\equiv v-b\equiv c`$ modulo $`q`$, so $`w\equiv u+q^mc`$ modulo $`q^{m+1}`$. By Proposition 5.3, $`u`$ and $`c`$ leave every digit $`v`$ possible. ∎

![Three rows of boxes. y is the digit v followed by u, the last m digits. w is v − b^m followed by u. z is b^m followed by zeros, and equals (qb)^m](figures/digits.svg)

So the paper has found the second ingredient of lesson 2 in a whole-number form: an $`m`$-th power that does not destroy the jump in rank.

## Why this is not yet enough (Picture)

At a prime $`p\ne q`$, the number $`q^m`$ is not divisible by $`p`$, and $`z=(qb)^m`$ need not be divisible by $`p`$ either. To get $`m`$ factors of $`p`$, the paper uses $`b^p\equiv b`$ modulo $`p`$ separately for each of the $`m`$ factors of $`b^m`$. It writes each factor as a sum, multiplies out, and keeps only some of the terms. A matrix cannot keep track of which terms are allowed without losing the jump in rank. The next lesson shows what can.

## Exercises

**1.** Take $`m=10^6`$, an excess $`\varepsilon=10^{-5}`$ and $`q=3`$. For which $`A`$ does the inequality $`\varepsilon\le A\log q/m`$ fail, so that there is a contradiction?

<details><summary>Solution</summary>

It fails when $`A\log3<m\varepsilon=10`$, that is, when $`A<9.10`$. So $`A\le9`$ gives a contradiction.

</details>

**2.** Check that $`b^9\equiv b`$ modulo 3 for $`b=0,1,2`$. Find a $`b`$ with $`b^6\not\equiv b`$ modulo 3.

<details><summary>Solution</summary>

$`0^9=0`$, $`1^9=1`$ and $`2^9=512=3\cdot170+2`$. But $`2^6=64=3\cdot21+1`$, which is not $`2`$ modulo 3. So Lemma 5.2 needs $`m`$ to be a power of $`q`$.

</details>

**3.** Take $`q=2`$ and $`m=1`$. List the eight triples $`(u,v,b)`$ and count the different labels $`(u,c,y)`$ with $`c=v-b`$ modulo 2.

<details><summary>Solution</summary>

Here $`y=u+2v`$ and $`c=v+b`$ modulo 2. The eight triples give eight different labels $`(u,c,y)`$, because $`y`$ determines $`u`$ and $`v`$, and then $`c`$ determines $`b`$. So the rank is $`8=2^{m+2}`$.

</details>

**4.** Let $`y_1,\dots,y_N`$ be different whole numbers. Show that the matrix with rows $`(1,y_i,y_i^2,\dots,y_i^{N-1})`$ has rank $`N`$, and that column operations turn it into the label matrix of Lemma 5.1.

<details><summary>Solution</summary>

Its determinant is a Vandermonde determinant, which is not 0. For each $`k`$, there is a polynomial of degree less than $`N`$ that is 1 at $`y_k`$ and 0 at the other $`y_i`$ (Lagrange interpolation). Combining the columns with its coefficients gives a column with a single 1 in row $`k`$.

</details>

**5.** Why can the labels not include $`b`$?

<details><summary>Solution</summary>

Together with $`c`$, the digit $`b`$ determines $`v=b+c`$ modulo $`q`$. Then $`(u,c,b)`$ determines $`y`$, and the jump in rank is gone.

</details>

---

**Stopping here, or stuck?** [Tell us how it went.](../../../../issues/new?template=reader-report.yml) Your answer is how we find out whether AI can teach this.

[Next: Where the tensors come in →](06-tensors.md)
