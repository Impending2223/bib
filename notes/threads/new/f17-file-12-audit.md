# Threads filing, file 12: the audit

This is the audit of `f17-file-12.tsv`, the threads filing of data rows 2608-2844 of `notes/leftovers/threads-to-file-2026-12-16.tsv` (file lines 2609-2845, 237 entries, Sept. 1960 to Sept. 1963). I mended the TSV in place. Nothing was applied or committed.

## What I read

- The job brief (`rules/briefs/job.md`) and the assignment.
- The owner's words of Dec. 16 in `rules/owner-words/2026-12.md`: the "# threads" notes and the answers to "Threads, 1 of 8" to "8 of 8".
- `notes/proposals/regional-threads-2026-11-28.md`.
- The STYLE note at the head of `tools/threads/rebuild.py`, and the head of `tools/threads/apply_new.py`.
- The statements in `lists/cal/th.yaml` of the threads the file uses most: Europe and the alliance and its children, Britain, West Germany, Italy, Canada, Cyprus, Turkey and its 1960 coup, the Cuban Missile Crisis and its Settlement, Arms control and testing, Berlin and Vienna, Defense, Trade, Law of the sea, European Community and Comecon.
- The audit of file 11 (`f17-file-11-audit.md`), so that the two files are judged the same way.
- The two earlier reports: the first pass (237 rows, 30 unsure) and the unsure pass (30 rows settled, basis "settled:").

The rules I audited against:

- Europe and the alliance holds NATO and the other security arrangements with non-Bloc European states to which the U.S. is a party: multilateral or bilateral, formal or informal, actual or anticipated (the owner, Dec. 16). Any other entry on a European nation goes to that nation's thread.
- An entry on a Communist party of a noncommunist state goes to the nation's thread, with `communist-parties-abroad` in also. No row of this file has such a party.
- A China subthread is used only where it is the entry's matter. No row of this file touches China's own matters.
- The Turkish coup's entries outside April-June 1960 go to Turkey or to Turkey: 1960 coup, by their matter.

## The checks by script

I ran these over the whole TSV, before and after the mends. All passed both times.

- One row for each of the 237 ids of the slice. No id is missing, none is doubled, and none is from outside the slice.
- Every row has four columns. No also holds a space.
- Every slug, primary and also, is in `lists/cal/th.yaml`.
- No row has its primary in its also, and no also lists a thread twice.
- No row puts a thread beside its own parent or child (checked up each thread's line of parents).
- Every id is an entry in the calendar: all 237 were printed by `./bib show`.

## What I read by eye

Each row below was read whole with `./bib show`, against the row's primary, also and basis, and against the slice's thread, also, proposal and reason.

- All 30 rows whose basis begins "settled:".
- A sample of one in five of the other 207 rows: 41 rows, drawn with Python's `random.sample` and seed 1217.
- The sample had one clear fault (`cal.1960-10-07.indonesia-2`). I first counted a second one, Caccia's British paper on NATO strategy filed under Britain, and so read the other 166 rows too. On reflection that row is a choice the rule allows, not a fault (see "Left for the owner"). Every row of the file has been read in any case.

## Faults found, by kind

7 faults in 7 rows.

- A primary chosen against the owner's scope of Europe and the alliance: 2.
  - `cal.1960-11-07.europe-and-the-alliance` and `cal.1960-11-10.europe-and-the-alliance`: Defense became Europe and the alliance, with defense in also. NSC paragraph 28 readies U.S. help to Sweden in a Soviet attack. Sweden is a non-Bloc European state, and the owner's answer takes arrangements that are informal or only anticipated.
- A primary that does not fit the entry's matter: 1.
  - `cal.1962-12-12.europe-and-the-alliance`: Settlement became Jupiters, with missile-crisis-settlement, turkey and italy in also. The line is the Jupiters' removal and the Polaris submarines put in their place, Dec. 12 to Jan. 27. Settlement's statement does not take the Jupiters.
- An also dropped although the line holds it: 2.
  - `cal.1960-09-21.trade-3`: europe-and-the-alliance put back. Half the line is Burgess, the ambassador to NATO, on how NATO would take a review of the COCOM controls.
  - `cal.1960-09-26.congo-3`: europe-and-the-alliance put back. The line ends on Belgium's NATO contribution, an item of its own.
- An also with no ground in the line: 1.
  - `cal.1960-10-07.indonesia-2`: west-germany taken out. Luns is the Dutch Foreign Minister, and the line has no German matter. NATO is only a passing fear in the line, so the alliance was not put back either.
- An also left out where the line's matter holds it: 1.
  - `cal.1961-01-25.europe-and-the-alliance-2`: britain added. The entry is the House of Lords debate on NATO, and its sibling rows -3, -4 and -5 have Britain.

Where the faults were found: 5 among the settled rows, 1 in the sample, and 1 in the reading of the rest.

## Rows changed

7 rows changed. I kept each row's basis and added a note in brackets beginning "audit:". The other 230 rows are unchanged.

## Health

0 rows have a basis beginning "health:".

## Left for the owner

These are choices the rule allows, not faults. I left them as filed.

- The first filer was not even-handed between nations. Entries filed under France whose matter is NATO were moved to Europe and the alliance (for example `cal.1960-09-18.europe-and-the-alliance-france`, de Gaulle's press conference on NATO). The like entries under Britain, West Germany and Canada stayed under the nation, with the alliance in also (for example `cal.1961-01-23.europe-and-the-alliance-britain` and `cal.1961-01-24.europe-and-the-alliance-britain`, the British paper on NATO strategy; `cal.1961-01-28.europe-and-the-alliance-britain`; `cal.1961-02-01.europe-and-the-alliance-federal-republic-3`; `cal.1961-02-20.canada-12`). The owner may want one way for both.
- The NATO-Warsaw Pact nonaggression pact (`cal.1963-07-26.berlin-and-vienna`, `-2`, `cal.1963-07-26.europe-and-the-alliance-2`, `cal.1963-07-26.europe-and-the-alliance-federal-republic-5`). Two stay under Berlin, though their lines name only the pact. The first filer also took Arms control and testing out of all four. Their lines do not name the test ban, so I left that as filed, as file 11's audit did.
- `cal.1961-07-23.berlin-and-vienna` (McNamara and Norstad on non-nuclear war) stays under Berlin. Its line never names Berlin; its source sits in a Berlin file of July 1961.
- `cal.1961-07.berlin-and-vienna-2` (Spaak's Berlin settlement) gains Comecon in also, only because he spoke through the Polish Embassy. The ground is thin, but Comecon's statement takes those states' dealings with the West.
- Greece, Spain, Iceland, Norway, Belgium and the Netherlands have no thread of their own. Their entries stay in Europe and the alliance where the matter is the bases or NATO (Spain, Iceland), or go to the thread of their matter (the Congo, Indonesia).
- Kennedy in Europe is still a child of Europe and the alliance, and the owner has not ruled on it. `cal.1963-06-24.europe-and-the-alliance-federal-republic-3`, a meeting at Bonn on that trip, stays under West Germany.
