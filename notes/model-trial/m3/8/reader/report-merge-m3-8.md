Merged all three patches (c, b, d, in that order) into /home/user/trials/u-8. Nothing is committed or built. `./bib conflicts` shows 0, and `./bib check` ended at 0 errors before I appended the leads.

I have not re-run `check` since appending the leads to `notes/leads.md`.

- **Before merging:** `ejvoda` was in `sources/people.yaml` twice (b and d both wrote it). I removed one and patch-check then showed 0 errors on all three. `leaveouts.py` found nothing without a C1 ground. Its one hit each for b and d is the "Passed over" heading line.
- **Entries:** 380 added (182 c, 103 b, 95 d). The merge flagged 272 duplicates. I combined 112 clusters of one act, folding 182 entries into the kept ones. The folded ids stay as aliases, and the other 198 entries remain.
- **How each cluster was settled:** I kept the most exactly dated entry, or c's on a tie. The line is c's text. I added five sentences that c lacked, from b and d: Colombian aid in FY 1961, Johnson's Aug. 26 refusal, Clay on Steinstücken, the IMF review not raised with the South Africans, and the British reply on Tshombe. Notes were joined with every cite kept. A dropped entry's thread went to `also`. The remaining flags (false matches, distinct acts of one day) were kept with `--take keep`.
- **Not exhaustive:** I compared the readings only on names, figures and quotations, not line by line.
- **Grain:** where one reading told in one entry what another told in several (Laos, Latin America, Greece, Berlin), I folded the coarse entry into its best-matching fine one.
- **Witness rows:** the merge folded them in with 35 schema errors, which I corrected. The "open" reasons now sit in `where`.
- **Date fields:** I dropped `at` from five day-dated entries and `time` from one (`cal.1961-09-26.latin-america`).
- **Leads and press:** leads are in `notes/leads.md`. None of the three runs had press lines.
- **Report file:** `notes/book-checks/merge-frus-1961-09-8-u.md`.

For the session: the merge ran `fold.py` itself, so the runs' `inbox/witnesses` files show as deleted. My combine and resolve scripts are in the scratchpad, not `tools/`.
