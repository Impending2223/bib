# Merge of inbox/2026-12-16-frus-1961-09-5-v.yaml (tree t-5)

- Merged: the one patch (patch-check 0 errors; leaveouts.py: 0 lines with no ground C1 allows). Run's people rows in sources/people.yaml reviewed: new surnames only (Arango, Djerdja, Kasterer, Bocheley-Davidson ...).
- Entries: added about 90 calendar entries in lists/cal/ (almost all 1961-09, a few for Aug.-Oct.); changes to earlier entries as the patch made them.
- Flags: the merge wrote 88 duplicate flags (all in lists/cal/196109.yaml, no field conflicts). Each read against the entries it named: all tell distinct units (own actor, day or substance: separate sittings of the Sept. 15 Foreign Ministers' conference, separate Congo telegrams and calls, each Sept. 14-16 report adding its own substance). All settled "keep" (C8); flag blocks removed from the file by script, as `resolve --take keep` takes 23 s each. No combine; no cite or sentence dropped.
- Leads copied to notes/leads.md; the run had no press lines.
- Fixed: nine witness rows in inbox/witnesses/2026-12-16-frus-1961-09-5-v.yaml had kinds not in witnesses.KINDS (check errors); mapped appointment book/journal -> diary, draft -> manuscript, summary -> report, despatch/message -> letter, briefing -> memorandum.
- `./bib check`: 0 errors. Not built, not committed.
- Disregarded under C1: nothing.
- Left for session: a check takes ~4 min and a merge ~5 min in this tree; the patch file shows "AD" in git (archived by merge; commit the archive).
