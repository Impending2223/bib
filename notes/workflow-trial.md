# Trial A: the duplicate list and bounded runs, on FRUS, February 1961

The first trial of `work/proposals/workflow-efficiency.md` (section 4), run on the night of Dec. 15 to 16, 2026, on the owner's ruling of Dec. 15 (`rules/owner-words/2026-12.md`). The figures come from `notes/runs.tsv` (`python3 tools/workflow/runs.py show`), the audit notes, and the merge flags in `notes/workflow-trial/`. The one step not yet run is the full comparison of the month by hand, which waits for the owner (`work/questions.md`).

## What was run

- The month's 196 uncited FRUS documents, in six lists of whole days (`tools/daybook/frus_lists.py`; `notes/frus-reading/1961-02-1.tsv` to `-6.tsv`).
- Lists 1, 3 and 5, the old way: a Sonnet reader and an Opus audit on the role briefs as they stand.
- Lists 2, 4 and 6, the new way: a Sonnet reader and an Opus audit on the briefs with the changes of the proposal's section 5. The reader runs `./bib dupes` before each new entry. The audit checks the pairs `./bib dupes` ranks high, not the whole day, and samples tags one entry in five.
- All six merged in list order, with every duplicate flag looked at and settled by the session.

## The results against the success test

| Test (section 4) | Old way (lists 1, 3, 5) | New way (lists 2, 4, 6) | Met? |
|---|---|---|---|
| Tokens a new entry down by at least 30% | 2,127 (1,191,137 tokens, 560 entries) | 2,368 (1,290,717 tokens, 545 entries) | No: up 11% |
| Audit faults per 100 reader ops not higher | 78.5 (318 faults, 405 ops) | 90.4 (416 faults, 460 ops) | No |
| Real duplicates missed no more than the old way | not yet known | not yet known | Waits for the full comparison |
| Flags settled by hand at the merge down by at least 80% | 370 (89, 158, 123) | 361 (156, 101, 104) | No: down 2% |
| No second round | one: list 5 left sections IV and V of the Fisk report unread | none | Yes |

Each list, reader and audit together:

| List | Way | Tokens | New entries | Tokens a new entry | Faults per 100 reader ops | Entries the audit added | Flags at the merge |
|---|---|---|---|---|---|---|---|
| 1 | old | 449,499 | 156 | 2,881 | 85 | 53 | 89 |
| 2 | new | 485,580 | 231 | 2,102 | 122 | 61 | 156 |
| 3 | old | 460,456 | 222 | 2,074 | 98 | 55 | 158 |
| 4 | new | 345,043 | 149 | 2,316 | 82 | 34 | 101 |
| 5 | old | 281,182 | 182 | 1,545 | 48 | 70 | 123 |
| 6 | new | 460,094 | 165 | 2,788 | 58 | 29 | 104 |

## What the figures mean

- **Cost did not fall.** The new-way readers cost more, not less: two of them each used over 330,000 tokens, against 130,000 to 155,000 for the old-way readers. One of the two lost time on a day-order script that would not finish. The new-way audits cost less (497,000 against 759,000 for the three), but not enough to make up for the readers.
- **The token figures are rough.** They are the figure the system reports when an agent finishes. Two audits wrote in their notes that they used about 400,000 and 450,000 tokens, against 150,000 and 237,000 reported. The reported figure seems to leave out earlier parts of a long run. Both ways were measured the same way, so the comparison holds, but no figure here should be set beside the 1960 runs' figures.
- **The fault counts are not a fair measure.** Each auditor sorts and counts faults in its own way. The list 2 auditor counted about 45 name faults, 38 places and 20 typos that other auditors did not count at all. The spread within each way (48 to 98 old, 58 to 122 new) is wider than the gap between them.
- **The audits did much of the reading either way.** They added 32% of the old way's entries and 23% of the new way's. The commonest fault on both sides was an act told inside another entry's line or note with no entry of its own (C5).
- **The duplicate list cannot cut the flags at the merge.** To keep 95% of real duplicates flagged, the merge would have to flag every pair that shares a thread (`tools/workflow/flags.py`: the level comes out at 2.5, one shared thread). At that level all 731 flags of the six lists stay. Every flag the session looked at was two distinct acts, most often a condition dated by the report that tells it, beside the report itself (C6). The list's worth is in putting the likely duplicate first, not in flagging fewer pairs.
- **The duplicate list did help the readers.** The new-way readers found 12 or more events already in the tree or another patch by running it, and added to those entries instead of making new ones. One possible duplicate six days apart, beyond its two-day window, is noted for the full comparison (`notes/leftovers/merge-followups-2026-12.md`).
- **Sampling the tags was never tried.** Every new-way audit found more than two tag faults in its first fifth, so it checked every entry, as the changed brief says. No script set the tags, because scripts 3 to 5 are not written. That half of the new way waits for them.
- **Bounded runs held.** No new-way list needs a second reader; one old-way list does (the Fisk report's tables).

## Left to do

- The full comparison of the month by hand (one Opus job): the only measure of missed duplicates. It waits for the owner's word, since it is the one cost that belongs to the trial alone.
- The follow-ups the merges left are in `notes/leftovers/merge-followups-2026-12.md`.
- Trial B (reading from text) and scripts 3 to 5 and 7 wait until the owner has seen this.
