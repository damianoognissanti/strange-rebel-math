# Lesson 5. When many networks work together

[← Two ways to cheat](04-two-errors.md) · [Course page](README.md) · [Next: One matrix, two places →](06-two-places.md)

*You need: lessons 1 to 4, and being comfortable with objects that are defined by rules. The main theorem is cited. We prove what follows from it.*

So far, one network has done all the work. A smarter cheat is to build several tensors, each from its own network, and add them up:

```math
Y=Z_1+Z_2+\dots+Z_m .
```

We say that the attempt costs as much as its most expensive network. Can a sum of cheap tensors be an expensive one?

This is where the elementary part of the story ends. The methods of lessons 3 and 4 can't answer the question, and it is worth seeing exactly why.

## Cuts are fooled

Compare two tensors on the unit triangle. The first is our old friend $`D`$, an index with $`d`$ values shared by all three sites. The second is

```math
U=\sum_{j=2}^{d}\bigl(e_1\otimes e_j\otimes e_j+e_j\otimes e_1\otimes e_j+e_j\otimes e_j\otimes e_1\bigr).
```

Here $`e_1,\dots,e_d`$ are the standard basis vectors, and $`e_i\otimes e_j\otimes e_k`$ is the tensor whose only nonzero entry is a 1 at position $`(i,j,k)`$. In each of the three parts of $`U`$, one site does nothing (it always holds $`e_1`$), and the other two share an index with $`d-1`$ values. So $`U`$ is a sum of three single wires, and each of them costs only $`\log_2(d-1)`$. (For $`d\ge3`$ this is known as the small Coppersmith–Winograd tensor. The comparison with $`D`$ is taken from the paper.)

![D is one index shared by three sites. U is a sum of three single wires. Both have rank d across every cut, but their prices differ](figures/cuts-fooled.svg)

Yet across every cut, both tensors have rank $`d`$. An argument that looks only at cut ranks can't tell them apart. To see the difference we need a new way to measure.

## What a fair price has to satisfy

Fix a finite set $`S`$ of sites. Instead of guessing a formula, we write down the rules that any sensible measure should follow. This was Strassen's idea.

We write $`T\oplus T'`$ for two tensors kept in separate blocks at every site. We write $`T\otimes T'`$ for two independent tensors side by side.

> **Definition.** A **price system** on $`S`$ is a function $`F`$ that gives every tensor on $`S`$ a number $`F(T)\ge0`$, such that
>
> 1. $`F`$ never increases when a tensor is changed locally,
> 2. $`F(T\otimes T')=F(T)\,F(T')`$,
> 3. $`F(T\oplus T')=F(T)+F(T')`$,
> 4. $`F(0)=0`$, and $`F=1`$ for a tensor with a single entry 1 and zeros elsewhere.
>
> The **price** of $`T`$ is $`H(T)=a\log_2F(T)`$, where $`a>0`$ is the price of one bit shared by all of $`S`$.

(The papers call $`F`$ a *spectral point* and $`H`$ a *spectral functional* or simply a *price*.)

The cut rank for one single line satisfies all four rules. But a single line doesn't know about distances. Lesson 3 averaged the logarithms of the cut ranks over many lines, and that average breaks rule 3 (Exercise 2). Rule 3 is precisely what we need when we add tensors.

> **The sum rule (Proved here).** In every price system,
>
> ```math
> H(T_1+\dots+T_m)\le\max_i H(T_i)+a\log_2 m .
> ```

*Proof.* Keep the tensors in separate blocks: $`T_1\oplus\dots\oplus T_m`$. If every site adds its $`m`$ blocks together, the result is $`T_1+\dots+T_m`$. That is a local operation. So rules 1 and 3 give

```math
F(T_1+\dots+T_m)\le F(T_1)+\dots+F(T_m)\le m\cdot\max_iF(T_i).
```

Take logarithms and multiply by $`a`$. ∎

Adding a million tensors raises the price by at most $`20a`$. That is the control we need. But is there any price system in which a wire costs its *length*?

> **Theorem 5.1 (Cited. OpenAI, 24 November 2026, Theorem 1.1).** Yes. There are price systems for all finite sets of points in the plane, compatible with each other, in which every wire costs its length times its bits. In every such family, an index with $`d`$ values shared by the sites in $`I`$ costs exactly $`\Delta(I)\log_2 d`$.

Compatible means that the price of a tensor doesn't change when we add sites that hold nothing. In particular, the constant $`a`$ for a set $`S`$ is $`\Delta(S)`$.

Stop and compare this with lesson 3. There we *proved* that half the perimeter is the price for one network. Here half the perimeter comes back in a system that also obeys the sum rule. The existence of such systems is the hard and new part. The proof in the paper is long, and we will not try to retell it.

## What follows from it

> **Theorem 5.2 (Proved here, from Theorem 5.1).** Suppose that $`n`$ independent copies of $`Y`$ are a sum of $`m`$ tensors, each made locally from its own network of wires between the sites in $`S`$. Then at least one of the networks costs at least
>
> ```math
> n\cdot w(Y)-\Delta(S)\log_2 m .
> ```

*Proof.* By rule 2 and Theorem 5.1, $`n`$ copies of $`Y`$ have the price $`n\cdot w(Y)`$. By rules 1 and 2, a tensor made locally from a network has at most the price of the network. The sum rule gives

```math
n\cdot w(Y)\le(\text{cost of the most expensive network})+\Delta(S)\log_2m .
```

Move the last term to the other side. ∎

