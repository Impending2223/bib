# Threads filing, U.S. cut, slice 5: the audit

This is the audit of `f17-us-5.tsv`, the threads filing of data rows 969-1210 of `notes/leftovers/threads-us-cut-2026-12-16.tsv` (file lines 970-1211, 242 entries, all of group `both`). Each row is an entry filed under a thread that is to take "U.S.:" which shows a foreign sign and no U.S. place. I mended 3 rows of the TSV in place. Nothing was applied or committed.

## What I read

- The job brief (`rules/briefs/job.md`) and the assignment.
- The owner's words in `rules/owner-words/2026-12.md`: the Dec. 16 "# threads" notes, the answers "Threads, 1 of 8" to "8 of 8", the answer on a first cut of entries that are not really "U.S.:", the answer "U.S. cut, the misses ... By the actor", and the answer "A thread beside its parent? Never beside any ancestor".
- `notes/proposals/regional-threads-2026-11-28.md`.
- The STYLE note at the head of `tools/threads/rebuild.py` (STYLE 6 is the U.S. cut), and `tools/threads/apply_new.py`.
- The statements in `lists/cal/th.yaml` of Press and broadcasting, Program and Republican Party, and the parents of the threads the rows use.
- The two earlier reports: the first pass (242 rows, 9 unsure) and the unsure pass (9 rows settled, with a basis beginning "settled:").
- The audits of slices 1, 2 and 4 of the same list, for the form and the rule as applied there.
- The Hong Kong row of `sources/places.yaml` (in: uk), and the other Ta Kung Pao entries of the calendar (`./bib find Ta Kung Pao`): its editorial is filed under China: Foreign affairs.

The rule I audited against: the actor is whoever did the act. An entry whose actor is foreign goes to its nation's thread, or to the region's thread where the nation has none. The U.S. thread stays in also only where the act addresses or concerns the U.S. An entry whose actor is the U.S., or that is a U.S. matter, keeps its thread. A thread never sits beside any of its ancestors.

## The checks by script

I ran these over the whole TSV, before and after the mends.

- One row for each of the 242 ids of the slice, in the slice's order. None is missing, doubled or from outside the slice. Passed both times.
- Every row has four columns, and no also holds a space. Passed both times.
- Every slug, primary and also, is in `lists/cal/th.yaml` (381 threads). Passed both times.
- No row has its primary in its also, and no also lists a thread twice. Passed both times.
- No row puts a thread beside its own parent or child, or any other ancestor. Before the mends this failed on 2 rows: `republican-party-congress` beside its parent `republican-party`. In both the entry already held the pair and the row kept it. After the mends it passed.
- Every id is a calendar entry. Passed both times.

I also compared every row with its entry as it stands. Before the mends 5 rows changed an entry, all moves to a nation's thread. After them 8 rows change an entry (listed below under "The dry run").

## What I read by eye

Each row below was read with `./bib show`, against its primary, also and basis.

- All 9 rows whose basis begins "settled:". No fault.
- A sample of one in five of the other 233 rows: 47 rows, drawn with Python's `random.seed(1217)` and `random.sample`. They are the rows at file lines 2, 6, 8, 15, 19, 23, 38, 41, 46, 48, 56, 65, 76, 87, 94, 102, 109, 111, 120, 132, 134, 135, 136, 137, 141, 142, 155, 157, 165, 166, 178, 179, 182, 189, 202, 203, 204, 213, 215, 220, 222, 225, 226, 227, 230, 232 and 235. No fault.
- The sample had no faulty row, so a full reading was not required. I read every other row too, with `./bib show` over the whole file: the line, the place, the thread, the also and the tags of each, and the notes of rows 2-60. That reading found one fault, below.

## Faults found, by kind

3 faults in 3 rows. None was among the settled rows or in the sample.

- A thread kept beside its own parent: 2 (found by the script).
  - `cal.1962-03.republican-party-congress`: republican-party taken out of also.
  - `cal.1967-05.republican-party-congress-2`: republican-party taken out of also; china stays.
- A foreign actor kept on a U.S. thread: 1 (found by eye, outside the sample).
  - `cal.1964-01-22.robert-kennedy`: the entry is Sukarno speaking to Cindy Adams, his biographer, at Djakarta: "I have agreed to a cease-fire," and "Bob is very warm." Robert Kennedy does nothing in it. Indonesia is made primary. The act concerns Robert Kennedy's mission, so robert-kennedy stays in also.

## Rows changed

3 rows changed. I kept each row's basis and added a note in brackets beginning "audit:". The other 239 rows are unchanged.

## Health

0 rows have a basis beginning "health:".

## Left for the owner

These are defaults, not faults.

- `cal.1960-01-11.press-and-broadcasting` (*Ta Kung Pao* at Hong Kong prints an American newsreel's story): filed under China, with Press and broadcasting in also. The gazetteer puts Hong Kong in the United Kingdom, so Britain is the other choice. I kept China because the paper is Peking's paper in Hong Kong and the calendar already files its editorial under China: Foreign affairs.
- `cal.1962-12.robert-kennedy`: Bolshakov asks Robert Kennedy to stop an article, Robert Kennedy answers, and Bolshakov is recalled. Both men act, so it stays on Robert Kennedy. Soviet Union is not in its also; it could be added.
- `cal.1964-01-23.robert-kennedy`: Sukarno agrees to a cease-fire in his talks with Robert Kennedy. Both men act, so it stays on Robert Kennedy, with Indonesia in also.
- Some rows keep Europe and the alliance in also only because the entry already holds it, for example `cal.1963-06-24.peace-corps`, `cal.1962-02-24.robert-kennedy`, `cal.1964-01.robert-kennedy-3`, `cal.1964-06-26.robert-kennedy` and `cal.1966-01-23.press-and-broadcasting`. The filings of Europe and the alliance (`f17-file-3.tsv`, `f17-file-4.tsv`, `f17-file-13.tsv`) deal with them.
- 16 ids of this slice are also in other filings: `anz.tsv`, `cm-b.tsv`, `cm-d.tsv`, `jd.tsv`, `los.tsv`, `f17-file-2.tsv`, `f17-file-3.tsv`, `f17-file-4.tsv`, `f17-file-10.tsv`, `f17-file-11.tsv` and `f17-file-13.tsv`. None of them sets a different primary, and none holds the 3 rows I changed.

## The dry run

`python3 tools/threads/apply_new.py --dry-run notes/threads/new/f17-us-5.tsv`: entries read 242; thread changed 6; also changed 2; unchanged 234; added to also: `press-and-broadcasting` 3, `program` 2, `robert-kennedy` 1; nothing refused; "dry run: nothing written". Not applied.

The 6 thread changes are the 5 moves of the first pass (China, Soviet Union, Britain, Japan, France) and `cal.1964-01-22.robert-kennedy` (Indonesia). The 2 also changes are the two Republican rows.
