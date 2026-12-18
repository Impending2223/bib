Both patches are merged in /home/user/trials/z-5 and `./bib check` ends at 0 errors. I did not build, commit or push. The report is also in notes/book-checks/merge-frus-1961-09-5-z.md, as the trial instruction asked.

**Patches.** I merged `-c` first (157 entries added), then `-b` (122 added). Neither was audited, as instructed.

**Before the merge.**
- Both patches passed patch-check apart from two duplicate keys in `sources/people.yaml`, tombelaine and ricardo-chiari, which both runs had added. I removed the second pair.
- `leaveouts.py` printed 1 line for c (its "Passed over" heading) and 16 for b (its "undated" items). I left those for the session.

**Flagged duplicates.** The merge flagged 203 entries: 114 from b and 89 from c.
- 108 were b's entries retelling units already told by c or the tree. I folded each with `combine` into the richer entry.
- I added what only b had to the kept line as a sentence appended to its last part, since a line with cuts must end in one. I joined the notes: cites, Names and Checks from both are kept, with repeated bare links removed.
- Threads of the dropped entries went into `also`.
- Two more pairs (Congo, 1962-01-19 and 1962-03-08) were combined the same way.
- The other 51 flagged pairs are distinct units and stand (`resolve --take keep`).

**Other fixes.**
- Time and time_range clashes on four entries.
- `part_of` links that pointed at dropped ids.
- Four witness rows that both runs had written; I kept c's.
- Eight witness kinds, mapped to the registry's.
- Both runs' witness files are folded into the registry.
- c's leads are copied to `notes/leads.md`. Neither run wrote press lines, so `notes/press.md` is unchanged.

**Left for the session.**
- Some b entries partly overlap c's and I left them as written (C8 allows either way): Sept. 15 berlin-and-vienna-10 and -20, europe-and-the-alliance-3, europe-and-the-alliance-federal-republic, and Sept. 11 laos-4, -5 and -8.
- I guessed the time range of cal.1961-09-15.congo-6 (11:45Z to 16:00Z). The date of the midnight call in cal.1961-09-15.congo-13 is open (Sept. 15–16 or 16–17); I put a Check in its note.
- The b run's leaveouts lines need settling.

**Memory.** I used none and have nothing new to add.
