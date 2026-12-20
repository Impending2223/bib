# Threads filing, U.S. cut, slice 1: the audit

This is the audit of `f17-us-1.tsv`, the threads filing of data rows 1-242 of `notes/leftovers/threads-us-cut-2026-12-16.tsv` (file lines 2-243, 242 entries: 153 of group `foreign`, 89 of group `both`). Each row is an entry filed under a thread that is to take "U.S.:" which shows a foreign sign and no U.S. place. I mended the TSV in place. Nothing was applied or committed.

## What I read

- The job brief (`rules/briefs/job.md`) and the assignment.
- The owner's words in `rules/owner-words/2026-12.md`: the Dec. 16 "# threads" notes, the answers "Threads, 1 of 8" to "8 of 8", the answer on a first cut of entries that are not really "U.S.:", the answer "A thread beside its parent? Never beside any ancestor", and the answer on a "China: health" thread ("Decide after threads").
- `notes/proposals/regional-threads-2026-11-28.md`.
- The STYLE note at the head of `tools/threads/rebuild.py` (STYLE 6 is the U.S. cut), and `tools/threads/apply_new.py`.
- The statements in `lists/cal/th.yaml` of Comecon, South Asia, Foreign aid, Immigration, Space and the Garrison subthread, and the Comecon rule in `notes/threads/new/cm-c.md`.
- The two earlier reports: the first pass (242 rows, 71 unsure) and the unsure pass (69 settled, with a basis beginning "settled:"; 2 left).

The rule I audited against: the actor is whoever did the act. An entry whose actor is foreign goes to its nation's thread, or to the region's thread where the nation has none. The U.S. thread stays in also only where the act addresses or concerns the U.S. An entry whose actor is the U.S., or that is a U.S. matter, keeps its thread. A thread never sits beside any of its ancestors.

## The checks by script

I ran these over the whole TSV before and after the mends.

- One row for each of the 242 ids of the slice, in the slice's order; none missing, doubled or from outside the slice. Passed both times.
- Every row has four columns, and no also holds a space. Passed both times.
- Every slug, primary and also, is in `lists/cal/th.yaml` (381 threads). Passed both times.
- No row has its primary in its also, and no also lists a thread twice. Passed both times.
- No row puts a thread beside its own parent or child, or any other ancestor. Before the mends this failed on 2 rows; after them it passed. In both rows the pair was already in the entry, and the row kept it.
- Every id is a calendar entry. Passed both times.

I also printed every row beside its entry as it stands (thread, also, place, tags and line), and read that list through for all 242 rows.

## What I read by eye

Each row below was read whole with `./bib show`, against its primary, also and basis.

- All 69 rows whose basis begins "settled:".
- A sample of one in five of the other 173 rows: 35 rows, drawn with Python's `random.seed(1217)` and `random.sample`. They are the rows at positions 1, 9, 11, 20, 25, 31, 32, 51, 58, 63, 70, 78, 90, 94, 124, 144, 150, 157, 165, 167, 177, 184, 191, 193, 195, 196, 197, 201, 202, 215, 217, 220, 225, 231 and 234 of the file.
- The sample had one faulty row (`cal.1967-03-02.assassination`), which is fewer than two. So I did not read the other 138 rows whole with `./bib show`. I read their lines, threads and tags in the printed list above.

## Faults found, by kind

6 faults in 6 rows.

- A thread kept beside its own parent: 2.
  - `cal.1960-04-12.defense-soviet-forces`: defense taken out of also.
  - `cal.1967-03-02.assassination`: the Garrison subthread made primary in place of Assassination, with robert-kennedy in also. The call reports on Garrison's files.
- A U.S. act, or an act with the U.S. among its actors, moved to a foreign thread: 2.
  - `cal.1963-12-05.assassination-2`: the entry is the CIA's report to Bundy, dated Dec. 5 and placed at Washington. The Soviet officer's attempt at New Delhi is what the report tells. It goes back to Assassination, with soviet-union and communist-parties-abroad in also, as the entry now stands.
  - `cal.1960-01-12.space`: the actors are allied officials, Americans among them, who will consult together. Khrushchev is what they speak of, not the actor. Space stays primary, with soviet-union and europe-and-the-alliance in also.
- A foreign actor kept on a U.S. thread: 1. `cal.1960-03-23.immigration-2`: the Spanish Embassy suggests an amendment to U.S. law. Spain has no thread, so it goes to Europe and the alliance, with immigration in also, as the act addresses the U.S.
- A primary chosen by the place, not the actor: 1. `cal.1963-10-04.trade`: the only actor is the Albanian trade delegation, and Karachi is only the place it leaves. Comecon's statement names Albania, so Comecon is primary, with south-asia in also. Its sister row `cal.1963-09-20.trade` (Albania and Pakistan sign at Karachi) has two actors and stays as filed.

Where the faults were found: 4 among the settled rows, 1 in the sample, and 1 by the script outside both.

## Rows changed

6 rows changed. I kept each row's basis and added a note in brackets beginning "audit:". The other 236 rows are unchanged.

## Health

0 rows have a basis beginning "health:". The slice has two Health rows, and neither is on China: `cal.1960-01-06.health` (Soviet cancer research) goes to Soviet Union, and `cal.1968-07-29.health` (the encyclical) goes to Europe and the alliance.

## Left for the owner

These are defaults, not faults.

- 7 rows go to Europe and the alliance only because their nation has no thread: Denmark (`cal.1960-01-06.crime-and-hijacking-5`), Belgium (`-6`, `cal.1960-08-01.farm-2`), Austria (`-8`), Ireland (`cal.1960-06-03.transportation`), the Vatican (`cal.1968-07-29.health`) and Spain (`cal.1960-03-23.immigration-2`). The owner's answer keeps that thread for NATO and other security arrangements. Each needs a thread for its nation, and a script can move them once the threads exist.
- 2 rows on Taiwan stay on U.S. threads, because Taiwan has no thread and no region thread fits: `cal.1960-01-06.labor-disputes` and `cal.1960-01-03.trade` (with china-foreign in also, which it already held).
- Rows on bodies the U.S. belongs to (GATT, the OECD, the gold pool, the Group of Ten, SEATO, the IAEA) keep their U.S. threads. A single nation's own act under such a body goes to that nation, for example West Germany signing a GATT protocol.
- `cal.1960-02.foreign-aid-2` (a World Bank mission and the Western creditors' loans to India) goes to South Asia and drops Foreign aid. The line names no U.S. part, so I left it. It could keep Foreign aid in also if the owner reads the World Bank like the OECD.
- 21 Soviet space rows go to the subthread Soviet Union: Space.

## The dry run

`python3 tools/threads/apply_new.py --dry-run notes/threads/new/f17-us-1.tsv`, after the mends: entries read 242; thread changed 80; also changed 6; unchanged 156; nothing refused; "dry run: nothing written". Not applied.
