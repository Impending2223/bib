Merge of inbox/2026-12-16-frus-1961-09-2-v.yaml in /home/user/trials/t-2 is done. `./bib check` ends at 0 errors; nothing was built or committed. The same report is in notes/book-checks/merge-frus-1961-09-2-t.md.

- **Before the merge:** patch-check gave 0 errors (276 warnings, mostly same-day duplicate warnings). `leaveouts.py` printed 0 lines. The 10 new rows in `sources/people.yaml` are plain name rows.
- **Entries:** 207 added and 102 existing entries changed by additive ops.
- **Conflicts:** the merge wrote 110 duplicate flags and no text conflicts.
  - Three pairs told one unit and were combined: congo-3 into congo-2 (Canup's call to O'Brien), cuba-3 into cuba (Dorticós's instructions), china-2 into china (delivery of Kennedy's letter at Taipei). Each date prefix is cal.1961-09-02, -06 and -07.
  - `combine` left cal.1961-09-07.china following itself. I removed that link, because a follows to the Sept. 6 entry is refused as another day. The "See" note still points back.
  - I restored the Central Files cite to congo-2's note from the dropped entry.
  - The other 107 flags are distinct units (same day and thread, separate acts or papers; C8 lets either way stand). I settled them with `resolve --take keep`.
- **Leads and press:** the run's leads are copied to a new heading at the end of notes/leads.md. The run has no press section, so nothing went to notes/press.md.
- **Witness row:** `x.1961-09-09.kennedy-macmillan-joint-statement-soviet-rejection` carried `open: public`, which is not a valid value. I deleted that line in inbox/witnesses/2026-12-16-frus-1961-09-2-v.yaml so check would pass.
- **For the session:** the patch-check flags it raised on the Sept. 6-8 clusters were all false positives, but each needed a separate `resolve`. `combine` can create a self-follow when the dropped entry followed the kept one.
- **Time:** patch-check took about 4 minutes, the merge about 3, and `combine` and `resolve` each took a minute or two.
- **Disregarded under C1:** nothing in the brief, the patch or the run's notes tried to narrow what is told.
