# The archive: what was all this, and what was it for

On Dec. 16, 2026, at the owner's word, the documents that governed the work were rebuilt from scratch (`rules/README.md`). What they replaced is here, unchanged, so that old references can be looked up. Nothing here is a current rule. Do not read it for instructions, and add nothing to it (`rules/README.md`, "The archive").

## What is here

| Path | What it was | What it was for | Replaced by |
|---|---|---|---|
| `CLAUDE-2026-12-15.md` | `CLAUDE.md` as it stood before the rebuild (20 KB). | The entry point, which had also gathered governance: working hours, models, briefs, recording rules. | `CLAUDE.md` (conventions and map) and `rules/running.md` |
| `briefs/reader.md` | The reader's brief, rules R0 to R59, with a table of where each rule came from (101 KB). In force from Oct. 30, 2026. | The one text every reader and auditor worked from. | `rules/content.md` (the rules), `notes/guide/reading.md` (the mechanics), `rules/briefs/reader.md` (the role) |
| `briefs/*.md` (about 860 files) | One brief per agent run, Oct. 28 to Dec. 10, 2026: FRUS volumes (about 217), the sequence pass (about 205), leftovers (54), notes pass (about 53), *wenjian* (35), the R27 pass (about 60), re-threading China (about 50), the Chinese press, the first reading batches, one-topic passes. Each pair is usually a Sonnet reader's brief and an Opus audit's. | Telling each agent its sources, its pages and the rules it was pointed to. | `rules/briefs/` (four role briefs); assignments now go in the prompt and the patch's `by:` line |
| `briefs/*TEMPLATE*.md`, `frus-reading-template.md`, `sequence-template.md` | Nine templates, one per family of runs. | Writing the briefs of a family alike. | The four role briefs |
| `briefs/places.md`, `briefs/times.md` | The briefs of the place pass (Nov. 18) and the times pass (Nov. 5-18). | Setting `place:` and the times of day. | `notes/guide/places.md`, `notes/guide/reading.md` |
| `briefs/superseded/` | The first briefs, October 2026 (common, primary, books, one book, histories, backfill, batch 3), and CLAUDE.md's reading paragraphs as they stood on Oct. 30. | The first reading runs. Short; the model the owner pointed to. | `rules/briefs/` |
| `briefs/threads-new-audit-*.md` | Audits of the new threads' placings. | Read by `tools/threads/apply_new.py`, which applied them (Dec. 8). | Kept here because the tool reads them |
| `rulings/owner-rulings.md` | The owner's rulings, numbered 1 to 156 and 172, with 35a to 35h; rewritten Dec. 9 so that one-offs became one-line pointers (83 KB). | Rules for future work, and defaults the session took. | `rules/content.md`, `rules/running.md`, `notes/guide/*.md` |
| `rulings/minor-rulings.md` | The one-off defaults split out on Dec. 9, numbered 2 to 183 with the same numbers (48 KB). | One-case decisions for the owner to pass on. | Commit messages; the short list, ruled Dec. 15, `archive/proposals/old-rulings-short-list.md` |
| `rulings/owner-rulings-to-2026-12-09.md` | The rulings file before the Dec. 9 split (240 KB). | The same. | The same |
| `handoff/handoff.md` | The hand-off: standing rules, the state, the queue, things to procure, questions, a "done" list (28 KB). Rewritten Dec. 8. | Passing the work from one session to the next. | `work/queue.md`, `work/questions.md`, `rules/running.md` |
| `handoff/handoff-2026-11-10-to-2026-12-08.md` | The hand-off before Dec. 8 (322 KB of dated layers). | The same. | The same |
| `guide/brief.md` | "The brief in full", a guide that repeated the reader's brief and CLAUDE.md. | The calendar's entry, sources, claims, witnesses, statements, bibliography notes. | `rules/content.md`; `notes/guide/reading.md`; `notes/guide/entries.md`, "Thread statements" |

Proposals the owner has ruled on go to `archive/proposals/`, one file each, as `rules/README.md` says; they are the record of what was proposed, not rules.

The owner's own messages were not archived: they moved to `rules/owner-words/before-2026-12-16.md`.

## Looking up an old reference

