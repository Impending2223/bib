Reader report: the 31 FRUS documents of notes/frus-reading/1961-09-8.tsv (Sept. 26-28, 1961). Nothing was merged, committed or pushed. `./bib patch-check` ends at 0 errors with about 200 warnings.

**Copy:** sources/frus-text/1961-09.json.xz, no page offset (cited by volume and document). All 31 documents were read whole with their footnotes.

**Cites held up (C29):**
- Held, with the cite and words added as `primary` ops: cal.1961-09-28.middle-east (XVII 110 and 111), cal.1961-09-27.transition-and-staff (XXV 91), cal.1961-05-04.intelligence (XXV 91 n.3), cal.1961-09-04.foreign-aid (XII 84 n.3) and cal.1960-04-26.united-nations (XXV 496).
- Not these documents, no cite made: the China candidates the list offers for XVI 99 and 319, cal.1961-09-26.laos (it cites XXIV 187, not 188 or 189), cal.1961-09-22.laos, and cal.1961-09-28.berlin-and-vienna (the McNamara interview, not XIV 160).

**New entries:** 172. The chief ones are:
- the Vienna IMF and IBRD meetings (IX 190);
- the Kennedy–Frondizi talks (X 264, XII 173);
- Berlin and Rusk–Gromyko (XIV 159–161);
- Norstad in Athens, Yugoslavia, the Congo, Bizerte, Ghana and South Africa;
- Laos and Vietnam;
- Newport (thread `program`);
- Bundy's "Washington News" and McCone;
- the law of the sea;
- Colombia, Goodwin, and the Syrian revolt.

The patch also has same-day `follows` ops, with cross-day ones removed. All ids are claimed in the ledger. The `./bib dupes` and duplicate flags are all distinct acts, and the note says so.

**Witnesses:** 30 rows in inbox/witnesses/2026-12-16-frus-1961-09-8-r.yaml. XXV 497 is an editorial note and has no row. New people.yaml rows: jean-de-bassompierre and sadok-mokkadem.

**Passed over (C31):** four rows in the note, three outside the span and one cross-references. **Leads (C32):** four, in the note.

**C1:** nothing in the assignment was disregarded. `leaveouts.py` reports 0 lines with no ground C1 allows.

**Files:**
- /home/user/trials/r-8/inbox/2026-12-16-frus-1961-09-8-r.yaml
- /home/user/trials/r-8/inbox/witnesses/2026-12-16-frus-1961-09-8-r.yaml
- /home/user/trials/r-8/notes/book-checks/frus-1961-09-8-r.md
- /home/user/trials/r-8/sources/people.yaml (two rows)
- /home/user/trials/r-8/inbox/new-entries.tsv (changed by the ledger claims)

**Slip:** I ran `tools/witnesses/fold.py --help`, and it actually folded the pending witness files. I restored them with `git checkout -- inbox/witnesses sources/witnesses` and rewrote my own witness file. `git status` shows only my files changed.

**Memory:** nothing new worth saving.
