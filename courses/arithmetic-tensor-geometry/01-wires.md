# Lesson 1. Wires

[Course page](README.md) · [Next: Three places, one index →](02-sharing.md)

*You need: matrices and rank. Everything in this lesson is proved here.*

Look at an ordinary sum of products:

```math
x_1y_1 + x_2y_2 + \dots + x_dy_d .
```

Suppose that the numbers $`x_j`$ are stored in one place and the numbers $`y_j`$ in another. To compute the sum, both places have to use *the same* $`j`$. That shared index is what this whole course is about. What does it cost to share it?

![A wire between two sites, and the identity matrix that describes it](figures/wire.svg)

## A wire is an identity matrix

Put the $`x`$'s at a point $`X`$ and the $`y`$'s at a point $`Y`$. We call such points **sites**. The sum uses the product $`x_iy_j`$ only when $`i=j`$. Write a 1 for every pair $`(i,j)`$ that is used and a 0 for every pair that is not. The result is the identity matrix $`I_d`$.

> **Definition.** A **wire of size $`d`$** between $`X`$ and $`Y`$ is the identity matrix $`I_d`$, with its row index at $`X`$ and its column index at $`Y`$.

It takes $`\log_2 d`$ bits to name one of $`d`$ values, so a wire of size $`d`$ carries $`\log_2 d`$ bits. Two wires side by side, of sizes $`d`$ and $`e`$, carry a pair of values. There are $`de`$ pairs, so together they act as one wire of size $`de`$. Sizes multiply and bits add.

## What a site can do on its own

A site may transform its own numbers with any linear map, but it can't see the other site. If $`X`$ uses the matrix $`A`$ and $`Y`$ uses the matrix $`B`$, then a matrix $`M`$ shared between them turns into

```math
A\,M\,B^{T}.
```

We say that the new matrix is **made locally** from $`M`$. This is the only kind of operation we allow for free.

> **Theorem 1.1 (Proved here).** A matrix $`M`$ can be made locally from a wire of size $`r`$ exactly when $`\operatorname{rank} M\le r`$.

*Proof.* Suppose that $`\operatorname{rank} M\le r`$. Let $`A`$ be a matrix with $`r`$ columns that span the column space of $`M`$. (If the rank is smaller than $`r`$, fill up with columns of zeros.) Every column of $`M`$ is a combination of the columns of $`A`$. If we collect the coefficients in $`B^T`$, we get $`M=AB^T=A\,I_r\,B^T`$. That is a wire of size $`r`$, changed locally.

In the other direction, a product of matrices never has larger rank than any of its factors. So $`\operatorname{rank}(A\,I_r\,B^T)\le r`$. ∎

So between two sites, the number of bits you need is the logarithm of the rank. Remember this. The rest of the course asks what takes the place of rank when there are more than two sites.

## Paying for distance

Now let the positions matter. Suppose that there is a wire of size $`d`$ from $`X`$ to a third site $`Z`$, and another from $`Z`$ to $`Y`$. The site $`Z`$ holds one end of each. It can join them by adding up the terms where its two indices agree:

```math
\sum_{z=1}^{d} I_d[x,z]\;I_d[z,y] = I_d[x,y].
```

The result is a wire straight from $`X`$ to $`Y`$. Since a detour can always be turned into a direct wire, the price of the direct wire should never be higher than the price of the detour. That is the triangle inequality, and ordinary distance obeys it.

> **Definition.** The **price of a wire** is its length times its number of bits: $`\text{length}\times\log_2 d`$.

## Where the idea comes from

All of matrix multiplication is contained in the single sum

```math
\sum_{i,j,k} a_{ij}\,b_{jk}\,c_{ki},
```

because the number that multiplies $`c_{ki}`$ is the entry of $`AB`$ in row $`i`$ and column $`k`$. Put the $`a`$'s, $`b`$'s and $`c`$'s at three sites. The index $`i`$ is shared by $`a`$ and $`c`$, the index $`j`$ by $`a`$ and $`b`$, and the index $`k`$ by $`b`$ and $`c`$. Matrix multiplication is three wires in a triangle. Volker Strassen's work on how fast matrices can be multiplied led him to study what can be made locally from what, and this theory grew out of his.

## Exercises

**1.** How many bits does a wire of size 8 carry? What does it cost if the sites are 3 apart?

<details><summary>Solution</summary>

$`\log_2 8=3`$ bits. The price is $`3\times3=9`$.

</details>

**2.** What is the smallest wire from which $`M=\begin{pmatrix}1&2\\2&4\end{pmatrix}`$ can be made?

<details><summary>Solution</summary>

The second row is twice the first, so the rank is 1, and a wire of size 1 is enough. Such a wire carries $`\log_2 1=0`$ bits. The two sites don't have to share anything: $`X`$ stores $`(1,2)`$, $`Y`$ stores $`(1,2)`$, and the entries of $`M`$ are the products.

</details>

**3.** The sites $`X`$ and $`Y`$ share five wires of size 2. Which single wire is that?

<details><summary>Solution</summary>

Sizes multiply: $`2^5=32`$. It is one wire of size 32, and it carries 5 bits.

</details>

**4.** The site $`Z`$ lies on the segment between $`X`$ and $`Y`$. Compare the price of the direct wire with the price of the detour through $`Z`$. What happens if $`Z`$ is not on the segment?

<details><summary>Solution</summary>

On the segment, the two distances add up to the distance from $`X`$ to $`Y`$, so the prices are equal. Off the segment the detour is longer and costs more.

</details>

**5.** The site $`X`$ adds up all its values: it uses the $`1\times d`$ matrix $`A=(1\;1\;\cdots\;1)`$. What is left of the wire?

<details><summary>Solution</summary>

$`A\,I_d=(1\;1\;\cdots\;1)`$, a matrix with a single row. It has rank 1, so nothing is shared any longer. By Theorem 1.1 no later local operation can bring the wire back. Shared bits can be destroyed locally, but not created.

</details>

---

**Stopping here, or stuck?** [Tell us how it went.](../../../../issues/new?template=reader-report.yml) Your answer is how we find out whether AI can teach this.

[Next: Three places, one index →](02-sharing.md)
