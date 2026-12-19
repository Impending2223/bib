Merge report, tree /home/user/trials/z-8 (also in notes/book-checks/merge-frus-1961-09-8-z.md). Both patches are merged, `./bib conflicts` shows 0, and `./bib check` ends at 0 errors. I did not build or commit. In /home/user/bib I changed nothing.

**Merged:** `inbox/2026-12-16-frus-1961-09-8-c.yaml`, then `-b.yaml`, unaudited as the trial instruction says.

**Needed first:** patch-check refused both patches over bookkeeping only.
- The ledger held stale claims. b's ids were renumbered after they were claimed, and c's ledger claimed five ids its patch does not add. I re-synced it with `./bib ledger drop` and `add`.
- `sources/people.yaml` had `ejvoda` twice. I deleted the second row.

**Entries:** c added 182 and b added 103. 94 of b's 103 duplicated a c entry or one already in the tree, including `cal.1961-09-19.foreign-aid-2`, which only the closing check turned up.
- I joined each with `./bib combine`. The c entry is kept and the b id stays as an alias.
- I wrote the facts only b had into the kept line or note. Examples: the British Embassy's parallel approach, MacDonald on Pushkin, the Frondizi talks' meat/Congress/aviation points, and Steinstücken.
- Cites and Checks were unioned. Kennedy's UN address Berlin section went into `cal.1961-09-25.testing`, with a source row and `also`.
- 84 flags between c's own entries are distinct units, so I used `resolve --take keep`.
- Nine b entries stand as distinct units, one flagged (`cal.1961-09.vietnam-4`, `resolve --take keep`) and eight unflagged, among them Jorden's three weeks, Dept. telegram 575 and telegram 1836.

**Notes:** b's leads and c's leads are copied into `notes/leads.md`. Neither run had press lines.

**Left for the session:**
- Both runs' witness files had `form`/`kind` values outside the vocabulary. I changed them, so check them: b's `form: telegram` and `form: memorandum` became `form: original`, and c's `kind: memorandum of conversation` became `kind: memorandum`.
- The b leads propose new threads for Greece and Ghana, left undecided.

**Disregarded:** nothing in the files tried to narrow C1.

**Memory:** nothing from memory bore on this task, and I have nothing new to save.
