# Trial A: the duplicate list and bounded runs, on FRUS, February 1961

The first trial of `work/proposals/workflow-efficiency.md` (section 4), run on the night of Dec. 15 to 16, 2026, on the owner's ruling of Dec. 15 (`rules/owner-words/2026-12.md`). The figures come from `notes/runs.tsv` (`python3 tools/workflow/runs.py show`), the audit notes, and the merge flags in `notes/workflow-trial/`. The full comparison of the month by hand was started on Dec. 16, on the owner's word ("Immediate"), in five Opus jobs over day sheets made by `tools/workflow/daysheets.py`; their findings go in `notes/workflow-trial/comparison-*.tsv`.

## What was run

- The month's 196 uncited FRUS documents, in six lists of whole days (`tools/daybook/frus_lists.py`; `notes/frus-reading/1961-02-1.tsv` to `-6.tsv`).
- Lists 1, 3 and 5, the old way: a Sonnet reader and an Opus audit on the role briefs as they stand.
- Lists 2, 4 and 6, the new way: a Sonnet reader and an Opus audit on the briefs with the changes of the proposal's section 5. The reader runs `./bib dupes` before each new entry. The audit checks the pairs `./bib dupes` ranks high, not the whole day, and samples tags one entry in five.
- All six merged in list order, with every duplicate flag looked at and settled by the session.

## The results against the success test

| Test (section 4) | Old way (lists 1, 3, 5) | New way (lists 2, 4, 6) | Met? |
|---|---|---|---|
| Tokens a new entry down by at least 30% | 48,300 weighted (27.06 million, 560 entries) | 45,700 weighted (24.93 million, 545 entries) | No: down 5% |
| Audit faults per 100 reader ops not higher | 78.5 (318 faults, 405 ops) | 90.4 (416 faults, 460 ops) | No |
| Real duplicates missed no more than the old way | 2 (lists 3, 5) | 3 sure, 1 likely, 3 probable (lists 2, 6) | Not met (the full comparison, below) |
| Flags settled by hand at the merge down by at least 80% | 370 (89, 158, 123) | 361 (156, 101, 104) | No: down 2% |
| No second round | one: list 5 left sections IV and V of the Fisk report unread | none | Yes |

The token figures in this table are corrected (Dec. 16, morning). The first version used the figure the system reports when an agent ends, which leaves out most of a long run's reading; by it the new way was 11% dearer. The corrected figures come from each agent's own record of its use (`tools/workflow/usage.py`), weighted by the usual price ratios: a token re-read from the cache counts a tenth of a fresh one, and a token written counts five. Readers (Sonnet) and audits (Opus) are added together here without weighting the two models against each other; since Opus costs more per token, the audits' saving counts for somewhat more than this shows.

By role, weighted tokens a new entry:

| | Old way | New way | Change |
|---|---|---|---|
| Readers (Sonnet) | 18,700 (10.48 million) | 25,200 (13.71 million) | up 35%, nearly all from list 2's reader |
| Audits (Opus) | 29,600 (16.58 million) | 20,600 (11.22 million) | down 30% |

Each list, reader and audit together (tokens here are still the figure the system reports, kept for the record):

| List | Way | Tokens | New entries | Tokens a new entry | Faults per 100 reader ops | Entries the audit added | Flags at the merge |
|---|---|---|---|---|---|---|---|
| 1 | old | 449,499 | 156 | 2,881 | 85 | 53 | 89 |
| 2 | new | 485,580 | 231 | 2,102 | 122 | 61 | 156 |
| 3 | old | 460,456 | 222 | 2,074 | 98 | 55 | 158 |
| 4 | new | 345,043 | 149 | 2,316 | 82 | 34 | 101 |
| 5 | old | 281,182 | 182 | 1,545 | 48 | 70 | 123 |
| 6 | new | 460,094 | 165 | 2,788 | 58 | 29 | 104 |

## What the figures mean

