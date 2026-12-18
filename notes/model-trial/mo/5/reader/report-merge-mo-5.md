Both patches are merged (c, then b) and `./bib check` ends at 0 errors. I did not build or commit. The report is also in /home/user/trials/e-5/notes/book-checks/merge-frus-1961-09-5-e.md.

**Entries:** c added about 157 records and b about 122.

**Duplicates:** the merge flagged 206 entries.
- 100 were the same act read twice. I combined each into the c or earlier entry and kept b's id as an alias.
- 57 were distinct acts on the same day and thread. I kept them with `resolve --take keep`.
- Each combine wrote conflicts. `n` was joined. `place`, `when`, `thread`, `part_of`, `cuts` and `src` took the kept entry's value.
- For `c`, I wrote b's extra facts (telegram numbers, hours, the crash and similar) into the kept sentence for about 30 entries. Three took b's fuller text.
- Some pairings were judged from clipped texts, so a reader should recheck b's laos-17 into laos-6 and b's berlin-11, -17, -18 and -19 into berlin-7, -4, -5 and -6.

**My own error, repaired:** I first combined b's midnight Bunche call into the wrong entry (09-16.congo-13, the Lansdowne talk). It now sits in cal.1961-09-15.congo-13, and b's Sept. 16–17 reading is noted there as a second reading.

**Other fixes:**
- `time` and `time_range` both set on panama and congo-5.
- A wrong Kinshasa time range on congo-6, which I removed.
- `part_of` pointing at absorbed ids.
- Two repeated keys in `sources/people.yaml`.
- Witness rows: c's kinds were not in the registry, so I remapped them. I folded c (66 rows), then b (64 rows), after dropping b's 4 rows that c already held.

**Leads and press:** both runs' leads went into `notes/leads.md`. Neither run had press lines.

**Left for the session:**
- b's note has 16 leave-outs, such as Quadros's resignation, Che's decoration and Naim's Moscow visit. They are dated only loosely or by the report that tells them. C1 makes them entries, so `leaveouts.py` is right to flag them. I did not read the copy, so none was added.
- c has one flagged line, under "Passed over".

I disregarded nothing that tried to narrow C1.
