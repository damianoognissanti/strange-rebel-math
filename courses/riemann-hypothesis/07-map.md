# Lesson 7. The map of the proof

[← Where the tensors come in](06-tensors.md) · [Course page](README.md)

*You need: lessons 1 to 6. One example is proved here. The two main theorems are cited.*

## What is measured (Picture)

The proof builds a family of tensors $`T`$ whose indices sit at points in the plane. Some extra indices record auxiliary numbers modulo $`q`$, like $`c`$ in lesson 5. Others, the *outputs*, record exact values $`y`$, like the exact $`y`$ in lesson 5. The *excess per output* $`e(T)`$ measures how much the exact outputs add to a price system at $`q`$, after the proof has paid in full for the residues it reveals, divided by the number of outputs. It is the tensor version of the jump in rank.

## Two bounds for the same number (Cited)

> **The arithmetic bound.** If the primes have the excess of lesson 4, then every admissible family of tensors has $`e(T)\le o(1)`$.

> **The geometric construction.** For a large enough fixed prime $`q`$, there is an admissible family with $`e(T)\ge cA-o(A)`$, where $`c>0`$ is fixed and $`A=\lfloor\sqrt{\log m}\rfloor`$.

*Admissible* collects the conditions on size and position that make the first bound work, including a test that each prime in the range is counted $`m`$ times. The second bound uses only the lengths and gaps of the intervals, not the primes. If the Riemann hypothesis failed, both would apply to the same family. Since $`A\to\infty`$, they contradict each other. So every zero lies on the line.

![Six boxes and a conclusion. A zero off the line leads to too many primes counted m times, and to the arithmetic bound. Pieces moved by powers of q lead to extra digits that stay independent, and to the geometric construction. Both apply to the same tensor, and as A grows they contradict each other](figures/proof-map.svg)

The arithmetic bound uses the product formula of lesson 6 at all the primes in the range at once. The geometric construction uses arithmetic tensor geometry to keep the extra digits of lesson 5 independent while each prime is counted $`m`$ times.

## How the factors are kept apart

Here is a small model of a difficulty the construction must solve. Take

```math
F(X)=1+pX+X^2 .
```

The coefficient of $`X^2`$ in $`F(X)^2`$ is $`1+p^2+1`$: one term from $`X^2\cdot1`$, one from $`pX\cdot pX`$ and one from $`1\cdot X^2`$. Only the middle term has one factor $`p`$ from each copy of $`F`$. To pick it out, replace $`X`$ by $`XY`$ in the first copy. The power of $`Y`$ then records how much of the degree came from the first copy, and the coefficient of $`X^2Y`$ in $`F(XY)F(X)`$ is exactly $`p^2`$ (Proved here, Exercise 1).

In the proof, positions in the plane play the role of $`Y`$ (Picture). They force each of the $`m`$ factors to supply about $`1/m`$ of the total, exactly where it contributes one factor of $`p`$. That is how each prime in the range is counted $`m`$ times without giving away the digit $`b`$.

## Where the 1/2 comes from (Picture)

Where does the number $`1/2`$ in the hypothesis enter the proof? Through the choice of $`m`$. The construction pays a cost of order $`m`$ for each of the $`m`$ factors, so it needs $`m^2`$ to be smaller than $`X`$. So $`m`$ is a little below $`\sqrt X`$, and an excess of size $`1/m`$ is a little above $`X^{-1/2}`$. A zero with real part $`\beta>1/2`$ produces an excess of about $`X^{\beta-1}`$, which is larger. If every zero lies on the line, the excess is at most about $`X^{-1/2}`$, which is smaller.

## The whole comparison

| | Curves over $`\mathbf F_Q`$ | The Riemann hypothesis |
|---|---|---|
| What is counted | points | primes, each with weight $`(p-1)\log p/p^2`$ |
| Why each one vanishes | $`v(a)^Q=v(a)`$ | $`z^p\equiv z`$ modulo $`p`$ |
| Where the high power comes from | $`f`$ is an $`r`$-th power | $`b^m\equiv b`$ modulo $`q`$ for a digit $`b`$ |
| How many times each is counted | $`r=\sqrt Q`$ | $`m`$, a little below $`\sqrt X`$ |
| What bounds it | the degree of $`f`$ | the size of the outputs, about $`m\log q`$ |
| What must not be lost | that $`f\ne0`$ | the excess per output, at least $`cA`$ |

## Exercises

**1.** Multiply out $`F(XY)F(X)`$ and find the coefficients of $`X^2`$, $`X^2Y`$ and $`X^2Y^2`$.

<details><summary>Solution</summary>

$`F(XY)=1+pXY+X^2Y^2`$. The terms of degree 2 in $`X`$ in the product are $`1\cdot X^2`$, $`pXY\cdot pX`$ and $`X^2Y^2\cdot1`$. So the coefficients are 1, $`p^2`$ and 1. The power of $`Y`$ separates the three ways of splitting the degree.

</details>

**2.** Which claims in this course have you seen proved, and which are cited?

<details><summary>Solution</summary>

Proved: the Euler product, Lemmas 2.1 and 2.3, Bombieri's trick on the line, everything in lessons 3 and 5 including Mertens's bound, the example of matrix multiplication, Lemma 6.2, the product formula for whole numbers, and the example in this lesson.

Cited: the prime number theorem, the explicit formula, Theorems 1.2, 2.2, 2.5, 4.1, 4.2 and 6.3, and the two main theorems of this lesson.

</details>

**3.** Explain to a friend, without formulas, why too many primes would be a problem.

<details><summary>One possible answer</summary>

You can build one large number, or rather one table of numbers, that every prime in a certain range must divide many times. The more primes there are in the range, the more divisible it has to be. But a number that is divisible many times by many primes has to be large, and we can also show that this one is not that large. If the primes were bunched up more than the Riemann hypothesis allows, the table would have to be divisible by more than its size permits.

</details>

## Where to go from here

- The first course, [*What does it cost to share a bit?*](../arithmetic-tensor-geometry/README.md), if you skipped it.
- In the paper itself, the part of the introduction called *Sketch of the ideas* and the section *Outline of the proof of RH* should now be within reach.
- More reading is listed on the [course page](README.md#further-reading).

---

**Stopping here, or stuck?** [Tell us how it went.](../../../../issues/new?template=reader-report.yml) Your answer is how we find out whether AI can teach this.

[← Course page](README.md)
