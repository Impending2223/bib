# The model trials: the cheapest way to sound entries, and whether to keep the audit

The owner asked on Dec. 18, 2026 (`rules/owner-words/2026-12.md`, "the cost of coverage", and "Immediate" after it): what is the lowest-cost way to sound entries for 50, 60, 70 and 80% of the real events; can the scripts that point at missed acts be made binding, and should they; and does the reader and audit setup make sense. This file answers from the trial's saved results. No agent was run for it. The figures come from `python3 tools/workflow/modeltrial_score.py coverage`, whose whole output is `notes/model-trial/coverage-2026-12-18.txt`.

## How it is counted

A way of reading is one reader alone, or one reader and its audit, at what its agents cost (`notes/runs.tsv`). A recipe is several ways of reading done apart on the same documents, their patches put together. A recipe gives an act a sound entry where any of its patches has a sound version of the act, by the judges' answers (the report's verdicts).

Three things make the figures for recipes better than they would be in use:

- The patches would still have to be merged, and the merge is not priced.
- The figures assume the merger keeps the sound version wherever two patches enter the same act. A merger who keeps the faulty one lowers them.
- "Real acts" are the acts the runs found, plus the Opus search's. So a recipe of many runs comes near 100% partly by definition.

The second count in brackets corrects for that last point. It is the share of the acts the Opus search counted on its 18 documents, which includes the 17 acts only the search found. That count is the fairer one at the top of the range, but it rests on 18 documents. "Sound" below is the share of all real acts with a sound entry, not the report's share of entries that are sound.

## The cheapest recipes, lists 2, 5 and 8 together (84 documents, 965 real acts)

| Share of real acts with a sound entry | Cheapest recipe found | Cost | On the search's documents |
|---|---|---|---|
| 50% | one Sonnet reader and one Haiku reader | $18.15 | 50% |
| 60% | one Sonnet reader and four Haiku readers | $26.65–30.17 | 55–56% |
| 70% | two Sonnet readers, three Haiku readers, one Haiku reader with a Sonnet audit | about $50 | 63–64% |
| 80% | about eight ways, among them both Opus-audited arms | about $105 | 77–80% |

No single way of reading reaches 55%. The best alone is the Sonnet reader with the Opus audit (52%, $36.33). The cheapest single way near 50% is a Sonnet reader alone (sm1: 49%, $14.85).

List 5 alone (25 documents, 293 real acts) costs less for each step, because it is the smallest list and its readers did better there: 50% for $4.55 (one Sonnet reader), 60% for $6.18 (a Sonnet and a Haiku reader), 70% for $11.89, 80% for $24.57 (three Sonnet and three Haiku readers, no audit).

Every figure is a single run of each reader. The three Sonnet readers alone ranged from 44% to 49% on the same lists, so a recipe's figure can move a few points either way on another month.

## The reader and the audit

The audit, as the trial ran it, adds acts the reader missed. It does little for soundness: the Sonnet readers' entries were already 93–95% sound, and their audits left them there.

Measured as acts with a sound entry, a second reader done apart did as well as an audit or better, for less:

| Recipe | Cost | Sound |
|---|---|---|
| Sonnet reader, Opus audit | $36.33 | 52% |
| two Sonnet readers apart | $28.41–29.80 | 54–59% |
| Sonnet reader, Sonnet audit | $20.58 | 49% |
| a Sonnet reader and a Haiku reader apart | $18.15–19.16 | 48–55% |
| Haiku reader, Opus audit | $33.47 | 44% |
| the same Haiku reader (ho) and a Sonnet reader apart | $18.36 | 53% |
| Haiku reader, Sonnet audit | $12.14 | 34% |
| two Haiku readers apart | $7.29 | 30% |

The Opus audit is on the frontier, where no cheaper recipe gives as much, only at 80% and above. The Haiku reader with a Sonnet audit is the one audited way that recurs on the frontier.

So by this measure the setup is the wrong way round for finding acts. A second reader, cheaper than an auditor, finds more of what the first one missed. That holds only so long as two patches can be merged cheaply and soundly.

What the audit may still be for is what this trial did not measure:

- faults the judges would not see, such as a wrong id, a bad link or a broken claim map;
- the merge that two separate readers would need.

My judgment: before the audit is dropped, one test should price that merge.

## Making the marking scripts binding

It can be done by script. After the reader finishes, the scripts run on its patch, and the documents they mark go back to a reader in an assignment, whether or not the first reader ran them.

