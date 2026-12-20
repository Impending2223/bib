# Threads filing, U.S. cut, slice 3: the audit

This is the audit of `f17-us-3.tsv`, the threads filing of data rows 485-726 of `notes/leftovers/threads-us-cut-2026-12-16.tsv` (file lines 486-727, 242 entries, all of group `both`). Each row is an entry filed under a thread that is to take "U.S.:" which shows a foreign sign and no U.S. place. I mended the TSV in place. Nothing was applied or committed.

## What I read

- The job brief (`rules/briefs/job.md`) and the assignment.
- The owner's words in `rules/owner-words/2026-12.md`: the Dec. 16 "# threads" notes, the answers "Threads, 1 of 8" to "8 of 8", the answer on a first cut of entries that are not really "U.S.:", the answer "By the actor" on the entries with a U.S. word, the answer "A thread beside its parent? Never beside any ancestor", and the answer on a "China: health" thread ("Decide after threads").
- `notes/proposals/regional-threads-2026-11-28.md`.
- The STYLE note at the head of `tools/threads/rebuild.py` (STYLE 6 is the U.S. cut), and `tools/threads/apply_new.py`.
- The statements in `lists/cal/th.yaml` of Europe and the alliance, United Nations, Foreign aid, South Asia, Middle East, Intelligence, Vietnam and Saigon's governments, and the lists of the subthreads of Soviet Union, Vietnam, Middle East and South Asia.
- The audits of slices 1 and 2 (`f17-us-1-audit.md`, `f17-us-2-audit.md`) and the bases of their TSVs, for how they filed foreign papers, bodies the U.S. belongs to, and nations with no thread.
- The two earlier reports: the first pass (242 rows, 18 unsure) and the unsure pass (18 settled, with a basis beginning "settled:").

The rule I audited against: the actor is whoever did the act. An entry whose actor is foreign goes to its nation's thread, or to the region's thread where the nation has none. The U.S. thread stays in also only where the act addresses or concerns the U.S. An entry whose actor is the U.S., or that is a U.S. matter, keeps its thread. A foreign paper's own editorial or commentary is a foreign act; a foreign paper that only reports a U.S. act is a source. A body the U.S. belongs to (the IAEA, the OECD and the like) keeps its U.S. thread, as slice 1 ruled. A thread never sits beside any of its ancestors.

## The checks by script

I ran `python3 -I tools/threads/check_new_tsv.py notes/threads/new/f17-us-3.tsv --slice notes/leftovers/threads-us-cut-2026-12-16.tsv 485 726` before and after the mends. It checks:

- One row for each of the 242 ids of the slice, each once, none from outside it. Passed both times.
- Every row has four columns. Passed both times.
- Every slug, primary and also, is in `lists/cal/th.yaml`. Passed both times.
- No row has its primary in its also, and no also lists a thread twice. Passed both times.
- No row puts a thread beside its own parent or child, or any other ancestor. Before the mends this failed on 1 row (`cal.1968-06.elections-1968-chennault`, where the entry already held the pair and the row kept it). After the mends it passed.

The dry run of `apply_new.py` also found every id as a calendar entry (below). I also printed every row beside its entry as it stands (thread, also, place and line), and read that list through for all 242 rows.

## What I read by eye

Each row below was read whole with `./bib show`, against its primary, also and basis.

- All 18 rows whose basis begins "settled:" (lines 16, 18, 64, 117, 118, 126, 127, 130, 132, 133, 150, 157, 163, 167, 174, 235, 238 and 239 of the file).
- A sample of one in five of the other 224 rows: 45 rows, drawn with Python's `random.seed(1217)` and `random.sample` over the file's line numbers. They are the rows at lines 2, 6, 7, 14, 20, 23, 24, 36, 39, 44, 46, 54, 63, 68, 75, 86, 92, 99, 106, 108, 119, 136, 138, 139, 140, 141, 145, 146, 161, 164, 173, 175, 186, 187, 190, 196, 209, 213, 215, 220, 226, 227, 229, 232 and 242.
- The sample had no faulty row, which is fewer than two. So I did not read the other 179 rows whole. I read their lines and threads in the printed list. Where that list raised a doubt I read the entry whole too: lines 10, 21, 114, 115, 131, 135, 144, 148, 179, 231 and 241.

## Faults found, by kind

4 faults in 4 rows.

