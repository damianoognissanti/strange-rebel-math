# Lesson 4. Two ways to cheat

[← Drop a line at random](03-random-lines.md) · [Course page](README.md) · [Next: When many networks work together →](05-sums.md)

*You need: lessons 1 to 3 and determinants. Everything in this lesson is proved here, except Hadamard's inequality for determinants, which we quote.*

So far the shared index had to be exactly right. Now we allow mistakes. Instead of the tensor $`Y`$ that we want, we build another tensor $`Z`$, and we accept two kinds of error:

```math
Y = Z + G + L .
```

- $`L`$ is **small**. Its length is at most a fraction $`\varepsilon`$ of the length of $`Y`$. (The length of a matrix or a tensor is the square root of the sum of the squares of its entries. We write $`\|L\|`$.)
- $`G`$ is **divisible**. Every entry is a multiple of $`2^q`$, where $`q`$ is large. The entries of $`G`$ may be enormous.

It is natural to allow a small error. Why would anyone allow the other kind? Because in number theory we often know a number only up to multiples of some power of two. In lesson 6 you will see both errors turn up together, without anyone having asked for them.

Can cheating like this lower the price?

## Cheating works

We begin with two sites, where the price is the logarithm of the rank. Here is the $`2\times2`$ identity matrix, which has rank 2:

![The identity matrix written as a rank-one matrix plus a matrix divisible by 8 plus a small matrix](figures/two-errors.svg)

The matrix after the equals sign is a fake. Its determinant is $`65\cdot1-8\cdot8.125=0`$, so it has rank 1. Still, it differs from the identity only by multiples of 8 and an error of $`\tfrac18`$. For any $`k`$ we can do the same with

```math
Z=\begin{pmatrix}4^k+1&2^k\\[2pt]2^k+2^{-k}&1\end{pmatrix},\qquad
G=-\begin{pmatrix}4^k&2^k\\[2pt]2^k&0\end{pmatrix},\qquad
L=\begin{pmatrix}0&0\\[2pt]-2^{-k}&0\end{pmatrix}.
```

When $`k`$ grows, $`G`$ becomes divisible by any power of two you like and $`L`$ becomes as small as you like. The rank of $`Z`$ is still 1. By lesson 1, a matrix of rank 1 costs nothing at all, since $`\log_21=0`$. We seem to have got a shared bit for free!

So where is the catch? Look at the number $`8.125`$. The fake needs decimals, or rather **binary places**, and the better the fake is, the more of them it needs. The rank that seems to be missing is hidden there. (This example was made for the course. It is not taken from the paper.)

## The theorem that stops both

So we have to count the binary places too. Let $`b`$ be the number of binary places in $`Z`$. That means that every entry of $`Z`$ is a whole multiple of $`2^{-b}`$.

> **Theorem 4.1 (Proved here. Theorem 2.1 in the paper).** Suppose that $`I_r=Z+G+L`$, where every entry of $`Z`$ is a multiple of $`2^{-b}`$, every entry of $`G`$ is a multiple of $`2^q`$, and $`\|L\|\le\varepsilon\sqrt r`$ with $`\varepsilon<1`$. Then
>
> ```math
> \operatorname{rank}Z\;\ge\;(1-\varepsilon^2)\,r\cdot\frac{q-\lambda}{q+b},
> \qquad\text{where }\lambda=\log_2\!\Bigl(1+\frac{\varepsilon}{\sqrt{1-\varepsilon^2}}\Bigr).
> ```

(The length of $`I_r`$ is $`\sqrt r`$, so $`\varepsilon`$ is the relative error. Here $`b\ge0`$ and $`q\ge1`$ are whole numbers.)

**Read the formula.** If $`Z`$ has few binary places compared with $`q`$, the fraction is close to 1, and the rank can hardly drop at all. If it has as many binary places as $`q`$, the rank may be halved, which saves exactly one bit. Our fake has $`r=2`$ and $`b=q=k`$. As $`k`$ grows, the theorem says that the rank is at least a number that approaches 1, and the rank is 1. So the formula can't be improved in general.

### The proof

