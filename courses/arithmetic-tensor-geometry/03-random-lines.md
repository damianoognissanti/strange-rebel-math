# Lesson 3. Drop a line at random

[← Three places, one index](02-sharing.md) · [Course page](README.md) · [Next: Two ways to cheat →](04-two-errors.md)

*You need: lessons 1 and 2, and integrals in one variable. Everything in this lesson is proved here, given standard facts about rank.*

In lesson 2 we bought a shared index for close to half the perimeter per bit. Now we show that nobody can buy it for less. The idea is to cut the plane in two along a line, look at what has to cross the cut, and then average over all lines.

## One cut

Draw a line that misses all the sites. It splits them into two groups. Pretend that everything on one side is a single big site, and the same for the other side. The tensor then becomes a matrix: its rows are labelled by all the index values on one side, and its columns by those on the other. The rank of this matrix is called the **cut rank** for that line.

Three facts are all we need.

1. **A shared index $`D_I(d)`$ has cut rank $`d`$ if the line separates the sites in $`I`$, and cut rank 1 otherwise.** If the line separates them, each of the $`d`$ values gives its own row and its own column, with a single 1 where they meet. That is an identity matrix with some zero rows and columns added. If the line doesn't separate them, one of the sides has nothing to say, and the matrix has only one row or one column.
2. **For independent shared indices, the cut ranks multiply.** The matrix of the whole is the Kronecker product of the matrices of the parts, and the rank of a Kronecker product is the product of the ranks.
3. **Local operations never increase the cut rank.** They multiply the matrix from the left and from the right, as in lesson 1.

A **network** is a collection of wires. Suppose that a product $`Y`$ of shared indices is made locally from a network. Fact 3 says that the cut rank of $`Y`$ is at most the cut rank of the network. Take logarithms and use facts 1 and 2:

```math
\sum_{\text{shared indices}}\log_2 d\;\;\le\;\;\sum_{\text{wires}}\log_2 d .
```

On the left we add over the shared indices that the line separates. On the right we add over the wires that the line crosses. We call this the **crossing inequality**. In words: **every line must be crossed by enough wire.**

## All cuts at once

One line says little about distance. All the lines together say everything.

Describe a line by its direction and its position. We need a way to say how large a set of lines is. For each direction $`\theta`$ from 0 to $`\pi`$, measure the length of the interval of positions. Then integrate over $`\theta`$ and take half:

```math
\text{size of a set of lines}=\frac12\int_0^{\pi}(\text{length of the positions in direction }\theta)\,d\theta .
```

Which lines separate the sites in $`I`$? Think of light shining along the lines. The lines in one direction that separate the sites fill a strip exactly as wide as the shadow of the region they span.

![Left: a line that separates the sites crosses the boundary twice. Right: the lines in one direction fill a strip as wide as the shadow](figures/random-line.svg)

> **Theorem 3.1 (Cauchy and Crofton, Proved here).** The size of the set of lines that separate the sites in $`I`$ is $`\Delta(I)`$, half the perimeter.

*Proof.* Begin with two sites at distance $`\ell`$. If the segment between them makes the angle $`\varphi`$ with the screen that the shadow falls on, the shadow has width $`\ell\,|\cos\varphi|`$. As $`\theta`$ runs through all directions, so does $`\varphi`$, and

```math
\frac12\int_0^{\pi}\ell\,|\cos\varphi|\,d\varphi=\frac12\cdot\ell\cdot2=\ell .
```

So the size of the set of lines that cross a segment is the length of the segment.

Now take a polygon. A line that enters the polygon has to leave it again, so it crosses exactly two sides. (Lines through a corner are an exception, but in each direction there are only finitely many of them, so they have size 0.) Add up, over all the sides, the size of the set of lines that cross that side. By the first step the sum is the perimeter. But every line that hits the polygon has been counted twice. So the lines that hit the polygon have size half the perimeter.

Finally, a line separates the sites in $`I`$ exactly when it cuts through the region they span. If all the sites are on one side of the line, so is the whole region. ∎

## The lower bound

> **Theorem 3.2 (Proved here).** If a product $`Y`$ of shared indices is made locally from a network of wires, then
>
> ```math
> w(Y)\;\le\;\text{the sum of length}\times\text{bits over all the wires in the network}.
> ```

*Proof.* The crossing inequality holds for every line that misses the sites. Integrate both sides over all lines. On the left, each shared index contributes $`\log_2 d`$ times the size of the set of lines that separate it, which is $`\Delta(I)\log_2 d`$. The sum is $`w(Y)`$. On the right, each wire contributes $`\log_2 d`$ times its length. ∎

Together with lesson 2 this settles the question. For three sites, the price of a shared bit is half the perimeter. You can get as close to it as you like, and you can't get below it.

It is worth pausing here. The definition in lesson 2 may have looked arbitrary. Now we know where it comes from: **half the perimeter is what a random line sees.**

Averaging over cuts was not invented by an AI either. David Bryant and Paul Tupper describe half the perimeter in this way in their work on [diversities](https://doi.org/10.46298/dmtcs.2080), and Huanyi Zhou has a formula of this kind for shared indices in a [preprint from 2026](https://arxiv.org/abs/2611.38525).

## Exercises

**1.** The corners of a unit square share 10 bits. What is the least that a network must cost?

<details><summary>Solution</summary>

$`\Delta=2`$, so every network that does it costs at least $`2\times10=20`$.

</details>

**2.** Why doesn't the price change when we add a site inside the region that the others span?

<details><summary>Solution</summary>

A line separates the sites exactly when it cuts through the region they span. A new site inside the region doesn't change the region, so exactly the same lines separate the sites.

</details>

**3.** Show that $`\Delta(I)`$ is at least the distance between any two sites in $`I`$. Then show that it is at most the total length of any tree of wires that connects all the sites in $`I`$.

<details><summary>Solution</summary>

A line that separates the two sites also separates $`I`$. So the lines that separate $`I`$ include those that cross the segment between the two sites, and their size is at least the distance.

If a line separates $`I`$, there are sites on both sides of it. The tree connects them, so the line has to cross at least one of its wires. The size of the set of lines that cross at least one wire is at most the sum of the lengths.

</details>

**4.** What is the average width of the shadow of the unit triangle, over all directions?

<details><summary>Solution</summary>

The size of the set of lines that hit it is $`\frac12\int_0^\pi\text{width}\,d\theta=\frac32`$, so the integral is 3 and the average is $`3/\pi\approx0.955`$. This is reasonable, because the width varies between the height $`\sqrt3/2\approx0.866`$ and the side 1.

</details>

**5.** The sites $`X`$ and $`Y`$ are at distance 2 and share 10 bits. In addition, $`X`$, $`Y`$ and $`W`$ share 4 other bits, where $`W`$ is at distance 2 from both. What is $`w(Y)`$ for the whole tensor?

<details><summary>Solution</summary>

The wire costs $`2\times10=20`$. The triangle has perimeter 6, so the shared index costs $`3\times4=12`$. The total is 32.

</details>

**6.** Suppose that the network may also use relay stations: extra sites that hold nothing when we are done. Does Theorem 3.2 still hold?

<details><summary>Solution</summary>

Yes. Let the line divide all the sites into two groups, relay stations included. The three facts still hold. In the finished tensor a relay station holds only a single number, which doesn't affect the rank. So the crossing inequality holds for every line, and the rest of the proof is the same.

</details>

---

**Stopping here, or stuck?** [Tell us how it went.](../../../../issues/new?template=reader-report.yml) Your answer is how we find out whether AI can teach this.

[Next: Two ways to cheat →](04-two-errors.md)
