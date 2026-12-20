# Threads filing, U.S. cut, slice 4: the audit

This is the audit of `f17-us-4.tsv`, the threads filing of data rows 727-968 of `notes/leftovers/threads-us-cut-2026-12-16.tsv` (file lines 728-969, 242 entries, all of group `both`). Each row is an entry filed under a thread that is to take "U.S.:" which shows a foreign sign and no U.S. place. I found no faults, so the TSV is unchanged. Nothing was applied or committed.

## What I read

- The job brief (`rules/briefs/job.md`) and the assignment.
- The owner's words in `rules/owner-words/2026-12.md`: the Dec. 16 "# threads" notes, the answers "Threads, 1 of 8" to "8 of 8", the answer on a first cut of entries that are not really "U.S.:", the answer "U.S. cut, the misses ... By the actor", the answer "A thread beside its parent? Never beside any ancestor", and the answer on a "China: health" thread ("Decide after threads").
- `notes/proposals/regional-threads-2026-11-28.md`.
- The STYLE note at the head of `tools/threads/rebuild.py` (STYLE 6 is the U.S. cut; STYLE 7 is the second list, which takes every entry holding Europe and the alliance), and `tools/threads/apply_new.py`.
- The statement of the Opinion thread in `lists/cal/th.yaml`.
- The two earlier reports: the first pass (242 rows, 6 unsure) and the unsure pass (6 rows settled, with a basis beginning "settled:").
- The 2026-12-16 audits of slices 1 and 2 of the same list, for the form and the rule as applied there.

The rule I audited against: the actor is whoever did the act. An entry whose actor is foreign goes to its nation's thread, or to the region's thread where the nation has none. The U.S. thread stays in also only where the act addresses or concerns the U.S. An entry whose actor is the U.S., or that is a U.S. matter, keeps its thread. A thread never sits beside any of its ancestors.

## The checks by script

I ran these over the whole TSV. All passed.

- One row for each of the 242 ids of the slice, in the slice's order. None is missing, doubled or from outside the slice.
- Every row has four columns, and no also holds a space.
- Every slug, primary and also, is in `lists/cal/th.yaml` (381 threads). This covers `european-community` and `australia-new-zealand`, which the unsure pass had not checked.
- No row has its primary in its also, and no also lists a thread twice.
- No row puts a thread beside its own parent or child, or any other ancestor.
- Every id is a calendar entry.

I also compared every row with its entry as it stands. Only 4 rows change an entry: `cal.1963-02-08.opinion` (to France), `cal.1966-08-31.opinion` (to Britain, Opinion kept in also), `cal.1966-10.opinion-2` and `cal.1966-11-13.opinion` (also only). I printed each of the other 189 rows beside its entry's line and place, and read through every row that is not a dated Gallup or Harris poll of Americans.

## What I read by eye

Each row below was read whole with `./bib show`, against its primary, also and basis.

- All 6 rows whose basis begins "settled:".
- A sample of one in five of the other 236 rows: 47 rows, drawn with Python's `random.seed(1217)` and `random.sample`. They are the rows at positions 1, 5, 6, 13, 17, 20, 33, 36, 41, 43, 51, 60, 71, 82, 88, 95, 102, 104, 114, 126, 128, 129, 130, 131, 135, 136, 149, 151, 159, 160, 171, 172, 175, 181, 196, 197, 198, 213, 218, 221, 225, 226, 227, 228, 229, 230 and 232 of the file.
- The sample had no faulty row, so I did not read the other 189 rows whole. I read their lines in the printed list above. I also read whole three rows from that list that needed a closer look: `cal.1968-06-08.king`, `cal.1966-08-31.opinion` and `cal.1964-10-14.king`.

## Faults found, by kind

None. 0 faults among the settled rows, 0 in the sample, and 0 in the rest of the list.

Rows I looked at closely and left as filed:

- `cal.1968-06-08.king`: Scotland Yard arrests Ray at London Airport, and Ramsey Clark announces it in Washington. The U.S. is among the actors, so it keeps King.
- `cal.1964-10-14.king`: the Norwegian Nobel Committee awards the prize, and the rest of the entry is King's press conference at Atlanta. It keeps King. So do the Oslo, Stockholm, London and Paris rows of King's journeys, where King is the actor.
- `cal.1966-08-31.opinion` (a Gallup poll in Britain, moved to Britain): it keeps Europe and the alliance in also. The poll asks whether Britain should support the Americans, so I did not count the alliance as a fault. The filing of Europe and the alliance in `f17-file-3.tsv` drops it from this entry, and `apply_new.py` takes the drop.
- The 150 rows with the basis "Gallup or Harris poll of American opinion": each is a poll of Americans, or of Americans first with a foreign figure after it, as in `cal.1961-11-29.opinion` (Britain) and `cal.1966-06-03.opinion` (Canada).

## Rows changed

0 rows changed. The TSV is as the unsure pass left it.

## Health

0 rows have a basis beginning "health:".

## Left for the owner

These are defaults, not faults.

- Polls of several foreign nations, with no U.S. figures: `cal.1966-10.opinion-2` (Britain, France, West Germany), `cal.1966-11-13.opinion` (France, West Germany, Australia) and `cal.1967-11-01.opinion` (ten nations). The unsure pass keeps Opinion as their primary, because no one nation comes first and each poll is about the U.S. war. The owner's words give no rule for this. The other choice is to file each under its first-named nation, with Opinion in also.
- `cal.1963-02-08.opinion` (Gallup's French and Dutch affiliates on de Gaulle's veto): this file moves it to France and drops Opinion, since the poll does not address the U.S. Two filings of Europe and the alliance, `f17-file-10.tsv` and `f17-file-11.tsv`, keep Opinion as its primary but do not set a primary of their own. So `apply_new.py` takes this file's move without refusing it. The Netherlands has no thread.
- Some rows keep Europe and the alliance in also only because the entry already held it: for example `cal.1966-03-31.king` (Stockholm) and `cal.1966-09-25.opinion` (Britain and Canada). Those entries are on the second list, and `f17-file-3.tsv` takes the alliance out of them.
- 13 ids of this slice are also in other filings: `anz.tsv`, `cm-b.tsv`, `jd.tsv`, `f17-file-3.tsv`, `f17-file-10.tsv` and `f17-file-11.tsv`. None of them sets a different primary, so applying them together is not refused.

## The dry run

`python3 tools/threads/apply_new.py --dry-run notes/threads/new/f17-us-4.tsv`: entries read 242; thread changed 2; also changed 2; unchanged 238; added to also: `britain` 2, `france` 2, `west-germany` 2, `opinion` 1, `vietnam` 1; nothing refused; "dry run: nothing written". Not applied.
