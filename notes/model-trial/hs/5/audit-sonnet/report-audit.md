Audit of inbox/2026-12-16-frus-1961-09-5-k.yaml (tree /home/user/trials/k-5-x) is finished. `./bib patch-check` gives 0 errors and 140 warnings, all "one event?" or "duplicate?" advisories. `leaveouts.py` is clean on my note and shows 1 line on the reader's note, the "## Passed over" heading itself. Nothing was merged, committed or pushed.

**Ops checked.** I read all 25 documents in full, plus FRUS I doc. 131, against the 70 adds and 2 follows. The first sample of tags and fields turned up several faults, so I checked all entries, not one in five.

**Result.** 69 of the 70 adds kept, 58 of them mended; 1 struck; 46 added; 1 `edit` (expand), 1 `check`, and follows ops (6 in all).

**Faults by kind.**
- C7 (3): `cal.1961-09-15.laos-4` (doc. 183) is the same Rostow memorandum as the existing `cal.1961-09-15.laos` (printed in FRUS I doc. 131); struck, and the existing entry expanded by `edit` (base 0141ecef), settling its Check on the briefing day (doc. 183 n.2 gives Sept. 15). The luncheon and the restricted session were each one over-long line that gave only part of the record; now parents with parts.
- C25/C26 (6): part-two content cited as part one (Yugoslavia); wrong item letter on Tito's remarks (B for A); an unsupported "memo by Blue"; Johnson's statement attributed to Rusk; telegram 683's points cited only to n.6; a "See" pointing at the unrelated Nevada test.
- C8: about 20 lines gave too little of the record's substance or mixed two calls.
- C14: about 25, mainly missing `time` fields, `place: berlin` set for the subject, and a wrong time zone on the Léopoldville evening ranges.
- C12: about 22 missing name tags or Names lines. The reader's report claimed Diệm and Subandrio were tagged, but Diệm was not.
- C28: about 14 missing "Made public".
- C1/C31: the reader's passed-over list was unfinished and no item is passed over on C9 or C10. I entered 46 dated items from the documents.
- C16 (1): the Check settled above.
- C17: about 6 cite parentheticals moved into `c`.

**Pages left for a new reader.** None of the 25 documents. Works they cite but I did not read stay behind "To check:" (Macmillan *Pointing the Way*, Public Papers of the Secretaries-General V, *American Foreign Policy: Current Documents, 1961*).

**Disregarded under C1.** Nothing in the assignment narrowed C1. I disregarded the reader's report that the laos-4 pair were different acts.

**People register.** Four rows added to `sources/people.yaml`: `arango`, `lansdowne`, `djerdja`, `e-bocheley-davidson`. O'Brien is tagged `obrien-conor-cruise`, though the page gives only "O'Brien"; the note flags it for Check.

**Ledger.** `inbox/new-entries.tsv` has my claims, with the laos-4 claim released and its id reused for the Burmese-host entry.

**Open items.** Day-order pairs with no link: the Sept. 15 Laos entries, congo-3 against congo-2, and the Kibwe and Tshombe–O'Brien entries against Gullion's 12:45 talk. Checks left in the entries: which Dean, the place of the Sept. 14 Sukarno–Stevenson talk, and the zone of "1300" and "1800".
