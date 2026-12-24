# Lesson 2. Three places, one index

[← Wires](01-wires.md) · [Course page](README.md) · [Next: Drop a line at random →](03-random-lines.md)

*You need: lesson 1 and logarithms. Everything is proved here except one classical theorem, which is cited.*

Add a third factor to the sum from lesson 1:

```math
x_1w_1y_1 + x_2w_2y_2 .
```

Now three sites $`X`$, $`W`$ and $`Y`$ need the same index. In lesson 1 we recorded who shares what in a matrix. With three sites we need an array with three indices: a 1 where all three agree and a 0 everywhere else.

> **Definition.** Let $`I`$ be a set of sites. The **shared index** $`D_I(d)`$ is the array with one index from 1 to $`d`$ at each site in $`I`$. An entry is 1 if all the indices are equal, and 0 otherwise.

An array with several indices is called a **tensor**. For two sites, $`D_I(d)`$ is a wire. As before, each site may apply its own linear map for free, and we say that the result is made locally.

Place the three sites at the corners of a triangle where every side has length 1. We call it the **unit triangle**.

## First attempt: two wires

Run one wire from $`X`$ to $`W`$ and one from $`W`$ to $`Y`$. The site $`W`$ holds two indices. It throws away every pair where they differ and keeps one copy of the common value. That is a linear map, and afterwards all three sites hold the same index.

The cost is 2 per bit, since each wire has length 1. Can we do better?

## The price

> **Definition.** For a set $`I`$ of sites in the plane, let $`\Delta(I)`$ be **half the perimeter** of the smallest convex region that contains them. Sharing $`d`$ values among the sites in $`I`$ has the price $`\Delta(I)\log_2 d`$.
>
> If a tensor $`Y`$ consists of several independent shared indices, we add their prices and write $`w(Y)`$ for the sum.

For two sites the region is just a segment. Its perimeter is the walk there and back, so half of it is the length, and we get the price of a wire again.

![Prices per bit: segment 1, three sites on a line 1, unit triangle 3/2, a site inside the triangle 3/2, unit square 2](figures/prices.svg)

For the unit triangle the price is $`3/2`$ per bit, which is less than 2. So far this is only a definition. Can you really buy at that price?

## The progression trick

Yes, almost, and the reason comes from number theory.

Use three wires, one along each side, each of size $`N`$. They cost $`3\log_2 N`$ in total. Call the values they carry $`u`$, $`v`$ and $`t`$, all between 0 and $`N-1`$. Every site sees two of the three values.

Choose a set $`M`$ of whole numbers **without three-term progressions**. That means: if $`a`$, $`b`$ and $`c`$ are in $`M`$ and $`a+b=2c`$, then $`a=b=c`$. Now every site throws away the pairs that break its own rule.

![Three wires carrying u, v and t around a triangle, with one rule at each site. The surviving triples are evenly spaced](figures/progression.svg)

Suppose that a triple $`(u,v,t)`$ passes all three tests. Put

```math
a=v-u,\qquad b=t-v,\qquad c=\tfrac{t-u}{2}.
```

All three are in $`M`$, and $`a+b=t-u=2c`$. Since $`M`$ has no progressions, $`a=b=c`$. Call the common value $`m`$. Then

```math
(u,v,t)=(x,\;x+m,\;x+2m).
```

So the only triples that survive are the evenly spaced ones with step in $`M`$. Now look at what each site knows. From any two of the three numbers $`x`$, $`x+m`$ and $`x+2m`$ you can work out both $`x`$ and $`m`$, as long as you know which two you have. **All three sites know the same pair $`(x,m)`$.** They share an index, and its size $`L`$ is the number of surviving triples.

How big is $`L`$? If every $`m`$ in $`M`$ is at most $`N/4`$, then each $`m`$ leaves at least $`N/2`$ choices of $`x`$. Hence $`L\ge\tfrac12N\,|M|`$. We want $`M`$ to be as large as possible.

> **Theorem (Behrend 1946, Cited).** Among the numbers $`1,\dots,n`$ there is a set without three-term progressions that has at least $`n^{1-o(1)}`$ elements.

The notation $`o(1)`$ stands for something that tends to 0 as $`n`$ grows. With Behrend's sets, $`\log_2L\ge(2-o(1))\log_2N`$. We paid for three wires with $`\log_2N`$ bits each and got nearly $`2\log_2N`$ shared bits. The price per shared bit is therefore

```math
\frac{3\log_2N}{\log_2L}\;\longrightarrow\;\frac32 .
```

The same calculation works for any triangle. If the wires run along sides with total length $`P`$, they cost $`P\log_2N`$, and the price per shared bit tends to $`P/2`$.

