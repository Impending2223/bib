The audit of `inbox/2026-12-16-frus-1961-09-8-v.yaml` is finished in `/home/user/trials/v-8-y`. I found 90 faults and mended the patch; `./bib patch-check` now ends at 0 errors and 248 warnings. The warnings are "one event?" and "duplicate?" pairs inside the patch's own days; I looked at them and they are distinct. Nothing was merged or committed.

**Ops checked:** all 176 (175 adds and the place-key), each against its document in `sources/frus-text/1961-09.json.xz`. The reader read all 31 documents and I read them all again. I checked every tag, place and thread, not one in five, because more than two faults turned up early. The mended patch has 198 adds, the place-key and 2 add-words ops. In the ledger I claimed 25 ids and released 2.

**Faults by kind (90):**
- **C8, document form or number in the line:** 13.
- **C8/C17, the document's substance missing from `c`:** 15 (Clay, the Rusk–Gromyko sitting, Taylor, Komer, Canup and others).
- **C25, words the page does not support:** 5 (for example, Dillon's GNP figures read as 1960 when the page has an expected rise in 1961).
- **C6/C14, dates:** 6. Five were reports that needed "By"; the Shark remarks were moved to Sept. 24–25, with a new id.
- **C14, places:** 2.
- **C4, thread:** 1 (the Greek election had been filed under the American 1962 elections).
- **C7, one act per entry:** 6.
  - Bundy's "Washington News" memo was six separate entries; its items are now parts of one entry.
  - Sarit and the Thai King, Goodwin's memo, the law-of-the-sea referral, and Pretoria's Aug. 29 telegram with its reply were split.
  - One was a duplicate of a tree entry: cal.1961-01-05.latin-america. I struck it and moved its words into that entry.
- **C28, "Made public" on acts done in public:** 10.
- **C12/C13, name tags:** 4.
- **C2, an identification not on the page:** 2 ("Mr. Johnson" had been tagged as U. Alexis Johnson; now a Check).
- **C31, invalid grounds in the reader's Passed over list:** 2.
  - The 1960 Geneva proposal was called "outside the span", but 1960 is in the span. The event is already in the tree, so I cited the document there with add-words.
  - "A statistic" is not a ground; the figure stands in Dillon's line.
- **C1/C5, dated acts the reader did not enter:** 24, now added (for example, the renewed US pledge to Greece, the Bulgarian build-up, the Addis–Sen talks, Pretoria's telegrams, the Bui report, Bassompierre's statement, and the Sixth Fleet at Rhodes).

**Entries added from Passed over:** none. Two rows had invalid grounds, but neither event needed a new entry: one is in the tree and the other is in Dillon's line.

**Pages left for a new reader:** none.

**For the merger:** four documents in `1961-09-5.tsv` to `-7.tsv` cover events this patch also enters from footnotes. When those lists are read, the entries should be combined:
- XX-123 → cal.1961-09-28.congo-2
- VIII-44 → cal.1961-09-27.defense
- XXIV-184 and 185 → cal.1961-09-18.laos and -2
- XX-111 → cal.1961-09-15.congo and -16.congo

The day's order for Sept. 26–30 still has to be printed against the tree after the merge.

**People register:** the reader's 14 rows in `sources/people.yaml` use descriptive names ("Welensky of the Federation Government"). They pass the checks but don't follow the register's surname form; the session may want to rename them. I added one row, `colonel-ewell`.

**Disregarded under C1:** nothing in the assignment narrowed what counts as an entry. I set aside the reader's "a statistic" ground.

Tokens: about 190,000. Pages opened: 31 FRUS documents, no page images.

Files:
- /home/user/trials/v-8-y/inbox/2026-12-16-frus-1961-09-8-v.yaml (its `by:` line now names the audit and the note)
- /home/user/trials/v-8-y/notes/book-checks/audit-frus-1961-09-8-v.md
- /home/user/trials/v-8-y/inbox/new-entries.tsv
- /home/user/trials/v-8-y/sources/people.yaml

**For memory (learned here):**
- `./bib patch-check` refuses a `part_of` entry that `follows` an entry outside its parent sitting.
- The register refuses a bare surname as a key when another person's row already has that form, as happened with `wight`.
