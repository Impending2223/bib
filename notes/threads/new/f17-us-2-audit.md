# Threads filing, U.S. cut, slice 2: the audit

This is the audit of `f17-us-2.tsv`, the threads filing of data rows 243-484 of `notes/leftovers/threads-us-cut-2026-12-16.tsv` (file lines 244-485, 242 entries, all of group `both`). Each row is an entry filed under a thread that is to take "U.S.:" which shows a foreign sign and no U.S. place. I mended the TSV in place. Nothing was applied or committed.

## What I read

- The job brief (`rules/briefs/job.md`) and the assignment.
- The owner's words in `rules/owner-words/2026-12.md`: the Dec. 16 "# threads" notes, the answers "Threads, 1 of 8" to "8 of 8", the answer on a first cut of entries that are not really "U.S.:", the answer "By the actor" on the entries with a U.S. word, the answer "A thread beside its parent? Never beside any ancestor", and the answer on a "China: health" thread ("Decide after threads").
- `notes/proposals/regional-threads-2026-11-28.md`.
- The STYLE note at the head of `tools/threads/rebuild.py` (STYLE 6 is the U.S. cut), and `tools/threads/apply_new.py`.
- The statements in `lists/cal/th.yaml` of Europe and the alliance, Comecon, Soviet forces and Thule.
- `f17-us-1.tsv` and its audit, for how slice 1 filed foreign papers, bodies the U.S. belongs to, and nations with no thread.
- The two earlier reports: the first pass (242 rows, 12 unsure) and the unsure pass (12 settled, with a basis beginning "settled:").

The rule I audited against: the actor is whoever did the act. An entry whose actor is foreign goes to its nation's thread, or to the region's thread where the nation has none. The U.S. thread stays in also only where the act addresses or concerns the U.S. An entry whose actor is the U.S., or that is a U.S. matter, keeps its thread. A foreign paper's own editorial or commentary is a foreign act; a foreign paper or radio that only reports a U.S. act is a source. A thread never sits beside any of its ancestors.

## The checks by script

I ran these over the whole TSV before and after the mends.

- One row for each of the 242 ids of the slice, in the slice's order. Before the mends this failed: the file began one row early and ended one row early. It held `cal.1960-01-03.defense` (data row 242, which is in slice 1) and lacked `cal.1968-04-25.elections-1968-2` (data row 484). After the mends it passed.
- Every row has four columns, and no slug holds a space. Passed both times.
- Every slug, primary and also, is in `lists/cal/th.yaml` (381 threads). Passed both times.
- No row has its primary in its also, and no also lists a thread twice. Passed both times.
- No row puts a thread beside its own parent or child, or any other ancestor. Before the mends this failed on 4 rows: 2 where the row added the parent, and 2 where the entry already held the pair and the row kept it. After the mends it passed.
- Every id is a calendar entry. Passed both times.

I also printed every row beside its entry as it stands (thread, also, place, tags and line), and listed every thread each row adds, takes out or makes primary.

## What I read by eye

Each row below was read whole with `./bib show`, against its primary, also and basis.

- All 12 rows whose basis begins "settled:".
- A sample of one in five of the other 230 rows: 46 rows, drawn with Python's `random.seed(1217)` and `random.sample`, after the slice's first and last rows were mended. They are the rows at lines 2, 9, 10, 17, 21, 24, 37, 41, 46, 48, 56, 65, 77, 89, 95, 104, 112, 114, 123, 136, 138, 139, 140, 141, 145, 146, 160, 162, 170, 171, 182, 183, 186, 192, 206, 208, 214, 216, 221, 226, 227, 228, 229, 231, 236 and 239 of the file.
- The sample had 3 faulty rows: `cal.1967-03-03.elections-1968`, `cal.1960-03-03.elections-1960-religion` and `cal.1967-03.elections-1968-2`. That is two or more, so I read the other 184 rows whole with `./bib show` too. All 242 rows were read whole.

## Faults found, by kind

22 faults in 22 rows.

