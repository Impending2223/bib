# The instruments: where they are, and how they are kept

This file is the map of every document that governs the work, and the rules for keeping them. The session reads it at the start of every session. It changes only on the owner's word.

## The map

Every file in `rules/` and `work/` must be listed here; `./bib rules` fails on any file that is not. A new kind of document is added to this table, on the owner's word, before the file is made.

| Path | What it is | Who reads it | Who changes it |
|---|---|---|---|
| `CLAUDE.md` | The entry point: what the project is, how to find and change data, where to start. Loaded into every session. | everyone, automatically | the session, on the owner's word for anything that is a rule |
| `rules/README.md` | This map, and how each document is kept. | the session, at the start of each session | the owner's word only |
| `rules/content.md` | The rules for what goes into the series and how it is written and cited (rules C1, C2 ...). | every agent that writes data, and the session | the owner's word only |
| `rules/languages.md` | The rules for writing and citing other languages and scripts (rules L1, L2 ...). | every agent that writes data: L1 and the sections for its languages; the session | the owner's word only |
| `rules/newspapers.md` | The rules for reading newspapers, clippings and news digests (rules N1, N2 ...). | whoever reads one (C11); the session | the owner's word only |
| `rules/territory.md` | The rules on whose a place is, and who is presumed to know what happens there (rules T1, T2 ...). | whoever sets a place's parent or who knew of an act, or enters an act in a colony, on contested ground or in a federation of colonies (C15); the session | the owner's word only |
| `rules/running.md` | The rules for running the work: the owner, the queue, runs, records, publishing (rules S1, S2 ...). | the session, at the start of each session | the owner's word only |
| `rules/rules-session.md` | The rules session's charter: what it does, what it reads, how it answers, where to look up a past change. | the rules session, at each start | the owner's word only |
| `rules/briefs/reader.md` | The reader's role brief. | readers | see "Role briefs" below |
| `rules/briefs/auditor.md` | The auditor's role brief. | auditors | see "Role briefs" below |
| `rules/briefs/merger.md` | The merger's role brief. | mergers | see "Role briefs" below |
| `rules/briefs/job.md` | The brief for any other agent: a script, code, an inventory, a survey. | those agents | see "Role briefs" below |
| `rules/owner-words/*.md` | The owner's messages, verbatim and dated, one file a month (`2026-12.md`); `before-2026-12-16.md` has the earlier record. Append only. | nobody whole; the session searches it with grep | the session, appending only |
| `work/queue.md` | The one queue: what is running and what comes next. | the session | the session |
| `work/asks.tsv` | Every request of the owner, with "done? Y / N / part / other" and the proof: a test that counts the cases left, or the commit (`tools/bib/asks.py`). It sets no order. | the session | `./bib asks` |
| `work/shelf.md` | Items taken off the queue on the owner's word, kept for later; not a queue. | the session, and the owner | the queue session, on the owner's word |
| `work/questions.md` | Questions for the owner, each with the default taken meanwhile. | the session, and the owner | the session; the owner's answers |
| `work/proposals/*.md` | Designs and proposals for the owner, one file each, until the owner rules. | the owner | the session |

Outside `rules/` and `work/`:
- `notes/guide/*.md`: the guides. How to carry out the rules: forms, commands, file formats, settled cases. Read a guide when a task touches its topic. The index is in `CLAUDE.md`.
- `notes/`: the working records of runs (book-check files, reports, inventories, lists that tools read). Not instructions. A run's findings go here.
- `archive/`: everything the rebuild of Dec. 16, 2026 retired: the old briefs, rulings, hand-offs. `archive/README.md` is its map. Never read for current rules; it exists so that old references can be looked up.
- Code: the `STYLE` notes in each module of `tools/` state how that module works. They are not rules for agents.

## Order of authority

1. The owner's words: a newer message over an older one.
2. `rules/content.md`, `rules/languages.md`, `rules/newspapers.md`, `rules/territory.md` and `rules/running.md`.
3. The guides, `notes/guide/*.md`.
4. The role briefs, `rules/briefs/*.md`.
5. An assignment.

A lower document never narrows a higher one. Where a lower one disagrees with a higher, the higher one wins, and the session fixes the lower one in the next commit. Where two rules disagree, the session takes the reading the owner's words best support, rewrites the rules so that only one reading stands, and puts the question in `work/questions.md`. Two readings are never both kept.

## Who reads what

