# The duplicate trials, FRUS March 1961

Run on the owner's order of Dec. 16, 2026 (`rules/owner-words/2026-12.md`, "about 9:45 a.m."): after working hours, on the next FRUS batches, two trials A/B against the baseline, the reader and auditor briefs as they stand in `rules/briefs/` (trial A's new way, made the baseline on Dec. 16). Written before the runs began, so that what is measured is fixed before any result is seen. No threshold is fixed: the arms' results go to the owner side by side (the owner, Dec. 16: the rule for passing is not set in advance).

## The arms

- A, the baseline: `rules/briefs/reader.md` as it stands. Its step 2 already says to run `./bib dupes` on each event before adding it; in trial A the readers ran it two to four times, on the whole patch, and did not act on the pairs it ranked high.
- B, duplicates caught at reading: `briefs/reader-B.md`. The baseline, and before handing in the reader runs `./bib dupes` on its whole patch and settles every pair scored 4 or over by C7 and C8, listing the pairs it keeps apart, with a line on why.
- C, `./bib dupes` forced: `briefs/reader-C.md`. The reader claims each new entry, runs `./bib dupes <id>` on it alone, and compares before writing the add. The arm's worktree holds `inbox/.require-dupes`, and `./bib patch-check` refuses an add on which that was not run (`tools/bib/dupes.py` STYLE 8; `tools/bib/patchcheck.py` STYLE 17). The mark is taken out before the audit.

Every arm's audit has the auditor brief as it stands (`rules/briefs/auditor.md`), and its assignment does not say which arm it audits.

## The design

- The lists: `notes/frus-reading/1961-03-1.tsv` (34 documents, Mar. 1-6), `-3.tsv` (32, Mar. 11-15) and `-5.tsv` (32, Mar. 21-25), one in each third of the month. Every arm reads all three. In trial A each arm read lists of its own, and the lists differed more than the arms did.
- Each arm works in a git worktree of its own (`.claude/worktrees/dup-A`, `-B`, `-C`), with its own inbox and ledger, so that no arm sees, or borrows from, another's patches on the same days.
- Each reader's patch is copied before its audit (`notes/dupes-trial/patches/`).
- The arms run list by list, the three readers of a list at once; each audit starts when its reader ends.
- No arm's patch is merged until the judging below is done. Then arm A's audited patches, with the duplicates the judging finds set right, are merged as March's entries for those days. That choice is made now, before the results, so that the results do not choose it.

## What is measured

1. Duplicates left: in each reader's patch and in each audited patch, the pairs (a new entry with an entry of the tree, or two new entries) that record one act under C7 and C8, and the items of one sitting left unlinked. The candidates are every pair `./bib dupes` lists at a score of 3 or over for the patch's adds, and the merge flag's pairs (`tools/bib/nouns.py` `same_matter`). Each candidate is judged apart by two judges, one Sonnet and one Opus, who are not told the arm and answer the same questions of the source (the same act? an item of the same sitting? two acts?). Where they agree, their answer stands. Where they differ, and a random twenty where they agree, go to the owner as a questionnaire; the owner's answers settle those pairs and show how far each judge can be trusted (work/proposals/model-trials.md, section 4).

   Amended Dec. 16, evening, on the owner's word, before any pair was judged (`rules/owner-words/2026-12.md`): the candidates came to about 20,000 pairs for lists 1 and 3 and will be about 30,000 with list 5, and two judges on every one would have cost about $1,000. So a screen comes first. Haiku reads every candidate pair, from the same sheets, with the matching test's third question (`notes/workflow-trial.md`, "The matching-pass test, third question"; it raised 148 of the 152 pairs that `combine` had joined). The two judges then read every pair the screen calls `same`, `part`, `told` or `unsure`, and a random thousand (seed 1961, drawn from all arms together) of those it calls `distinct`. A pair the screen calls distinct and the sample does not take counts as distinct; the share of the sample the judges find to be one act gives the screen's misses, and an estimate of the duplicates each arm's count leaves out. Sheets and screen verdicts: `notes/dupes-trial/screen/` (lists 1 and 3 screened first, while list 5 was still being read; list 5 after). The candidates of a patch are counted against the tree, the other waiting patches and itself, not against the trial's other patches (`tools/workflow/dupetrial.py`, STYLE 1).
   Amended Dec. 16, later, on the owner's word, after the two judges' pilot on one sheet and before the rest was judged: the judges decide from the two entries, not from FRUS (they count what each arm leaves for the merge; a pair they call unsure is looked up at the end). In the pilot, 21 of the 23 pairs on which the judges split on duplicate or not were an act done elsewhere and reported at a meeting, entered on its own, beside the meeting or another of its items: one judge counted it an item of the meeting, the other an act of its own, and C7 and C8 do not say. Such a pair gets a verdict of its own, `heard`, counted apart from `same`, `part` and `told` in the results; the owner rules on it with the results in hand.
   Amended Dec. 16, night, on the owner's word, after the judging (`rules/owner-words/2026-12.md`): the judges' sheets did not show `part_of` or `follows`, and 917 of the 3,600 pairs are joined by them (`notes/dupes-trial/judge/links.tsv`); those count as not duplicates, as the brief's rule on links has it, save 11 where both judges found the same act or one telling the other, which go to the owner. The meeting question and the passing-mention question (a clause that names another entry's act without its substance) the owner rules on from a sample: `notes/dupes-trial/owner/`.
   Amended Dec. 17, about 11:30 a.m., on the owner's word ("Start them now. Immediate."), after the owner's 70 answers (`notes/dupes-trial/owner/answers.tsv`): one Opus judge at a time applies the owner's rules on the reported act and the passing mention, with the owner's answers as worked examples, to the 718 pairs, not joined by a field, that a judge called `heard` or `told` or on which the judges split over those questions (`notes/dupes-trial/rejudge/main-*`; verdicts `same`, `item` and `tells` count as duplicates, `act`, `names` and `distinct` do not). Before its verdicts are used, two calibration judges each rule on half the owner's 70 with the other half as examples (`rejudge/cal-*`); their agreement with the owner is reported beside the results, with no pass mark. The 27 pairs that turn on a fact are looked up in FRUS (`notes/dupes-trial/lookup/`). The rest go to the owner as a questionnaire: the 47 splits on other grounds, the 11 joined pairs, and 20 agreed pairs drawn at random (`owner/quest.html`). The routing: `tools/workflow/dupetrial.py`, STYLE 9.
