# Merge, frus-1961-09-2 (c, then b)

Patches merged unaudited, as the trial instruction says: `2026-12-16-frus-1961-09-2-c` (172 entries), then `2026-12-16-frus-1961-09-2-b` (48 entries). Both read the same FRUS documents.

**Before the merge.** b's ledger claims were under ids that b's patch no longer used (38 of 48) and c's ids were claimed by b: patch-check refused c. I released b's 48 claims (`ledger drop`) and re-added the ids the b patch adds; b's `cal.1961-09-07.laos-2` was held by the unmerged `small-readings-y18`, so b's entry became `cal.1961-09-07.laos-6` (patch, witness file and note changed to match). `sources/people.yaml` had both runs' rows, 6 keys twice: the second copies went (the accented Rodriguez kept). b's witness file gave `form: document`, not a form `check` allows: changed to `original`, as c's.

**c.** Merged with 92 flagged duplicates, all among c's own entries or against unrelated tree entries (same day, shared words, different acts): `resolve --take keep` on each.

**b.** Merged with 47 flagged duplicates. Every one told a unit c already tells (b read the documents more coarsely: one line where c has a sitting and its parts). Each was joined with `combine` into c's entry (the keep is c's; b's id is its alias). The text conflicts were settled by hand: c's line kept, plus what b had that c lacked (the London visit of Sept. 13, the first-generation ICBM and satellite-division figures, the Sept. 6 Afghan cause, the SNIE's other motives, Schlesinger's last-sentence request, "no new aid" for Brazil, Chinese entrepreneurs, tin as a threat to producers); b's cites joined to c's note ("Also doc. N (...)"), its Checks and new names added; places, threads and `when` took c's. Left alone: Canup, Byroade's advice, the Indian battalion, Miró's insistence, Thanat Khoman's Sept. 4 words (c tells each in its own entry).

**Not taken from b.** b names the Secretary-General at the Sept. 6 and Sept. 8 Congo talks as Thant; c has Hammarskjöld, and the date is before Thant held the office. I kept c's line and took off b's Names word and `name:u-thant` tag on the two entries. Where b says the Panel "takes no position" and c "is uncertain" (Sept. 8, testing), I kept c's. Left for the session: both against the document.

`cal.1961-09-07.middle-east` carried a `part_of` to its own alias after combining: removed, with b's `follows` to the Talbot report entry.

Leads from both notes copied to `notes/leads.md`; neither run had press lines. `./bib check`: 0 errors.
