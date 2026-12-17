# Threads filing f17-file-8: the audit

This audit checks `notes/threads/new/f17-file-8.tsv`. That file files data rows 1660-1896 of `notes/leftovers/threads-to-file-2026-12-16.tsv` (lines 1661-1897 of that file, 237 entries). The rebuild script proposed `china-shipping` for 190 of them and `china-forests` for 47. A first filer wrote the file, and a second pass settled its 40 unsure rows. The audit was run on Opus on Dec. 17, 2026. I mended the TSV in place. Nothing in `lists/`, `th.yaml` or `sources/` was changed, and nothing was applied.

## What I read

- `rules/briefs/job.md`, `CLAUDE.md`, the owner's Dec. 16 notes under "# threads" and the answers after them in `rules/owner-words/2026-12.md` (answers 3, 4, 7 and 8 above all), `notes/proposals/regional-threads-2026-11-28.md`, the STYLE note at the head of `tools/threads/rebuild.py`, and the docstring of `tools/threads/apply_new.py`.
- The thread tree in `lists/cal/th.yaml`: every slug and its parent, and the statements of `china-shipping`, `china-transport`, `china-forests`, `china-agriculture-pigs`, `china-famine`, `china-propaganda`, `china-united-front`, `china-foreign`, `china-zhou-foreign`, `europe-and-the-alliance`, `overseas-chinese`, `farm`, `trade`, `health`, `economy`, `defense`, `foreign-aid` and `law-of-the-sea`.
- The two earlier reports (the first filer's and the unsure pass's).
- Every one of the 237 entries, read whole with `./bib show` (the line, the place, the thread and `also:`; the note where it bore on the thread). The 40 rows whose basis begins "settled:" were read first. Then came a sample of 47 rows, one in five, drawn with Python's `random.Random(20261217).sample` from row numbers 1-237; 8 of the 47 were settled rows. The sample held 6 faults, more than two, so I read all the other rows as well.

## Checks by script, over the whole TSV

The checks are in `tools/threads/check_new_tsv.py` (it only reads). I ran it before and after the mends: `python3 -I tools/threads/check_new_tsv.py notes/threads/new/f17-file-8.tsv --slice notes/leftovers/threads-to-file-2026-12-16.tsv 1660 1896`.

- One row for each id of the slice: yes. There are 237 rows, with no id missing, none extra and none twice. The order of the rows is unchanged.
- Every row has four columns, and every primary and every `also:` slug is in `th.yaml`: yes, before and after the mends.
- No `also:` holds its row's primary, and no slug is given twice: none does.
- No thread beside its own parent, child or other ancestor: none, before and after. The filers had already struck `china-agriculture` where `china-famine` (its child) stood, and `china` where a China subthread was primary.
- Rows whose basis begins "settled:": 40. Rows whose basis begins "health:": 1 (`cal.1961-09-20.china-leadership-9`, disease control in a Sichuan commune during the famine). The first filer had three; the unsure pass settled the other two (`cal.1960-02-20.china-agriculture`, the pig epidemic, now under `china-agriculture-pigs`; `cal.1963-10-07.china-economy`, liver surgery, now under `china-propaganda`), so their basis now begins "settled:".

## The settled rows

Of the 40 settled rows, 37 stand as the unsure pass left them. Three are mended below: `cal.1965-04-16.china-leadership-4`, `cal.1961.china-leadership-63` and `cal.1963-05-13.china-leadership`.

## Faults, by kind

There are 27 faults, in 26 rows. All 26 rows are mended. Each mended row keeps its basis, with "| audit:" and the reason added at the end.

