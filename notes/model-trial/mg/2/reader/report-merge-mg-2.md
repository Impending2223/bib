Both patches are merged in /home/user/trials/z-2, c first and then b. `./bib check` ends at 0 errors and `./bib conflicts` shows 0. I did not build, commit or push. The report is also in `/home/user/trials/z-2/notes/book-checks/merge-frus-1961-09-2-z.md`.

**Setup problems.** Neither patch passed patch-check as handed over.
- **Ledger:** b's ledger claims were under ids its patch no longer used, and they collided with c's. I released the 48 claims with `ledger drop` and re-added the ids the patch actually uses. b's `cal.1961-09-07.laos-2` was held by the unmerged `small-readings-y18`, so it is now `cal.1961-09-07.laos-6` (patch, witness file and note changed to match).
- **`sources/people.yaml`:** both runs had added the same people rows. I removed the second copies of six keys.
- **b's witness file:** it had `form: document`, which `check` rejects. I changed it to `original`, as in c's file.

**Merge results.**
- **c:** it added 172 entries and the merge flagged 92 as possible duplicates. All were false positives (same day, different acts), so I settled each with `resolve --take keep`.
- **b:** it added 48 entries, 47 of them flagged, and all 47 tell units c already tells. I joined each into c's entry with `combine`. I kept c's text and added what only b had (the London visit, ICBM and satellite figures, the Afghan cause, a few smaller details). b's cites, Checks and names went into c's note.

**Left for the session.**
- b has "Secretary-General Thant" for the Sept. 6 and Sept. 8 Congo talks. c has Hammarskjöld, and Thant was not Secretary-General then. I kept c and removed the Thant name and tag.
- b says the Panel "takes no position" where c says it "is uncertain" (Sept. 8, testing). I kept c's. Both should be checked against FRUS doc. 104.

I copied both runs' leads into `notes/leads.md`. Neither run had press lines.
