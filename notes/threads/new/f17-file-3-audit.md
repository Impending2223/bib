# Threads filing f17-file-3: the audit

This audit checks `notes/threads/new/f17-file-3.tsv`. The file should hold data rows 475-711 of `notes/leftovers/threads-to-file-2026-12-16.tsv` (lines 476-712 of that file, 237 entries). A first filer wrote it, and a second pass settled 35 of its 47 unsure rows. The audit was run on Opus on Dec. 17, 2026. I mended the TSV in place. Nothing in `lists/`, `th.yaml` or `sources/` was changed, and nothing was applied.

## What I read

- `rules/briefs/job.md`, `CLAUDE.md`, the owner's Dec. 16 notes under "# threads" and the answers after them in `rules/owner-words/2026-12.md` (answers 1, 3, 4, 7 and 8 above all), `notes/proposals/regional-threads-2026-11-28.md`, the STYLE note at the head of `tools/threads/rebuild.py`, and the docstring and checks of `tools/threads/apply_new.py`.
- The thread tree in `lists/cal/th.yaml`: every slug and its parent, and the statements of the threads this file uses (Europe and the alliance, Comecon, Economy, Trade, Defense, the Soviet Union, China and its Foreign affairs, Finance and economy, Split with Moscow and Polemic, Vietnam's Hanoi and Diplomacy, Britain, France, West Germany, Turkey, Italy, Communist parties abroad, Jewish diaspora).
- The two earlier reports: the first filer's (237 rows, 47 unsure) and the unsure pass's (35 rows settled, basis "settled:", 12 left as filed).
- Every entry of the slice, read whole with `./bib show`. The 35 rows whose basis begins "settled:" came first. Then came a sample of 47 rows, one in five, drawn with Python's `random.Random(20261217).sample(range(1, 238), 47)` over the file's row numbers 1-237 as I found it. Eight settled rows fell in the sample. The sample held more than two faults (for example row 116, `cal.1967-01-13.vietnam-diplomacy`, with `vietnam` beside its child; row 228, `cal.1962-10-10.europe-and-the-alliance-2`, filed under Economy; row 95, `cal.1966-06-11.china-2`), so I read all the other rows as well. In all, 237 entries were read.

## Checks by script, over the whole TSV

- One row for each id of the slice: yes, before and after the mends. 237 rows, in the slice's order; no id missing, none extra, none twice.
- Every primary and every `also:` slug is in `th.yaml`: yes, before and after.
- No `also:` holds its row's primary: none does, before or after.
- No thread beside its own parent, child or other ancestor: no, before the mends. 11 rows put one there, and none of these pairs was already on the entry, so `apply_new.py` would have refused them all. After the mends: none.
- Every row has four columns: yes.
- Rows whose basis begins "settled:": 35. Rows whose basis begins "health:": 0.
- No entry of the slice is a Turkish coup entry, and none is a matter for the new China subthreads (pigs, irrigation, forests, shipping, industry). `cal.1967-02-08.china` names the cancelled China–Czechoslovak shipping cooperation as one grievance of four; its matter is the protest, so it stays under Foreign affairs.

## The settled rows

33 of the 35 settled rows stand as the unsure pass left them. Two are mended (below): `cal.1963-01-24.trade` and `cal.1966-10-07.europe-and-the-alliance`.

## Faults, by kind

There are 42 faults, in 36 rows. All are mended. Each changed row keeps its basis, with "| audit:" and the reason added at the end.

- **A thread beside its own parent (11 rows).** `apply_new.py` refuses these. `cal.1963-12-17.europe-and-the-alliance` and `-3` (Split with Moscow beside Polemic: now Polemic, with Europe and the alliance and the Soviet Union in `also:`, since Rusk spoke at the North Atlantic Council, as `f17-file-13.tsv` files the Dec. 16 entry); `cal.1965-11-08.europe-and-the-alliance` (Humphrey in Asia beside Vietnam); `cal.1966-04-09.africa`, `cal.1966-12-16.africa-rhodesia`, `cal.1967-01-05.africa` and `cal.1960-01-18.africa-3` (Africa beside Rhodesia); `cal.1967-01-13.vietnam-diplomacy` (Vietnam beside Diplomacy); `cal.1968-07-22.soviet-union-czechoslovakia`, `cal.1968-08-20.soviet-union` and `cal.1968-08-20.soviet-union-czechoslovakia-2` (the Soviet Union beside Czechoslovakia).
- **The wrong thread (5).**
  - `cal.1965-11-08.europe-and-the-alliance`: Humphrey in Asia, for Humphrey's weekend with Erlander at the Greenbrier. Now Vietnam.
  - `cal.1962-10-10.europe-and-the-alliance-2` and `cal.1962-10-18.europe-and-the-alliance-2`: Economy, which is U.S. fiscal and monetary policy, for the Bank of England's Governor and Maudling with Macmillan. Now Britain.
  - `cal.1966-06-11.china-2` and `cal.1967-03-23.china`: Vietnam: Diplomacy for China's protocols with the GDR on the transit of aid to Vietnam. That aid is Hanoi's allies' aid, so the thread is now Vietnam: Hanoi.
- **A less exact thread than the matter has (3).** `cal.1963-01-24.trade` (settled): the Jupiters' own thread was replaced by its parent, Europe and the alliance. The Jupiters are restored. `cal.1966-06-11.china-2` and `cal.1966-12-08.china`: plain China, where every other protest and protocol with a European state in this file is under China: Foreign affairs. Now Foreign affairs.
- **A thread the entry does not touch (7 rows).** A nation's thread was put in `also:` where that nation's government does not act in the line. `cal.1963-09.europe-and-the-alliance` (Britain, France and West Germany, for American aircraft withdrawn from bases there); `cal.1964-04.europe-and-the-alliance` (West Germany, for American forces in Germany); `cal.1966-01-23.press-and-broadcasting` (Britain, for Rusk's interviews with journalists in four capitals); `cal.1966-12-16.africa-rhodesia` (Britain, which the line does not name); `cal.1967-03.conservation` (Britain and France, for the Torrey Canyon spill); `cal.1962-08-30.missile-crisis-3` (Britain, for a State circular to the embassies in Europe; Europe and the alliance kept, the allies being briefed). Also `cal.1962-10-03.europe-and-the-alliance-2`: Cuban Missile Crisis: Diplomacy, on Oct. 3, before the crisis; Cuba holds the boycott.
- **A thread the matter needs was missing or dropped (16 rows).**
  - Europe and the alliance: `cal.1963-10-31.elections-1964` (the six divisions in Germany and the roundout units), `cal.1966-01-17.defense` (Palomares: the bases in Spain, as the Thule rows keep it), `cal.1966-03-10.program` (de Gaulle's ultimatums of March 1966, the withdrawal from NATO's command), `cal.1966-10-07.europe-and-the-alliance` (settled; a revision of force levels on both sides).
  - Comecon, where the Bloc state's government acts and no other thread holds it: `cal.1965-08-29.transition-and-staff` (Gronouski to Poland), `cal.1965-10-13.india-and-china-kashmir` (Romania's good offices), `cal.1967-12-13.vietnam` (the Polish ambassador), `cal.1966-07-08.europe-and-the-alliance` (NSAM 352, bridge-building, as rows 65, 106 and 110 file it), and `cal.1969-03-14.soviet-union-leadership` (the Warsaw Pact committee at Budapest, as rows 89, 90, 96, 114 and 141 file the other Pact meetings).
  - Communist parties abroad (the owner's answer 8): `cal.1967-03.europe-and-the-alliance` (the Communists in France and Italy), `cal.1960-01-17.europe-and-the-alliance-2` and `-3` (the stories of Communists ordered to stir the anti-Semitic incidents).
  - Others: `cal.1965-05-14.china-leadership-2` (China: Finance and economy restored, for Yao Yilin's report); `cal.1968-08-20.soviet-union` (Missile talks restored, which the entry held); United Nations added to `cal.1966-04-09.africa` and `cal.1966-12-16.africa-rhodesia` (Security Council resolutions).

Rows changed: 36. None was struck or added. The file has 237 rows.

## Left for the owner: nations with no thread

12 rows keep Europe and the alliance as their primary thread, or in `also:`, though their matter is one nation's own business and not a security arrangement. That breaks the owner's ruling of Dec. 16 (answer 3). But these nations have no thread, and making a thread is the owner's call. The unsure pass named them; I agree with it.

- Greece, 5: the dissolution of parliament, the caretaker cabinet and the Pipinelis resignation of September 1963; the King's funeral; the colonels' coup of April 1967.
- Finland, 4: the Department's telegrams of Sept. 2, 5 and 19, 1960, on ties with the West, and the Moscow package of Dec. 3, 1960 (under the Soviet Union, with the alliance in `also:`).
- Ireland, 2: de Valera's state visit of May 1964.
- Denmark, 1: the state dinner for Krag.

## Judgments left as filed, worth the owner's look

- Comecon is struck from the Czechoslovak rows of 1968 (12 rows), the Polish party congress, and the China rows with the Bloc states. In each, another thread holds the Bloc state's act (Czechoslovakia, Soviet leadership, China's Foreign affairs or Finance and economy). Comecon's statement would cover them. I kept or restored Comecon only where no other thread holds the state's act, and for the Warsaw Pact's own meetings, which concern all its members (above).
- Four rows change a primary thread that was not Europe and the alliance. `cal.1964-03-14.china-leadership` and `cal.1969-11-24.china-leadership-2` move from Zhou's Foreign affairs to China's Foreign affairs or Leadership. `cal.1965-05-14.china-leadership-2` moves to Leadership. `cal.1968-11-12.soviet-union` moves to Soviet leadership. Each fits the matter, so I left them.
- `cal.1967-12-13.vietnam` and `cal.1968-01-05.soviet-union` now have Europe and the alliance as their primary thread, for the Harmel Report and the two alliances' troop cuts. Both also touch Vietnam and the Soviet Union.
- The Jupiter rows add Turkey and sometimes Italy to `also:`, as in `f17-file-2.tsv`. The Turkey thread covers the Turkish government, army and parties. In most of these rows only the U.S. acts.
- The Kennedy in Ireland and Vatican rows (18) stay under Kennedy in Europe, which is a child of Europe and the alliance. The trip has its own thread, so they stay.