- **A primary changed while the basis says "kept" (9).** In most of these the primary had been taken from the id (`cal.1960-10.china-economy` filed under `china-economy`), when the entry's thread is another. I set each row back to the entry as it stands. The rows: `cal.1960-05-20.china-economy-2` and `cal.1960-10-09.china-economy` (`china-industry-light`); `cal.1960-10.china-economy`, `cal.1960-10.china-economy-2`, `cal.1960-10.china-economy-3` and `cal.1960-11-08.china-economy` (`china-transport`, with `china-coal` and `china-industry-steel`); `cal.1960-12-13.china-economy` (`china-transport`); `cal.1961-01-14.china-leadership` (`china-twelve-articles`, the Ninth Plenum); `cal.1964-02-29.china-leadership-4` (`china-africa-tour`, which the row had dropped: the Ceylon visit is a stop of the tour).
- **A U.S. thread newly added to an entry with nothing American (4).** The filers dropped `farm` from Chinese entries because it is the U.S. thread, as the owner's Dec. 16 note asks. By the same rule, a filer should not add another U.S. thread. I struck `health` from `cal.1961-09-20.china-leadership-9`, `trade` from `cal.1961.china-leadership-63` (the silver bars) and `cal.1961-03-13.china-leadership-12` (Zhu De at the Canton conference on exports), and `defense` from `cal.1962.china` (Taipei's invasion plan).
- **A China subthread where it is not the entry's matter (6).** `china-forests` struck from `cal.1965-04-16.china-leadership-4` (the timber felled is one figure among a county's), and from `cal.1969-05-07.china-leadership-2` and `cal.1969-05-08.china-leadership` (the lumber mill is only the case, as the settled rows of May 5 and 8 say). `china-transport` struck from `cal.1961-08-20.china-leadership-9` (Zhu De travels by river steamer, like the settled Liu row of May 15, 1960) and from `cal.1965-03-23.china-leadership-14` (the Navy's war readiness). `china-shipping` struck from `cal.1964-01-13.china-leadership` (Tema is Ghana's harbor; the Port Said and Koulikoro rows carry no shipping either).
- **Seaborne matter left in inland transport (3).** The owner put coasting and seaborne transport under China: shipping and took it out of railways and inland transport. I struck `china-transport` from `cal.1963-08-26.china-leadership-3` (the safety of ocean ships), `cal.1964-01-06.china-leadership-12` (Lianyungang port) and `cal.1964-02-16.china-leadership-5` (Huangpu port). The filers had already done this for the Qinhuangdao rows.
- **The actor's thread dropped when the primary moved (3).** Three Yuejin and ocean-ship rows moved Zhou's entries to `china-shipping` and dropped his thread, where the rows of May 8 and 10, 1963 keep it. I restored `china-zhou-foreign` in `cal.1963-05-01.china-leadership` and `cal.1963-05-13.china-leadership`, and `china-zhou` in `cal.1963-08-26.china-leadership-3`.
- **China: shipping missing where the port handling of imported grain is part of the matter (2).** `cal.1961-02-11.china-leadership-11` (half of Chen Yun's letter is on unloading foreign grain ships at Xingang) and `cal.1961-01-30.china-leadership` (the group to receive imported grain at the ports, which already jam). This matches the Xingang rows of Feb. 1961, which the filer gave `china-shipping`.

Rows changed: 26 of 237.

## Judgments left as filed, worth the owner's look

- `cal.1963-12-20.china-foreign-2`: a *Renmin ribao* commentary on the NATO council. The first filer made `europe-and-the-alliance` the primary, with `china-foreign` in `also:`. Both threads are kept, so only the primary is in question; the actor is Peking's paper, and the matter is NATO.
- `cal.1962-12-29.china-3`: armed agents landed from Taiwan, filed under `china-political-legal` with `china-foreign`. Taiwan is named in the statement of `china-united-front`. The unsure pass already flagged it.
- `cal.1969-05-05.china-leadership-3`: the unsure pass dropped `india-and-china-cultural-revolution` (China: Cultural Revolution) without a word. The sibling rows of May 7 and 8 do not carry it, so I left it out.
- Many Chinese entries in this file already carry U.S. threads that the filers did not add: `trade` (for example the trade and navigation treaties of 1962, and Zhou's grain imports of July 1961), `economy`, `defense` and `foreign-aid`. Across the calendar there are hundreds of such entries. I left them. They need one ruling for all, not a change in a few rows. Once these threads take "U.S.:", they will be wrong on these entries.
- There is no "China: health" thread. The health row above, the pig epidemic and the liver surgery would move if one were made.

## The dry run

`python3 tools/threads/apply_new.py --dry-run notes/threads/new/f17-file-8.tsv` was run after this note was written. Its last lines are in the auditor's report. Nothing was applied.