Only one script is worth it on the evidence. "Names" marked 21% of documents, and they held 37% of the acts the run had missed. "Dates" marked 60% of documents for 75% of the missed acts, little better than picking documents at random. The other three caught 1–4%. These are measured by document, not by passage.

Whether a reader sent back to a marked document finds the act it missed is not yet known, and the recipes above suggest a plain second reader is the thing to beat. A test that settles it:

- **What runs.** On the three lists, the documents "names" marked for the Sonnet reader sm1 go to one lean Sonnet reader, told to enter what sm1's patch lacks. An equal number of unmarked documents goes to another lean Sonnet reader, as a control.
- **How it is judged.** Sonnet judges both, as in the second round.
- **Cost.** About $8–10 in all. It is my estimate: about 18 documents each, at the Sonnet readers' cost of about $0.17 a document, plus judging.

If the marked documents give clearly more new sound acts than the control, the script is worth making binding. If not, a second whole reader is the better buy.

## For the owner

1. Run the test of the "names" script (about $8–10)?
2. Run a test of merging two separate readers' patches (one Sonnet and one Haiku, on list 5), to price the merge and see whether the merger keeps the sound version? Its cost depends on the merger's model. My estimate is under $10 with Sonnet.

The default, under S2, is to wait for the owner on both: each spends money.

## Results of the tests of Dec. 18, 2026

You answered both questions above "Both. Immediate.", and then asked for a full test from reading to merged calendar. All three are done, and every new entry has been judged by Sonnet, as in the second round. The figures below come from `python3 tools/workflow/modeltrial_score.py coverage`, saved in `notes/model-trial/coverage-e2e-2026-12-18.txt`, and from `python3 tools/workflow/modeltrial_folds.py`. The new runs found more acts, so the real acts on the three lists rose from 965 to 1,026, and every share given earlier in this file is now a few points lower. For example, sm1 alone was 49% and is now 46%.

### The two ways from reading to merged calendar

One way is the house's present way: one Sonnet reader, an Opus audit, then the merge. The other is two separate readers, one Sonnet and one Haiku, with no audit, then the merge. Both were merged under your revised merger brief and rules. Over the three lists:

| | Cost | Real acts with a sound entry |
|---|---|---|
| One reader with an audit, as given to the merger | $36.33 | 49% |
| The same, merged | $38.01 | 48% |
| Two readers, no audit, as given to the merger | $19.16 | 51% |
| The same, merged | $25.65 | 47% |

The merge of one audited patch cost $1.68 for the three lists. The merge of two patches cost $6.49. Even so, the two readers' way is about a third cheaper for the same share of sound entries.

The two readers' way loses about four points in the merge. Almost all of that is acts that the merger folded into another entry. Of the 36 acts the two readers had and the merged calendars do not, 32 still have the dropped entry's id in the merged patch, kept there by `./bib combine`. The merger judged the Haiku reader's entry to tell the same act as the Sonnet reader's and added what only the Haiku entry had to the kept line. The scoring counts such an act as missing, because the judges ruled it a separate act. So the merged figure of 47% understates what the calendar tells, and the true figure lies somewhere between 47% and 51%. Whether those folds are right under your new rules on joining is a judgment I cannot make by script.

Two faults in my own setup made the two-reader merges cost a little more than they should. I have fixed the first. The merger had to put the shared ledger of claimed ids right, and it had to remove people rows that both readers had added. The README of the trial describes both.

### The "names" script

The documents the "names" script marked for the Sonnet reader sm1 went to one lean Sonnet reader, told to enter only what sm1's patch lacked. An equal number of unmarked documents went to another as a control. The marked documents gave 6% of the three lists' real acts as new sound entries, for $2.34. The control gave 3%, for $1.63. Per dollar the marked documents gave about 40% more, but they were also about 1.4 times as long as the control's, so most of the gain may be length alone. It is a small gain either way. sm1 plus this reader reaches 52% for $17.19. That is the cheapest way to 50% in the trial.

### The lean agent

The lean agent type did not make a reader cheaper, as reported before. It may have made one better. The lean Haiku reader reached 28% on the three lists, against 19% to 23% for the four ordinary Haiku readers, at about the same cost. The lean Sonnet reader on list 5 reached 50%, against 38% to 48% for the ordinary Sonnet readers there. These are single runs, so the gain may be chance.

### Haiku in pieces

You scrapped it. Its pieces did not stay under the 100,000-token price step: their context filled with rules, guides and `./bib` output, not with documents.

