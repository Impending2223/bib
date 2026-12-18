# Threads filing, Cambodian entries, slice 1: the audit

This is the audit of `f17-kh-1.tsv`, the threads filing of data rows 1-184 of `notes/threads/new/kh-ids.tsv`. I mended the TSV in place. Nothing was applied or committed.

## What I read

- The job brief (`rules/briefs/job.md`) and the assignment.
- The owner's words of Dec. 16 in `rules/owner-words/2026-12.md`: the "# threads" notes and the answers to "Threads, 1 of 8" to "8 of 8".
- `notes/proposals/regional-threads-2026-11-28.md` and the STYLE note at the head of `tools/threads/rebuild.py`.
- `tools/threads/apply_new.py`, for what it refuses.
- The two earlier reports: the first pass (all rows, 55 unsure) and the unsure pass (55 rows settled, basis "settled:").
- The parents of the threads the rows use, from `lists/cal/th.yaml` (for example `china-india-war` is under `china-foreign`, and `vietnam-diplomacy` is under `vietnam`).

## The checks by script

I ran these over the whole TSV, before and after the mends (script: `kh1_check.py` in the session's scratchpad; it changes nothing).

- One row for each id of the slice: 183 rows for 184 ids. The one id with no row is `cal.1963-09-30.china-leadership-9`. It is now only an alias of `cal.1963-09-30.china-foreign-10` (Romania's foreign minister cabling Chen Yi), which is not a Cambodian entry; the entry was split and renumbered after the id list was made. The Cambodian cable of that day is `cal.1963-09-30.china-foreign-35`, and it has its row. `apply_new.py` refuses an alias, so no row is right. No row is doubled and none is from outside the slice. Every row has four columns.
- Every slug, primary and also, is in `lists/cal/th.yaml`: no failures.
- No row has its primary in its also, and no also lists a thread twice: no failures.
- No thread beside its own parent or child, up the whole line of parents: 4 failures before the mends, 0 after.

## What I read by eye

Each row was read against the entry as it now stands, with `./bib show`.

- All 54 rows whose basis begins "settled:".
- A sample of one row in five of the other 129 rows: 25 rows, drawn with Python's `random.sample`, seed 1218.
- The sample had no fault, so I did not read the other rows by eye. The script checks covered all rows.

## Faults found, by kind

5 faults in 5 rows.

- A thread beside its own parent: 4. `vietnam` was in `also:` beside `vietnam-diplomacy` on `cal.1960-05-03.vietnam-diplomacy`, `cal.1962-03-25.vietnam-diplomacy`, `cal.1962-04-05.vietnam-diplomacy` and `cal.1963-09-20.vietnam-diplomacy`. I took `vietnam` out, since the entry's matter is the child thread. (Three of these are settled rows; the script found all four.)
- A basis that says one thing and a row that does another: 1. `cal.1962-12-18.china-leadership-2` (Chen Yi at the treaty-anniversary party) said the primary was China foreign business, but the row keeps `china-india-war`, because `china-foreign` is that thread's parent and cannot stand beside it. The row is right; I changed the basis to say so.

By eye, in the sample: 0 faults. In the settled rows: the one basis fault above.

## Rows changed

5 rows changed, each with a bracketed "audit:" note added to its basis or its basis reworded. The other 178 rows are unchanged.

## Health

0 rows have a basis beginning "health:". One row has "health:" inside its basis (`cal.1963-06-03.china-leadership-3`, Chinese medicine for the Cambodian queen). It is a foreign queen's care, not public health in China, so it stays in `china-zhou-foreign`.

## Left for the owner

These are choices, not faults:

- `cal.1963-02.china` (the joint communique on Sihanouk's visit) has `cambodia` as primary. China is an equal author, and the other rows of the visit are in China's threads. It could go to `china-foreign`.
- `cal.1962-06-04.china-leadership` (Zhou with Penn Nouth, mostly on building, then the Sino-Indian border) keeps `china-india-war` as primary. `china-zhou-foreign` fits as well.
- `cal.1962-11-26.china` and `cal.1962-12-10.south-asia` leave Cambodia out of `also:`, as one of six states.
- Ruling 119 says the Cambodian entries wait for the regional re-filing. These rows file them now, as the brief asked.

## The dry run

`python3 tools/threads/apply_new.py --dry-run notes/threads/new/f17-kh-1.tsv`, after the mends: entries read 183; thread changed 21; also changed 158; unchanged 4; nothing refused; "dry run: nothing written". Not applied.