- **Cost fell a little, not enough.** By the agents' own records, the new way used 5% less per new entry, against the 30% sought. The audits used 30% less: they made fewer tool calls (115 to 158 against 169 to 181), and each call re-reads the whole of the agent's work so far. The readers used 35% more, and nearly all of that is one reader: list 2's wrote about 620,000 tokens of output, four times any other reader. Its list was the longest (40 documents) and gave the most entries (170), but not four times as many; why it wrote so much is not known.
- **The duplicate list was hardly used, and cost almost nothing.** The brief told the new readers to run `./bib dupes` before each new entry. They ran it 2 to 4 times each, on the whole patch, about 5,000 tokens of output in all. The saving the proposal expected from it, a shorter search before each entry, was therefore not tried as designed.
- **The fault counts are not a fair measure.** Each auditor sorts and counts faults in its own way. The list 2 auditor counted about 45 name faults, 38 places and 20 typos that other auditors did not count at all. The spread within each way (48 to 98 old, 58 to 122 new) is wider than the gap between them.
- **The audits did much of the reading either way.** They added 32% of the old way's entries and 23% of the new way's. The commonest fault on both sides was an act told inside another entry's line or note with no entry of its own (C5).
- **The duplicate list cannot cut the flags at the merge.** To keep 95% of real duplicates flagged, the merge would have to flag every pair that shares a thread (`tools/workflow/flags.py`: the level comes out at 2.5, one shared thread). At that level all 731 flags of the six lists stay. Every flag the session looked at closely was two distinct acts (the session did not look at each; below, the full comparison), most often a condition dated by the report that tells it, beside the report itself (C6). The list's worth is in putting the likely duplicate first, not in flagging fewer pairs.
- **The duplicate list did help the readers.** The new-way readers found 12 or more events already in the tree or another patch by running it, and added to those entries instead of making new ones. One possible duplicate six days apart, beyond its two-day window, is noted for the full comparison (`notes/leftovers/merge-followups-2026-12.md`).
- **Sampling the tags was never tried.** Every new-way audit found more than two tag faults in its first fifth, so it checked every entry, as the changed brief says. No script set the tags, because scripts 3 to 5 are not written. That half of the new way waits for them.
- **Bounded runs held.** No new-way list needs a second reader; one old-way list does (the Fisk report's tables).

## The merge's own duplicate flag

The flag the merge writes (`tools/bib/merge.py`, `find_duplicates`: the same date, and the same thread or nearly the same words) was never tested against the 95% level set for `./bib dupes`. On the same 212 joined pairs it catches 90 (42.5%); `./bib dupes` catches 192 (90.6%) (`python3 tools/workflow/flags.py oldflag`). In this trial it raised 731 flags. The session settled them all as distinct acts without reading each pair, and that was wrong: the full comparison (below) found that 7 of them were real or probable duplicates. The 19 duplicates struck before the merge were struck by the readers and audits. Used at the merge in its place, `./bib dupes` would not raise fewer flags: on the 1,102 new February entries it would flag 572 at a level that catches as many joined pairs as the old flag (8), and 988 at a level that catches three in four (5) (`flags.py asflag`). It is a better search, not a better filter.

### The flag changed, Dec. 16

On the owner's word of Dec. 16, 2026, the merge first flagged two calendar entries of one date only where their lines were nearly the same words. The full comparison then showed that this would have raised none of the 21 pairs it found, where the old flag had raised 9. On the owner's word later that morning ("make that the merge flag"), the merge now flags two entries of one date where at least half the proper nouns of the line with fewer are in the other, or they share a number of two digits or more, not a date or a year (`tools/bib/nouns.py`). Measured on trial A (`python3 tools/workflow/nounflag.py`):

| Test (two entries of one date) | Pairs to read | Trial's same-day duplicates caught (of 7) | Earlier same-day joined pairs caught (of 153) |
|---|---|---|---|
| Old: the same thread, or nearly the same words | 2,736 | 7 | 92 |
| Nearly the same words only | 60 | 0 | 8 |
| Half the names shared, or a number (now the merge's) | 1,620 | 6 | 119 |

The one trial pair it misses (the Committee of Principals, Mar. 2) shares no name or number with its partner. Tests: `tests/unit/test_dupflag.py`; the goldens `06-deferred` and `10-fields` gained the flags the new test raises.

## The full comparison (Dec. 16)

Five Opus jobs compared each of the 1,102 new entries with every entry of its day, by hand, from day sheets (`tools/workflow/daysheets.py`). They found 21 pairs (`notes/workflow-trial/comparison-*.tsv`); the session settled the 9 they marked unsure by reading both entries. `python3 tools/workflow/flags.py pairs notes/workflow-trial/comparison-*.tsv` gives each pair's score and flags.

| | Old way (lists 1, 3, 5; 560 entries) | New way (lists 2, 4, 6; 542 entries) |
|---|---|---|
| The same act entered twice | 2: South Tyrol, Oct. 27, 1960 (list 3); the Venus launch, Feb. 13 and 20 (list 5) | 3: the Kashmir paper, Nov. 8 and 18, 1960; the Committee of Principals, Mar. 2; tax-sparing, Feb. 7, two entries from one document (all list 2); 1 likely: the Mexico conference, March (list 6, against list 3) |
| Probably the same act | none | 3: CIA reports of Lumumba's death, Feb. 8 and 9, entered from the Station's telegrams beside the old entries from their disseminations (list 2) |
| An item of a sitting not linked to it | 4 (lists 3, 5) | 4 (list 2) |

- Every pair came from list 2 on the new side. The new way's reader of list 2 ran `./bib dupes` on its whole patch, and dupes scored every one of these pairs at 4 or over; the reader did not act on them.
- The merge's old flag raised 4 of the 6 sure or likely duplicates and all 3 probable ones. The two it missed lie on different days. The session settled all of them as distinct, unread. The flag as narrowed on Dec. 16 (nearly the same words) would have raised none of the 21 pairs.
- Settled: the four sure duplicates combined (`./bib combine`, both notes kept), one of them undone later the same day (below, "rescored"); `part_of` set on six items of four sittings. Left: `notes/leftovers/merge-followups-2026-12.md`.
- Cost: 4.41 million weighted tokens (Opus), about 4,000 a new entry, beside about 47,000 for the reading and audit.

## The Haiku test (Dec. 16)

On the owner's word ("run the Haiku test"), ten Haiku jobs read the 731 flags the old merge flag raised on trial A, 2,622 pairs, each with both lines and the first 300 characters of each note, from sheets made at the commit before the comparison's combines (`tools/workflow/flagsheets.py`). Verdicts: `notes/workflow-trial/haiku-*.tsv`: 2,485 distinct, 75 same, 62 part.

- The 7 duplicates the old flag raised (the Opus comparison's): Haiku called 4 the same (South Tyrol; the Mexico conference; the Lumumba reports of Feb. 8 and of Feb. 9, one of the two pairs). It called 3 distinct: tax-sparing (two entries from one document, the clearest pair), the Committee of Principals, and the other Lumumba pair of Feb. 9.
- The 6 sitting items the comparison found: 2 were among the flags (two Congo items of Feb. 6); Haiku called both distinct.
- Its other 71 "same" and 62 "part": 70 and 61 of them cite one FRUS document in both entries. A sample read by the session is nearly all a report beside the act it reports, or a summary line beside an entry for one of its items: distinct by C6 and C7. A few are summaries that repeat another entry's act. None was checked one by one.
- Cost: 12.0 million weighted Haiku tokens, 323 tool calls. At list prices, by `tools/workflow/usage.py` as corrected on Dec. 16 (each request priced by its model; Haiku's price five times higher on a request whose prompt is over 100,000 tokens, which most of these were), $5.22. The first figure given here, about $1.20, left out that step and was wrong. The Opus comparison, on the same entries by days, $12.47.

So Haiku cost about two-fifths of the Opus comparison, not a tenth as first written. Its three "misses" are not duplicates by the rules (below); it did miss both sitting items among the flags, and its 137 other calls would all need reading.

### The trial's duplicates rescored by the rules (Dec. 16)

Read against C7 and C8, three of the pairs counted above as duplicates are not:
- Tax-sparing, Feb. 7: Rashish's covering memorandum adds substance of its own (doubts, and advice to see Dillon), so it is an entry (C8), and Martin's memorandum is another act. The combine was undone; Rashish's entry `follows:` Martin's.
- The Committee of Principals, Mar. 2: two acts, two entries. The fault was a sentence of the Fisk report's entry ("Senior officials settle every question but the number of on-site inspections") telling the Principals' meeting; it was moved into the meeting's entry, with its cite (Poole, 94). The fault lay in an old entry, not in what the new way wrote.
- Lumumba, Feb. 9 (the contact's belief, from a talk of Feb. 2): unsettled until the TDCS numbers are checked against the Station's telegrams (`notes/leftovers/merge-followups-2026-12.md`).

So the missed duplicates stand: old way 2 (South Tyrol; the Venus launch, on another day); new way 2 (the Kashmir paper, on another day; the Mexico conference), and 3 Lumumba pairs not yet checked. Sitting items not linked: 4 each way. On this count the new way is not worse, and the owner made it the baseline (Dec. 16): its brief changes are in `rules/briefs/reader.md` and `auditor.md`, with C7 and S11 to match.

## The matching-pass test, revised question (Dec. 16)

On the owner's word ("do these new trials now: the revised question on the Haiku matching pass"), ten Haiku jobs read 2,777 pairs, shuffled, with no label shown (`tools/workflow/matchtest.py`; key and verdicts in `notes/workflow-trial/match/`). The question: is any act recorded twice in the two entries? Verdicts `same`, `part`, `told` (one entry also states, in a clause, an act the other records), `unsure`, `distinct`; `distinct` only where sure; a report and the act it reports, an announcement and its act, a note and its reply, a covering memo with substance of its own are distinct.

| Pairs (known answer) | Pairs | Raised | Called distinct |
|---|---|---|---|
| Joined as duplicates by earlier runs, same date, and trial A's two sure ones | 153 | 127 (83%) | 26 |
| Trial A's sitting items | 6 | 3 | 3 |
| Trial A's repeated sentence (the Principals) | 1 | 0 | 1 |
| Trial A's unchecked Lumumba pairs | 3 | 3 | 0 |
| Passed by the Opus comparison as distinct | 2,614 | 298 (11%): told 154, unsure 96, part 28, same 20 | 2,316 |

- Of the 26 joined pairs called distinct, 17 are two answers at one news conference (or two items of one call or meeting), each entered on its own and later joined. Haiku saw that each time ("separate items of one news conference") but the question gave such a pair no verdict: `part` asked that one entry record the sitting. Three more are items of one sitting of other kinds (a luncheon, a House debate, a congress). The other six are a report beside what it reports, or two cables or calls of one day, which earlier runs joined and the question told Haiku to keep apart.
- The three sitting items missed are Hammarskjöld's words in his talk with Stevenson; the lines do not say they were said in the talk, and only the telegram shows it.
- The Principals pair was again called distinct: the job compared the two entries' main acts and did not see the clause.
- The 298 raised among the 2,614: not checked. The Opus comparison looked for duplicates and sitting items, not for repeated clauses, so some of the 154 `told` may be real faults; the jobs also noted six possible duplicates outside their pairs (`notes/leftovers/merge-followups-2026-12.md`).
- Cost: 20.6 million weighted Haiku tokens, 494 tool calls; $9.28 at list prices by the corrected script (first given as about $2.10, without Haiku's price step).

## The matching-pass test, third question (Dec. 16, evening)

The same 2,777 pairs, the same sheets, Haiku again (`notes/workflow-trial/match/q3-1.tsv` to `q3-10.tsv`), with the question refined as the second test's results suggested. `part` now also takes two items of one sitting, meeting, talk, call or news conference entered apart; the job reads every sentence and clause of each line; minutes and a memorandum of conversation count as the meeting, and a report or debrief made afterwards to others as an act of its own (C8, the owner's word of Dec. 16); and the job may not look the entries up in the tree, which has changed since the sheets were made (the second test did not forbid it, and a joined entry's alias would have shown the answer). Scored on a key with Burke's debrief pair (2670) labelled distinct, as the owner ruled (`key3.tsv`; `python3 tools/workflow/matchtest.py score notes/workflow-trial/match/key3.tsv notes/workflow-trial/match/q3-*.tsv`).

| Label | Pairs | Raised, third question | Raised, second question (same key) |
|---|---|---|---|
| Joined as one act (same) | 152 | 148 | 127 |
| Items of a sitting (part) | 6 | 5 | 3 |
| One act told in another (told) | 1 | 0 | 0 |
| Passed by the Opus comparison as distinct | 2,615 | 843 (32%): part 541, told 177, unsure 96, same 29 | 298 (11%) |

- The joined pairs it passed as distinct: 4 of 152, against 25. Pair 6, two Bundy cables to Lodge of Oct. 29, 1963 ("different times... different content"); pair 190, two calls at 4:32 p.m. on Aug. 25, 1964 ("different conversations"); pair 1284, an NSC meeting and the note announcing its draft (Dec. 8, 1960); pair 1292, two Saigon entries of July 14, 1968. Each was joined by a reader or audit; whether each join was right under C7 and C8 has not been checked, and the owner's ruling of Dec. 16 on the three Haiku "misses" shows that a join is not always right.
- Pair 641 (Achilles's memo of his talk with Dillon, and the talk), missed by the second question, is now raised as `same`, as the new C8 has it. Burke's debrief (2670) is called distinct, as ruled.
- Still missed: the congo-7 talk items (1063) and the Principals pair (1392), both as before.
- The price of the gain is more false alarms. It raised 843 of the pairs the Opus comparison passed, nearly three times as many as before; 541 of them are `part`, most of them two items of one memorandum of conversation or one telegram. Some of these may be real (the Opus comparison looked for duplicates and sitting items, not for every item of a memorandum), but none has been checked.
- Cost: $7.73 at list prices by the corrected script, 358 tool calls, 257 of 354 requests over Haiku's 100,000-token step.

So the third question catches 97% of the joined pairs (148 of 152) where the second caught 84%, at the cost of a second reader having about 1,000 pairs to read in place of about 430.

## Left to do

- The follow-ups the merges left are in `notes/leftovers/merge-followups-2026-12.md`.
- Trial B (reading from text) and scripts 3 to 5 and 7 wait until the owner has seen this.
