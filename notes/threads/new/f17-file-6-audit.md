# Threads filing, file 6: the audit

This is the audit of `f17-file-6.tsv`, the threads filing of data rows 1186-1422 of `notes/leftovers/threads-to-file-2026-12-16.tsv` (file lines 1187-1423, 237 entries). Almost all are China entries of 1960-1969 that the rebuild script flagged for the new Pigs and Irrigation subthreads. I mended the TSV in place. Nothing was applied or committed.

## What I read

- The job brief (`rules/briefs/job.md`) and the assignment.
- The owner's words of Dec. 16 in `rules/owner-words/2026-12.md`: the "# threads" notes, the answers to "Threads, 1 of 8" to "8 of 8", the ruling "never beside any ancestor", and the answer on a "China: health" thread ("Decide after threads").
- `notes/proposals/regional-threads-2026-11-28.md`.
- The STYLE note at the head of `tools/threads/rebuild.py`, and the head of `tools/threads/apply_new.py`.
- The statements in `lists/cal/th.yaml` of the threads the file uses: Agriculture, Pigs, Irrigation, Famine, Electric power, Finance and economy, Propaganda and culture, Lei Feng, Dazhai, Daqing, Wuhan and the army, Zhou Enlai, Comecon, and the U.S. threads Farm, Economy, Trade, Health and Press and broadcasting.
- The audit of file 12 (`f17-file-12-audit.md`), for its form.
- The two earlier reports: the first pass (237 rows, 23 unsure) and the unsure pass (23 rows settled, basis "settled:").

## The checks by script

I ran these over the whole TSV, before and after the mends.

