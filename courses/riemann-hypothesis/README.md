# Why can't there be too many primes?

*A crash course in OpenAI's proof of the Riemann hypothesis*

[← All courses](../../README.md)

**The result behind this course.** OpenAI, [*The extended Riemann hypothesis for Dedekind zeta functions*](https://github.com/openai/math/tree/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026), edition of 11 December 2026. The paper proves the Riemann hypothesis for the zeta function of every number field. For the rational numbers, this is the classical Riemann hypothesis. OpenAI says that its manuscripts were produced by an internal model that has not been released.

**Why people care.** The Riemann hypothesis has been open since 1859 and is one of the Millennium Prize Problems. It says how evenly the primes are spread, and many results in number theory have been proved on the assumption that it is true.

**The idea.** For curves over finite fields, the analogue of the hypothesis has been known since the 1940s. One proof of it, by Stepanov and Bombieri, builds a polynomial that vanishes many times at every point to be counted but has small degree. The paper builds the analogue for whole numbers: a tensor that is divisible by high powers of many primes, but is not too large. If the hypothesis failed, there would be too many primes in certain ranges, and the tensor would have to be more divisible than its size allows. Arithmetic tensor geometry, the subject of [the first course](../arithmetic-tensor-geometry/README.md), measures the size of the tensor.

![A staircase showing the weighted count of primes up to 30, and a smooth curve built from the zeros of the zeta function, which follows the steps](figures/waves.svg)

## Status

| | |
|---|---|
| The result | Preprint. Not peer reviewed. OpenAI calls its manuscripts [raw research data](https://github.com/openai/math#readme) rather than polished papers. |
| Computer check | The Lean proof has been checked again by [Andrew Sutherland](https://math.mit.edu/~drew/erh/) at MIT and by [Michael Rubinstein](https://mrubinst.github.io/openai-erh-lean-check/). It covers the classical, the generalized and the extended Riemann hypothesis ([scope](https://github.com/openai/math/blob/main/lean/docs/384.md)). Sutherland notes that the checks do not settle whether the formal statements say what the paper claims. |
| Numbers and examples | Run `python3 check/check.py` in this folder. It needs no packages. |

## Lessons

| | Lesson | The question | You need | Level | Proved here |
|---|---|---|---|---|---|
| 1 | [The hypothesis](01-the-hypothesis.md) | What does the Riemann hypothesis say about primes? | Series and complex numbers | Bachelor, year 1 | The Euler product. The rest is cited |
| 2 | [Counting points on curves](02-curves.md) | How is the analogue proved for curves? | Polynomials and congruences. Finite fields are explained | Bachelor, year 2 | The method on the simplest curve. The general theorems are cited |
| 3 | [One number for all primes](03-one-number.md) | How can one number say something about every prime? | Determinants and congruences | Bachelor, year 1 | Everything |
| 4 | [Too many primes](04-too-many-primes.md) | What would a zero off the line do? | Lesson 1 and logarithms | Bachelor, year 2 | The bookkeeping. The link to the zeros is cited |
| 5 | [Counting each prime many times](05-multiplicity.md) | Why is one number not enough? | Lessons 3 and 4, and linear algebra | Bachelor, year 2 | Everything |
| 6 | [Where the tensors come in](06-tensors.md) | Why does the proof need tensors in a plane? | The first course, lessons 1 to 5 | Bachelor, year 3 to master | The examples. The comparison theorem is cited |
| 7 | [The map of the proof](07-map.md) | How do the pieces fit together? | Lessons 1 to 6 | Orientation | One example. The two main theorems are cited |

Labels: **Proved here** means the full argument is on the page. **Cited** means that it is proved in the source. **Picture** means a way to think, not an argument. The levels are estimates, since courses differ between universities.

Short of time? Lessons 1 to 3 form a complete story: what the hypothesis says, how its analogue is proved for curves, and a full proof of a classical bound on primes by the method of the paper.

**Stopping here, or stuck?** [Tell us how it went.](../../../../issues/new?template=reader-report.yml) Your answer is how we find out whether AI can teach this.

## What this course leaves out

You will not learn the whole proof of the Riemann hypothesis. You will learn the method it adapts, prove a classical bound on primes with that method, and see why the paper needs tensors to go further. The course is based on the introduction and the outline of the proof in the paper, not on the full proofs of the cited theorems.

## Credit

- **Bernhard Riemann** stated the hypothesis in 1859. **Hans von Mangoldt** proved the explicit formula that links the zeros to the primes in 1895.
- **Helmut Hasse** and **André Weil** proved the analogue for curves over finite fields in the 1930s and 1940s. **Sergei Stepanov** found the polynomial method in 1969, and **Enrico Bombieri** turned it into a short proof for all curves in 1973. The paper models its argument on Bombieri's.
- **Pafnuty Chebyshev** and **Franz Mertens** proved the bounds on primes in lesson 3 in the 19th century. The short proof of Chebyshev's bound used there comes from **Paul Erdős**.
- **Bernard Dwork**'s work on zeta functions over finite fields (1962) is the model for how the paper counts each prime many times.
- **Volker Strassen** and the others named in [the first course](../arithmetic-tensor-geometry/README.md#credit) are behind the tensor methods.

Have we missed someone? [Please tell us.](../../CONTRIBUTING.md)

## Further reading

- [*What does it cost to share a bit?*](../arithmetic-tensor-geometry/README.md), the first course on this site, explains the prices of tensors that lessons 6 and 7 use.
- The paper itself. After this course, the part of its introduction called *Sketch of the ideas* and the section *Outline of the proof of RH* should be within reach.
- Baiying Liu, [*An alternative proof of the extended Riemann hypothesis for Dedekind zeta functions*](https://arxiv.org/abs/2612.21460), 14 December 2026, and [*Two alternative proofs of Artin holomorphy and the extended Riemann hypothesis*](https://arxiv.org/abs/2612.28560), 16 December 2026.
- [*Arithmetic Tensor Geometry Done Right*](https://perelmanai.github.io/atg/), a free book whose chapter 16 sketches how the theory reaches the Riemann hypothesis.
- Tokuhiro Eto, [*Reading OpenAI's Proof of the Extended Riemann Hypothesis*](https://hexagonmath.org/2612.01637v1). For readers with a background in number theory. Labelled by its author as primarily AI-generated text.
- Enrico Bombieri, *Counting points on curves over finite fields (d'après S. A. Stepanov)*, Séminaire Bourbaki, exposé 430 (1973), for the method of lesson 2.
- Harold Davenport, *Multiplicative Number Theory*, for the explicit formula and the prime number theorem.
- A different proof of the Riemann hypothesis was announced by Levent Alpöge, working with Claude, on 20 November 2026. William Banks has written [an exposition of it](https://arxiv.org/abs/2612.09198).
