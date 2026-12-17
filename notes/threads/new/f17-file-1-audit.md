# Threads filing, file 1: the audit

This is the audit of `f17-file-1.tsv`, the threads filing of data rows 1-237 of `notes/leftovers/threads-to-file-2026-12-16.tsv` (file lines 2-238, 237 entries, all dated Jan.-Aug. 1960). I mended the TSV in place. Nothing was applied or committed.

## What I read

- The job brief (`rules/briefs/job.md`) and the assignment.
- The owner's words of Dec. 16 in `rules/owner-words/2026-12.md`: the "# threads" notes and the answers to "Threads, 1 of 8" to "8 of 8", and the Dec. 15 answer "A thread beside its parent? Never beside any ancestor".
- `notes/proposals/regional-threads-2026-11-28.md`.
- The STYLE note at the head of `tools/threads/rebuild.py`, and `tools/threads/apply_new.py`.
- The statements in `lists/cal/th.yaml` of the threads the rows use: Europe and the alliance, Comecon, Communist parties abroad, Trade, Foreign aid, Defense, Transportation, European Community, Labor, Press and broadcasting, Congress, Italy, Arms control and testing.
- The rule for Comecon in `notes/threads/new/cm-c.md`: a member's own dealings with the West are in.
- The two earlier reports: the first pass (237 rows, 133 unsure) and the unsure pass (34 rows settled, basis "settled:").

The rules I audited against:

- Europe and the alliance holds NATO and the other security arrangements with non-Bloc European states to which the U.S. is a party. Any other entry on a European nation goes to that nation's thread.
- An entry on a Communist party of a noncommunist state goes to the nation's thread, with `communist-parties-abroad` in also.
- A foreign actor's entry goes to its nation's thread, not to a thread about the United States (rebuild.py STYLE 6).
- A China subthread is used only where it is the entry's matter. No row of this slice touches China's economy, so none applies.
- The Turkish coup's entries outside April-June 1960 go to Turkey or Turkey: 1960 coup. No row of this slice is one of them.

## The checks by script

I ran these over the whole TSV, before and after the mends. All passed both times.