2. Joins made wrongly: of the cites and additions each arm made to entries already in the tree, a random sample of twenty an arm, judged the same way: does the entry record the act the page gives?
3. Pairs left unsettled: how many pairs scored 4 or over each reader's patch still holds when handed in.
4. Cost: each reader and each audit in dollars (`tools/workflow/usage.py` as corrected Dec. 16 by the session "Model trials"), and the cost of each new entry.
5. The audit's share: entries the audit added, and duplicates it struck.

How likely the measures are to tell the arms apart: in trial A each way left two to five duplicates over three lists. A difference of that size on three lists cannot be told from chance. Measures 3 and 4 are counted on every pair and every run, and will show more; measure 1 will show only a large difference.

## Results (Dec. 17, 2026)

Written on the owner's word ("Please do. Immediate.", `rules/owner-words/2026-12.md`), for the owner's verdict. No threshold was fixed beforehand and none is applied here. The figures come from `tools/workflow/dupetrial.py` (`tally`, STYLE 10) and are kept in `notes/dupes-trial/tally.tsv`.

### How the pairs were settled

30,331 candidate pairs. The Haiku screen raised 2,600 and called 27,731 distinct. The Sonnet and Opus judges read the 2,600 and a random 1,000 of the 27,731. The owner then ruled on 148 pairs: 70 on the two open questions (`owner/answers.tsv`) and 78 in the questionnaire (`owner/quest-answers.tsv`). On the owner's rules, one Opus judge at a time read the 718 pairs that turned on the reported act or the passing mention. Two calibration judges, each ruling on half the owner's 70 with the other half as examples, agreed with the owner on duplicate or not on 58 of the 70; the first judges had agreed with the owner on 40 (Sonnet) and 30 (Opus). Ten of the twelve misses are pairs the owner had called either way. The 27 pairs that turned on a fact were looked up in FRUS (`lookup/verdicts.tsv`): 8 one act, 18 not, 1 unsure, and no entry found wrong.

The order in which the answers count, first to last: the owner's rulings; the joined pairs (`part_of`, `follows`) as not duplicates; the FRUS lookups; the new judging; and last the first judges, where they agree. Where nothing settles a pair it is left open. Of the pairs judged, 3,309 are not duplicates, 267 are, and 24 are open.

On the 20 agreed pairs drawn at random for the questionnaire the owner sided with the judges on 19. Of the 11 joined pairs both judges had called one act, the owner called 5 duplicates; the rule that joined pairs count as not duplicates was left as it stands, and those 5 count as duplicates here, by the order above.

### Measure 1, duplicates left

Pairs count every duplicate pair. One entry split out of a sitting can pair with each item of that sitting, so the pair count runs high where that happens. "To fold" is the number of entries that would have to be folded into others to leave no duplicate pair (a greedy count, `fold`), which is the nearer measure of the work a duplicate leaves for the merge.

| Arm, stage | Entries | Duplicate pairs | Open | To fold | To fold per 100 entries |
|---|---|---|---|---|---|
| A, reader | 428 | 12 | 3 | 9 | 2.1 |
| A, audited | 568 | 54 | 7 | 19 | 3.3 |
| B, reader | 458 | 42 | 4 | 23 | 5.0 |
| B, audited | 668 | 103 | 4 | 41 | 6.1 |
| C, reader | 396 | 23 | 2 | 10 | 2.5 |
| C, audited | 618 | 59 | 7 | 20 | 3.2 |

By list (to fold, reader then audited): A 2 and 7, 5 and 5, 2 and 7; B 8 and 9, 2 and 5, 13 and 27; C 1 and 8, 2 and 8, 7 and 4. Arm B's higher count is mostly list 5: without it, B's reader patches leave 10 to fold in 278 entries (3.6 per 100) and its audited patches 14 in 412 (3.4 per 100), about where A and C stand.

