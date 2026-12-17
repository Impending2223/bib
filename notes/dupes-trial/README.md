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
2. Joins made wrongly: of the cites and additions each arm made to entries already in the tree, a random sample of twenty an arm, judged the same way: does the entry record the act the page gives?
3. Pairs left unsettled: how many pairs scored 4 or over each reader's patch still holds when handed in.
4. Cost: each reader and each audit in dollars (`tools/workflow/usage.py` as corrected Dec. 16 by the session "Model trials"), and the cost of each new entry.
5. The audit's share: entries the audit added, and duplicates it struck.

How likely the measures are to tell the arms apart: in trial A each way left two to five duplicates over three lists. A difference of that size on three lists cannot be told from chance. Measures 3 and 4 are counted on every pair and every run, and will show more; measure 1 will show only a large difference.