## For the owner, after the tests

1. Should the house read with two separate readers and no audit, in place of one reader with an Opus audit? On this trial it costs about a third less for the same share of sound entries. The audit may still catch faults the judges do not see, such as bad ids, links or claim maps.
2. Are the merger's folds right? On the two-reader merges it folded 32 acts the judges call separate into another entry's line. A sample of them could be put to you as questionnaire items.

The default, under S2, is to change nothing until you rule.

## Two readers or three (Dec. 18, 2026, after the owner's ruling)

You chose two readers and no audit, and asked whether the house should use three: one Sonnet and two Haiku. The trial has the readers to answer it before any merge, but it merged only two patches. Over the three lists, before merging (`modeltrial_score.py coverage --recipe ...`):

| Readers | Cost of reading | Real acts with a sound entry |
|---|---|---|
| Sonnet sm1 alone | $14.85 | 46% |
| sm1 and one Haiku (hm1) | $19.16 | 51% |
| sm1 and the lean Haiku (hl) | $19.55 | 53% |
| sm1 and two Haiku (hm1, hm2) | $23.14 | 54% |
| sm1, hm1 and the lean Haiku | $23.86 | 56% |
| sm1, hm1 and a Sonnet reader of the documents "names" marked | $21.50 | 57% |
| sm1 and a second Sonnet (sm3) | $29.80 | 55% |

A second Haiku reader adds about three to five points for about $4. That is a better buy than a second Sonnet reader. Two things are not known.

- **The merge of three patches.** Merging two cost $6.49 for the three lists, against $1.68 for one. A third patch would cost more again, and the merger folded about four points' worth of acts into other entries with two patches; with three it may fold more.
- **The lean agent.** Both of the best mixes use the lean Haiku reader. It was one run, so its lead may be chance.

The way to settle the first is one more merge, needing no new reading: the three patches sm1, hm1 and hl merged on lists 2, 5 and 8 under your revised rules, then judged by Sonnet. My estimate is about $10 for the merges, from the two-patch merges' $6.49, and about $4 for judging.

My recommendation: one Sonnet and two Haiku, both lean, if that merge keeps most of the gain. Until then, two readers is the specification that has been tested whole.

The default, under S2, is to wait for the owner before running the merge, as it spends money.

## The merger's folds, judged (Dec. 18, 2026)

You adopted the check on Dec. 18 ("Please do all of that. Immediate."). The two-reader merges (mg) seemed to lose 36 real acts that a reader had entered. One Sonnet judge asked of each whether any entry of the merged calendar that cites the same document, or holds the reader's id, tells the act by main's C7 (its actor, its substance and its day). It cost $0.38 (`notes/runs.tsv`, modeltrial-folds-mg-judge). The items and answers are in `notes/model-trial/ref/folds/`; the tool is `tools/workflow/modeltrial_foldcheck.py`.

28 of the 36 acts are told in the merged calendar after all: list 2, 7 of 7; list 5, 13 of 17; list 8, 8 of 12. Three are told with another day: two survey missions of 1960 that the merged entries date in 1961, and a Laos report of Sept. 26 that only the earlier meeting's entry tells. Five are not told. Four of those are earlier acts a document mentions in passing (a Security Council resolution of Feb. 21, a roundup of Aug. 28, a Foreign Office announcement, Kennedy's address of Sept. 25), and one is a suggestion of Rostow's for the U.N. speech.

So the merges lost far less than the scoring showed. If the 28 told acts are sound, the two-reader merged arm rises from 47% to at most about 50% (28 of 1,026 real acts is 2.7 points), against 51% for the two patches before merging. My earlier reading of this as "32 folded" also counted ids the two readers happened to share; the judge's question covers both.

## The three-patch merge, and the folds of both merges (Dec. 18, 2026)

The three-patch merges (sm1, hm1 and the lean Haiku reader hl, unaudited, merged under the new rules) cost $5.69 for the three lists: list 2 $1.91, list 5 $2.16, list 8 $1.62 (`notes/runs.tsv`, modeltrial-m3-*-merge). Their new entries were judged by three Sonnet judges ($1.24, batches 184-186), and the reference rebuilt, which brought ten more real acts into it (1,036 in all). From `modeltrial_score.py coverage` (`notes/model-trial/coverage-e2e-2026-12-18.txt`):

