# Lesson 7. The road to Birch and Swinnerton-Dyer

[← One matrix, two places](06-two-places.md) · [Course page](README.md)

*Nothing is proved here. This is a map of how far it is from half a perimeter to the famous results, and of what has been checked along the way.*

## What the conjecture says

An **elliptic curve** over the rational numbers is given by an equation such as

```math
y^2=x^3+ax+b ,
```

where $`a`$ and $`b`$ are rational and the curve has no sharp corners or crossings. We look for points where both $`x`$ and $`y`$ are rational. There is a way to add two such points and get a third. It turns out that all of them can be built from finitely many. The **rank** is the number of independent points that you need, not counting those that return to the starting point after a finite number of steps.

The rank is hard to compute. In the 1960s Bryan Birch and Peter Swinnerton-Dyer noticed that you can often predict it by counting something much easier: the solutions of the equation *modulo* each prime number $`p`$. All these counts can be packed into a single function $`L(E,s)`$. The rank part of their conjecture says:

> The rank is equal to the order of the zero of $`L(E,s)`$ at the point $`s=1`$. In other words, it tells you how many times the function is zero there.

On 19 December 2026 OpenAI published [a proof](https://github.com/openai/math/tree/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026) that this holds for every elliptic curve over the rational numbers. There is also a refined conjecture, which predicts the first nonzero coefficient of $`L(E,s)`$ at $`s=1`$. The paper says that it does not determine that coefficient in general.

## Where our theory comes in

![A chart of papers, from Strassen and Bryant-Tupper through arithmetic tensor geometry to the rank part of the Birch and Swinnerton-Dyer conjecture](figures/map.svg)

An arrow means that the lower paper uses the upper one. The chart is simplified, and some arrows pass through further papers.

The introduction to the Birch and Swinnerton-Dyer paper says exactly where the tool is used. The proof depends on two other papers from the same day. One is about the Riemann hypothesis for elliptic curves and their symmetric powers. The other is about the finiteness of Tate–Shafarevich groups. Both use constructions called *restriction families*, and these rest on

- Theorem 5.8 in *Arithmetic tensor geometry*. It says that there are price systems in every dimension that tolerate both kinds of error. This is the difficult core behind our Theorem 5.3.
- Theorem 1.3 in [*Simultaneous adelic comparison and arithmetic tensor geometry*](https://github.com/openai/math/tree/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026). It continues lesson 6 and handles all the finite places at once.

So arithmetic tensor geometry is a tool, several floors below the final theorem. This course has explained the tool, not the building.

## Why would wires know anything about prime numbers?

Here is a first hint, from the introduction to the paper on the [extended Riemann hypothesis](https://github.com/openai/math/tree/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026).

Suppose that you can construct a whole number $`n\ne0`$ that is divisible by $`p^r`$ for every prime $`p\le M`$. Then $`n`$ is at least as large as the product of all those prime powers. Take logarithms:

```math
r\sum_{p\le M}\log p\;\le\;\log|n| .
```

If $`n`$ isn't too large, there can't be too many primes up to $`M`$. **A number that is divisible by a lot but isn't very large sets a limit for the primes.** Exercise 1 constructs such a number.

One single number doesn't give a sharp enough limit. The paper replaces it with a tensor and measures the tensor with prices of the kind you have met here. The prices show that certain digits must reveal a certain amount of information. If the Riemann hypothesis were false, there would be too many primes in some range, and the same amount of information would have to shrink towards zero. That is a contradiction. (**Picture.** The real proof is long, and the details matter.)

## What has been checked

| Claim | Lean proof | Checked again outside OpenAI |
|---|---|---|
| The rank part of Birch and Swinnerton-Dyer | Yes | [Andrew Sutherland, MIT](https://math.mit.edu/~drew/openai-bsd/). All checks passed on 20 and 24 December 2026 |
| The extended Riemann hypothesis for Dedekind zeta functions | Yes | [Sutherland](https://math.mit.edu/~drew/erh/) and [Michael Rubinstein](https://mrubinst.github.io/openai-erh-lean-check/) |
| The *abc* conjecture | Yes | [Sutherland](https://math.mit.edu/~drew/abc/) |
| Schanuel's conjecture | Yes | [Sutherland](https://math.mit.edu/~drew/schanuel/) |
| The general tensor bounds in *Arithmetic tensor geometry* | [Not among the listed statements](https://github.com/openai/math/blob/main/lean/docs/382.md) | – |

As of 24 December 2026 we know of no peer review of any of these papers.

What does "checked in Lean" mean? It means that a formal statement follows from the axioms. Two things remain for people. Someone has to confirm that the formal statement says what we think it says, and Sutherland points out that his checks don't settle that question. Then mathematicians have to work out why the result is true and how it fits with everything else they know. A crash course can't replace that work.

## Exercises

**1.** Let $`y_0,\dots,y_M`$ be $`M+1`$ different whole numbers, and let $`n`$ be the product of all the differences $`y_j-y_i`$ with $`i<j`$. Show that $`n`$ is divisible by every prime $`p\le M`$, and that $`n\ne0`$.

<details><summary>Solution</summary>

There are only $`p`$ possible remainders modulo $`p`$, and we have $`M+1>p`$ numbers. So two of them have the same remainder, and their difference is divisible by $`p`$. That makes $`n`$ divisible by $`p`$. The numbers are all different, so no factor is zero.

So $`n`$ is at least as large as the product of all primes up to $`M`$. The paper starts from the same product, which is called a Vandermonde determinant.

</details>

**2.** In your own words, explain to a friend why the price of a shared bit is half the perimeter. Use no formulas.

<details><summary>One possible answer</summary>

Put the friends who share a secret in different places on a map, and draw a line across the map at random. If the line separates them, some of the wire that connects them has to cross it. The chance that a random line separates them is proportional to the distance around the group. A line that goes in has to come out again, so each line is counted twice when you walk around the edge. That is why it is half.

</details>

**3.** Which of these claims have you seen a complete proof of in this course? (a) No single network can share a bit between three sites for less than half the perimeter. (b) A sum of many networks can't do it either. (c) It doesn't help to allow both kinds of error at the same time.

<details><summary>Solution</summary>

(a) Yes, Theorem 3.2.

(b) Only given that price systems exist, which is cited (Theorem 5.1).

(c) For a single network, yes, in the sense that the loss per copy disappears (Corollary 4.2). For many networks it is the new theorem in the paper, and it is cited (Theorem 5.3).

</details>

## Where to go from here

- Want to see how the theory is used for the Riemann hypothesis? Take the next course, [*Why can't there be too many primes?*](../riemann-hypothesis/README.md)
- Want to see the whole theory at a slower pace? Try the free book [*Arithmetic Tensor Geometry Done Right*](https://perelmanai.github.io/atg/).
- Want to read the original? Section 1 and Section 2 of [the paper](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026) should now be within reach.
- Did you find a mistake, or a step that you couldn't follow? [Tell us.](../../CONTRIBUTING.md)

---

**Stopping here, or stuck?** [Tell us how it went.](../../../../issues/new?template=reader-report.yml) Your answer is how we find out whether AI can teach this.

[← Course page](README.md)