- The session, at the start of each session: `CLAUDE.md` (loaded automatically), this file, `rules/running.md`, `work/queue.md`, `work/questions.md`. That is about 50 KB. Then, for a task, the guide it touches.
- A reader, auditor or merger: its role brief, `rules/content.md`, L1 and the sections of `rules/languages.md` for its sources' languages, `rules/newspapers.md` and `rules/territory.md` where C11 and C15 say, and the guide sections its brief names. Never `rules/running.md`, the queue, the owner's words or the archive.
- Any other agent: `rules/briefs/job.md` and what its assignment names.
- The rules session, at each start: this file, `rules/rules-session.md`, `rules/content.md`, `rules/languages.md`, `rules/newspapers.md`, `rules/territory.md`, `rules/running.md`; then, for a draft, the owner's words it cites and the code and guides it touches.
- A session other than the queue session reads S6 before it finishes work that the queue names.

## Changing a rule

Before the owner rules on it, every proposed change to a rule (in `rules/content.md`, `rules/languages.md`, `rules/newspapers.md`, `rules/territory.md` or `rules/running.md`), to this file, or to a role brief goes to the rules session, the session kept for the series' rules (`rules/rules-session.md`). The session that drafts the change sends it by `send_message`: the issue, the owner's words on it, and the draft's branch and commit, without opening its pull request. The rules session answers two questions: how it would address the issue; and whether to adopt the change as it stands, with amendments (which), or something else. The drafting session puts the answer to the owner with the draft, and the owner decides. Not sent: a stamp, a fix to a reference or a key, and words the owner dictates whole. Where no rules session is running, the queue session starts one from `rules/rules-session.md`.

A rule in any of these files changes only on the owner's word: a request to add, change or drop a rule, or an answer to a question in `work/questions.md` that settles a general point. Then, in one commit:
1. Append the owner's words, verbatim and dated, to `rules/owner-words/<year>-<month>.md`.
2. Edit the rule where it stands. If the new rule overlaps an old one, merge them into one. A new rule goes in the section where it belongs, not at the end.
3. State the rule as it now stands, in the fewest words that will be obeyed: what to do or not do. No dates, no quotations, no history, no "formerly", no "superseded by". A rule that is dropped is deleted, and leaves no line behind.
4. Move anything that says *how* (a command, a field, a file format, a list of settled cases) to the guide for that topic, and point to it.
5. Run `./bib rules stamp` (it renumbers the rules and recomputes their keys), then `./bib rules`.
6. The commit message names the rule changed, its new number and key, and quotes the owner's words. Where the rules session answered on the change, the message says in a line what it advised, and what the owner took or declined.

The test for a rule: it says what must or must not be done, for any case of its kind. A decision that settles one case, one entry or one run is not a rule: it is carried out in the data and recorded in that commit's message, and nowhere else.

A file that would pass its limit after a change must be cut in the same commit: merge overlapping rules, or move detail to a guide.

## Numbers and keys

Each rule is numbered in reading order (C1, C2 ... in `content.md`; L1, L2 ... in `languages.md`; N1, N2 ... in `newspapers.md`; T1, T2 ... in `territory.md`; S1, S2 ... in `running.md`) and carries a key in brackets: the first four hexadecimal digits of a checksum of the rule's own text. `./bib rules stamp` renumbers and restamps; nobody writes a number or a key by hand.
- Cite a rule as "C2 [57fb]". The number says where it is now; the key says which text was meant.
- If the key of a citation no longer matches the rule at that number, the rule has moved or changed. `./bib rules find 4837` finds the rule with that key today, or, if its text has changed, the commit where that key last appeared.
- Old numbers (R18, ruling 114) are retired. `archive/README.md` says where to look them up.

## Guides

A guide (`notes/guide/*.md`) says how to carry out the rules. The session may change a guide without the owner's word where the change carries out a rule, records a settled case, or corrects a form the code enforces; the commit message says which rule it serves. A guide never adds a ground for passing an item over, a scope, or a limit on what is an entry. A new guide is added to the index in `CLAUDE.md` in the same commit.

## Role briefs

There are four role briefs, and only four: reader, auditor, merger, job. Each is short, and each ends with its assignment form. A role brief changes when a rule changes, or when audits show the same fault in three or more runs (then the brief names the fault and the rule it breaks, in one line, in its list of common faults). It never states a scope or a list of kinds of event, and it never repeats a rule's text beyond rule C1, which reading briefs quote whole. A new role is added on the owner's word only.

