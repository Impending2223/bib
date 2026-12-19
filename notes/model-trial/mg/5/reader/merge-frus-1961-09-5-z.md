# Merge report, frus-1961-09-5 (trial z-5)

Merged unaudited, as instructed: `2026-12-16-frus-1961-09-5-c` (157 entries added), then `-b` (122 added). `./bib check` ends at 0 errors; not built.

**Before.** Both patches passed patch-check apart from two `sources/people.yaml` keys (tombelaine, ricardo-chiari) that both runs added; the second pair was removed. leaveouts.py: c 1 line (its "Passed over" heading), b 16 (leads and "undated" items in its Passed over section); left for the session, not settled here.

**Duplicates.** The merge flagged 203 entries (114 from b, 89 from c). 108 were b's entries retelling a unit already told (by c or the tree), folded with `combine` into the richer entry; what only b had was added to the kept line, and the notes were joined (cites, Names and Checks of both kept; duplicate bare links removed). Threads of the dropped entries went to `also`. 2 more (1962-01-19, 1962-03-08 Congo) combined likewise. The other 51 flagged pairs are distinct units (separate speakers, acts or days) and stand (`resolve --take keep`).

**Fixes.** Time and time_range clashes (panama, congo-5, congo-6, congo-13), part_of links to dropped ids, 4 duplicate witness rows, 8 witness kinds mapped to the registry's, c's witness file folded, then b's.

**Left.** Entries b-only that overlap c in part (bv-10, bv-20, europe-3, europe-federal-republic of Sept. 15; laos-4/5/8): left as either-way (C8). Congo-6's time range (11:45Z-16:00Z) and congo-13's midnight (Sept. 15-16 or 16-17) are marked or guessed; a reader should settle them. Leads copied to notes/leads.md; neither run wrote press lines.
