# Threads filing f17-file-10: the audit (failed: do not apply)

This audit checks `notes/threads/new/f17-file-10.tsv`. The assignment says the file files data rows 2134-2370 of `notes/leftovers/threads-to-file-2026-12-16.tsv` (file lines 2135-2371). It does not. Its 237 rows are the entries of data rows 2371-2607 (file lines 2372-2608). Those are the same 237 entries that `f17-file-11.tsv` files, and that file has its own audit. The entries of data rows 2134-2370 have no filing in this file. The audit was run on Opus on Dec. 17, 2026. I did not change the TSV, and nothing was applied or committed.

**This file must not be applied.** This note exists because the assignment asks for it. `tools/threads/apply_new.py` takes any audit note as leave to apply. Here it must not be read that way.

## What I read

- `rules/briefs/job.md`, `CLAUDE.md`, the owner's Dec. 16 notes under "# threads" and the answers to "Threads, 1 of 8" to "8 of 8" in `rules/owner-words/2026-12.md`, `notes/proposals/regional-threads-2026-11-28.md`, the STYLE note at the head of `tools/threads/rebuild.py`, and the docstrings of `tools/threads/apply_new.py` and `tools/threads/check_new_tsv.py`.
- The two earlier reports (the first filer's and the unsure pass's).
- The first filer's working files in the session scratchpad (`f17-job/slice.tsv` and `f17-job/dec.tsv`), to find where the wrong slice came from.
- `notes/threads/new/f17-file-11.tsv` and the head of `f17-file-11-audit.md`, to compare.

I read no entry with `./bib show`. The rows are for entries outside this slice, so a reading by eye could not mend the file (see below).

## Checks by script, over the whole TSV

I ran `python3 -I tools/threads/check_new_tsv.py`, with and without `--slice`.

- One row for each id of the slice (data rows 2134-2370): **failed.** All 237 ids of the slice have no row. All 237 rows are for ids outside the slice.
- The same check against data rows 2371-2607: passed. The file's ids are exactly that slice's ids, one row each.
- Every primary and every `also:` slug is in `lists/cal/th.yaml`: passed.
- No `also:` holds its row's primary: passed.
- No thread beside its own parent, child or other ancestor: passed.
- Rows whose basis begins "settled:": 79. Rows whose basis begins "health:": 0.

## Where the wrong slice came from

The first filer's `slice.tsv` begins with `cal.1960-12-17.europe-and-the-alliance-11`, which is file line 2372. It holds exactly file lines 2372-2608. The leftovers file was last changed at 08:40 UTC on Dec. 17, before the filer cut its slice at 12:08 UTC, so the list did not shift under it. The filer cut the slice one block of 237 too far down. The first filer's report describes its rows as "mostly NATO, France, Italy, Britain and China", which fits data rows 2371-2607.

## Faults, by kind

- **Wrong slice (237 rows, 1 fault).** Every row is for an entry of data rows 2371-2607. No row is for an entry of data rows 2134-2370.
- **A second filing of entries another file already files (237 rows).** `f17-file-11.tsv` files the same 237 entries. The two files agree on 175 rows. They give a different primary in 15 rows and a different `also:` in 47 more. `apply_new.py` refuses the whole run, and writes nothing, when two TSVs set one entry's `thread:` differently. So applying both files together would stop the whole apply. Applying this file alone, or in a run without `f17-file-11.tsv`, would put this file's choices over the audited ones.

The 15 rows whose primary differs from `f17-file-11.tsv` (this file first): `cal.1961-02-23.europe-and-the-alliance-2` (france, european-community); `cal.1963-01.europe-and-the-alliance-france-2` (europe-and-the-alliance, france); `cal.1960-12-28.china-leadership-10` (china-political-legal, overseas-chinese); `cal.1965-05-18.vietnam-hanoi-2` (overseas-chinese, vietnam-hanoi); `cal.1966-06-09.china` (overseas-chinese, china-foreign); `cal.1960-03-04.europe-and-the-alliance` (europe-and-the-alliance, foreign-aid); `cal.1960-03-11.europe-and-the-alliance` (europe-and-the-alliance, testing); `cal.1960-04-15.defense` (europe-and-the-alliance, defense); `cal.1960-04-19.europe-and-the-alliance-2` (europe-and-the-alliance, africa); `cal.1960-04-26.europe-and-the-alliance` (europe-and-the-alliance, testing); `cal.1960-05-04.europe-and-the-alliance` (europe-and-the-alliance, foreign-aid); `cal.1960-05-05.europe-and-the-alliance-federal-republic` (west-germany, testing); `cal.1960-06-17.europe-and-the-alliance-france` (europe-and-the-alliance, france); `cal.1960-08-03.europe-and-the-alliance-2` (turkey, europe-and-the-alliance); `cal.1960-09-05.europe-and-the-alliance-france` (europe-and-the-alliance, france).

## Rows changed

None. To mend the file, all 237 rows would have to be replaced by a new filing of data rows 2134-2370. That is a first filing, not an audit, so I did not do it. The sample by eye and the reading of the settled rows were not done, for the same reason: they would only audit slice 11 a second time.

## What the session has to do

- Keep `f17-file-10.tsv` out of every apply run. One way is to move it to an archive folder, or rename it, so no script picks it up.
- File data rows 2134-2370 afresh, with a first pass, an unsure pass and an audit. By the leftovers file, the slice's current threads are mostly France (37), West Germany (35), Europe and the alliance (35), Britain (30) and Berlin and Vienna (20). The script's proposals are "europe-and-the-alliance" for 151 rows, "france" for 55 and "communist-parties-abroad" for 29. The slice begins with `cal.1965-03-10.china-leadership-2` and ends with `cal.1960-12-16.yugoslavia`. About 23 of its ids also have rows in other filing TSVs (`anz`, `cm-a`, `cm-c`, `ind-g`, `f17-file-3`, `f17-file-13`, `f17-us-1`, `f17-us-3`, `f17-us-6`). The new filing should agree with those rows, or `apply_new.py` will refuse.

## The dry run

`python3 tools/threads/apply_new.py --dry-run notes/threads/new/f17-file-10.tsv` was run after this note was written. Its last lines are in the auditor's report. They show what the file would do to the entries of data rows 2371-2607, not to this slice. Nothing was applied.

I also ran the dry run on this file and `f17-file-11.tsv` together. It refused 3 entries and wrote nothing ("3 refused: nothing written"): `cal.1961-02-23.europe-and-the-alliance-2` and `cal.1966-06-09.china` (the two files set different threads), and `cal.1960-08-03.europe-and-the-alliance-2` (`turkey-1960-coup` would sit beside its parent `turkey`).
