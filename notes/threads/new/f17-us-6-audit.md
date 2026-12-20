# Threads filing, U.S. cut, slice 6: the audit

This is the audit of `f17-us-6.tsv`, the threads filing of data rows 1211-1448 of `notes/leftovers/threads-us-cut-2026-12-16.tsv` (file lines 1212-1449, 238 entries, the last rows of the list, all of group `both`). Each row is an entry filed under a thread that is to take "U.S.:" which shows a foreign sign and no U.S. place. I mended 5 rows of the TSV in place. Nothing was applied or committed.

## What I read

- The job brief (`rules/briefs/job.md`) and the assignment.
- The owner's words in `rules/owner-words/2026-12.md`: the Dec. 16 "# threads" notes, the answers "Threads, 1 of 8" to "8 of 8", the answer on a first cut of entries that are not really "U.S.:", the answer "U.S. cut, the misses ... By the actor", and the Dec. 15 answer "A thread beside its parent? Never beside any ancestor".
- `notes/proposals/regional-threads-2026-11-28.md`.
- The STYLE note at the head of `tools/threads/rebuild.py` (STYLE 6 is the U.S. cut), and `tools/threads/apply_new.py`.
- The statements in `lists/cal/th.yaml` of Trade, Space, Opposition to the war, United Nations, Europe and the alliance, Students, Succession, Transition and staff and Robert Kennedy, and the parents of the threads the rows use.
- The two earlier reports: the first pass (238 rows, 21 unsure) and the unsure pass (21 rows settled, with a basis beginning "settled:").
- The audit of slice 5 of the same list, for the form and the rule as applied there.

The rule I audited against: the actor is whoever did the act. An entry whose actor is foreign goes to its nation's thread, or to the region's thread where the nation has none. The U.S. thread stays in also only where the act addresses or concerns the U.S. An entry whose actor is the U.S., or that is a U.S. matter, keeps its thread. Where a U.S. person and a foreign person both act (a meeting, a talk), the entry keeps its U.S. thread, as in slice 5. Europe and the alliance holds only NATO and the other security arrangements with non-Bloc European states to which the U.S. is a party. A thread never sits beside any of its ancestors.

## The checks by script

I ran these over the whole TSV, before and after the mends.

- One row for each of the 238 ids of the slice, in the slice's order. None is missing, doubled or from outside the slice. Passed both times.
- Every row has four columns, and no also holds a space. Passed both times.
- Every slug, primary and also, is in `lists/cal/th.yaml` (381 threads). Passed both times.
- No row has its primary in its also, and no also lists a thread twice. Passed both times.
- No row puts a thread beside its own parent or child, or any other ancestor. Before the mends this failed on 1 row: `cal.1967-11-11.war-opposition` kept `vietnam` beside its child `vietnam-prisoners` (a pair the entry already held). After the mends it passed.
- Every id is a calendar entry. Passed both times.

I also compared every row with its entry as it stands, and with every other filing in `notes/threads/new/` that holds an id of this slice (`cm-c.tsv`, `cm-f.tsv`, `f17-file-3.tsv`, `f17-file-4.tsv`, `f17-file-10.tsv`, `f17-file-11.tsv`, `f17-file-13.tsv`, `ind-b.tsv`, `jd.tsv`: 14 rows). None sets a different primary. One differs in also (`cal.1963-11-20.trade`, below).

## What I read by eye

Each row below was read whole with `./bib show`, against its primary, also and basis.

- All 21 rows whose basis begins "settled:". Two faults, below.
- A sample of one in five of the other 217 rows: 44 rows, drawn with Python's `random.seed(1217)` and `random.sample` (the number rounded up). They are the rows at file lines 2, 12, 13, 20, 24, 27, 28, 40, 43, 48, 50, 59, 69, 73, 80, 91, 100, 108, 116, 118, 128, 136, 142, 145, 146, 147, 148, 152, 153, 166, 168, 176, 177, 188, 189, 192, 198, 210, 211, 212, 217, 223, 224 and 227. No fault.
- The sample had no faulty row, so a full reading was not required. I also read the other 173 rows' lines as the cut list gives them (the first 200 characters), and read whole the ones that raised a doubt. That found three faults, below.

## Faults found, by kind

5 faults in 5 rows. 2 were among the settled rows, none in the sample, 3 in the rest.