> **Theorem 2.1 (Proved here, using Behrend's theorem).** Three wires along the sides of a triangle can be turned locally into one index shared by all three corners. The cost per shared bit can be brought as close as you like to half the perimeter.

**This is not an AI discovery.** Volker Strassen showed in 1987, by a related method, that three wires contain nearly $`2\log_2N`$ shared bits. The pattern $`x,\;x+m,\;x+2m`$ goes back to a construction by Imre Ruzsa and Endre Szemerédi from the 1970s. Don Coppersmith and Shmuel Winograd made sets without progressions a standard tool for matrix multiplication in [a famous paper](https://doi.org/10.1016/S0747-7171%2808%2980013-2).

## It works with simple sets too

You don't need Behrend to beat 2. Let $`M`$ be the numbers with only 0s and 1s in base 3: $`0,1,3,4,9,10,12,13,\dots`$ (Exercise 4 shows that this set has no progressions.) With all such numbers that have at most $`k`$ digits, and wires of size $`N=2\cdot3^k`$, we get:

| $`k`$ | wire size $`N`$ | shared values $`L`$ | price per bit |
|---:|---:|---:|---:|
| 1 | 6 | 10 | 2.33 |
| 2 | 18 | 56 | 2.15 |
| 4 | 162 | 1,952 | 2.01 |
| 8 | 13,122 | 2,519,552 | 1.93 |
| 16 | 86,093,442 | 4,231,664,893,952 | 1.89 |

For this set the price tends to $`3/(1+\log_32)\approx1.84`$. Behrend's sets go all the way to $`1.5`$, but slowly.

One question remains. Is there an even better trick that goes below $`3/2`$? Lesson 3 answers it.

## Exercises

**1.** Three sites form a triangle with sides 3, 4 and 5. What is the price of one shared bit? What do two wires cost?

<details><summary>Solution</summary>

Half the perimeter is $`(3+4+5)/2=6`$. Two wires along the shorter sides cost $`3+4=7`$.

</details>

**2.** What is the price of one bit shared by the corners of a unit square? Compare it with three wires along the sides.

<details><summary>Solution</summary>

Half the perimeter is $`4/2=2`$. Three sides connect all four corners and cost 3.

</details>

**3.** The site $`Z`$ lies on the segment between $`X`$ and $`Y`$. Show that $`X`$, $`Z`$ and $`Y`$ can share an index for the price of a single wire from $`X`$ to $`Y`$.

<details><summary>Solution</summary>

Run a wire from $`X`$ to $`Z`$ and one from $`Z`$ to $`Y`$. Their lengths add up to the distance from $`X`$ to $`Y`$. The site $`Z`$ keeps the pairs that agree and holds on to a copy. A stop on the way is free.

</details>

**4.** Show that the numbers with only 0s and 1s in base 3 contain no three-term progression.

<details><summary>Solution</summary>

Suppose that $`a+b=2c`$ with $`a,b,c`$ in the set. In base 3, $`2c`$ has only the digits 0 and 2. When we add $`a`$ and $`b`$, each digit of the sum is 0, 1 or 2, so nothing is carried. Every digit of $`a+b`$ must be 0 or 2, which means that $`a`$ and $`b`$ have the same digit in every position. So $`a=b`$, and then $`c=a`$ as well.

</details>

**5.** Do the trick by hand with $`M=\{0,1\}`$ and $`N=6`$. List the surviving triples and compute the price per bit in the unit triangle.

<details><summary>Solution</summary>

With $`m=0`$: $`(x,x,x)`$ for $`x=0,\dots,5`$, which makes 6 triples. With $`m=1`$: $`(x,x+1,x+2)`$ for $`x=0,\dots,3`$, which makes 4 triples. In total $`L=10`$.

The wires cost $`3\log_26\approx7.75`$, and we get $`\log_210\approx3.32`$ bits. The price is about $`2.33`$ per bit.

</details>

**6.** (Harder) Carry out the trick for a convex polygon with $`k`$ corners, with one wire along each side. What property must the set $`M`$ have?

<details><summary>Solution</summary>

Let the wires carry $`x,\;x+m,\;x+2m,\;\dots,\;x+(k-1)m`$ in order around the polygon. Every corner except one sees two neighbouring values and checks that their difference is in $`M`$. The last corner sees the first and the last value and checks that their difference, divided by $`k-1`$, is in $`M`$.

If all the tests pass, we have $`m_1+\dots+m_{k-1}=(k-1)\,m_k`$ with every $`m_i`$ in $`M`$. So $`M`$ must be a set where a number is the average of $`k-1`$ others only if they are all equal. Behrend's construction gives such sets too. It uses points on a sphere, and an average of points on a sphere is never on the sphere unless the points coincide.

The wires cost the perimeter times $`\log_2N`$ and give nearly $`2\log_2N`$ shared bits. Again we get half the perimeter.

</details>

---

**Stopping here, or stuck?** [Tell us how it went.](../../../../issues/new?template=reader-report.yml) Your answer is how we find out whether AI can teach this.

[Next: Drop a line at random →](03-random-lines.md)
