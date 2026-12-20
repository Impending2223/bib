# Threads filing, file 13: the audit

This is the audit of `f17-file-13.tsv`, the threads filing of data rows 2845-3081 of `notes/leftovers/threads-to-file-2026-12-16.tsv` (file lines 2846-3082, 237 entries, Jan. 1960 to Nov. 1968). I mended the TSV in place. Nothing was applied or committed.

The file has had two audits. The first, of Dec. 17, is the body of this note, from "What I read" on. A second audit was run on Dec. 18, on the file as the first audit left it. Its results come first.

## The second audit (Dec. 18)

What I read: the job brief and the assignment; the owner's words of Dec. 16 ("# threads" and the answers to "Threads, 1 of 8" to "8 of 8"); `notes/proposals/regional-threads-2026-11-28.md`; the STYLE notes of `tools/threads/rebuild.py`, `apply_new.py` and `check_new_tsv.py`; the threads of `lists/cal/th.yaml` the file uses; the first audit below and the two earlier reports.

The checks by script, run after the mend: `python3 -I tools/threads/check_new_tsv.py notes/threads/new/f17-file-13.tsv --slice notes/leftovers/threads-to-file-2026-12-16.tsv 2845 3081` gave 0 faults. A second script of my own, written apart from that tool, gave the same results:

- 237 rows, one for each id of the slice, and no other ids.
- Every row has four columns.
- Every slug is in `lists/cal/th.yaml`.
- No also holds its row's primary, and none lists a slug twice.
- No row puts a thread beside its own parent or child.

What I read by eye, each entry whole with `./bib show`, against its row and its line in the slice:

- All 51 rows whose basis begins "settled:".
- A sample of one in five of the other 186 rows: 37 rows, drawn with Python's `random.sample` and seed 1218.
- I also read the four rows the first audit changed that neither set holds (`cal.1960-10-04.europe-and-the-alliance-turkey`, `cal.1960-07-19.europe-and-the-alliance-7`, `cal.1963-07-18.testing`, `cal.1960-05-04.europe-and-the-alliance-3`). I agree with the first audit's changes to them.

Faults found: 1, in the sample. None was found among the settled rows. One fault in the sample is under the two that would call for reading every row, so I did not read the rest again. The first audit had already read them all.

- A primary chosen against the file's own test: 1. `cal.1961-02-17.economy` (Brentano with Kennedy and Rusk) was filed under West Germany. Most of its line is the American balance of payments. The file files the Bonn mission and the offset of 1960-61 under Economy, with West Germany in also. I made Economy the primary again, with west-germany, europe-and-the-alliance and berlin-and-vienna in also. `cm-b.tsv` also keeps this entry under Economy, so the two files now agree.

Rows changed by the second audit: 1. Its basis keeps its earlier text and adds a note in brackets beginning "second audit, Dec. 18". With the first audit's 17, 18 rows of the file have been changed by audit.

Rows whose basis begins "health:": 0.

The dry run after the mend, `python3 tools/threads/apply_new.py --dry-run notes/threads/new/f17-file-13.tsv`, ended: "entries read 237; thread changed 102; also changed 75; unchanged 60" and "dry run: nothing written".

One more choice for the owner, not a fault: `cal.1968-11-14.europe-and-the-alliance` (the NATO ministers after the invasion of Czechoslovakia) has soviet-union in also. The Soviet Union's Czechoslovakia subthread would also fit.

## What I read

- The job brief (`rules/briefs/job.md`) and the assignment.
- The owner's words of Dec. 16 in `rules/owner-words/2026-12.md`: the "# threads" notes and the answers to "Threads, 1 of 8" to "8 of 8".
- `notes/proposals/regional-threads-2026-11-28.md`.
- The STYLE note at the head of `tools/threads/rebuild.py`, and the heads of `tools/threads/apply_new.py` and `tools/threads/check_new_tsv.py`.
- The statements in `lists/cal/th.yaml` of the threads the file uses: Europe and the alliance, Jupiters, Kennedy in Europe, Turkey and its 1960 coup, West Germany, Yugoslavia, Italy, Comecon, Communist parties abroad, Economy and Franc and the mark, Cyprus, Berlin and Vienna, LBJ abroad, China's Foreign affairs.
- The audit of file 12 (`f17-file-12-audit.md`), so that the two files are judged the same way.
- The two earlier reports: the first pass (237 rows, 53 unsure) and the unsure pass (51 rows settled, basis "settled:"; 2 left for the owner).

