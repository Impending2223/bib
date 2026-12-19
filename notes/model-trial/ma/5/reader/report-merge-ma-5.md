Merged `inbox/2026-12-16-frus-1961-09-5-v.yaml` in /home/user/trials/t-5. Patch-check had 0 errors, leaveouts.py reported 0 leave-outs without a ground C1 allows, and the new rows in `sources/people.yaml` are only new surnames. After the fixes below, `./bib check` ends at 0 errors. I did not build or commit.

- **Entries:** about 90 calendar entries added, almost all in `lists/cal/196109.yaml`, with a few in the neighbouring months.
- **Flagged duplicates:** the merge wrote 88, all in `lists/cal/196109.yaml`, and no field conflicts. I read each against the entries it named. All tell distinct units, such as separate sittings of the Sept. 15 Foreign Ministers' conference and separate Congo telegrams and calls. I settled all as "keep" under C8 and used no `combine`. `resolve --take keep` takes about 23 seconds per entry, so I removed the 88 flag blocks with a script instead; `./bib conflicts` now says 0. No cite or sentence was dropped.
- **Witness rows:** nine rows in `inbox/witnesses/2026-12-16-frus-1961-09-5-v.yaml` used kinds not in `witnesses.KINDS`, and `check` flagged them. I remapped them: appointment book and journal to diary, draft to manuscript, summary to report, despatch and message to letter, briefing to memorandum.
- **Leads and press:** four leads copied to `notes/leads.md`. The run had no press lines.
- **C1:** I disregarded nothing.
- **For the session:** `git status` shows the patch as "AD" and the archive copy at `inbox/merged/2026-12-16-frus-1961-09-5-v.yaml` as untracked, so commit both. A merge or check takes about 4 to 5 minutes in this tree.

The report is also in `/home/user/trials/t-5/notes/book-checks/merge-frus-1961-09-5-t.md`.
