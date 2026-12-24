# Lesson 6. Where the tensors come in

[← Counting each prime many times](05-multiplicity.md) · [Course page](README.md) · [Next: The map of the proof →](07-map.md)

*You need: lessons 1 to 5, and lessons 1 to 5 of [the first course](../arithmetic-tensor-geometry/README.md). The examples are proved here. The comparison theorem is cited.*

## Together or apart

In lesson 5, the summands $`w`$ and $`z`$ of $`y`$ must both be available, but not together. A matrix cannot express this. If the pair $`(w,z)`$ labels the columns, a linear map on the columns can send the basis vector for $`(w,z)`$ to the basis vector for $`(w,z,w+z)`$. That appends $`y`$ for free.

Tensors can express it. Place the indices at points, as in the first course. If $`w`$ and $`z`$ sit at different points, each local linear map sees only one of them, and none can append their sum.

![Left: the labels w and z sit together at one point, and one local map can add w + z. Right: w and z sit at two points, and each local map sees only one of them](figures/two-points.svg)

## Prices, again

The first course described price systems for tensors whose indices sit at points in the plane (Cited there, Theorem 5.1). In this course $`\log`$ is the natural logarithm, while the first course used base 2. That only changes the unit.

- A wire of size $`d`$ costs its length times $`\log d`$.
- An index with $`d`$ values, shared by the sites in a set $`I`$, costs $`\Delta(I)\log d`$, where $`\Delta(I)`$ is half the perimeter of the region they span.
- Local linear maps never raise the price.

So a copy of a label at a point on the segment between two copies is free, while a copy at the third corner of the unit triangle costs $`\frac12\log d`$ more. In the proof, the positions of the copies decide what each copy may contribute.

## An example: multiplying matrices

A *bilinear algorithm* computes the entries of the product $`XY`$ of two $`s\times s`$ matrices as combinations of $`R`$ products. Each product is a combination of entries of $`X`$ times a combination of entries of $`Y`$. The usual method uses $`R=s^3`$.

> **Proposition 6.1 (Proved here).** Every bilinear algorithm that multiplies two $`s\times s`$ matrices uses at least $`s^2`$ products.

*Proof.* Put $`X`$, $`Y`$ and the product $`XY`$ at the corners of a unit triangle. The algorithm says that the matrix multiplication tensor is made locally from $`R`$ products of numbers: one index with $`R`$ values, shared by all three corners. Cut off the corner $`X`$. The shared index gives cut rank $`R`$. The matrix multiplication tensor consists of three wires, for the row index $`i`$, the inner index $`j`$ and the column index $`k`$. The wires for $`i`$ and $`j`$ cross the cut, so its cut rank is $`s^2`$. Local maps do not raise cut rank (first course, lesson 3), so $`R\ge s^2`$. ∎

![Left: R products of numbers, one index shared by the corners X, Y and XY, with price three halves log R. Right: multiplying s × s matrices, three wires along the sides, with price 3 log s](figures/matmul.svg)

The prices give the same bound (Exercise 3). It is far from the best known, but OpenAI's paper on the exponent of matrix multiplication uses the same prices, on more general spaces, for much stronger bounds (Cited).

## Seeing divisibility

Look at

```math
U=\begin{pmatrix}1&1\\1&1+p\end{pmatrix}.
```

> **Lemma 6.2 (Proved here).** Row and column operations with whole numbers turn $`U`$ into $`\begin{pmatrix}1&0\\0&p\end{pmatrix}`$.

*Proof.* Subtract the first row from the second, and then the first column from the second. ∎

Over the rational numbers, $`U`$ has rank 2. With its two indices one unit apart, its price is therefore $`\log2`$. But its rows agree modulo $`p`$, and a price system over the rational numbers cannot see that.

The paper also uses price systems *at* $`p`$ (Cited). They measure a number by its $`p`$-adic size $`|a|_p=p^{-v_p(a)}`$, where $`v_p(a)`$ is the number of times $`p`$ divides $`a`$. A single number $`a\ne0`$ has the value $`\log|a|_p`$. Operations that can be undone with whole numbers do not change the value, and direct sums add, as in the first course. So

