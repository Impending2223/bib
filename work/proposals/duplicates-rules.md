# Duplicates: rule proposals from the trial

Asked for by the owner on Dec. 17, 2026 ("Can you give me the rule revision proposals now?", `rules/owner-words/2026-12.md`), after the duplicate trials on FRUS March 1961 (`notes/dupes-trial/README.md`). Nothing here changes a rule until the owner rules. Each proposal is drawn from the owner's rulings on 148 pairs of the trial (`notes/dupes-trial/owner/answers.tsv`, `quest-answers.tsv`), and from the points on which the judges found the rules hard to apply. The wording is the session's; the owner has not yet seen or approved any of it. Each proposal stands alone, and the owner can take any of them and leave the rest. The changes shown as diffs against the rules as they stand: `notes/dupes-trial/rule-diffs.md`.

## 1. The reported act (C1, C5, C7)

What the trial showed. The audits added most of the duplicates. They split out of a sitting, as "By Mar. X" entries, the acts and remarks reported at it, because C1 [c6d6] says every remark or opinion a source dates is an entry, and C5 [5070], "A report", says each act a report tells is an entry of its own. In the owner's rulings most of those are items of the sitting. Where the owner said a reported act could stand on its own or be folded in, either is right and neither is a fault.

Proposed, in C7 [42d6], after "A sitting (an NSC meeting, a session, a conference) is one entry, whose line names every item, speech or statement made at it.": "An act done elsewhere or earlier and reported at a sitting (told, relayed or read out there) is an item of the sitting, in its line or as a part, unless it is a discrete act: one with its own occasion, its own actor and its own substance, told with enough particulars that a reader could tell whether another entry is the same act (a named meeting between named people, a dateable proposal tabled at a conference, a promise one government made another). A discrete act may have an entry of its own or be folded into the sitting as an item, with its teller named; either is right, and neither is a fault for the audit or the merge. A speaker's views, reading or understanding; a government's position, plans, intentions or course of conduct as its spokesman gives them; vague indications or suggestions; a sub-point of the matter discussed: these are items of the sitting, never entries of their own."

Proposed, in C1, after "is an entry (C5, C6)": "; an item of a sitting (C7) is entered in the sitting's line or as a part of it, and that is its entry".

Proposed, in C5, "A report", at its end: "A report given at a sitting follows C7 on reported acts."

## 2. Thin reports (C8)

What the trial showed. In the questionnaire the owner merged a bare report, thin and made at about the same time, into the act it reports, and kept apart a report and an act where each was recorded richly. An undated intention went with the sitting where it was expressed. An appendix got no entry for being an appendix.

Proposed, in C8 [4023], after "One that adds substance of its own is an entry.": "So too a report of an act: one that tells no more than the act's own entry, made at about the same time, is cited on that entry, not entered; one that adds substance of its own is an entry, linked to the act by `follows:`. An intention or plan with no date of its own is entered with the sitting or record where it was expressed. An appendix or enclosure is no entry for being one; what it records is entered by these rules."

## 3. The passing mention (C7)

What the trial showed. Many pairs turned on a clause in one entry that names another entry's act. The owner ruled that a clause naming the act, even with its gist or the speaker's view of it, does not repeat it.

Proposed, in C7, after the sentence on `follows:`: "A clause in one entry's line that names or refers to the act another entry records, even with its gist or the speaker's view of it, does not repeat that act: both entries stand, linked by `follows:`. A line that gives the substance of another entry's act (what was decided, proposed, said or done, in its particulars) repeats it: trim it to a mention, or fold the two."

## 4. Whose account (C27, and the auditor's brief)

What the trial showed. In more than a dozen of the owner's notes the fault was not that an item stood apart but that it was stated as plain fact when it was someone's report ("a 'Fanfani observes' or something like it"; "more clearly given in the entry as McCloy's report than discrete fact"; "'Kennedy looks forward to it' needs more particular attribution").

Proposed, in C27 [ee3a], at its end: "What someone reports at a sitting, or in a record, is given as their report ('Ayub tells Harriman', 'McCloy reports'), never as plain fact, whether it stands as an item of the sitting or as an entry of its own." And in `rules/briefs/auditor.md`, among the checks: "Every reported act or view says whose report it is (C27)."

## 5. A "perhaps:" lead (a new field)

The owner's own idea (Dec. 16, night): a pointer between two entries that may record one act or overlap, which neither the reader nor the auditor could settle from the source in hand. It is weaker than `follows:`.