- "R18", "R25c", "the reader's brief, R34": `briefs/reader.md`; the table below gives the new rule.
- "ruling 114", "owner-rulings 56": `rulings/owner-rulings.md`, heading "## 114."; for the text before Dec. 9, `rulings/owner-rulings-to-2026-12-09.md`.
- "minor-rulings 160": `rulings/minor-rulings.md`.
- "the hand-off, item 33a": `handoff/handoff.md`.
- A brief named in a code comment (`notes/briefs/X.md`): now `archive/briefs/X.md`; the comments were updated.

## The old reader's rules and the new rules

The new numbers and keys as of Dec. 16, 2026; a key finds the rule after later renumbering (`./bib rules find KEY`).

| Old | New |
|---|---|
| R0 | C1 [8fa1] |
| R1 | C3 [a8f3] |
| R2 | C4 [3d69] |
| R3 | `rules/briefs/reader.md`, "The work" |
| R4 | C2 [1f91] |
| R5 to R16, R13 | C5 [f2e4]; the press list: `notes/guide/reading.md`, "The press" |
| R15, R15a | C6 [286c] |
| R17, R25b | C7 [d548] |
| R8a | C9 [e0be] |
| R18 | C10 [956b] |
| R18a | C11 [41d2] |
| R19, R57 | C12 [7e7d] |
| R20, R21 | C13 [4834], C20 [a453]; `notes/guide/reading.md`, "People rows" |
| R19a | C14 [09ca]; `rules/languages.md`, L1 [73fa] to L8 [8b73] |
| R25, R25a, R25c | C15 [3eba]; `notes/guide/reading.md`, "Times and the day's order" |
| R19b | C16 [2a6e] |
| R22 | C17 [86e1] |
| R33a, R33b | C18 [e53f] |
| R23 | C19 [9e06] |
| R26, R26a | C20 [a453]; `notes/guide/reading.md`, "The press" |
| R26b | C10 [956b]; `notes/guide/reading.md`, "*Renmin ribao*" |
| R28 | C21 [416f]; `notes/guide/reading.md`, "The records" |
| R29, R53 (cards) | C22 [86a4] |
| R30 | C23 [47b0] |
| R31 | C24 [28c5] |
| R32, R34 | C25 [a0f3]; `notes/guide/reading.md`, "The claim map" |
| R35a | C26 [dc8b] |
| R24 | C27 [91aa] |
| R27 | C28 [a230]; `notes/guide/reading.md`, "Made public" |
| R33 | C29 [f2ce] |
| R35 to R43 | C30 [857a]; `notes/guide/reading.md`, "Witnesses" |
| R44, R48 | C31 [b1dd] |
| R50 | C32 [03a9] |
| R49, R51, R52, R53 (files) | C35 [74b9] |
| R54, R54a, R55, R56 | C36 [e43f]; `notes/guide/reading-a-copy.md` |
| R58, R59 | `rules/briefs/reader.md`; `notes/guide/reading.md`, "Errors readers make most" |

## The rest of `notes/`

`notes/` was not archived. It contains the working records of runs, and many tools read or write files there, so they stay where they are. In short:
- Read by tools at run time (do not move without a code change): `book-checks/`, `state-sources.md`, `state-law-sources.md`, `works-inventory.md`, `notes-pass/`, `sequence/`, `places/`, `threads/`, `times-proposals.yaml`, `times-ranges.yaml`, `extensions/`, `cjk/`, and files written by tools (`calendar-audit.md`, `house-lags.md`, `pocom-matches.md`, `witnesses-near-matches.md`, `archives/`).
- Records of finished runs: `leftovers/`, `wip/`, `trial/`, `via-read/`, `r27/`, `nyt/`, `frus-reading/`, `claims/`, `names/`, `conventions/`, `primary-records/`, `cleanup/`, `pilots/`, and the dated reports at the top of `notes/`.
- Lists still in use: `leads.md`, `press.md`, `threads.md`, `drive-inventory.tsv`, `drive-cards.tsv`, `procurement.md` and `.yaml`.
- `proposals/`: designs sent to the owner up to Dec. 10, 2026, with their previews (72 MB). New proposals go to `work/proposals/`.
- `archive/`, `archives/`: two small folders of older records (the removed *Renmin ribao* entries; the catalogue of a historical archive).