- One row for each of the 237 ids of the slice, in the slice's order. No id is missing, none is doubled, and none is from outside the slice.
- Every row has four columns. No `also` holds a space.
- Every slug, primary and also, is in `lists/cal/th.yaml` (381 threads).
- No row has its primary in its also, and no also lists a thread twice.
- No row puts a thread beside its own parent or child, or any other ancestor (checked up each thread's line of parents).
- Every id is an entry in the calendar (all 237 found by `./bib show`).

I also compared each row with the entry as it stands, to list every thread a row would take out of `also:` other than Europe and the alliance, and every thread it would add. That list found three of the faults below.

## What I read by eye

Each row below was read whole with `./bib show`, against the row's primary, also and basis, and against the slice's thread, also, proposal and reason.

- All 34 rows whose basis begins "settled:".
- A sample of one in five of the other 203 rows: 41 rows, drawn with Python's `random.sample` and seed 1217.
- The sample had four faulty rows, which is more than two. So I then read the other 162 rows too. Every row of the file has been read.

## Faults found, by kind

25 faults in 24 rows. One row, `cal.1960-04-06.europe-and-the-alliance-4`, had two faults.

- Comecon left out of a Polish row, against the rule the unsure pass used for the other Polish rows (a member's dealings with the West): 12. `cal.1960-02-11.foreign-aid`, `cal.1960-02-26.europe-and-the-alliance-2`, `-3`, `cal.1960-02.europe-and-the-alliance-2`, `cal.1960-03-02.europe-and-the-alliance-2`, `cal.1960-03-24.europe-and-the-alliance-2`, `cal.1960-04-06.europe-and-the-alliance-4` to `-8`, `cal.1960-04-27.europe-and-the-alliance-2`.
- A primary that does not fit the entry's matter: 6.
  - `cal.1960-01-06.europe-and-the-alliance-2`: Defense became Transportation, with defense in also. The *Savannah* is a civilian freighter; the *Nautilus* keeps defense.
  - `cal.1960-04-19.europe-and-the-alliance`: Europe and the alliance became Trade, with european-community in also. The Group of Four plans the OEEC's successor, which is not a security arrangement.
  - `cal.1960-04-06.europe-and-the-alliance-4`: Press and broadcasting became Trade, as in the other Jaroszewicz rows. Press and broadcasting is about the President and the press.
  - `cal.1960-04-20.europe-and-the-alliance-3`: Labor became Europe and the alliance, held with the other Finland rows. Labor covers American unions; this is a Finnish union split.
  - `cal.1960-07-14.soviet-union-2`: the first pass moved it from Soviet Union into Europe and the alliance as a place to hold Austria. It goes back to Soviet Union. It follows `cal.1960-07-08.soviet-union-2`.
  - `cal.1960-01-13.europe-and-the-alliance-2`: West Germany became Australia and New Zealand, with west-germany and jewish-diaspora in also. The act is an Australian paper's, at Sydney.
- A Communist party entry not filed under the nation: 1. `cal.1960-01-09.jewish-diaspora-4` (the Communist group in the Italian Senate) became Italy, with jewish-diaspora and communist-parties-abroad in also.
- An also dropped although the entry's matter holds it: 2.
  - `cal.1960-01-10.congress`: foreign-aid put back. The report asks Western Europe to bear more of the aid burden.
  - `cal.1960-03-12.europe-and-the-alliance-5`: european-community put back. Karamanlis's first demand is admission to the Common Market.
- An also kept or added with no ground in the line: 4.
  - `cal.1960-02-22.europe-and-the-alliance` and `cal.1960-02-23.europe-and-the-alliance-2`: congress taken out. The lines give only Rodopoulos's arrivals.
  - `cal.1960-06-29.soviet-union-2`: europe-and-the-alliance taken out. The paper is on East-West summits.
  - `cal.1960-07-08.europe-and-the-alliance`: europe-and-the-alliance taken out, and berlin-and-vienna put in for the talk on Berlin.

Where the faults were found: 4 rows among the settled rows, 4 in the sample, and 16 in the reading of the rest.

One row looked wrong but is not. `cal.1960-02-21.transportation` (the U.S. refuses KLM landing rights) has indonesia in also with nothing in the line to show why. Its source is FRUS 1958-60, XVII, the Indonesia volume, so the row stands.

## Rows changed

24 rows changed. I kept each row's basis and added a note in brackets beginning "audit:". The other 213 rows are unchanged.

## Health

0 rows have a basis beginning "health:".

## Left for the owner

These are defaults, not faults:

- 96 rows keep Europe and the alliance as their primary only because their nation has no thread. They are on Greece (the prewar debt, Karamanlis, Rodopoulos's visit), Finland (the OCB plan), Spain (Castiella's visit), Austria (Dillon's stop at Vienna, the Assets Treaty), and on Denmark, Portugal, Iceland, Ireland, the Netherlands, Belgium, Scandinavia and the Vatican. The owner's rule does not allow these rows in that thread. Each needs a thread for its nation, and a script can move the rows once the threads exist. The unsure pass reported the same question.
- Six rows on Eisenhower's stop at Lisbon (`cal.1960-03-17.europe-and-the-alliance-2`, `cal.1960-05-18.europe-and-the-alliance-8`, `cal.1960-05-19.europe-and-the-alliance-6`, `-9`, `-12`, `cal.1960-05-20.europe-and-the-alliance`) stay in the alliance. Portugal is a NATO member and holds the Azores bases, but the rows themselves are about the visit. They would go to a Portugal thread if one is made.
- The many rows on the Western powers' preparations for the Paris summit stay in the alliance. I took them as informal security arrangements among the allies, as the owner's answer allows.
- `cal.1960-01-13.europe-and-the-alliance-2`: the Sydney *Tribune* was the Australian Communist Party's paper. The line does not say so, so I did not add communist-parties-abroad.

## The dry run

`python3 tools/threads/apply_new.py --dry-run notes/threads/new/f17-file-1.tsv`, after the mends: entries read 237; thread changed 39; also changed 43; unchanged 155; nothing refused; "dry run: nothing written". Not applied.