- A thread kept beside its own parent: 1. `cal.1968-06.elections-1968-chennault`: elections-1968 taken out of also. It is the parent of the Chennault thread. The entry held the pair already. Found by the script.
- A foreign paper's news report of a U.S. act filed as a foreign act: 1. `cal.1960-01-03.foreign-aid`: the *Sunday Times* prints its Hong Kong correspondent's report of the change in U.S. aid to Asia and the Asian governments' alarm. It is news, not the paper's opinion, and the Britain thread is the British government. Foreign aid stays primary, with nothing in also, as the entry now stands. Found in the reading of the list.
- A primary chosen by the place, not the actor: 1. `cal.1960-03-31.foreign-aid`: the only actor is Bock, the Austrian Trade Minister, on his visit to the U.S. The unsure pass kept Foreign aid because the visit was in the U.S. Austria has no thread, so Europe and the alliance is primary, as slice 1 filed Austria, with Foreign aid in also, as the visit addresses the U.S. Found among the settled rows.
- A body the U.S. belongs to moved off its U.S. thread: 1. `cal.1960-04.foreign-aid`: the IAEA Board approves a safeguards system. Slice 1 kept the IAEA's acts on their U.S. threads, and this slice keeps `cal.1961-09.foreign-aid` (the IAEA's General Conference) on Foreign aid. Foreign aid stays primary, with United Nations and testing in also. Found among the settled rows.

## Rows changed

4 rows changed. In each I kept the basis and added a note in brackets beginning "audit:". The other 238 rows are unchanged.

## Health

0 rows have a basis beginning "health:". The slice has no Health row.

## Left for the owner

These are defaults or judgments, not faults.

- The slice takes Europe and the alliance out of also on 8 entries that hold it now, as aid and atomic cooperation are not security arrangements: `cal.1960-01-07.foreign-aid`, `cal.1960-01-07.foreign-aid-2`, `cal.1960-06.foreign-aid-4`, `cal.1960-12-06.foreign-aid`, `cal.1960-12-16.foreign-aid-12`, `cal.1960-12-16.foreign-aid-19`, `cal.1960.foreign-aid-3` and `cal.1961-02-22.foreign-aid-4`. Slice 2 left such threads as the entries held them, for the re-filing pass. I left the rows as filed, since they follow the thread's statement. But the Greek aid of 1960 was partly grant defense support, which the Department tied to NATO's force goals (`cal.1960-06-03.foreign-aid-2`). The owner may want Europe and the alliance kept on the two Jan. 7 rows and the June row.
- 4 rows go to Europe and the alliance only because their nation has no thread: Spain (`cal.1960-03-23.foreign-aid-7`), Austria (`cal.1960-03-31.foreign-aid`) and Greece (`cal.1960-05-23.foreign-aid-3`, `cal.1960-12-21.foreign-aid`). Slice 1 took the same default. Pakistan (`cal.1960-01-02.foreign-aid`) goes to South Asia, and Israel (`cal.1960-10-27.foreign-aid-2`, `cal.1960-12-16.foreign-aid-8`) to Middle East, for the same reason.
- `cal.1968-10-27.elections-1968-chennault` (Bùi Diễm's cable to Saigon, intercepted) goes to Vietnam, with the Chennault thread in also, while `cal.1968-10-23.elections-1968`, which also holds the Nixon tip and the FBI's watch, stays on the Chennault thread. Saigon's governments or the Paris talks would also fit the cable. `cal.1968-10-30.elections-1968-chennault-3` (an intercepted message whose sender is not named) stays on the Chennault thread.
- `cal.1960-03-27.foreign-aid` (Lodge reports a Yugoslav proposal) goes to Yugoslavia: the proposal is the act, and Lodge's report is the source.
- The Soviet entries on U.S. matters (`cal.1961-06-25.intelligence`, `cal.1961-10-08.intelligence`, `cal.1962-03-09.intelligence`, `cal.1962-10-22.intelligence-2`, `cal.1968-09.elections-1968-19`) go to Soviet Union, with the U.S. threads in also.

## The dry run

`python3 tools/threads/apply_new.py --dry-run notes/threads/new/f17-us-3.tsv`, after the mends: entries read 242; thread changed 16; also changed 10; unchanged 216; added to also: `foreign-aid` 8, `intelligence` 5, `elections-1968-chennault` 1, `elections-1968-humphrey` 1, `united-nations` 1; nothing refused; "dry run: nothing written". Not applied.
