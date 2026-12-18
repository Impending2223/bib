Reader report: FRUS documents of Sept. 6-8, 1961 (`notes/frus-reading/1961-09-2.tsv`), tree `/home/user/trials/c-2`. `./bib patch-check` gives 0 errors on the patch. `./bib check` gives 0 errors (4137 warnings, mostly pre-existing). Nothing was merged or committed.

**Copy and offset:** `sources/frus-text/1961-09.json.xz`, no offset, cited by document number. I read all 28 documents whole, with source notes and footnotes.

**Cites held up (C29):**
- `cal.1961-08-08.testing` is supported by doc. 70. I added it as a primary.
- `cal.1961-09-03.berlin-and-vienna` is supported in part by doc. 142. Doc. 142 shows Thompson seeing Gromyko, not Khrushchev, on Sept. 7, so I added a Check.
- The other candidate entries on the list (`cal.1961-09-07.berlin-and-vienna`, `cal.1961-09-07.laos`, the china-leadership entries) turned out to be other events.
- No tree duplicate was found; `./bib dupes` scores were low.

**Errors in the list:**
- Doc. 57 is dated Oct. 7, not Sept. 7. I entered it on Oct. 7.
- Doc. 360 n.1 gives Public Papers p. 833, but the volume has the statement at p. 596.
- Doc. 103 dates the Congo ordinance Aug. 23 in the text and Aug. 24 in n.2.
- Doc. 68 n.3 dates the joint statement Sept. 9, but the "proposal of Sunday" is Sept. 3.
- Doc. 90 n.2 calls Gilpatric "Deputy Secretary of Defense Vance".
- All five are marked with Checks in the entries.

**New entries:** 172, plus 3 additive ops, in `inbox/2026-12-16-frus-1961-09-2-c.yaml`. The chief ones:
- Cabell's Sept. 6 memorandum and each act in it, 13 of them in the Berlin thread.
- SNIE 11-11-61 and its brief.
- Taylor's report and the Lemnitzer review.
- The Iran Task Force meeting, as a parent entry with 8 parts.
- NSAM 91 and 92.
- The Kennedy-Macmillan exchange.
- Thompson-Gromyko.
- The Congo, Afghanistan-Pakistan, Philippines, Bangkok and Laos entries, and others.

**Witnesses:** 56 rows in `inbox/witnesses/2026-12-16-frus-1961-09-2-c.yaml`. 28 FRUS documents were read (closed archive). 28 footnote records were not read (not held). None are open.

**People rows:** I added 10 rows to `sources/people.yaml`: bobozo, welk, lardner, stoops, burnstan, richard-collins, carlos-rafael-rodriguez, donald-sham, don-d-humphrey, david-s-burgess. Hansen, Spain, Polk, Bennett and Thurston are untagged, with a "who:" Check.

**Passed over (C31):**
- Battle's covering memorandum to Bundy (covering papers, C9).
- Pre-1961 background in footnotes (outside the span).
- The editors' Air Force/CIA disagreement footnote on the reconnaissance office (later commentary, glossed in the entry).

**Leads (C32):**
- The NSC 5412/2 Group and 303 Committee recommendation (doc. 90 n.2).
- Context documents not on the list: docs. 253, 254, 94, 97, 102, 138 and 143.
- Telegrams 1165 and 1181 on British Guiana.
- The unidentified "previous U.S. Ambassador" in doc. 105.
- First names of the unidentified people.

**Disregarded under C1:** nothing.

**Open points:**
- `tools/times/day_order.py` prints the tree only, not a patch. I set same-day `follows` from the sources and could not check the day order against a printed day.
- `tools/daybook/leaveouts.py` reports 1 line on my note: the "Passed over (C31)" heading, a false positive.
- The patch has about 219 patch-check warnings, mostly "one event?" flags among its own same-day, same-thread entries.
- `./bib check` is only just inside the tool's 120-second timeout, so run it in the background.

**Files:**
- `/home/user/trials/c-2/inbox/2026-12-16-frus-1961-09-2-c.yaml`
- `/home/user/trials/c-2/inbox/witnesses/2026-12-16-frus-1961-09-2-c.yaml`
- `/home/user/trials/c-2/notes/book-checks/frus-1961-09-2-c.md`
- `/home/user/trials/c-2/sources/people.yaml`
