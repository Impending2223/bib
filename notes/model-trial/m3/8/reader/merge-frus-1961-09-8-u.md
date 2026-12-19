# Merge of frus-1961-09-8-c, -b, -d (trial; none audited)

Patches merged, in order: c (182 adds), b (103), d (95). patch-check 0 errors after the duplicate `ejvoda` row in `sources/people.yaml` (written by both b and d) was removed. leaveouts.py: no leave-out without a ground (its one hit per b and d is the heading line).

Entries: 380 added; 182 folded away by `combine` into 112 kept entries, so 198 entries remain of the three runs' 380. Their ids stay as aliases. The run notes' witness rows were folded by the merge; 35 rows with a kind, form or open outside the schema were corrected (kind "memorandum of conversation" to memorandum, "newsletter" to report, form "file", "telegram", "memorandum" to original, open reasons to "not held" with the reason moved into `where`).

Conflicts: 272 duplicate flags. 112 clusters of one act told by two or three readings were combined (kept: the most exactly dated entry, c's on a tie). The text kept is c's line, with five sentences of b and d added that c lacked (Colombian aid in FY 1961 and the Colombian UN chairman; Johnson's Aug. 26 refusal; Clay on Steinstucken and the twenty hours; the IMF review not raised with the South Africans; the British reply on Tshombe). Notes were joined with notemerge, cites kept; a dropped entry's thread went to `also`. The other flags (false matches against China or other-day entries, and distinct acts of one day) were kept (`--take keep`).

Left: where one reading told in one entry what another told in several (Laos, Latin America, Greece, Berlin), the coarse entry was folded into its best-matching fine entry. Only names, figures and quotations were compared, not every line. Leads copied to notes/leads.md; no press lines in any run. `./bib check`: 0 errors.