| Readers | Cost, merged | Sound as given | Sound merged, as scored | Folded acts the merged calendar tells | Sound merged, those counted |
|---|---|---|---|---|---|
| One Sonnet, Opus audit | $38.01 | 48% | 48% | (4 acts lost in all) | about 48% |
| Sonnet and Haiku | $25.65 | 51% | 47% | 35 of 41 | about 50% |
| Sonnet and two Haiku | $29.55 | 56% | 49% | 63 of 69 | about 54% |

The fold check was run again on both merges against the rebuilt reference, one Sonnet judge for each list of each merge ($1.13 for the six; the first run of the two-reader merges, 28 of 36 told, is kept in `notes/model-trial/ref/folds/first-run/`). The last column adds to the scored figure the told folds whose reader's version the judges called sound (29 for the two-reader merges, 2.8 points; 53 for the three-reader merges, 5.1 points). It assumes the kept line is as sound as the reader's version, which no judge has checked; it is an estimate.

So the third reader adds about 4 points after merging (about 50% to about 54%) for $3.90 more, about $1 a point. That is about the rate at which the second reader paid its way before merging (sm1 alone 46% for $14.85; with hm1 51% for $19.16). On this trial the second Haiku earns its place. Two cautions: each arm ran once, and the second Haiku was the lean reader, which did better than the ordinary Haiku readers (28% against 19% to 23%) and may have been lucky. Under the new S11 every reader is lean, so the house standard would use the same kind of reader the trial did.

What the merges still lose is small and of one kind: acts a document mentions in passing (a resolution, a roundup, an announcement, a telephone call), which the merger folded into the entry for the document's own act. The merger brief's new step 3 (the kept line must tell every unit the dropped entry told) is aimed at exactly this.

## The writing: what the trial did not measure, and a sample for the owner (Dec. 18, 2026)

You ruled that two readers, Sonnet and Haiku, with no audit, stays the standard ("No, it seems like two readers, Sonnet and Haiku, and no audit is the safer default."), and that you want qualitative sampling. You adopted the Sonnet reader and Opus audit partly on the impression that Sonnet alone wrote worse: to the house style, and in lucid, dense, compact prose with a perceptive choice of detail.

The trial did not measure that. Its judges asked whether an entry tells a real act, with the right date and the right facts; not how well it is written.

One figure bears on it, from a comparison of the Sonnet reader's patches (arm so) with the same patches after the Opus audit, by entry id, on the three lists: the audit left the line (`c`) as Sonnet wrote it in 386 of 465 entries (83%). It changed 79, and rewrote 25 of them heavily (under 80% alike); it added 100 entries of its own. So under the old standard most of what a reader of the calendar sees was Sonnet's prose already. The audit's gain, where there was one, was in what it added and corrected, not in the prose. Whether its 79 changes were better writing is a question for you.

A sample, on one page like the questionnaire, each pair shown blind and in random order, you choosing the better line or "the same", with a note if you like:

1. The audit's changes: 20 of the 79 lines the Opus audit changed, before and after. Did the audit improve the writing?
2. Sonnet against Haiku: 20 acts both separate readers entered (sm1 and hm1), the two lines side by side. Is the Haiku reader's writing worse, and how?
3. What the merge keeps: 10 acts from the two-reader merges, the merged line beside the two readers' lines. The trial's mergers often kept the longest line; the new merger brief keeps differing facts as a Check. Does the merge keep the better writing?

About 50 pairs, a script's work and no agent; nothing spent but your time. The default, under S2, is not to build it until you say so.

