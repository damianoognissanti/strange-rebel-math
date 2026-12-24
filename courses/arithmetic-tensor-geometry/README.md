# What does it cost to share a bit?

*A crash course in arithmetic tensor geometry*

[← All courses](../../README.md)

**The result behind this course.** OpenAI, [*Arithmetic tensor geometry*](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026), edition of 11 December 2026. It builds on [*Euclidean geometry in the asymptotic spectrum of tensors*](https://github.com/openai/math/tree/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026), 24 November 2026. OpenAI says that its manuscripts were produced by an internal model that has not been released.

**Why people care.** The theory is used, directly or through other papers, in OpenAI's proofs of the rank part of the Birch and Swinnerton-Dyer conjecture, the extended Riemann hypothesis, the *abc* conjecture and Schanuel's conjecture.

**The idea.** Place the indices of a tensor at points in the plane. When several points use the same index, they pay for sharing it: half the perimeter of the region they span, for every bit. Nothing you do separately at each point can bring that price down. It stays the same even if you may be slightly wrong *and* wrong by multiples of a large power of two. Number theory produces exactly those two kinds of error, and that is how a theorem about wires becomes a theorem about numbers.

![Sharing one bit between three sites: two wires cost 2, a trick with three wires approaches 3/2, and half the perimeter is 3/2](figures/three-ways.svg)

## Status

| | |
|---|---|
| The result | Preprint. Not peer reviewed. OpenAI calls its manuscripts [raw research data](https://github.com/openai/math#readme) rather than polished papers. |
| Computer check | Lean proofs of several theorems that use the theory have been [checked again at MIT](https://math.mit.edu/~drew/openai-bsd/). OpenAI [notes](https://github.com/openai/math/blob/main/lean/docs/382.md) that its list of checkable statements does not include the general tensor bounds themselves. |
| Numbers and examples | Run `python3 check/check.py` in this folder. It needs no packages. |

## Lessons

| | Lesson | The question | You need | Level | Proved here |
|---|---|---|---|---|---|
| 1 | [Wires](01-wires.md) | What does it cost for two places to share an index? | Matrices and rank | Bachelor, year 1 | Everything |
| 2 | [Three places, one index](02-sharing.md) | What if three places need it? | Logarithms | Bachelor, year 1 | Everything except one classical theorem |
| 3 | [Drop a line at random](03-random-lines.md) | Can anyone do it cheaper? | Integrals in one variable | Bachelor, year 1 | Everything, given standard linear algebra |
| 4 | [Two ways to cheat](04-two-errors.md) | What if the answer may be slightly wrong? | Determinants | Bachelor, year 2 | Everything except Hadamard's inequality |
| 5 | [When many networks work together](05-sums.md) | What if we add up many cheap attempts? | Being comfortable with definitions by rules | Bachelor, year 3 | The consequences. The main theorem is cited |
| 6 | [One matrix, two places](06-two-places.md) | Where does number theory come in? | Nothing new. Numbers $`a+b\sqrt2`$ are explained | Bachelor, year 3 to master | A version for matrices. The version for tensors is cited |
| 7 | [The road to Birch and Swinnerton-Dyer](07-map.md) | How far is it from here to the famous results? | Nothing new to read it. The papers are at research level | Orientation | Nothing. It is a map |

Labels: **Proved here** means the full argument is on the page. **Cited** means that it is proved in the source. **Picture** means a way to think, not an argument. The levels are estimates, since courses differ between universities.

Short of time? Lessons 1 to 3 form a complete story with a complete proof.

**Stopping here, or stuck?** [Tell us how it went.](../../../../issues/new?template=reader-report.yml) Your answer is how we find out whether AI can teach this.

## What this course leaves out

You will not learn how the Birch and Swinnerton-Dyer conjecture is proved. You will learn what one of its tools says, prove the parts of it that are within reach, and see exactly where the new and difficult theorem begins.

The course is based on the introductions and selected sections of the papers, not on the full proofs of the cited theorems.

## Credit

Much of what this course proves was known before any AI was involved.

- **Volker Strassen** had the idea of measuring tensors by numbers that respect addition and multiplication, in the 1980s. He also showed how much three wires in a triangle can share.
- **Felix Behrend** (1946), **Imre Ruzsa and Endre Szemerédi** (1970s) and **Don Coppersmith and Shmuel Winograd** (1990) are behind the trick in lesson 2.
- **Augustin-Louis Cauchy and Morgan Crofton** are behind the averaging over lines in lesson 3, in the 1800s.
- **David Bryant and Paul Tupper** (2014) had already studied "half the perimeter" as an example of what they call a *diversity*. **Huanyi Zhou** has a formula for shared indices based on averaged cuts in a [preprint from 2026](https://arxiv.org/abs/2611.38525).

Have we missed someone? [Please tell us.](../../CONTRIBUTING.md)

## Further reading

- [*Arithmetic Tensor Geometry Done Right*](https://perelmanai.github.io/atg/), a free 126-page introduction with solutions. It covers more ground than this course and goes on to *abc*, the Riemann hypothesis and Schanuel's conjecture.
- Tokuhiro Eto, [*Reading OpenAI's Proof of the Extended Riemann Hypothesis*](https://hexagonmath.org/2612.01637v1). For readers with a background in number theory. Labelled by its author as primarily AI-generated text.
- David Bryant and Paul Tupper, [*Diversities and the geometry of hypergraphs*](https://doi.org/10.46298/dmtcs.2080), 2014.
- Volker Strassen, *The asymptotic spectrum of tensors*, J. Reine Angew. Math. 384 (1988).