Proposed: a field `perhaps: [id]`, written by a reader, auditor or merger instead of a guess. `./bib find -t perhaps` lists them. A later reader who reads the other entry's source settles it: `combine`, `follows:`, or the lead is taken out. It is never a fault for the audit, and `./bib dupes` and the merge flag do not raise a pair joined by it. Ruled by the owner, Dec. 17, 2026: the build prints it on the pages ("put perhaps: on the pages"), both ways, as "Perhaps Mar. 4" beside the "See" links. Tools to change: the entry schema, `./bib check`, `./bib dupes`, the merge flag, with tests.

## 6. A participant's memorandum of a meeting (C8)

What the trial showed. McGhee's memorandum on the Congo (pairs 1189, 2994, 3354), which FRUS calls "McGhee's record of the meeting", written by a participant for his principal. C8 says minutes and a memorandum of conversation are the meeting's entry, and a debrief or report made afterwards to others is an entry of its own. This memorandum is both.

Ruled by the owner, Dec. 17, 2026: option (a) ("Take option (a) for McGhee"). The choice was between (a): "A memorandum of a meeting by one who was there, for the file or for his principal, is the meeting's record and the meeting's entry, though written afterwards; a report to others that adds argument or recommendation of its own is an entry of its own." Or (b): "Any memorandum addressed to one who was not at the meeting is a report of it, and an entry of its own." The session's advice is (a): it keeps one entry where FRUS sees one record.

## 7. Not rules: the trial's own decisions

The arms: adopt arm C. Amended Dec. 17, 2026, on the owner's word; this paragraph first recommended arm A, the brief as it stands, and that advice is withdrawn.

Why C. C7 [42d6] already tells the reader to run `./bib dupes` on each entry before adding it and to compare it with the entries the list gives; arm A's brief says the same. In the trials A's readers ran it two to four times over the whole patch and did not act on the pairs it ranked high. Arm C is that rule enforced: the reader runs `./bib dupes <id>` on each entry and compares before writing the add, and `./bib patch-check` refuses an add on which it was not run. Every test in proposals 1 to 5 is a judgment made on a new entry against an old one (a discrete act or an item of a sitting already entered; a mention or a repetition; a thin report or one with substance; a pair for a `perhaps:` lead), and C makes it at the moment of writing, with the nearby entries in view. B checks only at the end; A leaves it to the reader.

What the trial shows, and does not. The count does not tell A and C apart; the case for C rests on the rules and on cost. Entries to fold to leave no duplicate, per 100 entries (`notes/dupes-trial/tally.tsv`): after the reader, A 2.1 (9 in 428), B 5.0 (23 in 458), C 2.5 (10 in 396); after the audit, A 3.3 (19 in 568), B 6.1 (41 in 668), C 3.2 (20 in 618). Duplicate pairs: after the reader A 12, B 42, C 23; after the audit A 54, B 103, C 59. B's excess is mostly its list 5; without it B stands at 3.6 after the reader and 3.4 after the audit. The error on these counts is larger than the differences: of a random 1,000 pairs the Haiku screen passed as distinct, the judges found 4 duplicates, which puts the screen's misses at about 110 duplicate pairs (30 to 280 at 95 per cent) against 293 counted over all six stages. Measure 2, the joins made wrongly, was not done.

Cost, in dollars, from each run's transcript (a run's own sub-agents may not be counted): readers, three lists, A 17.50, B 16.03, C 16.85; audits A 41.92, B 37.78, C 43.44; in all A 59.42, B 53.81, C 60.29. Per entry the reader wrote, A 0.041, B 0.035, C 0.043; per entry of the audited patch, reader and audit together, A 0.105, B 0.081, C 0.098. The spread between one arm's lists (A's audits 8.66 to 18.98, C's 10.99 to 16.55) is wider than the spread between arms. C's readers' reports show the check at work: on list 1, 150 runs of `./bib dupes` logged and 5 duplicates folded; on list 3, 2 claims released. The check proves only that `./bib dupes` was run, not that the comparison was made.

To carry it out, once the owner rules: `rules/briefs/reader.md` takes the per-entry step of `notes/dupes-trial/briefs/reader-C.md`; the shared inbox holds `inbox/.require-dupes`, which turns on the refusal in `tools/bib/patchcheck.py` (STYLE 17); the auditor's brief is unchanged. In the trial the mark was taken out before each audit; in the shared inbox it would check the auditor's adds too, as C7 asks, which the trial did not test.

The merge of arm A's audited patches waits on proposal 1. If it is taken, the merger folds the split-out items the rule makes items of the sitting, and leaves discrete acts as they stand.

The Haiku screen, if used again, starts a fresh context for each sheet: most of its requests went over Haiku's 100,000-token step and paid five times the lower rate.
