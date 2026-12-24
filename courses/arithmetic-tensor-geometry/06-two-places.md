# Lesson 6. One matrix, two places

[← When many networks work together](05-sums.md) · [Course page](README.md) · [Next: The road to Birch and Swinnerton-Dyer →](07-map.md)

*You need: lessons 1 to 5. We explain the numbers $`a+b\sqrt2`$ from scratch. The matrix version of the result is proved here. The tensor version is cited.*

Why is it called *arithmetic* tensor geometry? So far we have seen tensors and geometry. Now the arithmetic arrives, and it brings the two errors from lesson 4 with it.

## Numbers with two values

Look at all numbers of the form $`x=a+b\sqrt2`$, where $`a`$ and $`b`$ are whole numbers. They can be added and multiplied, and the result has the same form. We write $`\mathbb Z[\sqrt2]`$ for the set of them.

The only thing we use about $`\sqrt2`$ when we calculate is that its square is 2. But $`-\sqrt2`$ has that property too. So every $`x`$ really has *two* values, and one is as good as the other:

```math
x_1=a+b\cdot1.414\ldots\qquad\text{and}\qquad x_2=a-b\cdot1.414\ldots
```

Number theorists say that we look at $`x`$ at two **places**. Any calculation with plus and times gives a correct answer at both places at once.

The two values can be very different. Take $`u=3-2\sqrt2`$. At place 1 it is $`0.17\ldots`$, and at place 2 it is $`5.83\ldots`$

> **The product rule (Proved here).** If $`x\ne0`$ is in $`\mathbb Z[\sqrt2]`$, then $`|x_1|\cdot|x_2|\ge1`$.

*Proof.* $`x_1x_2=(a+b\sqrt2)(a-b\sqrt2)=a^2-2b^2`$ is a whole number, called the *norm* of $`x`$. It is not zero, because $`\sqrt2`$ is irrational. ∎

So **a number that is tiny at one place has to be large at the other.** This is the same principle as in lesson 4, a nonzero whole number can't be small, but now it ties together two worlds that seem to know nothing about each other.

## A matrix at two places

Do the same with matrices. Let

```math
T=\begin{pmatrix}1&u\\0&1\end{pmatrix},\qquad u=3-2\sqrt2 .
```

![At place 1 the matrix hardly moves the unit square. At place 2 it stretches the square into a sliver that is close to a line](figures/two-places.svg)

At place 1, $`T`$ is almost the identity. At place 2 it crushes the square into something that is almost a line, so there it is close to a matrix of rank 1. If we replace $`u`$ by a higher power of $`\sqrt2-1`$, both effects become stronger.

The *exact* rank is the same at both places. A determinant in $`\mathbb Z[\sqrt2]`$ is zero at one place exactly when it is zero at the other. The interesting question is about approximations. **If a matrix looks expensive at one place, how close can it come to being cheap at the other?**

> **Theorem 6.1 (Proved here. Written for this course, not taken from the paper).** Let $`T`$ be an $`r\times r`$ matrix with entries in $`\mathbb Z[\sqrt2]`$, and let $`T_1`$ and $`T_2`$ be its values at the two places. Suppose that
>
> - at place 1, $`T_1`$ is close to the identity: $`\|T_1-I_r\|\le\varepsilon\sqrt r`$ with $`\varepsilon<1`$,
> - at place 2, $`T_2=A+E`$, where $`A`$ has rank $`R`$, every row of $`A`$ has length at most $`2^m`$, and every row of $`E`$ has length at most $`2^{-Q}`$, with $`m,Q\ge0`$ and $`m+Q>0`$.
>
> Then, with the same $`\lambda`$ as in Theorem 4.1,
>
> ```math
> R\;\ge\;(1-\varepsilon^2)\,r\cdot\frac{Q-1-\lambda}{Q+m}.
> ```

Compare this with Theorem 4.1. The accuracy $`Q`$ at the other place plays the part that divisibility $`q`$ played there, and the size $`m`$ plays the part of the binary places $`b`$. When $`Q`$ is much larger than $`m`$, the rank $`R`$ must be close to $`r`$. *A matrix that is expensive at one place can't be too close to a cheap one at the other.*

*Proof.* We follow lesson 4. Let $`s`$ be the rank of $`T_1`$. Just as in step 1 there, $`s\ge(1-\varepsilon^2)r`$. If $`R\ge s`$ we are done. Otherwise, choose an $`s\times s`$ submatrix of $`T`$ whose determinant $`D`$ is not zero at place 1. Since $`D`$ is a nonzero number in $`\mathbb Z[\sqrt2]`$, the product rule gives

