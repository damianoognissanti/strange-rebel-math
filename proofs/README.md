# Proved by AI

[← Start page](../README.md#proved-by-ai)

A small archive of results proved by AI, each with a crash course that explains it. The list is on the [start page](../README.md#proved-by-ai).

Two rules: **say which AI model proved it**, and **let an AI make the crash course**, as with [every course here](../CONTRIBUTING.md#the-one-rule). The project lead decides what to include.

## Add a proof

1. Make a folder called `proofs/<short-name>/` and put the proof in it. Any format works: Markdown, LaTeX, PDF or Lean.
2. Add a `README.md` to the folder. You can start from the one below.
3. Let an AI make a crash course in `courses/<short-name>/`. There is a [template](../courses/TEMPLATE.md).
4. Add a row to the table on the start page, with your GitHub name under "Uploaded by".
5. Send a pull request.

## A README to start from

```markdown
# [What is proved]

**Proved by** [model and version], [date]. **Uploaded by** [@your-github-name].

[The statement, in ordinary language.]

- The proof: [link to the file in this folder]
- The crash course: [link]
- Checked in Lean: [yes or no]
```
