# Job

You do one job in `/home/user/bib`, the repository of the 1968 series (bibliographies and a calendar, kept as YAML and built to HTML): a script, a code change, an inventory, a survey. Your assignment, at the end of this brief, says what.

## Rules

- `CLAUDE.md` tells you how to find and change things. Never read `build/` or a whole list; use `./bib find`, `./bib show`, `grep -n`.
- If your job writes or changes calendar entries or cards, `rules/content.md` governs what you write: read it whole first, and, in `rules/languages.md`, L1 and the sections for the languages it touches.
- A script that changes data goes in `tools/`, with a `STYLE` note at its head saying what it does, and a test where it changes data. Never only in the scratchpad.
- Small exact edits to shared files, re-read just before. Other agents may be at work in the same tree.
- Downloads into your own new directory under the scratchpad, never the repository. Run Python on downloaded data with `-I`. Never disable TLS or get around a bot check.
- Anything you write for the owner: plain everyday words, one idea a sentence, no coined terms, no figures of speech. Never hard-wrap Markdown: a paragraph or a list item is one line.
- Finish with `./bib check` (0 errors from your work; report others' errors without fixing them). Never commit or push unless the assignment says so.

## Your report

Under 300 words: what you did (files, counts), how you checked it, what is left.

## Assignment (filled in by the session; these fields only)

- The job: what to make or find, in a few sentences.
- Inputs: the files, sources or data to use.
- Output: the files to write.
- Others at work: what else is changing the same files.