```math
|D_1|\cdot|D_2|\ge1 .
```

*Place 1.* Step 3 in lesson 4 gives $`|D_1|\le2^{\lambda s}`$.

*Place 2.* Every row of the submatrix is a row from $`A`$ plus a row from $`E`$. Expand the determinant into $`2^s`$ terms. A term with more than $`R`$ rows from $`A`$ is 0, because those rows are dependent. A term with $`j\le R`$ rows from $`A`$ is, by Hadamard's inequality, at most $`2^{mj}\cdot2^{-Q(s-j)}`$, and that is largest when $`j=R`$. So

```math
|D_2|\le2^s\cdot2^{\,mR-Q(s-R)} .
```

*Together.* If we take logarithms of $`1\le|D_1|\cdot|D_2|`$, we get $`Q(s-R)-mR\le(1+\lambda)s`$, that is

```math
R\ge s\cdot\frac{Q-1-\lambda}{Q+m}.
```

If the fraction is positive, use $`s\ge(1-\varepsilon^2)r`$. Otherwise there is nothing to prove. ∎

**The example shows that this is sharp.** Let $`u=(\sqrt2-1)^n`$ and $`v=(\sqrt2+1)^n`$. At place 2 the entry $`u`$ becomes $`\pm v`$, and $`T_2`$ differs from the rank-one matrix

```math
A=\begin{pmatrix}1&\pm v\\\pm1/v&1\end{pmatrix}
```

only by $`1/v`$. Here both $`Q`$ and $`m`$ are close to $`\log_2v`$. The theorem says that $`R`$ is at least a number that tends to $`2\cdot\tfrac12=1`$, and the rank of $`A`$ is 1. (For $`n=2,4,8,16`$ the bound is $`0.53`$, $`0.80`$, $`0.90`$ and $`0.95`$.)

## From matrices to tensors

The proof used a determinant. For a matrix that is natural, since determinants detect rank. But for a tensor with three or more sites we know of no determinant that detects the *price*. (That is a **Picture** of why a new idea is needed, not a theorem.) The paper takes another route, and it is short enough to explain in full.

Instead of multiplying the two values of a number, **add** them. The sum

```math
x_1+x_2=(a+b\sqrt2)+(a-b\sqrt2)=2a
```

is always a whole number. It is called the **trace** of $`x`$.

Let $`T`$ now be a *tensor* with entries in $`\mathbb Z[\sqrt2]`$, and suppose that $`T_1`$ is very close to an expensive tensor $`Y`$, for example an index shared by three sites. Pick a multiplier $`\xi=2^q\eta`$ with $`\eta`$ in $`\mathbb Z[\sqrt2]`$, chosen so that $`\xi_1`$ is very close to 1. (There is such a multiplier, because the numbers $`a+b\sqrt2`$ lie arbitrarily close to every point on the number line.) Multiply every entry of $`T`$ by $`\xi`$ and take traces:

```math
G=\xi_1T_1+\xi_2T_2 .
```

Every entry of $`G`$ is $`2^q`$ times a whole number. Now solve for the first term, and remember that $`\xi_1T_1\approx Y`$:

```math
Y\;\approx\;\underbrace{-\,\xi_2T_2}_{\text{cheap, if }T_2\text{ is cheap}}\;+\underbrace{G}_{\text{divisible by }2^q}+\;\text{a small error}.
```

There they are. The divisible error comes from the trace, and the small error from the approximations. **Both errors from lesson 4 appear at the same time, because of arithmetic.** If $`T`$ were cheap at place 2, then $`Y`$ would be a cheap tensor plus the two kinds of error, and Theorem 5.3 says that this is impossible for an expensive $`Y`$.

This is the core of arithmetic tensor geometry: *a tensor can't be expensive at one place and cheap at too many others.*

Two things need care. First, the number $`\xi_2`$ is gigantic. The product rule for $`\eta`$ gives $`|\xi_1|\cdot|\xi_2|\ge4^q`$, and since $`\xi_1\approx1`$, the size of $`\xi_2`$ is at least about $`4^q`$. A factor doesn't change the price of a tensor, but it magnifies every error that we made when we approximated $`T_2`$. So the approximation at place 2 must be extremely accurate for the contradiction to work. Second, Theorem 5.3 counts binary places, so the cheap part has to be rewritten with few of them. The paper shows how to do that without losing the lower price. It then balances everything for any number field, with as many places as you like:

