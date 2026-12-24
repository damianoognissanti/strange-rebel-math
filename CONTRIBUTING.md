# Contributing

Pull requests are welcome, for anything from a typo to a whole course. You don't have to be a mathematician. The author decides what is added.

## Correct a mistake

Send a pull request. If you would rather just point at the problem, open an issue and say which lesson and which sentence. Confirmed mistakes are listed in [ERRATA.md](ERRATA.md) with credit. Say so if you would rather not be named.

## Take a course

Fill in the [reader report](../../issues/new?template=reader-report.yml) when you finish, or when you give up. The reports are counted in the "Taken by" column on the start page.

## Add a proof

[proofs/README.md](proofs/README.md) says how.

## Add a crash course

The result can be anyone's, as long as it is publicly available and an AI played a substantial part in finding or proving it.

1. Copy [the template](courses/TEMPLATE.md) to `courses/<short-name>/README.md`.
2. Send a pull request when the first lesson is finished. You don't need to wait for the whole course.

A good course:

- links to the exact version of the result it explains, with a date
- says what has been checked, and by whom
- has a table with the level and prerequisites of every lesson
- labels every claim as **Proved here**, **Cited** or **Picture**
- has exercises with full solutions, and figures with text descriptions
- names the people whose ideas it builds on

When the course is in place, add it to the table on the start page and to the list in the [reader report](.github/ISSUE_TEMPLATE/reader-report.yml). If an AI developed the course, write which model in the table.

Anyone may explain a publicly available result, but don't copy text or figures from a paper unless its licence allows it.

## How to write a lesson

- Begin with something the reader can already do.
- Show the example first and the definition after it.
- Introduce one new idea at a time, and say why it is needed.
- If a step is hard, say so.
- End with exercises that can be solved with what the lesson has taught.

## Licence

By contributing you agree that your text and figures are published under [CC BY 4.0](LICENSE-CC-BY) and your code under the [MIT licence](LICENSE-MIT). If you add something that has another licence, say so in the same folder.
