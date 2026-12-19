Report (reader, trial p-2, `/home/user/trials/p-2`)

Copy: `sources/frus-text/1961-09.json.xz`, cited by document number and paragraph or footnote (no page offset). I read all five documents whole, with source notes and footnotes: VII-IX supp. 240; XXII 59; XXV 41; VII 69 and 70.

Cites held up (C29): no cite of these documents stood in the tree. I added doc. 69 and doc. 240 as primary on `cal.1961-08-30.testing-2` (the Soviet resumption announced). I added a Check on `cal.1961-07.testing`: doc. 69 puts the Soviet decision to resume "probably in late July".

New entries: 10. I did not touch the earlier patch's entries.
- Doc. 240 (Cabell's memorandum), five entries:
  - Cabell's forecast of further Soviet moves (para. 11).
  - The disagreement on Soviet ICBM strength, "a few" to 125, under urgent review (para. 3).
  - His judgments on Soviet ICBM weakness and the medium-range missiles (paras. 5-6).
  - Naval out-of-area operations and normal readiness (para. 7).
  - The annex's remaining forces and the East German warhead evidence.
- Doc. 70 (Taylor's report), two entries:
  - The report sent to Hyannis Port for the weekend of Sept. 9, with Check the day.
  - The JCS paper to the NSC (n.3, Document 48), with Check the day.
- Doc. 59, two entries:
  - Taipei telegram 195 of Aug. 27 sending Chiang's letter of Aug. 26 (n.2).
  - The drafting and clearance of the Sept. 6 telegram (Wellons, Buffum, McConaughy, Cleveland, Bundy, Rusk), from the source note.
- Doc. 69, one entry: the Chinese pressing the Soviets against a test ban, dated 1961.
- Doc. 41 (NSAM 91) added nothing the earlier patch lacks.

Witnesses: the earlier patch's witness file already holds the five documents and their footnote records. I added two rows, Documents 48 and 53, both cited by doc. 70 and neither held nor read. No rows were added to `sources/people.yaml`.

Passed over: nothing, on any ground of C9 or C10. The acts the earlier patch has are named in the book-check file, not touched.

Leads: Documents 48 and 53 (FRUS VII), and the text of Taipei telegram 195 and Chiang's letter of Aug. 26.

Things to know:
- patch-check on my patch gives 0 errors and 13 warnings. They are the "one event?" flags among the memorandum's same-day entries, plus duplicate flags against unrelated entries (steel, china-leadership-9, opinion). I judged all of them distinct.
- The earlier patch is unmerged, so `[[ ]]` links to its ids fail patch-check. My entries name the first entries in plain words ("to be linked on merging"). I wrote no `follows:` on the Hyannis Port entry.
- No place on the doc. 240 and JCS-paper entries (the papers give none). Each has "Check: the place" and the tag `ok:fields-place`.
- `leaveouts.py` printed two lines, both headings in my book-check file.
- Disregarded under C1: nothing in the brief or assignment limited an entry. The assignment's "enter every act it records that the earlier patch does not have" I read as the earlier patch's coverage only, not a limit on kinds of act.

Files:
- `/home/user/trials/p-2/inbox/2026-12-16-frus-1961-09-2-p.yaml`
- `/home/user/trials/p-2/inbox/witnesses/2026-12-16-frus-1961-09-2-p.yaml`
- `/home/user/trials/p-2/notes/book-checks/frus-1961-09-2-p.md`

No memory items to save.
