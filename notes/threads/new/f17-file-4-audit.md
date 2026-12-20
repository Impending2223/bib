# Threads filing f17-file-4: the audit

This audit checks `notes/threads/new/f17-file-4.tsv`. The file should hold data rows 712-948 of `notes/leftovers/threads-to-file-2026-12-16.tsv` (lines 713-949 of that file, 237 entries). A first filer wrote it, and a second pass settled 45 of its 46 unsure rows. The audit was run on Opus on Dec. 17, 2026. I mended the TSV in place. Nothing in `lists/`, `th.yaml` or `sources/` was changed, and nothing was applied.

## What I read

- `rules/briefs/job.md`, `CLAUDE.md`, the owner's Dec. 16 notes under "# threads" and the answers after them in `rules/owner-words/2026-12.md` (answers 1, 3 and 8 above all), `notes/proposals/regional-threads-2026-11-28.md`, the STYLE note at the head of `tools/threads/rebuild.py`, and the docstring of `tools/threads/apply_new.py`.
- The thread tree in `lists/cal/th.yaml`: every slug and its parent, and the statements of the threads this file uses (Europe and the alliance, Britain, Canada, Defense, Economy, Vietnam and its Diplomacy, the Soviet Union, the Middle East, and under China: Agriculture, Irrigation, Famine, Electric power, Machinery and tools, Light industry, Railways and inland transport, Forests, Leadership, the Center's daily work, Zhou Enlai, Mao Zedong, Liu Shaoqi, Propaganda and culture).
- The two earlier reports: the first filer's (237 rows, 46 unsure, 2 rows with a "health:" basis) and the unsure pass's (45 rows settled, basis "settled:", one left as it was).
- Every entry of the slice, read whole with `./bib show`. The sample was drawn with Python's `random.Random(20261217).sample(range(1, 238), 47)` over the file's row numbers 1-237 as I found it. It held three faults (rows 100, 143 and 207; all below), so I read all the other rows as well. In all, 238 entries were read: the 237 rows I found, and the missing row 948. The 45 settled rows were each read and judged on their own.

## Checks by script, over the whole TSV

- One row for each id of the slice: no, before the mends. The file held data row 711 (`cal.1962-10-23.missile-crisis-16`), which belongs to `f17-file-3.tsv` and is filed there the same way, and it lacked data row 948 (`cal.1960-08-30.china-leadership-2`), which `f17-file-5.tsv` does not hold either. The file was off by one row at its start. After the mends: 237 rows, no id missing, none extra and none twice.
- Every primary and every `also:` slug is in `th.yaml`: yes, before and after the mends.
- No `also:` holds its row's primary: none does, before or after.
- No thread beside its own parent, child or other ancestor: 6 rows failed before the mends (7 pairs; all were `china-agriculture` beside `china-agriculture-irrigation` or `china-famine`). After the mends, none fails.
- Every row has four columns: yes.
- Rows whose basis begins "settled:": 45. Rows whose basis begins "health:": 2 (`cal.1960-01-12.china-agriculture-5`, medical workers sent to the water-works sites; `cal.1960-06-30.china-leadership-5`, Yang Shangkun's dental treatment). The calendar has no China health thread. I left both rows as filed.

## Faults, by kind

There are 12 faults, in 12 rows. All 12 are mended. Each changed row keeps its basis, with "| audit:" and the reason added at the end. The added row's basis begins "audit:".

- **The wrong slice (2).** `cal.1962-10-23.missile-crisis-16` (data row 711) is struck from this file. `f17-file-3.tsv` holds it with the same filing. `cal.1960-08-30.china-leadership-2` (data row 948) is added at the end: `china-zhou`, with `china-agriculture-irrigation` in `also:`. Zhou Enlai at the Miyun reservoir faults the housing of the villagers it displaced. This matches the Sanmenxia row of Aug. 10 (`cal.1960-08-10.china-leadership-6`).
- **A thread beside its own parent (6).** The owner ruled that a thread never sits beside any ancestor.
  - `cal.1960-01-09.china-agriculture-2` (the Sichuan winter drive), `cal.1960-01-10.china-agriculture-7` (Fu County's orchards) and `cal.1960-04-06.china-agriculture` (Tan Zhenlin's report on the farm program): `china-agriculture` stays primary and Irrigation is struck. Water works are only one part of each entry.
  - `cal.1960-02-25.china-agriculture` (the urgent drought directive): Irrigation is now primary, with `china-industry-machines` in `also:`. The directive is on the delivery and repair of irrigation machinery and pumps.
  - `cal.1960-03.china-leadership-11` (the Hunan report): Irrigation is now primary, with `china-famine` in `also:`. The report leads with the water works, and the famine thread stays for its rations and welfare.
  - `cal.1960-06-23.china-agriculture` (the Yellow River water released to Shandong): Irrigation is now primary. The Mar. 4 row on dividing the river's water (`cal.1960-03-04.china-agriculture`) was already filed there.
- **A primary that is not the entry's matter (1).** `cal.1960-06-12.china-economy`: the Center's directive is titled "on guaranteeing railway traffic safety in the flood season". The unsure pass made Irrigation primary. I made `china-transport` primary again, with Irrigation in `also:`.
- **A thread the matter needs was missing (3).**
  - `cal.1965-02-04.voting-rights`: added `britain`. The news conference takes up not sending Humphrey to Churchill's funeral. The other funeral rows (Jan. 24, 27 and 30) are filed under Britain. The unsure pass struck Europe and the alliance but put no nation in its place.
  - `cal.1960-02-24.china-leadership-3` (Yang Shangkun at Bengbu): kept `china-industry-light`, which the unsure pass dropped. The tour took in a glass works and a sweet-potato processing plant, beside the sluice and the machinery works it kept.
  - `cal.1960-06-30.china-agriculture`: Irrigation is now primary. The directive is titled "on the time of the Yellow River release and the opening of the Huai flood storage areas". It follows the June 23 row above.

Rows changed: 12 (one struck, one added, ten changed). The file has 237 rows. Six of the 12 faults were in settled rows.

## Judgments left as filed, worth the owner's look

- The Skybolt and Nassau rows (Nov.-Dec. 1962) stay under Europe and the alliance, with `defense` and `britain` in `also:`. They are a U.S.-British nuclear arrangement, which the owner's answer 3 seems to cover ("bilateral, formal or informal").
- Rows on one nation's business with no security arrangement were moved to Britain or Canada. A few rows on several nations now have no European thread: `cal.1968-01-07.economy` (the payments trip; it also has Wilson on the cost of British troops in Germany) and `cal.1968-06.soviet-union` (the systems analysis institute at Sussex).
- The leaders' visits to dams and reservoirs stay under China: Leadership, as the unsure pass filed them (Yang Shangkun on Feb. 18, 20 and 24, Zhu De on June 24, Liu Shaoqi at the Three Gorges site on May 16). Most of their other tour entries in 1960 are filed that way. Liu Shaoqi at Sanmenxia (Apr. 23) stays under Liu Shaoqi. Zhu De at Maotiao (Mar. 1) stays under Electric power.
- `cal.1960-01.china-leadership-6` (Gansu orders 209 reservoirs, by Yang Jisheng) stays under Famine. `cal.1960-01.china-agriculture-5`, the same order from the Gansu committee's own report, is under Irrigation.
- `cal.1965-06-30.europe-and-the-alliance` (Gordon Walker on the war) is filed under Vietnam: Diplomacy. Its matter is how the U.S. leaders judge the war, so Vietnam itself may fit better.
- The `press-and-broadcasting` thread stays on the two *Globe and Mail* rows and the *Cankao xiaoxi* Guinea row, as the entries already had it. Its statement is the U.S. President and the press.

## The dry run

`python3 tools/threads/apply_new.py --dry-run notes/threads/new/f17-file-4.tsv` was run after this note was written. Its last lines are in the auditor's report. Nothing was applied.
