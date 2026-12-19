# Merge of frus-1961-09-5-c, -b, -d (trial u-5)

Merged in that order, as they stood (no audit; trial instruction). Each patch-check ended 0 errors after the people.yaml rows were deduplicated (the three runs each added the same keys: tombelaine, ricardo-chiari, bocheley-davidson, lord-lansdowne). `./bib check`: 0 errors; `./bib conflicts`: 0.

Entries added: c 157, b 122, d 108 (no edits in any patch). The three readings told the same acts. The merge flagged 311 duplicates. 207 later entries were folded into earlier ones with `combine` (ids kept as aliases); 47 flagged pairs that are distinct units (different actors, days or substance, e.g. Prado/Frondizi talks, JCS memo vs Nitze covering note, Stikker visit vs Topol 365) stand by `resolve --take keep`.

Settling of the folded entries: `c` the fullest reading (shorter readings' extra details survive in the notes); `n` joined with `both` (no cite dropped); `src` kept; `place`, `when`, `thread`, `part_of` the keeper's. Fixed after: part_of pointing at folded ids; time and time_range both on three entries (kept the exact hour; congo-20 kept the range, the midnight call being of Sept. 16-17); self-links and two "follows itself" removed; congo-6's range set to 11:45Z-16:00Z so it follows the Gullion talk.

Witnesses: kinds outside KINDS mapped to the nearest (memorandum, diary, report, telegram, notes, statement, other); 4 rows of c's file and 20 of d's that b or c already held were dropped, not merged (b's and c's kept); folded with fold.py.

Leads copied to notes/leads.md. No press lines in any of the runs.

Left for the session: places of a few folded entries not unioned; Sept. 15 and Sept. 16 midnight Bunche-Cleveland call is told on two days (09-15.congo-13, 09-16.congo-20); Geneva week Sept. 4-11 told on Sept. 4 and Sept. 11; Berlin Sept. 15 sub-points (luncheon, restricted session) split differently by each reader and mostly left; `follows:` day order of Sept. 15-16 not set; the leave-out script flags notes' undated "Leads" lines (no C1 ground found; they are undated in the copy). Not built, not committed.