- One row for each of the 237 ids of the slice. No id is missing, none is doubled, and none is from outside the slice. Passed both times.
- Every row has four columns, and no also holds a space. Passed both times.
- Every slug, primary and also, is in `lists/cal/th.yaml`. Passed both times.
- No row has its primary in its also, and no also lists a thread twice. Passed both times.
- No row puts a thread beside its own parent or child (checked up each thread's line of parents). Before: 8 pairs in 7 rows failed. After: none.
- Every id is an entry in the calendar: all 237 were printed by `./bib show`.
- 30 ids of this slice also stand in other slices of the same list, and so in `f17-file-4.tsv`, `f17-file-5.tsv`, `f17-file-7.tsv` and `f17-file-8.tsv`. `apply_new.py` writes nothing if two TSVs set one entry's thread differently. Before: 4 ids had a different primary and 1 a different also. After: all 30 agree with the other files.

## What I read by eye

Each row was read whole with `./bib show`, against the row's primary, also and basis, and against the slice's thread, also, proposal and reason.

- All 23 rows whose basis begins "settled:".
- A sample of one in five of the other 214 rows: 43 rows, drawn with Python's `random.Random(20261217).sample`.
- The sample held more than two faults (among them `cal.1960-01-11.china-models`, `cal.1960-04-07.china-agriculture`, `cal.1960-01-14.africa-algeria-morocco` and `cal.1961-01-21.china-leadership`). So I read the other 171 rows too. Every row of the file has been read.

## Faults found, by kind

22 rows had faults. Some rows had more than one kind, and each row is counted once below, under its main fault.

- A thread beside its own parent: 7 rows. In 5 the pair was already on the entry and the first filer kept it; in 2 the filer put it there. I kept the child, as rebuild STYLE 5 does, except where the child was not the matter.
  - `cal.1960-01-11.china-models`: china-propaganda taken out.
  - `cal.1960-04-07.china-agriculture`: primary Famine, steel in also.
  - `cal.1960-09-08.china-agriculture` and `-2`: primary Famine.
  - `cal.1961-10-12.china-leadership-9`: primary Famine, Pigs in also.
  - `cal.1960-03.china-leadership-11`: primary Irrigation, Famine in also (as file 4 has it).
  - `cal.1961-12-09.china-leadership-5`: Irrigation taken out, since water works are one item of many (as file 5 has it).
- A primary that differs from another file's for the same entry: 3 rows. I took the other file's choice, which fits the line as well or better.
  - `cal.1960-06-30.china-agriculture`: primary Irrigation. The line is the Yellow River release and the Huai flood storage areas.
  - `cal.1961-12-15.china-leadership-9`: primary Famine, Irrigation in also. The matter is the evicted people.
  - `cal.1966-04-05.china-leadership-2`: primary Irrigation, Zhou in also (the Yuecheng reservoir).
- A U.S. thread kept on an entry with no U.S. matter: 6 rows. The owner's Dec. 16 notes make these "U.S.:" threads.
  - `cal.1961-04-15.china-leadership-10` and `cal.1961-09-17.china-leadership`: Farm taken out.
  - `cal.1961-12-16.china-leadership-3`: Economy replaced by China's Finance and economy.
  - `cal.1960-03-29.china-leadership-9`: Trade taken out.
  - `cal.1960-04-04.china-leadership-2`: Health replaced by China's Propaganda and culture, whose statement takes health.
  - `cal.1960-01-14.africa-algeria-morocco`: Press and broadcasting taken out.
- An also with no ground in the line: 2 rows.
  - `cal.1961-01-21.china-leadership`: West Germany taken out. The guests are East German; Comecon stays.
  - `cal.1960.china-leadership-62`: Zhou Enlai taken out. The Zhou of the line is a farmer.
- A subthread put where it is not the matter: 1 row.
  - `cal.1968-02-03.china-leadership-2`: Irrigation taken out. Liujiaxia is a hydroelectric station, and Electric power's statement takes the dams built for power.
- An also struck on a wrong ground: 1 row.
  - `cal.1968-06-28.china-leadership-2`: Comecon put back. The first filer struck it because Albania left Comecon after 1961, but Comecon's statement names Albania. Other rows of the file keep Comecon on China's dealings with East Germany and the Soviet bloc.
- An also left out where the line's matter holds it: 2 rows.
  - `cal.1961-08-08.china-leadership-9`: Pigs added. The sows report and the Xiaozheng herd figures are half the line.
  - `cal.1961-07-13.china-leadership-9`: Pigs added. The sows are one of Chen Yun's three questions, as in the Suzhou and Tianjin rows the file already gives Pigs.

Where the faults were found: 6 among the 23 settled rows, 6 in the sample of 43, and 10 in the reading of the other 171.

## Rows changed

22 rows changed. I kept each row's basis and added a note in brackets beginning "audit:". The other 215 rows are unchanged.

## Health

1 row has a basis beginning "health:": `cal.1960-04-04.china-leadership-2` (Zhou on Peking's public health). 2 more rows carry "health:" right after "settled:": `cal.1960-02-20.china-agriculture` (pigs dying in an epidemic) and `cal.1961-10-12.china-leadership-9` (rinderpest, swine fever and chicken flu in Guangdong). Both are animal disease, not human health.

## Left for the owner

These are choices the rules allow, not faults. I left them as filed.

- Whether "health:" should take animal disease (the 2 rows above).
- Pigs on propaganda about pigs. Stories, rhymes and pictures in *Renmin ribao* on the pig drive keep Pigs in also. So do the two rows on the made-up "Chairman Mao comes to our pig farm" (`cal.1960-05.china-leadership-25`, `cal.1960-12-27.china-leadership-8`), where the matter is the made-up quotation more than the pigs.
- Pigs on foreign pig farms. `cal.1960-01-11.korea-3` (a North Korean co-operative's pig farm) and `cal.1960-01-09.china-agriculture-11` (Soviet, East German and Czech methods) are in Pigs because *Renmin ribao* printed them for China's pig drive. The owner said Pigs is China only.
- Zhou's inspections in Hebei in April 1966. The Yuecheng reservoir row is now under Irrigation (as file 8 has it), but the rows on the wells (`cal.1966-04-02.china-leadership-2`, `cal.1966-04-03.china-leadership`, `cal.1966-04-05.china-leadership`) stay under Zhou Enlai with Irrigation in also.
- `cal.1968-06-19.china-leadership` (Zhou to Nyerere) gives half its line to water conservancy but has no Irrigation.
- `cal.1967-08-29.china-leadership-6` (the Daoxian killings in Hunan) is under Wuhan and the army, which the filing did not change.
