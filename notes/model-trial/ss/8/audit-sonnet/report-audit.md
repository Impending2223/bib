Audit of inbox/2026-12-16-frus-1961-09-8-r.yaml in /home/user/trials/r-8-x is done. The patch is mended in place; `./bib patch-check` ends at 0 errors (211 warnings, mostly "duplicate?" and "also holds"). Nothing was merged, committed or pushed.

**Checked:**
- All 31 documents, each opened whole with footnotes.
- 172 `add` ops against their pages, the 5 `primary` ops (all held) and the 14 `follows`.
- Times and places on every entry that sets them.
- `Names:` lines against `name:` tags on all 172 (all agree).
- `./bib dupes` on the patch: no pair is one act twice.
- A grep of the tree for the patch's persons and matters found no existing entry of the same act (`./bib find` was too slow to finish).

**Faults, by kind:**
- C14 time: 1. cal.1961-09-27.africa carried the telegram's hour for a discussion; time struck.
- C14 place: 2. cal.1961-09-27.africa-2 had Washington inferred for Kaiser's telegram, now unset. cal.1961-09-27.law-of-the-sea-5 now has `[washington, ottawa]`.
- C25/C27: 2. cal.1961-09-28.intelligence stated the Board's feeling as fact. cal.1961-09-28.africa-2 turned "suggest you should not inform" into an order.
- C8: 1. cal.1961-09-28.berlin-and-vienna-3 had the telegram's distribution in `c`.
- C8/C17: 6 lines were missing substance the page gives, and I added the words. They are cal.1961-09-18.economy, cal.1961-09-20.economy, cal.1961-09-27.berlin-and-vienna-2, -3 and -4, and cal.1961-09-28.congo.
- C1/C5: 8 dated acts were absent from the patch, and I entered them.
  - Jorden, FRUS I doc. 139: three VC operations that surprised the GVN; the VC junk operations; Vietnamese officers on U.S. equipment.
  - Bui, XXI 233.
  - The U.S. crisis of fall 1960 and the U.K. crisis of 1961 (IX 190): cal.1960.economy and cal.1961.economy.
  - Ulbricht's June 15 press conference (XIV 160 n.3).
  - The IDB survey of El Chocón (XII 173).
  - New ids are ledger-claimed.
- C31/C9: 2 of the reader's "Passed over" rows had no valid ground. "1960 recession and balance-of-payments figures: outside the span" is wrong, since 1960 is in the span and the figures are already in the line of cal.1961-09-20.economy. "Footnote cross-references: a reference, not an act" is not a ground. Both are struck in the reader's note, which `leaveouts.py` now passes with 0 lines.
- C14 day's order: 2 `follows` added (cal.1961-09-26.congo-3 and cal.1961-09-28.middle-east-syria-2).
- C12: about 14 persons named in `c` have no tag and no `people.yaml` row (Martin, Alemann, del Carril, Musich, Morales, McGhee, McConaughy, Hood, Sengier, Robiliart, Frontistis, Ejvoda, Desai, MacDonald). I left them: the pages give surnames only and C2 bars naming them from memory. They are listed in the audit note.

**Entries added from "Passed over":** none as such. The 1960 recession and BoP figures are already in the Dillon line (cal.1961-09-20.economy), and the footnote items became the new entries above.

**Pages left for the next batch** (cited by footnotes, not in the list):
- XX 111 and 123
- VIII 44
- XXV 87
- XXIV 184, 185, 187

**C1:** nothing in the assignment narrowed what is an entry. I disregarded the reader's two invalid passed-over grounds.

**Files:**
- /home/user/trials/r-8-x/inbox/2026-12-16-frus-1961-09-8-r.yaml (`by:` line now adds "audited by" and the note's path)
- /home/user/trials/r-8-x/notes/book-checks/audit-frus-1961-09-8-r.md (audit note; passes `leaveouts.py`)
- /home/user/trials/r-8-x/notes/book-checks/frus-1961-09-8-r.md (reader's note, passed-over rows corrected)
- /home/user/trials/r-8-x/inbox/new-entries.tsv (8 ledger claims)

**Tokens:** not metered inside the run. My estimate is about 0.35M read and 0.07M written, and the audit note records the same figures.
