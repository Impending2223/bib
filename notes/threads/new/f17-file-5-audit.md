# Threads filing f17-file-5: the audit

This audit checks `notes/threads/new/f17-file-5.tsv`. The file should hold data rows 949-1185 of `notes/leftovers/threads-to-file-2026-12-16.tsv` (lines 950-1186 of that file, 237 entries, from `cal.1960-08-31.china-leadership` to `cal.1965-06-01.china-leadership`). A first filer wrote it, and a second pass settled all 15 of its unsure rows. The audit was run on Opus on Dec. 17, 2026. I mended the TSV in place. Nothing in `lists/`, `th.yaml` or `sources/` was changed, and nothing was applied.

## What I read

- `rules/briefs/job.md`, `CLAUDE.md`, the owner's Dec. 16 notes under "# threads" and the answers after them in `rules/owner-words/2026-12.md`, `notes/proposals/regional-threads-2026-11-28.md`, the STYLE note at the head of `tools/threads/rebuild.py`, and the docstring and code of `tools/threads/apply_new.py`.
- The thread tree in `lists/cal/th.yaml`: every slug and its parent, and the statements of the threads this file uses most (China: Agriculture, Irrigation, Famine, Twelve Articles, Sixty Articles, Finance and economy, Leadership, the Center's daily work, Foreign affairs, Forests, Railways and inland transport, Political-legal work, United front and nationalities, Propaganda and culture, the models; the top-level Farm and Oil).
- The two earlier reports: the first filer's (237 rows, 15 unsure, 3 rows with a "health:" basis) and the unsure pass's (15 rows settled, basis "settled:").
- The entry as it now stands for every row (thread and `also:`, by script), to see what each row would change. After the mend, 125 rows change an entry (90 its primary thread, 35 its `also:` alone) and 112 leave it as it is; row 208 differs only in the order of its `also:`, which the apply script keeps.
- Entries read whole with `./bib show`: the sample, the settled rows, and eight more rows whose change I wanted to see (below).

## The sample

The sample is `random.Random(20261217).sample(range(1, 238), 47)` over the file's row numbers 1-237 as I found it: rows 2, 9, 11, 14, 18, 22, 26, 28, 29, 46, 48, 49, 61, 62, 63, 65, 70, 74, 83, 85, 89, 95, 97, 100, 101, 116, 127, 129, 130, 138, 143, 145, 147, 163, 164, 171, 180, 184, 187, 192, 201, 204, 206, 207, 208, 228 and 234. I found no fault in them, so I did not read all the rows.

Two rows in the sample looked wrong at first and are right. Rows 11 and 22 take `china-famine` or `china-agriculture` out of `also:`. In `th.yaml` Famine is a child of Agriculture, so the entries held a thread beside its own parent, and the rows mend that.

I also read all 15 settled rows (12 of them outside the sample) and eight other rows with a large change: rows 1, 25, 34, 38, 123, 151, 167 and 219. Row 34 was read because of the fault below. The others are right: row 219 (Li Fuchun's special group) moves from Political-legal work to the Third Front; row 167 (Zhou at the East China Bureau on the home economy) moves from Zhou's foreign affairs to Finance and economy; row 151 drops Steel, which the entry does not name.

## Checks by script, over the whole TSV

- One row for each id of the slice: yes, before and after the mend. 237 rows, none missing, none extra and none twice. Unlike `f17-file-4.tsv`, this file is not off by one row: data row 948 (`cal.1960-08-30.china-leadership-2`) is not here and does not belong here.
- Every primary and every `also:` slug is in `th.yaml`: yes, before and after.
- No `also:` holds its row's primary: none does, before or after.
- No thread beside its own parent, child or other ancestor: none, before or after.
- Every row has four columns: yes.
- Rows whose basis begins "settled:": 15.
- Rows whose basis begins "health:": 2. They are `cal.1960.china-famine-17` (Anhui birth and death rates, dropsy) and `cal.1961-01-03.china-leadership-15` (edema patients and death rates in Bao'an). Both stay under Famine. The first filer counted 3. The third, `cal.1963-10-29.china-leadership-5` (Zhu De's flood-relief letter, with quinine), was one of the unsure rows, and the unsure pass rewrote its basis to begin "settled:". The calendar has no China health thread; China: Propaganda and culture names health in its statement.

## Faults, by kind

There is 1 fault, in 1 row. It is mended. The changed row keeps its basis, with "| audit:" and the reason added at the end.

- **Two records of one report filed differently (1, a settled row).** `cal.1960-11-15.china-leadership-17` is the Capital Construction Commission's report on saving land, and the first filer gave it Irrigation in `also:`. `cal.1961-01-31.china-leadership-14` is the Center's forwarding of the same report, and the unsure pass gave it no Irrigation. Water conservancy took 68 percent of the land in the report, and the rows from its annex on water works taking land (`cal.1960-11-15.china-economy-2`, `-22`, `-23`, `-37`) are filed under Irrigation. I put `china-agriculture-irrigation` in `also:` of the Jan. 31 row, beside its primary `china-economy`.

Rows changed: 1. The file still has 237 rows.

## Judgments left as filed, worth the owner's look

- The leaders' visits to reservoirs and dams are filed under Irrigation as their primary thread in this file (Zhu De, Yang Shangkun, Peng Zhen, Peng Dehuai, Chen Yun, Deng Xiaoping; for example rows 99, 101, 119, 135, 142, 190, 204 and 207). The audit of `f17-file-4.tsv` left such visits in 1960 under China: Leadership. The two files differ on this. Within this file the rows agree with each other, except where the reservoir is only a stop or a setting (rows 105, 124, 170).
- The top-level Farm thread was taken out of `also:` on China-only entries (rows 6, 14, 16, 17, 38, 71, 113-115, 145). Its statement is U.S. farm policy.
- Rows 123 and 187 (Daqing) carry the top-level Oil thread beside China: Oil. Row 123 had it already; row 187 adds it. Oil's statement includes the world's output.
- `cal.1964-12-21.china-leadership-2` (Zhou on a motion at the National People's Congress about silting and upstream logging) loses Political-legal work, which covers the Congress. The settled row takes the motion's matter, not the Congress, as its subject.
- `cal.1964-04-22.china-foreign` (the Dongjiang water agreement with the Hong Kong authorities) is under Foreign affairs. China: United front and nationalities also names Hong Kong in its statement.
- `cal.1965-05-21.china-leadership` (Dazhai): Irrigation replaces Agriculture in `also:`, because the two cannot sit side by side. The owner may prefer Agriculture.

## The dry run

`python3 tools/threads/apply_new.py --dry-run notes/threads/new/f17-file-5.tsv` was run after this note was written. Its last lines are in the auditor's report. Nothing was applied.