The idea fits in one sentence: *a nonzero whole number that is divisible by a large number must itself be large.* We apply it to a determinant.

**Step 1. Without the small error, the rank is nearly right.** Put $`B=Z+G=I_r-L`$ and let $`s`$ be the rank of $`B`$. If $`Bv=0`$, then $`Lv=v`$. The vectors with $`Bv=0`$ form a space of dimension $`r-s`$. Choose an orthonormal basis of it and extend it to an orthonormal basis $`v_1,\dots,v_r`$ of the whole space. Then $`\|L\|^2`$ is the sum of all the $`\|Lv_i\|^2`$. The first $`r-s`$ of these are equal to 1, so $`\|L\|^2\ge r-s`$. But $`\|L\|^2\le\varepsilon^2r`$. Hence

```math
s\ge(1-\varepsilon^2)\,r .
```

**Step 2. A certain determinant is not too small.** Let $`R=\operatorname{rank}Z`$. If $`R\ge s`$ we are done, because the fraction in the theorem is at most 1. So let $`R<s`$. Since $`B`$ has rank $`s`$, it has an $`s\times s`$ submatrix with determinant $`D\ne0`$.

Every row of the submatrix is a row from $`Z`$ plus a row from $`G`$. A determinant is linear in each row, so we can expand $`D`$ into $`2^s`$ determinants, where each row comes either from $`Z`$ or from $`G`$. If more than $`R`$ rows come from $`Z`$, those rows are linearly dependent and the term is 0. If $`j\le R`$ rows come from $`Z`$, we can factor $`2^{-b}`$ out of each of them and $`2^q`$ out of each of the other $`s-j`$ rows. What is left is a whole number. So the term is a whole multiple of

```math
2^{\,q(s-j)-bj},
```

and the exponent is smallest when $`j=R`$. Therefore $`D`$ is a whole multiple of $`2^{q(s-R)-bR}`$. Since it isn't zero,

```math
|D|\ge2^{\,q(s-R)-bR}.
```

**Step 3. The same determinant is not too large.** Hadamard's inequality says that $`|D|`$ is at most the product of the lengths of the rows. By the inequality between the geometric and the arithmetic mean, that product is at most $`(\ell/\sqrt s)^s`$, where $`\ell`$ is the length of the whole submatrix. The submatrix comes from $`I_r-L`$. Its part of $`I_r`$ contains at most $`s`$ ones, so

```math
\ell\le\sqrt s+\varepsilon\sqrt r,\qquad\text{and}\qquad
|D|\le\Bigl(1+\varepsilon\sqrt{r/s}\Bigr)^s\le2^{\lambda s}.
```

The last step uses $`r/s\le1/(1-\varepsilon^2)`$ from step 1.

**Step 4. Compare.** Steps 2 and 3 give $`q(s-R)-bR\le\lambda s`$, which is the same as

```math
R\ge s\cdot\frac{q-\lambda}{q+b}.
```

If $`q\ge\lambda`$, use $`s\ge(1-\varepsilon^2)r`$. If $`q<\lambda`$, the theorem promises only that the rank is at least a negative number, and that is always true. ∎

## Back to the wires

Take any product $`Y`$ of shared indices and a line whose exact cut rank is $`r`$. Remove the rows and columns that contain only zeros. What is left can be divided into copies of $`I_r`$, one for each choice of the values that don't cross the line. If $`\|L\|\le\varepsilon\|Y\|`$, at least one of the copies has a relative error of at most $`\varepsilon`$. Theorem 4.1 applies to that copy. So for every line,

```math
\text{cut rank of }Z\;\ge\;c\cdot r,\qquad c=(1-\varepsilon^2)\,\frac{q-\lambda}{q+b}.
```

Now drop a line at random, just as in lesson 3.

> **Corollary 4.2 (Proved here).** Let $`Y=Z+G+L`$ be as above, and suppose that $`c>0`$ and that $`Z`$ is made locally from one network of wires. If $`S`$ is the set of all sites, the network costs at least
>
> ```math
> w(Y)-\Delta(S)\,\log_2(1/c).
> ```