- A foreign actor kept on a U.S. thread: 2.
  - `cal.1963-09-16.trade` (settled row): the line is Canada's wheat sale to the Soviet Union and the Soviet buyers asking after American wheat. No American acts in it; Kennedy's answer is a later entry. Soviet Union is made primary, with trade and canada in also. This matches `cal.1963-10-05.trade`, the Soviet reply, which the same pass filed under Soviet Union.
  - `cal.1961-04-12.space`: the line is "Gagarin orbits the earth." alone, a Soviet act. Soviet Union is made primary. Space stays in also, since the flight is a turn in the space race. The Komarov and Luna 9 rows keep Space, because Johnson's message is in their lines.
- A thread kept beside its own parent: 1 (found by the script).
  - `cal.1967-11-11.war-opposition` (settled row): vietnam taken out; vietnam-prisoners stays. The primary stays Opposition to the war: the NLF releases the men and Hayden brings them home, so both act, and `cal.1968-02.war-opposition-3` (the same kind of trip) is filed the same way.
- Europe and the alliance kept in also with no alliance matter in the line: 2.
  - `cal.1963-11-20.trade`: Ball to Kennedy on the Common Market's farm policy, Erhard and the wheat talks. Europe and the alliance is taken out, and european-community, soviet-union and west-germany are put in, as `f17-file-3.tsv` files the same entry.
  - `cal.1960-12-14.trade`: the signing of the OECD convention, which is not a security arrangement. Europe and the alliance is taken out; european-community stays.

## Rows changed

5 rows changed, those listed above. I kept each row's basis and added a note in brackets beginning "audit:". The other 233 rows are unchanged.

## Health

0 rows have a basis beginning "health:".

## Left for the owner

These are defaults, not faults.

- `cal.1969-03.trade` (Prebisch, resigning from UNCTAD): filed under United Nations, with trade and latin-america in also. Latin America rests on Prebisch's nation, not on the line. It could be taken out.
- `cal.1960-03-16.trade`: filed under Soviet Union. The line is the Soviet plan to sell cars, as Dillon reports it. Trade, with Soviet Union in also, is the other choice.
- `cal.1960-01-16.space` (the Committee on Space Research at Nice), `cal.1960-08-31.trade-2` (Greece signs a GATT declaration), `cal.1967-05-10.war-opposition`, `cal.1967-11.war-opposition` and `cal.1967-07.war-opposition` (the Russell tribunal and the Stockholm conference): the actors are foreign or international, but no nation's or region's thread fits. Greece has no thread, and Europe and the alliance now holds only security matters. They keep their threads.
- `cal.1964-03-11.succession`, `cal.1964-03-12.succession` and `cal.1964-03-12.succession-2`: King Paul's funeral in Greece, with Mrs. Johnson and Truman attending. They keep Succession, since the American party is the diary's subject and Greece has no thread. Whether Succession is the right thread for them at all is a separate question.
- `cal.1960-06-08.trade` (the textile talks with Hong Kong): china stays in also, as the entry and `ind-b.tsv` have it. The gazetteer puts Hong Kong in the United Kingdom, and the British act in the line, so britain is the other choice.
- `cal.1963-10-02.space`: Gromyko's draft, the Joint Chiefs' answer and Kennedy's decision. It stays under Space, with soviet-union in also, since most of the line is American.

## The dry run

`python3 tools/threads/apply_new.py --dry-run notes/threads/new/f17-us-6.tsv`: entries read 238; thread changed 10; also changed 9; unchanged 219; added to also: `trade` 9, `france` 2, `west-germany` 2, `soviet-union` 2, `canada` 2, `britain` 1, `space` 1, `european-community` 1, `latin-america` 1; nothing refused; "dry run: nothing written". Not applied.

The 10 thread changes are the 8 moves of the first two passes (Britain, Philippines, Italy, Canada, Soviet Union three times, United Nations) and the 2 audit moves to Soviet Union (`cal.1963-09-16.trade`, `cal.1961-04-12.space`). The 9 also changes are the 4 Robert Kennedy trip rows (Europe and the alliance for the nation), `cal.1963-10-02.space`, `cal.1968-02-18.trade`, and the audit's `cal.1960-12-14.trade`, `cal.1963-11-20.trade` and `cal.1967-11-11.war-opposition`.

## A second reading

The audit above was already in the tree when I was given the same slice. I re-ran the script checks (238 rows in the slice's order, four columns, every slug in th.yaml, no also holding its primary, no thread beside an ancestor, no ancestor pair) and all passed. I read whole, with `./bib show`, the 21 "settled:" rows again and a second sample of 48 rows (one in five, rounded up) drawn with `random.Random(1211).sample` from the other 217 rows. I found no further fault, so I changed no row. The count of rows whose basis begins "health:" is 0. The dry run gave the same result as above and nothing was applied.
