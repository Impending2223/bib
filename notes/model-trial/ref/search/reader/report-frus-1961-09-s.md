The reading of the 17 FRUS documents is done. Everything is written in /home/user/trials/s-search: the patch passes patch-check with 0 errors and 61 warnings, and `./bib check` gives 0 errors. Nothing was merged, committed or pushed.

**Copy:** sources/frus-text/1961-09.json.xz, no page offset. All 17 documents were read whole with source notes and footnotes. I also read the parts their notes rest on: VII 48 and 53, and XXI 384 n.3 (in the 1961-08 copy), and VII 17 para. 11 with its notes (in the 1961-04 copy). The scratch copies are deleted.

**Cites held up:** 121 pooled "-s" entries cite these documents. About 80 hold up as written. The changes:
- **Corrections:**
  - s23 attributed Hammarskjöld's words to Thant.
  - s97 (Louw's reaction) is now dated By Sept. 5, settled by XXI 384 n.3. s98 (the aide-memoire) moves to By Sept. 5 as well.
  - s108 is now the sitting for the Kennedy–Frondizi talk, with s109 and s111 as its parts.
- **Split under C7:** s31 (Cabell's concurrence), s58 (Indonesia's query and the reply) and s118 (Bell's work and his plan).
- **Duplicates deleted, their content and Checks moved to the entry kept:** s4, s12, s34, s65, s68, s76, s101 and s114.
- **Smaller fixes:** 12 places the record does not give were taken off, and three wrongly written `range_basis` fields removed. Placeholder text was replaced with links in s21, s62 and s90.
- **Cites and Checks added to older entries:** the Aug. 8 NSC entry (cal.1961-08-08.testing) is timed 10 a.m. and now names Taylor's charge. A Check says the "within a reasonable time" agreement came at Taylor's later meeting, not at the Council. Another Check notes that FRUS puts Hammarskjöld's crash on the evening of Sept. 17.

**New entries:** 32. The chief ones:
- the Joint Chiefs' memorandum of Aug. 2 (JCSM-517-61) on the Panofsky report
- Cabell's concurrence on the reconnaissance program
- the repatriation figures for the Katanga mercenaries
- the Yugoslav turn toward Soviet positions at Belgrade
- the attacks on Kamina
- Indonesia's query to the Dutch leaders and their reply
- Goulart's request to Frondizi
- six planned acts, each with "Check: that it took place as planned"

The merge will flag 28 of them as possible duplicates. All are distinct acts, and the book-check note gives the reasons.

**Witnesses:** 34 rows. The 17 documents and the four I read for their notes are `read: true`. The 13 telegrams and memoranda their notes cite are `read: false, open: not held`.

**Passed over:** GA resolution 1378 (XIV) and the 1958 Indonesian rebellion, outside the span. Despatch 131 is a covering paper (C9). The drafting and approval details of the documents are cited in the entries' notes.

**Leads:**
- the "Cuban documents" Kennedy mentions to Frondizi
- NSAM 69 of Aug. 15
- Satterthwaite's telegram 178 of Sept. 5
- Kabul telegram 164, Elisabethville 295 and Belgrade 507 (Kennan's part three)
- whether the untagged Djerdja in cal.1960-01-01.china-foreign is the same man

**C1:** nothing to disregard. I checked the brief's C7 fault item against the current C7 [42d6] and found no conflict.

**Unrequested changes:** I added two rows to sources/people.yaml: `richard-collins` and `djerdja`. My ledger claims (32) are in inbox/new-entries.tsv.

Files are in /home/user/trials/s-search:
- inbox/2026-12-16-frus-1961-09-s.yaml
- inbox/witnesses/2026-12-16-frus-1961-09-s.yaml
- notes/book-checks/frus-1961-09-s.md