(The paper describes the same way of averaging cuts in its Section 2.)

*Proof.* On every line that separates the sites, the logarithm of the cut rank drops by at most $`\log_2(1/c)`$ compared with the exact case. The size of the set of such lines is $`\Delta(S)`$. Integrate as in Theorem 3.2. ∎

Notice what is *not* in the loss: the amount we share. Take $`n`$ independent copies of $`Y`$. The price grows to $`n\cdot w(Y)`$, but with the same accuracy the loss is still $`\Delta(S)\log_2(1/c)`$. Counted per copy, it disappears. **For a single network, cheating doesn't pay in the long run.**

## Exercises

**1.** Write out the fake for $`k=1`$. Check that the sum is the identity and that $`Z`$ has rank 1.

<details><summary>Solution</summary>

```math
\begin{pmatrix}5&2\\2.5&1\end{pmatrix}+\begin{pmatrix}-4&-2\\-2&0\end{pmatrix}+\begin{pmatrix}0&0\\-0.5&0\end{pmatrix}=\begin{pmatrix}1&0\\0&1\end{pmatrix}.
```

The determinant of the first matrix is $`5\cdot1-2\cdot2.5=0`$.

</details>

**2.** Allow only divisible errors: $`L=0`$, $`b=0`$ and $`q=1`$. So $`Z`$ has whole entries, and $`Z`$ and $`I_r`$ differ by even numbers. What does the theorem say? Give a direct proof.

<details><summary>Solution</summary>

With $`\varepsilon=0`$ we have $`\lambda=0`$, and the theorem says that $`\operatorname{rank}Z\ge r`$. Directly: the determinant of $`Z`$ has the same parity as the determinant of $`I_r`$, which is 1. So $`\det Z`$ is odd, and in particular not zero.

</details>

**3.** Allow only small errors: $`G=0`$. Then $`q`$ can be chosen as large as we like. What does the theorem say in the limit? Find a $`Z`$ that shows that it can't be improved.

<details><summary>Solution</summary>

When $`q\to\infty`$, the fraction tends to 1, and we get $`\operatorname{rank}Z\ge(1-\varepsilon^2)r`$.

Let $`Z`$ be the identity matrix with $`r-s`$ of the ones replaced by 0. Then $`\|L\|^2=r-s`$, so $`\varepsilon^2=(r-s)/r`$ and $`(1-\varepsilon^2)r=s`$. That is exactly the rank of $`Z`$.

</details>

**4.** Let $`r=1000`$, $`q=10`$ and $`\varepsilon=0.1`$. How small can the rank be if $`b=0`$? If $`b=10`$?

<details><summary>Solution</summary>

$`\lambda=\log_2(1+0.1/\sqrt{0.99})\approx0.138`$. With $`b=0`$: $`990\cdot9.862/10\approx976.3`$, so the rank is at least 977. With $`b=10`$: $`990\cdot9.862/20\approx488.2`$, so the rank is at least 489.

</details>

**5.** Use the fake to build an approximation of the $`2m\times2m`$ identity that has rank $`m`$.

<details><summary>Solution</summary>

Put $`m`$ copies of the $`2\times2`$ fake along the diagonal. Each copy has rank 1, so the total rank is $`m`$. The divisible error is still divisible by $`2^k`$. The small error has length $`\sqrt m\,2^{-k}`$, and the identity has length $`\sqrt{2m}`$, so the relative error is still $`2^{-k}/\sqrt2`$.

</details>

**6.** Is there anything special about the number 2?

<details><summary>Solution</summary>

No. Replace 2 with any prime $`p`$, let $`Z`$ have entries that are multiples of $`p^{-b}`$, and let $`G`$ be divisible by $`p^q`$. The proof works word for word with logarithms to base $`p`$. All it uses is that a nonzero whole multiple of $`p^e`$ is at least $`p^e`$ in size.

</details>

---

**Stopping here, or stuck?** [Tell us how it went.](../../../../issues/new?template=reader-report.yml) Your answer is how we find out whether AI can teach this.

[Next: When many networks work together →](05-sums.md)
