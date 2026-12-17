Reader report: FRUS 1961-63 documents of Sept. 26-28, 1961 (31 documents, `notes/frus-reading/1961-09-8.tsv`). `./bib patch-check` on the patch ends at 0 errors, 215 warnings. I didn't run the day's order, because `day_order.py` reads only the merged lists.

**The copy:** the series' own `sources/frus-text/1961-09.json.xz`. All 31 documents were read whole. There is no page offset; documents are cited by number. Nothing is left unread.

**Cites held up (C29):** none of the 31 documents was cited before this patch, so no cite had to be confirmed or changed. Entries already on the same days or events cite other documents and are not contradicted. For example, `cal.1961-09-26.laos` cites doc 187, not 188, and the Syria entry cites doc 109. I added no `cite` or `primary` ops to existing entries.

**New entries:** 175, plus one `place-key` op (steinstuecken, Steinstücken). By thread: latin-america 23, foreign-aid 21, laos 20, berlin-and-vienna 20, africa 19, congo 12, and the rest smaller. The chief ones are:
- the Vienna IMF/IBRD/IDA/IFC meetings and addresses (doc 190);
- Kennedy and Frondizi (docs 264 and 173);
- Clay's cables, Steinstücken and the Rusk–Gromyko sittings (docs 159–161 and 160);
- Greece and Norstad (doc 319);
- the Congo cables (docs 124–126);
- Bizerte (doc 178);
- Thanat, Laos and Southeast Asia planning (docs 11, 188–190);
- Lemnitzer's CM-372-61 and the Newport weekend (doc 47);
- Bundy's "Washington News" (docs 245, 91, 75, 43);
- Syria, South Africa, Ghana and the law of the sea.

All 175 ids are claimed in the ledger. I added 14 rows to `sources/people.yaml`, listed in the note. Hamilton Fowler and Kenneth R. Hansen are used as tags only.

**Witnesses:** 31 new rows, one per document, all read whole. `where` gives each document's own source note. The archival originals (Central Files, Kennedy Library) were not reached, so nothing upstream of the prints is registered. 3 of the 31 (docs 54, 245, 497) have no source line in the text, so those rows give only the volume and document. No existing row was amended.

**Passed over (C31), by ground:** outside the span (C9), the May 5, 1949 communiqué, the 1957 Colombian coup and the 1960 Geneva proposal; and the 1959–60 trade figures, which are statistics with no dated act.

**Leads:**
- Deptel 284 (Congo).
- Docs 44, 184, 185, 187, 433 and 435, named in the footnotes.
- Tito's Belgrade speech.
- Public Papers items 627–29.
- The Bulletin of Oct. 9, 1961, for Dillon's and Ball's texts.

**Disregarded under C1:** nothing was narrowed by the assignment. The list's column of "entries that may record it" was treated as a hint, not a limit.

**Warnings left:**
- The `./bib dupes` flags compare entries within my own patch or on my own days. I read them and found only distinct events, except where I judged a "See" link enough.
- The merger must set the day's order against existing entries on Sept. 26, 27, 28 and 30, 1961. I wrote `follows` only within a day, where a document shows the order.
- `leaveouts.py` still prints the required "## Passed over" heading. The table under it gives a ground for every row.

**Files:**
- Patch: `/home/user/trials/v-8/inbox/2026-12-16-frus-1961-09-8-v.yaml`
- Note: `/home/user/trials/v-8/notes/book-checks/frus-1961-09-8-v.md`
- Witnesses: `/home/user/trials/v-8/inbox/witnesses/2026-12-16-frus-1961-09-8-v.yaml`

**For memory:** `day_order.py` cannot show a patch's days before the merge. The ledger holds the id claims, so after a date change the old claim must be dropped and a new one added. I learned both while working in this tree.
