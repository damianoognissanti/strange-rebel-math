# Proved by AI

[← Start page](../README.md#proved-by-ai)

A small archive of results that were proved by an AI, each with a crash course that explains it. The list is on the [start page](../README.md#proved-by-ai).

There is one rule: **say which AI model proved it.** The author decides what is added.

## Add a proof

1. Make a folder called `proofs/<short-name>/` and put the proof in it. Any format works: Markdown, LaTeX, PDF or Lean.
2. Add a `README.md` to the folder. You can start from the one below.
3. Add a crash course in `courses/<short-name>/`. There is a [template](../courses/TEMPLATE.md).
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