- The slice's bounds one row off: 1 fault, 2 rows. `cal.1960-01-03.defense` taken out (slice 1 files it). `cal.1968-04-25.elections-1968-2` added: Fulbright's letter on the U.S. election, a U.S. actor, so Elections 1968 with nothing in also.
- A foreign actor kept on a U.S. thread: 3.
  - `cal.1960-01-08.defense-8`: the act is the London *Daily Telegraph*'s editorial. Britain is primary, with defense in also. Slice 1 filed a British editorial the same way.
  - `cal.1960-01-04.elections-1960-rockefeller`: the act is the commentary of *Rude Pravo*, the Czechoslovak party daily. Czechoslovakia has no thread, so Comecon is primary, with the Rockefeller thread in also.
  - `cal.1968-01-22.defense-thule-2`: the Danish government is the only actor. Denmark has no thread, and the Greenland overflights fall under the defense agreement of 1951, which is within Europe and the alliance's statement. Europe and the alliance is primary, with Thule in also.
- A U.S. act, or an act with the U.S. among its actors, moved to a foreign thread: 2.
  - `cal.1960-11-19.economy-3`: Anderson tells Erhard. Economy stays primary, with West Germany in also, as the entry now stands.
  - `cal.1967-01-21.economy`: the communiqué of five finance ministers, Fowler among them, and Callaghan's and Fowler's talk. Economy stays primary, with Britain, France, West Germany and Italy in also. Europe and the alliance stays struck.
- A thread beside its own parent: 4.
  - `cal.1960-01-08.defense-8`: Soviet forces beside Defense. Soviet forces is dropped, as the editorial is no intelligence estimate (mended with the fault above).
  - `cal.1960.defense-soviet-forces`: Defense taken out of also.
  - `cal.1967-03-03.elections-1968`: Vietnam taken out of also, beside Vietnam: Elections.
  - `cal.1967-10-06.elections-1968`: Vietnam taken out of also, beside Vietnam: Support.
- Europe and the alliance added to also for a matter outside its statement (NATO and the security arrangements to which the U.S. is a party): 12. It is struck from `cal.1962-03-06.economy`, `cal.1965-05-13.economy`, `cal.1968-01-05.economy`, `cal.1968-03-29.economy`, `cal.1961-12.economy-gold`, `cal.1967-12-16.economy-gold`, `cal.1968-03-10.economy-gold`, `cal.1960-03-03.elections-1960-religion`, `cal.1961-11-22.elections-1964`, `cal.1963-09.elections-1964-3`, `cal.1964-08-01.elections-1964-johnson` and `cal.1967-03.elections-1968-2`. The rows that add it for NATO's forces or the Danish defense agreement keep it.

Where the faulty rows were found: 4 among the 12 settled rows; 3 in the sample (one of them also by the script); 4 more by the script alone (the 2 rows of the bounds and 2 parent pairs); and 11 in the reading of the other rows (Erhard and 10 of the Europe and the alliance rows).

## Rows changed

22 rows changed: 1 taken out, 1 added and 20 mended. In each mended row I kept the basis and added a note in brackets beginning "audit:"; the added row's basis begins "audit:". The other 221 rows are unchanged.

## Health

0 rows have a basis beginning "health:". The slice has no Health row.

## Left for the owner

These are defaults or judgments, not faults.

- `cal.1967-12-15.economy-gold` stays on the Gold thread, as the unsure pass settled it. Ansiaux speaks for the Germans, Italians, Dutch and Swiss, members of the gold pool, to which the U.S. belongs; slice 1 kept such bodies' acts on their U.S. threads. If the owner wants the foreign members' act filed apart, it has no fitting thread: Belgium has none, and the gold pool is not within Europe and the alliance's statement.
- Rows where a foreign official speaks to a U.S. official go to the foreign nation (Blessing, Baumgartner, Cobbold, Schiller, Sharp); rows where the U.S. official speaks first stay. `cal.1968-11-20.economy-franc` (Schiller at the Group of Ten in Bonn, with the Ten's credit, the U.S. a part) goes to West Germany by Schiller's act; it could stay on the franc thread if the owner reads the Ten's credit as the act.
- `cal.1960-01-07.defense-3` (Reuters: diplomatic observers in London on Eisenhower's Atlas disclosure) stays on Defense: the observers are unnamed, and the act they speak of is American.
- Europe and the alliance is held already, outside its statement, by many entries of this slice (the sterling and gold rows above all). I left those as the entries hold them; the re-filing pass of the Nov. 28 proposal is the place for them.

## The dry run

`python3 tools/threads/apply_new.py --dry-run notes/threads/new/f17-us-2.tsv`, after the mends: entries read 242; thread changed 15; also changed 134; unchanged 93; added to also, most often: `britain` 32, `soviet-union` 25, `vietnam` 23, `france` 21, `west-germany` 21; nothing refused; "dry run: nothing written". Not applied.