Built on your word ("Please do.", Dec. 18, about 3:30 p.m.): the page "September 1961: which line is better written" (https://claude.ai/artifact/DTvdYdFqhbqVdBLnNXWGzE), 50 items (20 audit, 20 readers, 10 merge), drawn by `tools/workflow/modeltrial_writing.py` (seed 1961) from the acts the judges found real. Words one version has and another lacks are shaded. The key (which run wrote which letter) is in `notes/model-trial/ref/writing/key.tsv`; do not open it before you answer. Of the ten merge items, eight show two versions, because the merge kept one reader's line as it stood.

### What you chose (Dec. 18, 2026)

You answered 49 of the 50 items (the page's rows, unblinded by `modeltrial_writing.py owner` into `notes/model-trial/ref/writing/answers-owner.tsv`). The one left: a line that follows another, which you said cannot be judged without its neighbours.

- **The audit's changes.** You preferred the line after the Opus audit 12 times, the Sonnet reader's line 6 times, and called one the same. So where the audit changed a line it usually improved it; but it changed only 79 of 465 lines (17%), so it improved the writing of roughly one line in nine.
- **Sonnet against Haiku.** On the 20 reader pairs, Sonnet 10 and Haiku 10. On the merge items, Haiku's line 6 times and Sonnet's 4. In all, Haiku 16 and Sonnet 14 of 30: no sign that the Haiku reader writes worse.
- **What the merge keeps.** In 8 of the 10 merge items the merge kept the Sonnet reader's line as it stood (the Sonnet patch is merged first, and `combine` keeps the earlier entry); in the other two it wrote a third line. You preferred the line the merge kept 3 times in 10. The merge does not choose the better writing; it keeps Sonnet's.

Your notes, in short: a document's numbers (telegram numbers) in the line are disfavoured detail; lead with the subject of interest, not the primary actor, where the actor is someone the reader will not know; keep the source's voice where it serves; avoid phrasing that sounds like the model ("Logistics is the ceiling:"); a bare telegraphic line can become opaque without its object ("to the U.N. General Assembly"); and attributions belong in the line.

### Telegram numbers in the line

The rule is in force: C9 [e0be] on main says "A document's form and number (telegram 18, airgram A-2), its classification, its file and its transmission go in the cite, never in the line." It was C8 [4023] before the revision of Dec. 17; it was not dropped. No brief repeats it; readers read `rules/content.md` whole.

But nothing enforces it, and the audit was what caught it. Lines naming a telegram or cable by number, by run, on the three lists (a pattern search over `c`): Sonnet reader (so) 19 of 470 (4%), the same after the Opus audit 7 of 565 (1%); sm1 31 of 511 (6%); hm1 37 of 273 (14%); the lean Haiku reader hl 14 of 320 (4%); the two-reader merges 37 of 534 (7%). With no audit, about one merged line in fifteen would carry one.

The trial's scores were not rated against this: the judges asked only whether a line tells a real act with the right date and facts, so a telegram number neither lowered nor raised a score. By the same token, the audit's improvements to the writing earned it nothing in the scores; this sample is the only measure of them.

A fix that needs no agent: a check in `./bib patch-check` (an error, so no patch with one is merged) and `./bib check` (a warning on entries already in) for a document's form and number in `c`, with the pattern above. A merger, or the reader before it, then moves the number to the cite. This changes a tool, not a rule; it waits for your word.

### A merger told to keep the better-written line (Dec. 18, 2026)

On your word ("Please do. Immediate."): list 2 merged again from the same two readings (sm1, then hm1) by a lean Sonnet merger, its assignment adding that where two patches enter the same act it should not let the order choose the line, but keep the better-written one by `rules/content.md` and work in what the other adds (arm mw, `tools/workflow/modeltrial.py`). The merge cost $0.96 and its 23 new judge items $0.39 (`notes/runs.tsv`).

The instruction barely took. Of 173 merged entries, the merger kept the Sonnet reader's line in 161 (the ordinary merge, mg: 164); it took the Haiku reader's line once; the two merges differ on 17 lines. Its report says it combined 47 pairs into the Sonnet reader's entries "because c's lines were the fuller ones": it read "better-written" as "longer", where in your sample you preferred the merged (Sonnet) line 3 times in 10. Soundness is unchanged: on list 2, 41% of the real acts have a sound entry after this merge, 42% after mg (`modeltrial_score.py coverage --sonnet`).

The 17 lines where the two merges differ are on a page for you, blind, as before: "September 1961, list 2: which merged line is better written" (https://claude.ai/artifact/P2vDV9i1dFsnzHTYZTYdSh; items and key in `notes/model-trial/ref/writing-mw/`). The default, under S2: no change to the merger brief.

What you chose (all 17 answered; unblinded by `modeltrial_writing.py owner FILE --mw` into `notes/model-trial/ref/writing-mw/answers-owner.tsv`): the line of the merger told to keep the better-written line 10 times, the ordinary merge's 7. So where the instruction changed a line it improved it a little more often than not; but it changed 17 lines of 173, so it improved about three lines net in 173. One note: the line "The first-generation ICBM force was kept small by choice in 1960–61, the propaganda overstating it." belongs immediately before "Soviet readiness is normal," (the day's order; a trial merge, not the calendar, so nothing is changed).

The default stands: no change to the merger brief. Telling the merger to choose did little because it barely chose; a gain worth having would take a merger that weighs both lines every time, which this instruction did not get.
