# Duplicates: rule proposals from the trial

Asked for by the owner on Dec. 17, 2026 ("Can you give me the rule revision proposals now?", `rules/owner-words/2026-12.md`), after the duplicate trials on FRUS March 1961 (`notes/dupes-trial/README.md`). Nothing here changes a rule until the owner rules. Each proposal is drawn from the owner's rulings on 148 pairs of the trial (`notes/dupes-trial/owner/answers.tsv`, `quest-answers.tsv`), and from the points on which the judges found the rules hard to apply. The wording is the session's; the owner has not yet seen or approved any of it. Each proposal stands alone, and the owner can take any of them and leave the rest.

## 1. The reported act (C1, C5, C7)

What the trial showed. The audits added most of the duplicates. They split out of a sitting, as "By Mar. X" entries, the acts and remarks reported at it, because C1 [c6d6] says every remark or opinion a source dates is an entry, and C5 [5070], "A report", says each act a report tells is an entry of its own. In the owner's rulings most of those are items of the sitting. Where the owner said a reported act could stand on its own or be folded in, either is right and neither is a fault.

Proposed, in C7 [42d6], after "A sitting (an NSC meeting, a session, a conference) is one entry, whose line names every item, speech or statement made at it.": "An act done elsewhere or earlier and reported at a sitting (told, relayed or read out there) is an item of the sitting, in its line or as a part, unless it is a discrete act: one with its own occasion, its own actor and its own substance, told with enough particulars that a reader could tell whether another entry is the same act (a named meeting between named people, a dated proposal tabled at a conference, a promise one government made another). A discrete act may have an entry of its own or be folded into the sitting as an item, with its teller named; either is right, and neither is a fault for the audit or the merge. A speaker's views, reading or understanding; a government's position, plans, intentions or course of conduct as its spokesman gives them; vague indications or suggestions; a sub-point of the matter discussed: these are items of the sitting, never entries of their own."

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

Proposed: a field `perhaps: [id]`, written by a reader, auditor or merger instead of a guess. `./bib find -t perhaps` lists them. A later reader who reads the other entry's source settles it: `combine`, `follows:`, or the lead is taken out. It is never a fault for the audit, and `./bib dupes` and the merge flag do not raise a pair joined by it. For the owner: should the build print it (as "Compare Mar. 4", both ways) or keep it out of the pages? The session's advice is to keep it out until settled. Tools to change: the entry schema, `./bib check`, `./bib dupes`, the merge flag, with tests.

## 6. A participant's memorandum of a meeting (C8)

What the trial showed. McGhee's memorandum on the Congo (pairs 1189, 2994, 3354), which FRUS calls "McGhee's record of the meeting", written by a participant for his principal. C8 says minutes and a memorandum of conversation are the meeting's entry, and a debrief or report made afterwards to others is an entry of its own. This memorandum is both.

For the owner to choose. Either (a): "A memorandum of a meeting by one who was there, for the file or for his principal, is the meeting's record and the meeting's entry, though written afterwards; a report to others that adds argument or recommendation of its own is an entry of its own." Or (b): "Any memorandum addressed to one who was not at the meeting is a report of it, and an entry of its own." The session's advice is (a): it keeps one entry where FRUS sees one record.

## 7. Not rules: the trial's own decisions

The arms: keep the reader's brief as it stands (arm A). Neither change left fewer duplicates or cost less. Arm C's check that refuses a patch is taken out of `tools/bib/patchcheck.py` with its tests, or kept switched off; the session's advice is to keep it, off, since it costs nothing unused.

The merge of arm A's audited patches waits on proposal 1. If it is taken, the merger folds the split-out items the rule makes items of the sitting, and leaves discrete acts as they stand.

The Haiku screen, if used again, starts a fresh context for each sheet: most of its requests went over Haiku's 100,000-token step and paid five times the lower rate.
