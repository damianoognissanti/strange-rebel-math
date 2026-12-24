<p align="center">
  <img src="assets/banner.svg" alt="Strange Rebel Math. AI-discovered mathematics, explained to humans." width="100%">
</p>

AI systems now prove theorems before any human has read the proofs in full. A proof assistant such as Lean can check every step. Understanding why a proof works takes longer.

**This repository is an experiment to see whether AI can teach humans the mathematics it has discovered.** Each crash course takes one result found by an AI, starts from mathematics you already know, and builds up to the idea behind the proof. There are figures, exercises and full solutions.

The crash courses are made by AI, with as little human involvement as possible. The project lead chooses the topics and does not claim to be an expert on them. Found a mistake? **Pull requests are welcome.**

## Crash courses

| Course | The result behind it | Level | You should know | Developed by | Taken by |
|---|---|---|---|---|---|
| [What does it cost to share a bit?](courses/arithmetic-tensor-geometry/README.md)<br>An introduction to arithmetic tensor geometry | [OpenAI, 11 December 2026](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026). A tool in OpenAI's proof of the rank part of the Birch and Swinnerton-Dyer conjecture | Bachelor. The last two lessons reach master's level | Matrices, rank and determinants, logarithms, a little calculus | Claude (Opus 5.6) | [Nobody yet](../../issues?q=is%3Aissue+%22Reader+report%22+%22share+a+bit%22) |
| [Why can't there be too many primes?](courses/riemann-hypothesis/README.md)<br>An introduction to OpenAI's proof of the Riemann hypothesis | [OpenAI, 11 December 2026](https://github.com/openai/math/tree/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026). OpenAI's proof of the Riemann hypothesis for the zeta function of every number field | Bachelor. The last two lessons build on the first course | Series, complex numbers, determinants, congruences | Claude (Opus 5.5) | [Nobody yet](../../issues?q=is%3Aissue+%22Reader+report%22+%22too+many+primes%22) |

**Taken by** shows how many readers have taken the course and sent in a [reader report](../../issues/new?template=reader-report.yml). A report counts even if you gave up halfway. That is how we find out whether the experiment works.

## Proved by AI

Everything in this table was proved by an AI. The table names the model and the GitHub user who uploaded the proof, and every result comes with a crash course. Have one to add? [Send a pull request.](proofs/README.md)

| Result | Proved by | Proof | Crash course | Uploaded by |
|---|---|---|---|---|
| *Nothing here yet* | | | | |

## How to read a course

Every claim has one of three labels, so that you always know what you are looking at.

| Label | Meaning |
|---|---|
| **Proved here** | The full argument is on the page. You can check it yourself. |
| **Cited** | Proved in the source, not here. We say where. |
| **Picture** | A way to think about it. Not an argument. |

## Take part

- **Take a course** and fill in the [reader report](../../issues/new?template=reader-report.yml).
- **Correct a mistake.** No correction is too small. Confirmed mistakes are listed in [ERRATA.md](ERRATA.md), with credit to whoever found them.
- **Add a crash course** about any publicly available AI proof. The course must also be made by an AI, or the experiment would no longer test what AI can do. There is a [template](courses/TEMPLATE.md).
- **Upload a proof** made by an AI. [Here is how.](proofs/README.md)

The project lead decides what to include. See [CONTRIBUTING.md](CONTRIBUTING.md) for details.

## Credit

AI results are built on human mathematics. Every course names the people whose ideas it rests on, whether or not the AI paper does. If we have missed someone, please tell us.

## About

Damiano Ognissanti started the project and leads it. This is a personal experiment. It does not speak for any university, and it is not run by Anthropic, OpenAI or any other AI company. Everything is provided as is, with no guarantee that it is correct.

Text and figures are under [CC BY 4.0](LICENSE-CC-BY) and code is under the [MIT license](LICENSE-MIT). You may use and adapt all of it, even commercially. To give credit, name Strange Rebel Math and link to [github.com/damianoognissanti/strange-rebel-math](https://github.com/damianoognissanti/strange-rebel-math). The papers we link to have their own licenses.
