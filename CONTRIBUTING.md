# Contributing

Pull requests are welcome, for anything from a typo to a whole course. You don't have to be a mathematician. The project lead decides what to include.

## The one rule

This repository is an experiment: can AI teach humans the mathematics it has discovered? So the crash courses must be made by an AI, with as little human involvement as possible. A person may choose the topic, give the model the sources, ask it for changes and send in the result, but should not write or rewrite the text. A course written by people would not tell us what AI can do.

## Correct a mistake

Send a pull request, or open an issue and say which lesson and which sentence. If you can, let an AI write the correction, and say which model. Every confirmed mistake goes into [ERRATA.md](ERRATA.md), together with who found it and whether a person or an AI wrote the fix. That way it is always clear where people have changed the text. If you would rather not be named, say so.

## Take a course

Fill in the [reader report](../../issues/new?template=reader-report.yml) when you finish, or when you give up. The reports are counted in the "Taken by" column on the start page.

## Add a proof

See [proofs/README.md](proofs/README.md).

## Add a crash course

The result can be anyone's, as long as it is publicly available and an AI played a substantial part in finding or proving it.

1. Let an AI make the course, following [the one rule](#the-one-rule). Give it [the template](courses/TEMPLATE.md) and the guidelines below.
2. Put the course in `courses/<short-name>/`.
3. Send a pull request when the first lesson is finished. You don't need to wait for the whole course. In the pull request, say which model made it and briefly how you used it.

A good course:

- links to the exact version of the result it explains, with a date
- says what has been checked, and by whom
- has a table with the level and prerequisites of every lesson
- labels every claim as **Proved here**, **Cited** or **Picture**
- has exercises with full solutions, and figures with text descriptions
- names the people whose ideas it builds on

When the course is in place, add it to the table on the start page and to the list in the [reader report](.github/ISSUE_TEMPLATE/reader-report.yml). In the table, say which model made it.

Anyone may explain a publicly available result, but don't copy text or figures from a paper unless its license allows it.

## What a good lesson looks like

Give these guidelines to the model.

- Begin with something the reader can already do.
- Show the example first and the definition after it.
- Introduce one new idea at a time, and say why it is needed.
- If a step is hard, say so.
- End with exercises that can be solved with what the lesson has taught.

## License

By contributing you agree that your text and figures are published under [CC BY 4.0](LICENSE-CC-BY) and your code under the [MIT license](LICENSE-MIT). If you add something under another license, put a note about it in the same folder.