The screen's misses. Of the random 1,000 pairs the screen called distinct, the judges found 4 duplicates and 1 open. At that rate the screen missed about 110 duplicate pairs among its 27,731, and on a sample of four the range is wide: 30 to 280 at 95 per cent. The four are too few to say which arms the misses fall in. Against the 293 duplicate pairs counted over all six stages, that is a tenth to nearly as many again, about two-fifths at the likeliest rate, and the differences between the arms are smaller than that uncertainty.

### Measure 2, joins made wrongly

Not done. The sample of twenty joins an arm has not been drawn.

### Measure 3, pairs left unsettled

Pairs scored 4 or over by `./bib dupes` in each reader's patch when handed in, lists 1, 3 and 5: A 903, 753 and 449 (2,105); B 962, 524 and 1,035 (2,521); C 697, 595 and 754 (2,046). These say nothing about duplicates: almost all such pairs are distinct, and the score of 4 is too loose to count by. Nor do they say which pairs were left unsettled: B's reader settled its pairs by listing those it kept apart, which leaves them in the count, and the other arms were not asked to list theirs.

### Measure 4, cost

Each run, from its transcript (`usage_new.py`; a run's own sub-agents may not be counted), in dollars, reader then audit:

| Arm | List 1 | List 3 | List 5 | Readers | Audits | In all | Per reader entry | Per audited entry |
|---|---|---|---|---|---|---|---|---|
| A | 7.03, 18.98 | 4.59, 14.28 | 5.88, 8.66 | 17.50 | 41.92 | 59.42 | 0.041 | 0.105 |
| B | 4.56, 17.31 | 5.67, 8.97 | 5.80, 11.50 | 16.03 | 37.78 | 53.81 | 0.035 | 0.081 |
| C | 6.28, 15.90 | 4.45, 10.99 | 6.12, 16.55 | 16.85 | 43.44 | 60.29 | 0.043 | 0.098 |

The differences between the arms are within the differences between lists in one arm. "Per audited entry" is the reader and the audit together over the audited patch's entries.

The judging cost more than the nine runs did: the Haiku screen $80.28 (123 agents), the first judges about $77, the sorters $4.24, and the new judging with the lookups $19.37, about $181 against $173.52 for the runs. Most of the screen's requests went over Haiku 5.5's 100,000-token step and paid the higher card, five times the lower: a screen agent kept its sheets in one context and it grew past the step. A screen run again should start a fresh context for each sheet.

### Measure 5, the audit's share

Entries the audit added: A 140, B 210, C 222. Of the reader's duplicate pairs, the audit took away A 7, B 27, C 13.

The audit also brought most of the duplicates. 186 duplicate pairs are found only in the audited patches (`auditonly.tsv`): A 49, B 88, C 49. In 165 of them one entry was added by the audit (A 42, B 79, C 44). Most are "By Mar. X" entries the audit split out of a sitting, as C1 [c6d6] and C5 [5070] tell it to (every remark a source dates is an entry; each act a report tells is an entry of its own). Under the owner's rulings in this trial, a reported act that is not discrete, and a view or position, is an item of the sitting, so those split-out entries count as duplicates. The content rules and the owner's rulings pull different ways here, and the audits followed the rules. Until that is settled, the audited counts measure that disagreement as much as any arm.

### What weakens the results

The new judges' brief mapped "wouldn't mind folding" to `act`, against the owner's ruling at M16 (pair 3441), and judges gave `act` on 3441, 2842 and 2060 against the owner. The owner's own rulings override those pairs, but pairs like them may lean toward `act`, so toward fewer duplicates.

Some of the owner's rulings pull different ways, and the judges said so: studies under way on Formosa ruled an act of its own (1358) and studies of Pakistan ruled an item (2533); the French Ambassador at M4 against M7 and M23. A judge applying the rules had to pick one.

Whether McGhee's memorandum on the Congo (pairs 1189, 2994 and 3354) is a report written afterwards, so not a duplicate, or the meeting's record under C8 [4023], so a duplicate, is not settled; FRUS calls it "McGhee's record of the meeting". Those pairs are counted by the lookup's verdict.

The three arms gave ids on their own, so one id names different entries in different arms. Candidates were counted only within an arm, but the screen agents' notes on pairs beyond their own were mostly confused by this and were set aside.

The first judges' sheets did not show `part_of` or `follows`, and some long sheet lines were cut off when read; the joined pairs were settled afterwards by the owner's ruling. Three Opus judges saw a few rows of another judge's verdicts when they listed the folder; none said it changed a verdict.

Measure 1 can show only a large difference, as the design said. The differences here are smaller than the screen's misses alone could make up.

### Left for the owner

The verdict on the arms. Then, if the owner wishes, rules from what the trial showed: the reported act and the item; bare reports and richness; whose account an entry is, checked in the audit; a "perhaps:" lead between entries that may be one; the conflict above between C1 and C5 and the owner's rulings; and McGhee's memorandum under C8. Measure 2, if wanted. Arm A's audited patches are to be merged with their duplicates set right, as the design fixed; that waits for the owner's ruling on the audit's split-out entries.