The rules I audited against:

- Europe and the alliance holds NATO and the other security arrangements with non-Bloc European states to which the U.S. is a party: multilateral or bilateral, formal or informal, actual or anticipated (the owner, Dec. 16). Any other entry on a European nation goes to that nation's thread.
- An entry on a Communist party of a noncommunist state goes to the nation's thread, with `communist-parties-abroad` in also. No row of this file has such a party.
- A China subthread is used only where it is the entry's matter. The file's three China rows are China's foreign affairs (a *Renmin ribao* commentary on NATO, and Deng with Ceaușescu); no subthread fits them.
- The Turkish coup's entries outside April-June 1960 go to Turkey or to Turkey: 1960 coup, by their matter. The unsure pass used this test, and I held the file to it: the junta's rule, its purge of the army, its trials, its laws and its election timetable go to the coup; the regime's foreign decisions, and anything before the coup or after the return to civil rule, go to Turkey.

## The checks by script

I ran `python3 -I tools/threads/check_new_tsv.py notes/threads/new/f17-file-13.tsv --slice notes/leftovers/threads-to-file-2026-12-16.tsv 2845 3081` before and after the mends. Both runs passed with 0 faults:

- One row for each of the 237 ids of the slice. No id is missing, none is doubled, and none is from outside the slice.
- Every row has four columns.
- Every slug, primary and also, is in `lists/cal/th.yaml`.
- No row has its primary in its also, and no also lists a thread twice.
- No row puts a thread beside its own parent or child (checked up each thread's line of parents).
- Every id is an entry in the calendar: all 237 were printed by `./bib show`.

## What I read by eye

Each row below was read whole with `./bib show`, against the row's primary, also and basis, and against the slice's thread, also, proposal and reason.

- All 51 rows whose basis begins "settled:".
- A sample of one in five of the other 186 rows: 37 rows, drawn with Python's `random.sample` and seed 1317.
- The sample had two faults (`cal.1961-02-17.economy` and `cal.1960-07-19.europe-and-the-alliance-7`), so I read the other 149 rows too. Every row of the file has been read.

## Faults found, by kind

17 faults in 17 rows.

- A primary chosen against the file's own Turkish test: 2.
  - `cal.1960-09.europe-and-the-alliance-turkey`: the coup became Turkey, with soviet-union in also. The line is the Committee's choice to keep the Western course against the Soviet overtures, a foreign decision like the two the unsure pass kept under Turkey.
  - `cal.1960-10-04.europe-and-the-alliance-turkey` (Averoff in New York): Turkey became the coup, its also kept. The Turkish part of the line is the junta's course and the trials. File 12 holds the same entry (the leftovers list has it twice) and its audit files it under the coup.
- A primary chosen by place alone: 1.
  - `cal.1960-07-19.europe-and-the-alliance-7` (Dillon from Belgrade on Kreisky and South Tyrol): Yugoslavia became Italy, and yugoslavia was taken out. Belgrade is only where Dillon was. The other South Tyrol rows of the list, in other files, are filed under Italy because Austria has no thread.
- An also dropped although the line holds it: 8.
  - `cal.1960-10-07.economy`, `cal.1960-10-20.economy-2`, `cal.1960-11-19.economy`, `cal.1961-10-24.economy`, `cal.1961-11-27.economy`: europe-and-the-alliance put back. Each line is about the cost of the American forces in Germany or its offset, which this file files under the alliance from 1963 on (`cal.1963-12-28.europe-and-the-alliance`, `cal.1964-06-12.europe-and-the-alliance-2`, `cal.1966-09-26.europe-and-the-alliance`). Economy stays the primary.
  - `cal.1963-07-18.testing`: europe-and-the-alliance put back. The line holds the NATO-Warsaw Pact nonaggression arrangement.
  - `cal.1965-07-24.china-leadership-11` and `cal.1968-06-11.berlin-and-vienna`: comecon put back. Ceaușescu (Romania) and East Germany have no thread but Comecon.
- An also with no ground but the place: 3.
  - `cal.1960-05-03.europe-and-the-alliance-2`, `cal.1960-05-04.europe-and-the-alliance-3`, `cal.1960-05-04.europe-and-the-alliance-4`: turkey taken out. The NATO meeting was at Istanbul, and the unsure pass took Turkey out of `cal.1960-04-30.europe-and-the-alliance` for that reason. I kept Turkey on the two rows where Zorlu, the Turkish Foreign Minister, acts (`cal.1960-05-02.europe-and-the-alliance-3` and `-5`).
- An also left out where the line's matter holds it: 3.
  - `cal.1961-02-17.economy`: berlin-and-vienna added. Berlin is the first matter the line names.
  - `cal.1965-12-20.europe-and-the-alliance-2`: vietnam added. Most of both toasts is on Vietnam.
  - `cal.1966-09-26.europe-and-the-alliance`: britain added. The line sets up the talks of the three governments.

Where the faults were found: 9 among the settled rows, 2 in the sample, and 6 in the reading of the rest.

## Rows changed

17 rows changed. I kept each row's basis and added a note in brackets beginning "audit:". The other 220 rows are unchanged.

## Health

0 rows have a basis beginning "health:".

## Other files that hold the same entries

30 ids of this slice are also rows of other files in this directory. `apply_new.py` takes such rows together: a removal from also in one file wins over the other file's keeping it, and a change of primary in one file stands if the other leaves the primary alone. None of these pairs makes the script refuse, but in some the two files disagree, and the result will not be what either file intended:

- File 8 makes `cal.1963-12-20.china-foreign-2` (the *Renmin ribao* commentary) Europe and the alliance; this file keeps China's Foreign affairs. File 8's change will stand.
- `f17-us-2.tsv` makes `cal.1960-10-20.economy-2`, `cal.1967-04-27.economy` and `cal.1968-11-20.economy-franc` West Germany; this file keeps Economy and Franc and the mark. Its changes will stand. It also keeps europe-and-the-alliance in also on `cal.1960-11-23.economy`, `cal.1960-11-28.economy`, `cal.1967-04-27.economy` and `cal.1968-11-20.economy-franc`, which this file takes out; this file's removals will win.
- File 12 keeps `cal.1961-01-10.europe-and-the-alliance-turkey` (military budget support asked by the National Unity Committee) under Turkey; this file puts it under the coup. This file's change will stand.
- File 12 keeps `cal.1961-02-03.europe-and-the-alliance-turkey` under Turkey; this file puts it under Jupiters. This file's change will stand.
- The Comecon filings (`cm-a.tsv` to `cm-f.tsv`) and `f17-us-5.tsv` leave europe-and-the-alliance in also on several entries this file moves to West Germany or takes it out of (for example `cal.1962-09-28.berlin-and-vienna`, `cal.1963-06-11.europe-and-the-alliance`, `cal.1963-06-24.peace-corps`, `cal.1964-06-26.robert-kennedy`). This file's removals will win. `cm-a.tsv` keeps `cal.1960-07-03.europe-and-the-alliance-2` (Karamanlis leaves Yugoslavia) under the alliance with comecon; this file makes it Yugoslavia and takes comecon out, and this file's change will stand.

## Left for the owner

These are choices the rule allows, not faults. I left them as filed.

- Greece and Austria have no thread. `cal.1960-06-30.europe-and-the-alliance-5` and `cal.1960-07-03.europe-and-the-alliance-2` (Karamanlis to Tito) stay under Yugoslavia. Averoff's Greek politics in `cal.1960-10-04.europe-and-the-alliance-turkey` have no thread of their own.
- The offset of 1960-61 stays under Economy, with the alliance in also; the offset from 1963 on is under the alliance, with economy nowhere. The line between the two is the lines' own weight (the dollar and gold, then the forces), but the owner may want one primary for the offset throughout.
- `cal.1966-06-02.europe-and-the-alliance` (Rostow: a Wilson visit "focused on NATO") stays under the alliance, with Britain in also, as the unsure pass settled it. Britain as primary would fit as well.
- `cal.1967-03.europe-and-the-alliance-2` (Nixon's trip, Rome) is under Italy, with the alliance and Nixon's 1968 campaign in also. The line is Italian leaders' views, Brosio's on NATO, and a Belgian's on détente.
- Kennedy in Europe is still a child of Europe and the alliance, and the owner has not ruled on it. `cal.1963-06-24.peace-corps` and `cal.1963-06-24.testing-2`, events of that trip, carry West Germany in also, not Kennedy in Europe.
- The Turkish force goals (NATO's MC-70) run through `cal.1960-07-12.europe-and-the-alliance-turkey`, `cal.1960-09-14.europe-and-the-alliance-turkey`, `cal.1960-09-29.europe-and-the-alliance-turkey` and `cal.1960-10-05.europe-and-the-alliance-turkey`, none of which has the alliance in also. NATO's force goals for an ally could count as a security arrangement; I left them as filed.