```math
P(U)=P\begin{pmatrix}1&0\\0&p\end{pmatrix}=\log\big(|1|_p+|p|_p\big)=\log\Big(1+\frac1p\Big)<\log2 .
```

The gap between $`\log2`$ and $`P(U)`$ records that the rows of $`U`$ agree modulo $`p`$. No common factor of the entries shows this, since none of the entries is divisible by $`p`$.

## The product formula

For a whole number $`n\ne0`$, unique factorization gives

```math
\sum_pv_p(n)\log p=\log|n| .
```

In the language of prices, a single number $`n`$ has price 0 over the rational numbers and the price $`\log|n|_p=-v_p(n)\log p`$ at $`p`$. So the gaps between the two prices, added over all primes, give exactly $`\log|n|`$. The paper extends this to tensors.

> **Theorem 6.3 (Cited. The paper's "Adelic comparison over all number fields", for tensors with whole-number entries).** There is one price system $`H`$ such that, for every tensor $`U\ne0`$ with whole-number entries,
>
> ```math
> 0\;\le\;\sum_p\big(H(U)-B_p(U)\big)\;\le\;\log\lVert U\rVert ,
> ```
>
> where $`B_p(U)`$ is the largest value of the allowed price systems at $`p`$, and $`\lVert U\rVert`$ is the square root of the sum of the squares of the entries. Every term of the sum is at least 0.

This is the lesson 3 principle, "divisible by a lot, therefore large", for tensors. To claim a gap at $`p`$, the proof must bound every allowed price system at $`p`$, and the congruences $`z^p\equiv z`$ modulo $`p`$ supply those bounds.

## Exercises

**1.** Carry out Lemma 6.2, and check that the operations can be undone with whole numbers.

<details><summary>Solution</summary>

Subtracting the first row from the second gives $`\begin{pmatrix}1&1\\0&p\end{pmatrix}`$. Subtracting the first column from the second gives $`\begin{pmatrix}1&0\\0&p\end{pmatrix}`$. To undo them, add instead of subtracting.

</details>

**2.** Check the product formula for $`n=360`$.

<details><summary>Solution</summary>

$`360=2^3\cdot3^2\cdot5`$, so $`|360|_2=1/8`$, $`|360|_3=1/9`$ and $`|360|_5=1/5`$, and all other $`|360|_p`$ are 1. Then $`3\log2+2\log3+\log5=\log360`$.

</details>

**3.** Prove Proposition 6.1 again with prices.

<details><summary>Solution</summary>

The shared index with $`R`$ values at the three corners of the unit triangle costs half the perimeter times $`\log R`$, that is, $`\frac32\log R`$. The matrix multiplication tensor consists of three wires of length 1 and size $`s`$, and costs $`3\log s`$. Local maps never raise the price, so $`3\log s\le\frac32\log R`$, which gives $`R\ge s^2`$.

</details>

**4.** What value does a price system at $`p`$ give to $`\begin{pmatrix}1&1\\1&1+p^k\end{pmatrix}`$?

<details><summary>Solution</summary>

The same operations give $`\begin{pmatrix}1&0\\0&p^k\end{pmatrix}`$, so the value is $`\log(1+p^{-k})`$. The more often $`p`$ divides the difference of the rows, the larger the gap to $`\log2`$.

</details>

**5.** Why is appending $`w+z`$ free when $`w`$ and $`z`$ sit at one point?

<details><summary>Solution</summary>

The linear map that sends the basis vector for $`(w,z)`$ to the basis vector for $`(w,z,w+z)`$ acts at that one point. It sends different basis vectors to different basis vectors, so it can be undone, and the price does not change. At two separate points, every local map sees only $`w`$ or only $`z`$.

</details>

---

**Stopping here, or stuck?** [Tell us how it went.](../../../../issues/new?template=reader-report.yml) Your answer is how we find out whether AI can teach this.

[Next: The map of the proof →](07-map.md)
