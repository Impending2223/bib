All three patches are merged in the order c, b, d, in /home/user/trials/u-5. `./bib check` ends at 0 errors and `./bib conflicts` shows 0. I did not build or commit. The same report is in `notes/book-checks/merge-frus-1961-09-5-u.md`.

**Before the merges.** The three runs had each added the same keys to `sources/people.yaml`, so patch-check gave 2 to 4 errors per patch. I removed the repeated rows, and all three then passed with 0 errors.

**Entries.** Patches c, b and d added 157, 122 and 108 entries, and none had edits. The merge flagged 311 duplicates.
- **Folded:** 207 later entries went into earlier ones with `combine`, and their ids stay as aliases.
- **Kept as distinct:** 47 flagged pairs are different actors, days or substance. Examples are the Prado and Frondizi talks, the JCS memo and Nitze's covering note, and Stikker's visit and Topol 365. I settled these with `resolve --take keep`.

**Choices in the folded entries.**
- **`c` text:** I took the fullest reading by length, with no hand merging. A shorter reading's extra detail, such as an hour or a name, is lost from `c` unless it is in the note.
- **Other fields:** `n` is joined with both sides, so no cite is dropped. `src` and `place` are kept as the surviving entry had them, so places are not unioned.
- **Repairs after the folds:**
  - I repointed `part_of` links that named folded ids.
  - I removed self-links and two "follows itself" links.
  - I fixed three entries that had both `time` and `time_range`.
  - I set the range of `cal.1961-09-15.congo-6` to 11:45Z–16:00Z so it follows the Gullion talk. That time is my judgment, not a source's.

**Witnesses.** I mapped invalid kinds to the nearest allowed ones and folded the files with `fold.py`. I dropped 4 rows from c's file and 20 from d's file that an earlier file already held, so their differences are lost.

**Leads and press.** I copied the leads into `notes/leads.md`. None of the runs had press lines.

**Left for the session.**
- The Bunche–Cleveland midnight call is told on two days (`cal.1961-09-15.congo-13` and `cal.1961-09-16.congo-20`).
- The Geneva week of Sept. 4–11 is told on Sept. 4 and on Sept. 11.
- The three readings split the Sept. 15 luncheon and restricted-session sub-points differently, and I mostly left them.
- The day order of Sept. 15–16 is not set with `follows:`.
- `leaveouts.py` flagged the runs' undated "Leads" lines. I found no C1 ground to enter them.
