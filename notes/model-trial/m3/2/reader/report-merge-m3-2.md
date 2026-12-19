Merge report. The three patches are merged in order c, b, d in /home/user/trials/u-2, and `./bib check` ends at 0 errors. I did not build, commit or push. The same text is in /home/user/trials/u-2/notes/book-checks/merge-frus-1961-09-2-u.md.

**Patches and entries**
- Merged as they stood: c added 172 entries, b added 48, d added 117.
- Before merging, `sources/people.yaml` had repeated keys (lardner, stoops, burnstan, richard-collins and others). Patch-check failed on them until I removed the repeats.
- `leaveouts.py` flagged 24 lines in b's note and one each in c's and d's. They are the runs' own leave-outs and I did not touch them.

**Conflicts and duplicates**
- The merge flagged 247 entries as possible duplicates. Most were different acts of one day in the same patch.
- The three runs read the same documents, so about 100 acts were entered two or three times. I joined 106 groups with `combine`. A reading's `c` was set to the longest line; the other readings' cites, Check, To check and Names were all kept.
- The other 57 flags I settled as distinct (`resolve --take keep`).
- My first pass wrongly joined two Byroade authorizations on Sept. 5 into one entry. I split them again (`cal.1961-09-06.south-asia` and `cal.1961-09-05.south-asia`).
- I repointed `follows` and `part_of` links that named absorbed entries. On the Iran Task Force entry of Sept. 7 I kept the exact `time` and dropped the afternoon `time_range` and `time_band`.

**Witnesses**
- b's witness rows had `form: document`, which is not allowed; I changed them to `original`, as c and d use.
- c's and b's witness files are folded. All 28 of d's rows had ids c already held, so d's file was not folded. In 26 of those rows I put d's longer `where` (it adds the classification) into the registry. d's pending witness file is removed from the index.
- By mistake I ran an unscoped `fold.py`, which folded other pending witness files. I undid it with git. No trace is left.

**Leads and press**
- The runs' leads are copied into `notes/leads.md`. The runs gave no press lines, so `notes/press.md` is unchanged.

**Left for the session**
- A joined `n` often cites one document three times, once in each reading's form.
- I searched only for duplicates sharing at least about 12% of their words, so lower-overlap duplicates may remain.
- About 10 of the group joins rest on overlap scores that I read only briefly, so an over-join like the Byroade one may remain.

New for memory: the scratchpad is shared with other sessions, and one of them overwrote my `show.py` there. I worked in a subdirectory, `/tmp/claude-0/s/418916115082/scratchpad/m32`.
