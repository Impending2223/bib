# Merge of the three readings frus-1961-09-2-c, -b, -d (Dec. 18, 2026)

Patches merged, in order, as they stood (no audit; the trial's instruction): c (172 entries), b (48), d (117). Patch-check 0 errors each after the fix below.

Before: `sources/people.yaml` held repeated keys from the three runs (lardner, stoops, burnstan, richard-collins, carlos-rafael-rodriguez, don-d-humphrey, david-s-burgess); the repeats were taken out (kept the accented Rodríguez) so the patches passed. `leaveouts.py` flagged lines in b's note (24 "not entered in this pass" rows) and one each in c's and d's; those are the runs' own leave-outs, not touched here.

Duplicates: the merge flagged 247 entries as possible duplicates, nearly all of them different acts of one day within a patch. The three readings were of the same documents, so about 100 acts were told two or three times. 106 groups were joined with `combine` (the longest line kept as `c`, every note sentence kept: cites, Check, To check, Names unioned, a "See" to the entry itself dropped). 57 other flags settled as distinct (`resolve --take keep`).

Corrected after the fact: the first pass joined two different authorizations to Byroade (Sept. 5, the King, then Prince Naim) into one entry; split again (`cal.1961-09-06.south-asia`, `cal.1961-09-05.south-asia`). Congo Sept. 2 and Iran Task Force Sept. 7: self-follows and part_of links to absorbed ids repointed; the Task Force entry kept `time` and lost the afternoon `time_range` and `time_band`.

Witnesses: b's rows had `form: document` (not a form); set to `original` like c and d. c and b folded with `tools/witnesses/fold.py`; all 28 of d's rows were ids c already held, so d's file was not folded, c's `where` taking d's longer one (the classification) in 26 rows. (An unscoped fold run by mistake folded other pending witness files; undone with git, no trace left.)

Leads of the three runs copied to `notes/leads.md`; the runs gave no press lines.

Left for the session: a joined `n` often cites one document three times (each reading's own form); join the cites if wanted. Duplicates below the similarity cut (same-date pairs under about 0.12 shared words) were not searched. No build.
