All 28 documents of `notes/frus-reading/1961-09-2.tsv` are read whole from `sources/frus-text/1961-09.json.xz`, and the patch-check gives 0 errors. It still gives 203 warnings, nearly all "also holds" flags between distinct same-day acts of one telegram or sitting, plus 3 fields-place. Nothing was merged or committed, and `lists/cal` is untouched.

**Files, all in /home/user/trials/v-2**
- Patch: `inbox/2026-12-16-frus-1961-09-2-v.yaml`.
- Witnesses: `inbox/witnesses/2026-12-16-frus-1961-09-2-v.yaml`. It has 41 rows: 28 documents read, 13 named in notes and not held. A dry-run of `fold.py` accepts it.
- Book-check note: `notes/book-checks/frus-1961-09-2-v.md`. `leaveouts.py` on it prints 0.
- `sources/people.yaml`: 9 new rows (burgess, collins, hansen, lardner, welk, bennett, stoops, burnstan, bobozo). The Robert H. Johnson, Foley and Blough tags use keys held by other sources.

**Cites held up (C29)**
- No existing entry cites any of the 28 documents.
- The candidates for docs 272, 59, 243 and 50 do not treat those documents, so no cite was made.
- The Sept. 7 Berlin entries and `cal.1961-09-09.berlin-and-vienna` are linked from NSAM 92, not cited.

**New entries: 163**
- Soviet forces and measures (Cabell's memorandum with nine reported acts).
- Afghanistan–Pakistan good offices and the break in relations.
- The Congo: Yost on Sept. 6, then Gullion and Linner on Sept. 8.
- The National Reconnaissance Program.
- The SNIE and the Kennedy–Macmillan exchange.
- Cuban exiles and the CRC.
- Laos at Bangkok and Geneva (15 entries).
- Tin, Somalia, Kaunda, the Indonesia team and Brazil.
- NSAM 92 and the Iran Task Force (one sitting with seven parts).

**Additive ops:** an `add-words` and a `names` op on `cal.1961-08-08.testing`, adding Taylor and doc. 70.

**Passed over:** nothing. Every act in the documents is entered or is a lead.

**Leads**
- The day of the NSC 5412/2 Group's recommendation against co-directorship (doc. 90 n.2).
- Rio telegrams 702 and 696, and the texts of FRUS V docs. 253–254 and VII docs. 17, 48, 53 and 138.
- Records cited: Documents on Disarmament 1961, Documents on Germany, Current Documents 1961, 26 Fed. Reg. 8425, and the Dept. of State Bulletin of Aug. 28.
- Who is meant by "Campbell (UK)", "Mau", "Johnson" in doc. 177 (left untagged), the signer of doc. 176, and Meyer.
- The 30 Tir date, entered as July 21 by conversion, with a Check.

**Disregarded under C1:** nothing.

**Discrepancies, each flagged in a Check**
- Doc. 57 is dated Oct. 7, 1961, not Sept. 7 as the list has it. I entered it on Oct. 7.
- FRUS XXIII doc. 360 n.1 puts the Public Papers statement at p. 833, but our copy has it at p. 596.
- The Congo ordinance is dated Aug. 23 in one place and Aug. 24 in another.

**Worth saving to memory:** nothing about the user. Two tree facts: person `name:` tags use the keys in `sources/frus-names/*.json`; and `patch-check` refuses new ids not claimed with `./bib ledger add`, and refuses `follows:` across days.
