I audited and mended `/home/user/trials/m-5-y/inbox/2026-12-16-frus-1961-09-5-m.yaml` in place. Patch-check: 0 errors, 170 warnings. Most warnings are "a duplicate of …? at the merge" between distinct same-day entries; the merger should keep them (`./bib resolve ID --take keep`). The `by:` line now says audited, with the note's path. Nothing was merged, committed or pushed.

**Ops checked:** all 85 of the reader's ops (81 adds, 3 primary, 1 check) against all 25 FRUS documents, plus I d131. Tags, places and threads were checked on every entry, since the first five already had two faults. The patch now has 153 ops: 144 adds, 1 edit, 6 primary, 2 check.

**Faults by kind:**
- C2/C25 12: lines not on the page, e.g. Rusk for Arthur Dean, and Home's position reversed.
- C22 3: wrong pinpoints.
- C26 5: records the notes cite given as read.
- C7 7: 2 adds struck (one duplicated `cal.1961-09.testing`, one a planned talk already in the tree) and 5 splits making 6 entries.
- C8 18: thin lines, or telegram numbers in the line.
- C12 16: wrong tag ids for O'Brien and Arango, duplicate register rows, missing and stray tags.
- C14 14: places, times and the day's order; the reader wrote no `follows:`.
- C18/C19 5; C17 1; C6/C32 4: dated items filed as leads; C29 1: the I d131 "conflict" is the same memorandum printed twice.

**Entries added:** 59 dated items the reader left out with no ground. The "Passed over" list was empty; it now has 7 rows, 6 outside the span and 1 under C9.

**Changes to shared files:** `sources/people.yaml`: removed `gerald-templer` and `sir-derek-riches` (FRUS keys exist); added `arango`, `maceoin`, `tombelaine` and `djerdja`. Ledger: 2 claims dropped and 65 claims added. The id `cal.1961-09-20.testing-2` was reissued to a new entry; it was never in the tree.

**Pages left unread:** none.

**C1:** nothing in the assignment was disregarded.

**Leads:** no cards yet for O'Brien's *To Katanga and Back* or *Public Papers of the Secretaries-General*, V. The witness rows were not audited.

Audit note: `/home/user/trials/m-5-y/notes/book-checks/audit-frus-1961-09-5-m.md`. Leave-outs check: 0 lines.
