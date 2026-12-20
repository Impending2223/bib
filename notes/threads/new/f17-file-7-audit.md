# Threads filing, file 7: the audit

This is the audit of `f17-file-7.tsv`, the threads filing of data rows 1423-1659 of `notes/leftovers/threads-to-file-2026-12-16.tsv` (file lines 1424-1660, 237 rows). Three ids stand twice in the slice (`cal.1963-04-13.china-leadership-12`, `cal.1964-03-03.china-leadership-7`, `cal.1964-03-22.china-leadership-8`), so the TSV has 234 rows, one for each id. Almost all are China entries of 1960-1969 that the rebuild script flagged for the new Pigs (35 rows of the slice) and Forests, timber, lumber (202 rows) threads. I mended the TSV in place. Nothing was applied or committed.

## What I read

- The job brief (`rules/briefs/job.md`) and the assignment.
- The owner's words of Dec. 16 in `rules/owner-words/2026-12.md`: the "# threads" notes, the answers to "Threads, 1 of 8" to "8 of 8", and the answer on a "China: health" thread ("Decide after threads").
- `notes/proposals/regional-threads-2026-11-28.md`.
- The STYLE note at the head of `tools/threads/rebuild.py`, and the head of `tools/threads/apply_new.py`.
- The statements in `lists/cal/th.yaml` of every thread the file uses (56 threads), with each one's parent.
- The audit of file 6 (`f17-file-6-audit.md`), for its form and its rulings.
- The two earlier reports: the first pass (234 rows, 23 unsure) and the unsure pass (21 rows settled, basis "settled:"; 2 rows left for the owner).

## The checks by script

I ran these over the whole TSV, before and after the mends.