> **Archimedean transfer theorem (Cited, in rough form. *Arithmetic tensor geometry*, Part IV).** Let $`T`$ be a tensor over a number field with entries of size about $`H`$ bits, extremely close at one place to a product $`Y`$ of shared indices. Let $`\rho`$ be the proportion of the places where $`T`$ lies within $`2^{-Q}`$ of tensors that are cheaper than $`Y`$ by $`g`$. Then, under the technical conditions in the paper, $`\rho Q`$ can't be as large as $`H/g^4`$.

You will recognize the shape from Theorem 6.1. Accuracy at the other places is weighed against size.

## Exercises

**1.** Compute $`(\sqrt2-1)^2`$ and $`(\sqrt2-1)^3`$ in the form $`a+b\sqrt2`$. What is $`a^2-2b^2`$ in each case?

<details><summary>Solution</summary>

$`(\sqrt2-1)^2=3-2\sqrt2`$, and $`9-8=1`$.

$`(\sqrt2-1)^3=(3-2\sqrt2)(\sqrt2-1)=-7+5\sqrt2`$, and $`49-50=-1`$.

</details>

**2.** Is there a nonzero $`x`$ in $`\mathbb Z[\sqrt2]`$ with $`|x_1|<\tfrac1{10}`$ and $`|x_2|<10`$?

<details><summary>Solution</summary>

No. The product would be less than 1, which contradicts the product rule.

</details>

**3.** What does Theorem 6.1 say when $`r=1`$ and $`R=0`$?

<details><summary>Solution</summary>

$`T`$ is then a single number $`x`$. At place 1 it is close to 1. At place 2 it is close to 0, namely at most $`2^{-Q}`$ in size. The theorem gives $`0\ge(1-\varepsilon^2)(Q-1-\lambda)/(Q+m)`$, so $`Q\le1+\lambda`$. The number $`x`$ can't be close to 0 at place 2. This is the product rule again, with a slightly worse constant.

</details>

**4.** Let $`q=1`$. Find an $`\eta=a+b\sqrt2`$ such that $`\xi=2\eta`$ is within $`0.05`$ of 1 at place 1. What is $`\xi`$ at place 2?

<details><summary>Solution</summary>

We need $`a+b\sqrt2\approx0.5`$. Try different values of $`b`$. For $`b=6`$, $`6\sqrt2=8.485\ldots`$, so $`\eta=-8+6\sqrt2=0.485\ldots`$ and $`\xi_1=0.970\ldots`$

At place 2, $`\xi_2=2(-8-8.485\ldots)=-32.97\ldots`$. The multiplier is harmless at one place and large at the other. It can't be avoided. By the product rule $`|\eta_1|\cdot|\eta_2|\ge1`$, so $`|\xi_1|\cdot|\xi_2|\ge4`$, and $`\xi_2`$ must be at least about 4 in size.

</details>

**5.** Take the $`\xi`$ from Exercise 4 and $`x=3+\sqrt2`$. Compute the trace of $`\xi x`$ and check that it is divisible by 2.

<details><summary>Solution</summary>

$`\xi=-16+12\sqrt2`$. Then

```math
\xi x=(-16+12\sqrt2)(3+\sqrt2)=-48-16\sqrt2+36\sqrt2+24=-24+20\sqrt2 .
```

The trace is $`2\cdot(-24)=-48`$, which is divisible by 2.

</details>

**6.** Let $`T`$ be a $`2\times2`$ matrix over $`\mathbb Z[\sqrt2]`$ with $`T_1=I_2`$ exactly. What is $`T_2`$?

<details><summary>Solution</summary>

If $`a+b\sqrt2=1`$ with whole numbers $`a`$ and $`b`$, then $`b=0`$ and $`a=1`$, because $`\sqrt2`$ is irrational. In the same way, 0 can only be written with $`a=b=0`$. So $`T`$ is the identity, and $`T_2=I_2`$. All the freedom lies in the word *almost*.

</details>

---

**Stopping here, or stuck?** [Tell us how it went.](../../../../issues/new?template=reader-report.yml) Your answer is how we find out whether AI can teach this.

[Next: The road to Birch and Swinnerton-Dyer →](07-map.md)
