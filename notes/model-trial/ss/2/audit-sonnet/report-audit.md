Audit of `inbox/2026-12-16-frus-1961-09-2-r.yaml` in `/home/user/trials/r-2-x` is done. `./bib patch-check` ends at 0 errors and 200 warnings, all the same "duplicate?" and "one event?" flags the reader had. `leaveouts.py` on the note prints 0 lines. I did not merge, commit or push.

**Checked:** all 28 documents opened whole (footnotes included) and every op read against its page. Tags, places and times were checked on every entry, since the first pass found two time faults. `./bib dupes`: the high pairs are all against existing Laos, Berlin, Cuba and testing entries, and each is a distinct act.

**Faults, by kind:**
- **C14, time:** 2. The telegram's dispatch hour had been set as the hour of a talk (`cal.1961-09-07.laos-3`, `cal.1961-09-08.congo`). Struck, tagged `ok:fields-time`.
- **C14, order:** 3 `follows` links added.
- **C25:** 5.
  - The footnote on Macmillan's Sept. 5 letter had been attached to his Sept. 7 message. It is moved to `cal.1961-09-05.testing-2`.
  - Two other Macmillan and Chiang entries stated Kennedy's description of a letter as fact.
  - Telegram 1499 and despatch 140 were given Rio as sender and place, which the text does not say. Both are struck, with a Check.
- **C12:** 3 tag faults. A Hammarskjöld tag the text does not support; Burgess named but untagged (row `david-s-burgess` added to `sources/people.yaml`); a Garcia tag on an entry whose line does not name him.
- **C8:** 6 lines thin or fused. Tin meeting of Sept. 1, Thompson's part of the Gromyko talk, Taylor paras. 4-5, the Rio 713 advice, the second ICA remark, and Abdirascid's talks fused with the Bloc's aid promises.
- **C9 / C31:** 1. The Sept. 1, 1960 signing of the Second Tin Agreement was "passed over" as outside the span. The span starts Jan. 1, 1960. It is now entered as `cal.1960-09-01.trade-2`, and the book-check row is mended.
- **C1/C5:** 30 entries added for dated acts and conditions the reader never entered.
  - Iran Task Force (doc. 105): 10 entries, plus a sixth part of the sitting for the discussion the five parts did not reach.
  - Somalia (doc. 274): 6 entries.
  - Thailand and Laos (doc. 176): 6 entries; Geneva ICC debate (doc. 177): 1.
  - Brazil (doc. 214): 3 entries.
  - Cuba (doc. 259): 1; Philippines (doc. 360): 1.
  - Tin: 1 (the signing, above).
- **C11:** 1 wording fix.

The new ids are claimed in `inbox/new-entries.tsv`. The `by:` line now names the audit.

**Files:** the mended patch, `notes/book-checks/audit-frus-1961-09-2-r.md` (the audit note) and the corrected `notes/book-checks/frus-1961-09-2-r.md`.

**Disregarded under C1:** the "entries that may record it" column, and the reader's "outside the span" ground for the 1960 signing.

**Unread pages:** none in this list. Leads for the next reader: FRUS XVII docs. 94, 97 and 102 (the Iran papers of Aug. 7, Aug. 11 and Aug. 27); XII docs. 253-254; XIV doc. 138; the Sept. 9 Kennedy-Macmillan statement.

**Left open:** the reader's `day_order.py` step was never done. I read the day order from the documents' own words and added only the three links above.

**For memory:** nothing to save.