- One row for each of the 234 ids of the slice. No id is missing, none is doubled, and none is from outside the slice. Passed both times.
- Every row has four columns, and no also holds a space. Passed both times.
- Every slug, primary and also, is in `lists/cal/th.yaml`. Passed both times.
- No row has its primary in its also, and no also lists a thread twice. Passed both times.
- No row puts a thread beside its own parent or child (checked up each thread's line of parents). Before: 1 row failed (`cal.1962-06-23.china-leadership`, Irrigation beside Agriculture). After: none.
- Every id is an entry in the calendar: all 234 were printed by `./bib show`.
- No row keeps a "U.S.:" thread (Economy, Farm, Conservation) on an entry with no U.S. matter. Before: 6 rows. After: none.
- The ids that also stand in the other TSVs of `notes/threads/new/`. In the other files of tonight's list (`f17-file-4.tsv`, `-5`, `-6`, `-8`) there are 37 shared ids, in 40 rows. Before: 3 had a different primary and 8 a different also. After: no primary differs, and 3 alsos differ (see "Left for the session"). The older `ind-*` and `cm-*` files also share ids, but the entries already stand as those files set them, so they are not compared.

## What I read by eye

Each row was read whole with `./bib show`, against the row's primary, also and basis, and against the slice's thread, also, proposal and reason.

- All 21 rows whose basis begins "settled:".
- A sample of one in five of the other 213 rows: 43 rows, drawn with Python's `random.Random(20261218).sample` over those rows in file order.
- The sample held more than two faults (`cal.1960-03-26.china-leadership-2`, `cal.1961-04-07.china-leadership`, `cal.1962-05-16.china-leadership`, and a difference from file 8 on `cal.1960-07-15.china-economy-15`). So I read the other 170 rows too. Every row of the file has been read.

## Faults found, by kind

24 rows had faults. Each row is counted once, under its main fault.

- A thread beside its own parent: 1 row.
  - `cal.1962-06-23.china-leadership` (settled): Agriculture taken out; its child Irrigation stays.
- A primary that differs from another file's for the same entry: 3 rows. `apply_new.py` would either refuse or let one file's choice stand silently. I took the other file's choice, which fits the line as well or better.
  - `cal.1961-01-05.china-leadership-19`: primary Agriculture (file 5). Chen Yun's speech is on farming's turn, not the Twelve Articles.
  - `cal.1963-12-12.china-leadership-11`: primary Agriculture (file 5). The line is the good harvest of 1963, not the famine.
  - `cal.1964-12-21.china-leadership-2` (settled): primary Zhou Enlai, with Irrigation and Forests in also (file 5). Silting and the upstream forests are both the matter.
- A primary changed with no ground: 1 row.
  - `cal.1961-06-03.china-leadership-4`: the row moved the primary from Sixty Articles to Mao, dropped Mao from also and added Industry. Its basis gives no reason. The entry's threads are put back.
- An also struck with no ground: 2 rows.
  - `cal.1960-03-26.china-leadership-2`: Chemicals, Light industry and Steel put back (the rubber, bicycle and steel plants).
  - `cal.1964-03-25.china-leadership` (settled): Comecon put back. Its statement names Albania, and the file's other Albanian rows keep it.
- A U.S. thread kept on an entry with no U.S. matter: 6 rows. The owner's Dec. 16 notes make these "U.S.:" threads.
  - `cal.1961-02-22.china-leadership-2`: Economy replaced by China's Finance and economy.
  - `cal.1961-04-07.china-leadership`: Farm taken out.
  - `cal.1961-04-14.china-leadership` (settled): Conservation taken out.
  - `cal.1961-09-27.china-leadership`, `cal.1961-12-06.china-leadership-2`, `cal.1961-12-28.china-leadership`: Economy taken out.
- A subthread put where it is not the matter: 1 row.
  - `cal.1964-04-18.china-leadership-7`: Forests taken out. The Kong forest at Qufu is the Kong family's graveyard.
- An also left out where the line's matter holds it: 4 rows.
  - `cal.1961-07-27.china-leadership`: Forests added (the pine forest, the nursery, the forestry bureau's planting).
  - `cal.1964-07-19.china-leadership-8`: Forests added (two of the three works are timber and particleboard).
  - `cal.1962-01-03.china-leadership-2`: Forests added (coal and timber output and the new timber group; Coal was already there).
  - `cal.1962-05-16.china-leadership`: Irrigation in place of Agriculture (flood and alkali control, reservoirs, and soil and water conservation are half the line).
- An also that differs from another file's for the same entry: 6 rows. I took the other file's also, which fits the line.
  - `cal.1960-11-15.china-leadership-13`: Forests and Machinery added (file 5).
  - `cal.1961-02-11.china-leadership-9`, `cal.1963-11-21.china-leadership-2`, `cal.1964-03-18.china-leadership-8`: Forests added (file 5).
  - `cal.1960-07-15.china-economy-15`: Coal added (file 8).
  - `cal.1961-02-19.china-economy-2`: Railways and inland transport added (file 8).

Where the faults were found: 4 among the 21 settled rows, 4 in the sample of 43, and 16 in the reading of the other 170.

## Rows changed

24 rows changed. I kept each row's basis and added a note in brackets beginning "audit:". The other 210 rows are unchanged.

## Health

2 rows have a basis beginning "health:": `cal.1960-03-06.china-propaganda-2` (the central leading group against endemic disease and plague) and `cal.1961-08-07.china-leadership-6` (silicosis in the Quren coal mine). No other row's basis carries "health:". Both stay as filed until the owner decides on a "China: health" thread.

## Left for the session

These are differences or choices the rules allow, not faults. I left them as filed.

- 3 alsos still differ from file 5. `apply_new.py` adds what either file adds and takes out what either takes out, so the result is as follows.
  - `cal.1962-06-23.china-leadership` and `cal.1962-05-16.china-leadership`: this file has Irrigation and takes out Agriculture; file 5 keeps Agriculture. The result is Irrigation without Agriculture, which is what this file wants.
  - `cal.1962-06-20.china-leadership-9`: this file keeps Iron and steel (Yunnan's nonferrous metals and tin, which that thread's statement takes); file 5's row leaves it out, which takes it off the entry. If the session agrees that Iron and steel belongs, file 5's row should get it back before the apply.
- Forests on entries where timber is one item of several (`cal.1962-03-25.china-leadership`, `cal.1962-05-30.china-leadership`, `cal.1961-02-12.china-leadership-6`, `cal.1960-03-16.china-leadership-10`). I left them without Forests.
- `cal.1964-05-25.china-leadership` (Liu on a survey of feeding pigs with goat milk): no Pigs, because Liu's comment is about goats.
- `cal.1966-04-04.china-leadership-9` (the pork the Soviet Union refused): Pigs in also, though the matter is the export trade.
- `cal.1962-11-12.china-leadership`: the first filer made Railways and inland transport the primary, with Zhou Enlai in also (the older filing had them the other way). Both are allowed.