If the number of networks grows more slowly than exponentially with $`n`$, then $`\log_2m`$ is negligible compared with $`n`$. Working together doesn't help.

**Back to $`D`$ and $`U`$.** With $`d=1024`$, the price of $`D`$ is $`\tfrac32\cdot10=15`$. By the sum rule the price of $`U`$ is at most $`\log_21023+\tfrac32\log_23\approx12.4`$. So no local operations can turn $`U`$ into $`D`$, even though every cut says that it might be possible.

## The main theorem

Now put everything together: many networks *and* both kinds of error.

> **Theorem 5.3 (Cited. OpenAI, *Arithmetic tensor geometry*, Corollary 1.2).** Let $`Y`$ be a product of shared indices on the sites $`S`$ in the plane. For each $`n`$, let $`n`$ copies of $`Y`$ be written as $`Z_n+G_n+L_n`$, where
>
> - $`Z_n`$ has $`b_n`$ binary places and is a sum of $`2^{o(n)}`$ tensors, each made locally from a network of wires between the sites in $`S`$,
> - $`G_n`$ is divisible by $`2^{q_n}`$, and $`b_n/q_n\to0`$,
> - the length of $`L_n`$, relative to that of the $`n`$ copies of $`Y`$, tends to 0.
>
> Then at least one of the networks costs at least $`n\cdot w(Y)-o(n)`$.

Here is what you have proved yourself, and what is new:

| | One network | Many networks |
|---|---|---|
| **Exact** | Theorem 3.2. *Proved here* | Theorem 5.2. *Proved here from the cited Theorem 5.1* |
| **Two kinds of error** | Corollary 4.2. *Proved here* | Theorem 5.3. *Cited. This is the new theorem* |

The lower right corner doesn't follow from the other three. A price system from Theorem 5.1 never lets the price go up under exact local operations, but it makes no promise about errors. The paper has to build new price systems that tolerate both errors, and that takes up more than half of it.

## Exercises

**1.** Write out $`U`$ for $`d=3`$. Show that the rank is 3 when one site is cut off from the other two.

<details><summary>Solution</summary>

$`U`$ has six ones, at the positions $`(1,2,2),(1,3,3),(2,1,2),(3,1,3),(2,2,1),(3,3,1)`$.

Cut off the first site. Row 1 has ones in the columns $`(2,2)`$ and $`(3,3)`$. Row 2 has ones in $`(1,2)`$ and $`(2,1)`$. Row 3 has ones in $`(1,3)`$ and $`(3,1)`$. No column is used twice and no row is empty, so the rows are linearly independent and the rank is 3. The other two sites give the same answer, since $`U`$ is symmetric.

</details>

**2.** Place three sites at 0, 1 and 2 on a line. Let $`A`$ be a wire of size $`d`$ between 0 and 1, and $`B`$ a wire of size $`d`$ between 1 and 2. Use the measure from lesson 3: add up $`\log_2(\text{cut rank})`$ for the gap between 0 and 1 and the gap between 1 and 2. Compute it for $`A`$, for $`B`$ and for $`A\oplus B`$. Why does it break the sum rule? (The example is from the paper.)

<details><summary>Solution</summary>

$`A`$ has cut rank $`d`$ in the first gap and 1 in the second, so its measure is $`\log_2d`$. The same goes for $`B`$.

In the first gap, $`A\oplus B`$ has rank $`d+1`$: $`d`$ from $`A`$ and 1 from $`B`$. It is the same in the second gap. The measure is $`2\log_2(d+1)`$.

A bit shared by all three sites has cut rank 2 in both gaps, so $`a=2`$. The sum rule would give at most $`\log_2d+2\log_22=\log_2d+2`$. But $`2\log_2(d+1)>\log_2d+2`$ as soon as $`d>1`$, because $`(d+1)^2>4d`$. For large $`d`$ the difference is as large as you like.

</details>

**3.** Use the rules to show that the prices of wires satisfy the triangle inequality.

<details><summary>Solution</summary>

Take a wire from $`X`$ to $`Z`$ and one from $`Z`$ to $`Y`$, both of size 2. By rule 2 their prices add. As in lesson 1, $`Z`$ can join them locally into a wire from $`X`$ to $`Y`$. By rule 1 that wire costs at most the sum.

</details>

**4.** Show that $`F(D_S(d))=d`$ in every price system on $`S`$, if the index is shared by *all* the sites in $`S`$.

<details><summary>Solution</summary>

$`D_S(d)`$ consists of $`d`$ separate blocks, each with a single entry 1. By rule 4 each block has $`F=1`$, and by rule 3 the values add up to $`d`$.

</details>

**5.** Let $`S`$ consist of only two sites. Show that $`F`$ must be the rank.

<details><summary>Solution</summary>

Let $`M`$ be a matrix of rank $`r`$. By Theorem 1.1, $`M`$ can be made locally from $`I_r`$. In the other direction, $`I_r`$ can be made locally from $`M`$: pick an invertible $`r\times r`$ submatrix and multiply by its inverse. By rule 1, used twice, $`F(M)=F(I_r)`$. By Exercise 4 this is $`r`$.

So with two sites there is nothing to choose. That is why ordinary linear algebra is enough for matrices, and why something new is needed for three sites.

</details>

---

**Stopping here, or stuck?** [Tell us how it went.](../../../../issues/new?template=reader-report.yml) Your answer is how we find out whether AI can teach this.

[Next: One matrix, two places →](06-two-places.md)