`./bib assign` writes every assignment (S12).

## The queue

`work/queue.md` has three sections: Running, Next, Waiting on the owner. One line above them, not an item, points to the shelf, `work/shelf.md`, which holds items taken off the queue on the owner's word (S6); the shelf has no limit and is never pruned or raised. Each item is one line: a short name in bold, what the work is, who asked and when, the date it was last worked on, and its status. The rules for the queue are S6 to S9 in `rules/running.md`. In short: one queue; items in the order they are to be taken up; a finished item is deleted, not marked done; an item untouched for 21 days is taken up or put to the owner, and one the owner keeps is not raised again for 60 days; past the limit, the session adds nothing of its own until the queue is pruned.

## Questions

`work/questions.md` has the questions for the owner. Each is a heading "## Short title", then one paragraph: the question, the default taken meanwhile, where it applies, and the date asked. When the owner answers: a general answer becomes a rule (above, "Changing a rule"); an answer on one case is carried out and recorded in the commit message. Either way the question is deleted. A question unanswered for 30 days is asked once more with the questionnaire tool; if it is still unanswered, the default stands, the question is deleted, and the commit message says so.

## Proposals

A design or proposal for the owner is one file in `work/proposals/`. When the owner rules on it, the ruling is carried out as above and the file moves to `archive/proposals/`. A proposal the owner has not taken up in 30 days goes to `work/questions.md` as "keep or drop". Previews and large data for a proposal go in the scratchpad or `notes/`, not in `work/`.

## The archive

`archive/` is closed: nothing new goes in it except proposals the owner has ruled on (`archive/proposals/`), and material retired by a rebuild on the owner's word, which updates `archive/README.md` in the same commit. Other retired material is deleted, and git keeps it.

## Limits

`./bib rules` enforces these. It fails on any file over its limit.

| File | Limit |
|---|---|
| `CLAUDE.md` | 14 KB |
| `rules/README.md` | 16 KB |
| `rules/content.md` | 36 KB |
| `rules/languages.md` | 12 KB |
| `rules/newspapers.md` | 6 KB |
| `rules/territory.md` | 6 KB |
| `rules/running.md` | 14 KB |
| `rules/rules-session.md` | 6 KB |
| each role brief | 6 KB |
| `work/queue.md` | 40 items, 16 KB |
| `work/questions.md` | 12 questions, 10 KB |
| `work/proposals/` | 10 files |
| each guide | 48 KB (a warning) |

It also fails where: a file in `rules/` or `work/` is not in the map above; a rule's number or key is out of step (run `./bib rules stamp`); a file in `rules/` or `work/` has a hard-wrapped paragraph; an owner-words file is changed other than by appending; a queue item has no "Last worked" date; a file outside `rules/briefs/` has a form for an assignment (`tools/bib/assign.py`, the archive and the records of past runs apart). It warns on a queue item untouched for 21 days, and a question asked more than 30 days ago.

## The failures this design guards against

The old setup failed in these ways; each line gives the guard.
- Rules added day by day as dated paragraphs, until no one could read them: rules are rewritten in place, with no dates or history, under a size limit.
- One rule stated in several files that drifted apart (`CLAUDE.md`, the reader's brief, two rulings files, the guides): each rule is stated once; everything else points to it by number and key.
- Retired rules kept as lines that point elsewhere: a dropped rule is deleted.
- Two rulings files, neither readable without the other: one-case decisions are not filed as rulings at all; they go in commit messages.
- Conflicting rules both kept, with the conflict noted: the session settles it at once and asks the owner.
- A queue that grew and was never pruned, with a "done" section: done items are deleted; stale items are flagged; the queue has a limit.
- 876 per-run brief files and nine templates, with no map: four role briefs; assignments go in prompts and patches, never in files.
- Briefs that narrowed what is an entry: the assignment form has fixed fields only; rule C1 is quoted in every reading brief.
- Scripts the work needed kept only in the scratchpad and lost with the container: scripts live in `tools/`.
- A session that pointed agents to a few rules in an unreadable mass: an agent reads its brief and `rules/content.md` whole, and both are short.

## `./bib rules`

- `./bib rules`: check everything above; exit 1 on an error.
- `./bib rules stamp`: renumber the rules and recompute their keys, in every file of numbered rules.
- `./bib rules find KEY`: the rule with that key now, or the commit where it last appeared.
- `./bib rules show C7`: print one rule.
