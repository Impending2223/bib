# China's industry threads, batches A to D: the audit

This audit covers four placing files: `ind-a.tsv`, `ind-b.tsv`, `ind-c.tsv` and `ind-d.tsv`, in `notes/threads/new/`. Their batches are `ind-a-ids.tsv`, `ind-b-ids.tsv`, `ind-c-ids.tsv` and `ind-d-ids.tsv`. The brief is `notes/briefs/threads-new-audit-ind-1.md`. Batches E to H have an audit of their own.

## What I read

I read each line whole, with its note, by the readers' brief, rules 1 and 2.

- Every row a reader put in a new thread as primary: A 147, B 158, C 154, D 129.
- Every row a reader's note names as undecided or a close call: A 12, B 9, C 16, D 9.
- A seeded random sample of 40 rows put in a new thread as secondary only, and 40 rows left out, for each batch. The seed was my own, one for each batch.
- For the search for missed entries, 366 entries of January 1960 to March 1962 that no list held, found by words of my own (described below).

## Checks by script

- Every id in each batch has one row, and no row is doubled.
- Every slug is in `th.yaml`.
- No row puts a thread beside a thread above it, except pairs the entry already holds in the calendar (for example China's famine beside Agriculture). The apply script allows those.
- No `also` holds the row's primary.
- `tools/threads/apply_new.py --dry-run` on the four files refuses nothing.

## Counts after the audit

- A: 454 rows (425 given, 29 found). 196 in a new thread as primary, 49 as secondary only, 209 in none.
- B: 468 rows (425 given, 43 found). 217 as primary, 44 as secondary only, 207 in none.
- C: 446 rows (425 given, 21 found). 169 as primary, 65 as secondary only, 212 in none.
- D: 431 rows (425 given, 6 found). 115 as primary, 99 as secondary only, 217 in none.

I mended 146 rows of the readers' and added 99. A: 39 mended, 29 added. B: 42 mended, 43 added. C: 22 mended, 21 added. D: 43 mended, 6 added. Each mended or added row's `basis` starts "AUDIT:" and says why.

## The mends, by kind

These faults came up more than once. I mended each in every batch where it came up.

1. A leader's visit to a plant was left out, or put in Industry alone. The plant's name says what it makes, so each visit now takes the sector of each plant named. Where the leader's own thread was primary (Liu Shaoqi, Zhou Enlai), it stays primary and the sectors go in `also`. A visit to an exhibition, to a plant abroad, or to a reservoir with no power named stays out.
2. Batch D put many rows in Industry alone where the line names the sectors. Those rows now take the sectors named. A wide report on industry as a whole keeps Industry.
3. Batch D moved the Lushan sittings and the drafting of the industrial articles from the Sixty Articles thread to Industry. That thread's statement names "the industrial articles at Lushan", so it fits, and a thread that fits keeps the entry (readers' brief, step 2). Those rows keep it as primary, with Industry or the sectors in `also`.
4. Grain shipping was placed three ways. I settled it one way: a notice whose business is shipping grain takes Railways and transport in `also`. Two notices of December 1960 whose whole business is the railways' grain haul take it as primary. A sitting on grain in general stays as it was.
5. Rule (a) of December 7: natural gas goes in Oil. Two rows of Sichuan gas (A and D) now take Oil, as primary in A and in `also` in D.
6. Rule (c): civil aviation and air lines go in Railways and transport. A civil-aviation school (B) and the air agreement with Laos (D) now take it.
7. Rule (b): Finance and economy left in `also` beside a new thread. It is dropped wherever a new thread is added. Where it was primary and the new thread is the chief business, the new thread replaces it.
8. Rule (d): a sitting of the Secretariat or the Politburo that hears a sector keeps the body's or the leader's thread as primary, with the sector in `also`. A mixed sitting where finance, trade or grain is equal business stays out of the new threads and keeps Finance and economy, since a new thread may not sit beside it.
9. Some rows were moved out of a thread that fits them (Agriculture for water-conservancy dams, Finance and economy for capital construction, a Vietnamese delegation's visit). They go back. A dam row keeps Agriculture as primary, with Electric power in `also` when power is named.

Batch C's moves out of the army thread (the quality of military factories' goods), out of the foreign threads, and batch D's moves out of China's famine (items of industry from Dikötter) are right, and stand.

Below, each row mended or added, by batch and by what changed. "Primary" means a new thread (Industry, a sector of it, or Railways and transport) is the row's primary. "Secondary" means a new thread is in `also` only. "None" means no new thread.

### Batch A (`ind-a.tsv`)

- Found, now primary (27): `cal.1960-01-08.china-economy`, `cal.1960-01-09.china-economy-12`, `cal.1960-01-10.china-economy-6`, `cal.1960-01-11.china-economy-18`, `cal.1960-01-22.china-leadership-6`, `cal.1960-02.china-economy-3`, `cal.1960-02.china-economy-4`, `cal.1960-03.china-economy-4`, `cal.1960-03.china-economy-5`, `cal.1960-04.china-economy-8`, `cal.1960-03-11.china-leadership-7`, `cal.1960-03-12.china-economy`, `cal.1960-03-15.china-leadership-12`, `cal.1960-03-20.china-leadership-3`, `cal.1960-03-28.china-economy-3`, `cal.1960-03-28.china-economy-5`, `cal.1960-03-28.china-economy-7`, `cal.1960-03-28.china-economy-8`, `cal.1960-03-28.china-economy-10`, `cal.1960-03-28.china-economy-11`, `cal.1960-03-28.china-economy-12`, `cal.1960-03-28.china-economy-20`, `cal.1960-03-28.china-economy-21`, `cal.1960-03-29.china-economy`, `cal.1960-04-28.china-leadership-18`, `cal.1960-04.china-economy`, `cal.1960-05.china-economy-6`
- Found, now secondary (2): `cal.1960-02-07.china-agriculture`, `cal.1960-04.china-organization-3`
- Primary to secondary (1): `cal.1960-04-07.china-agriculture`
- Primary, also changed (5): `cal.1960-02-20.china-leadership-4`, `cal.1960-04-14.china-economy`, `cal.1960-04-20.china-economy`, `cal.1960-04-24.china-leadership-14`, `cal.1960-04-29.china-leadership-6`
- Primary, a different new thread now primary (1): `cal.1960-04-27.china-economy`
- None to primary (23): `cal.1960-01-19.china-leadership-6`, `cal.1960-02-06.china-leadership-5`, `cal.1960-02-07.china-leadership-3`, `cal.1960-02-08.china-leadership`, `cal.1960-02-15.china-leadership-6`, `cal.1960-02-16.china-leadership`, `cal.1960-02-21.china-leadership-3`, `cal.1960-02-22.china-leadership-3`, `cal.1960-02-23.china-leadership-7`, `cal.1960-02-24.china-leadership-2`, `cal.1960-02-24.china-leadership-3`, `cal.1960-02-28.china-leadership-4`, `cal.1960-03-01.china-leadership-8`, `cal.1960-03-02.china-leadership-8`, `cal.1960-03-07.china-leadership-11`, `cal.1960-03-10.china-leadership-3`, `cal.1960-03-16.china-leadership-10`, `cal.1960-03-16.china-leadership-4`, `cal.1960-03-17.china-leadership`, `cal.1960-03-17.china-leadership-7`, `cal.1960-03-19.china-leadership-10`, `cal.1960-03-31.china-leadership-3`, `cal.1960-04.china-leadership-24`
- None to secondary (9): `cal.1960-02-15.china-leadership-7`, `cal.1960-02-18.china-leadership-6`, `cal.1960-02-21.china-leadership-5`, `cal.1960-03-09.china-leadership-11`, `cal.1960-03-23.china-leadership`, `cal.1960-03-26.china-leadership-2`, `cal.1960-04-10.china-leadership`, `cal.1960-04-17.china-leadership-10`, `cal.1960-04-19.china-leadership-9`

### Batch B (`ind-b.tsv`)

- Found, now primary (41): `cal.1960-05-07.china-economy-5`, `cal.1960-05-07.china-economy-6`, `cal.1960-05-09.china-leadership-8`, `cal.1960-05-12.china-economy-6`, `cal.1960-06-10.china-economy`, `cal.1960-06-10.china-economy-3`, `cal.1960-06-10.china-economy-4`, `cal.1960-06-10.china-economy-5`, `cal.1960-06-10.china-economy-7`, `cal.1960-06-10.china-economy-8`, `cal.1960-06-10.china-economy-9`, `cal.1960-06-10.china-economy-10`, `cal.1960-06-10.china-economy-11`, `cal.1960-06-10.china-economy-12`, `cal.1960-06-10.china-economy-13`, `cal.1960-07-09.china-economy-6`, `cal.1960-07-09.china-leadership-6`, `cal.1960-07-09.china-economy-3`, `cal.1960-07-10.china-economy`, `cal.1960-07-10.china-economy-2`, `cal.1960-07-10.china-economy-3`, `cal.1960-07-10.china-economy-4`, `cal.1960-07-10.china-economy-6`, `cal.1960-07-10.china-economy-7`, `cal.1960-07-10.china-economy-8`, `cal.1960-07-10.china-economy-9`, `cal.1960-09-17.china-economy`, `cal.1960-07-15.china-economy-3`, `cal.1960-07-15.china-economy-4`, `cal.1960-07-15.china-economy-10`, `cal.1960-07-15.china-economy-21`, `cal.1960-07-15.china-economy-22`, `cal.1960-07-19.china-economy-4`, `cal.1960-07-28.china-economy-5`, `cal.1960-07-28.china-economy-7`, `cal.1960-08-02.china-economy-6`, `cal.1960-08-02.china-economy-7`, `cal.1960-08-06.china-economy`, `cal.1960-09-08.china-economy-3`, `cal.1960-09-13.china-leadership-9`, `cal.1960-09-30.china-economy`
- Found, now secondary (2): `cal.1960-05-14.china-leadership-4`, `cal.1960-06-16.china-leadership-2`
- Primary, a different new thread now primary (3): `cal.1960-05-13.china-economy`, `cal.1960-05-13.china-leadership-12`, `cal.1960-07-19.china-economy`
- None to primary (18): `cal.1960-05-06.china-leadership-9`, `cal.1960-05-08.china-leadership-11`, `cal.1960-05-28.china-leadership-13`, `cal.1960-05-29.china-leadership-11`, `cal.1960-06.china-leadership-12`, `cal.1960-06-13.china-leadership-8`, `cal.1960-06-14.china-leadership-9`, `cal.1960-06-17.china-leadership-7`, `cal.1960-06-18.china-leadership-2`, `cal.1960-06-18.china-leadership-8`, `cal.1960-06-19.china-leadership-4`, `cal.1960-06-20.china-leadership-4`, `cal.1960-06-23.china-leadership-7`, `cal.1960-06-25.china-leadership-12`, `cal.1960-06-26.china-leadership-8`, `cal.1960-06-27.china-leadership-13`, `cal.1960-06-29.china-leadership-7`, `cal.1960-09.china-leadership-13`
- None to secondary (19): `cal.1960-05-07.china-leadership-4`, `cal.1960-05-12.china-leadership-4`, `cal.1960-05-25.china-leadership-5`, `cal.1960-05-28.china-leadership-8`, `cal.1960-06-06.china-leadership-6`, `cal.1960-06-10.china-leadership-2`, `cal.1960-06-14.china-leadership`, `cal.1960-07-13.china-leadership-6`, `cal.1960-07-15.china-leadership`, `cal.1960-07-19.china-propaganda-5`, `cal.1960-07-25.china-leadership-7`, `cal.1960-08-15.china-famine`, `cal.1960-08-15.china-leadership-8`, `cal.1960-09-02.china-famine`, `cal.1960-09-02.china-famine-2`, `cal.1960-09-18.china-famine`, `cal.1960-09-23.china-leadership-2`, `cal.1960-09-25.china-leadership-2`, `cal.1960-09-26.china-leadership`
- Secondary, also changed (2): `cal.1960-05-05.china-leadership-4`, `cal.1960-07-05.china-leadership-6`

### Batch C (`ind-c.tsv`)

- Found, now primary (18): `cal.1960-10-04.china-economy-9`, `cal.1960-10-26.china-leadership-4`, `cal.1960-10-28.china-economy-6`, `cal.1960-11-04.china-leadership-7`, `cal.1960-11-12.china-economy-9`, `cal.1960-11.china-leadership-24`, `cal.1961-01-28.china-leadership-13`, `cal.1961-02-05.china-leadership-5`, `cal.1961-02-06.china-economy-5`, `cal.1961-02-12.china-economy`, `cal.1961-02-12.china-economy-3`, `cal.1961-02-12.china-economy-4`, `cal.1961-02-12.china-economy-5`, `cal.1961-02-12.china-economy-7`, `cal.1961-02-19.china-economy-4`, `cal.1961-02.china-economy-3`, `cal.1961-02-24.china-economy`, `cal.1961-02-25.china-economy-5`
- Found, now secondary (3): `cal.1960-11-01.china-leadership-2`, `cal.1961-02.china-leadership-18`, `cal.1961-02.china-leadership-2`
- Primary to none (3): `cal.1960-10-04.china-economy-6`, `cal.1960-10-04.china-economy-7`, `cal.1961-01-24.china-leadership-11`
- Primary to secondary (2): `cal.1960-12-21.china-agriculture-7`, `cal.1961-01-23.china-leadership-7`
- Primary, a different new thread now primary (10): `cal.1961.china-leadership-83`, `cal.1961-01-25.china-leadership-5`, `cal.1961-01-27.china-leadership-2`, `cal.1961-01-27.china-leadership-9`, `cal.1961-01-29.china-leadership-6`, `cal.1961-01-30.china-leadership-9`, `cal.1961-02-11.china-leadership-9`, `cal.1961-02-12.china-leadership-6`, `cal.1961-02-19.china-leadership-5`, `cal.1961-02-27.china-leadership-10`
- None to primary (2): `cal.1960-12-13.china-economy`, `cal.1960-12-13.china-economy-2`
- None to secondary (4): `cal.1960-11-17.china-leadership-9`, `cal.1961-01-14.china-leadership`, `cal.1961-01-18.china-leadership-5`, `cal.1961-01-25.china-leadership-2`
- Secondary, also changed (1): `cal.1961-02-07.china-leadership-4`

### Batch D (`ind-d.tsv`)

- Found, now primary (4): `cal.1961-03-01.china-leadership-7`, `cal.1961-03-08.china-leadership-7`, `cal.1961-08-26.china-leadership-4`, `cal.1962-03.china-leadership-7`
- Found, now secondary (2): `cal.1961-05-28.china-leadership-3`, `cal.1961-07-26.china-leadership-3`
- Primary to none (5): `cal.1961-04-07.china-leadership-5`, `cal.1961-07-03.china-leadership`, `cal.1961-08-07.china-leadership`, `cal.1961-11-03.china-leadership-3`, `cal.1962.china-leadership-67`
- Primary to secondary (15): `cal.1961-07.china-leadership-2`, `cal.1961-08-14.china-leadership-10`, `cal.1961-08-23.china-leadership-8`, `cal.1961-08-24.china-leadership-4`, `cal.1961-08-31.china-leadership`, `cal.1961-09-01.china-leadership`, `cal.1961-09-02.china-leadership-3`, `cal.1961-09-04.china-leadership`, `cal.1961-09-06.china-leadership-2`, `cal.1961-09-11.china-leadership`, `cal.1961-09-11.china-leadership-3`, `cal.1961-09-12.china-leadership-6`, `cal.1961-09-15.china-leadership-9`, `cal.1961-09-16.china-leadership`, `cal.1961-09-17.china-leadership-3`
- Primary, also changed (1): `cal.1961-05-10.china-leadership-12`
- Primary, a different new thread now primary (7): `cal.1961-03-28.china-leadership-8`, `cal.1961-04-14.china-leadership-9`, `cal.1961-07-14.china-leadership-9`, `cal.1961-08.china-leadership-6`, `cal.1961-08-09.china-leadership-5`, `cal.1961-11-21.china-leadership-3`, `cal.1962-02-24.china-leadership-6`
- None to primary (1): `cal.1961-04-17.china-leadership-11`
- None to secondary (7): `cal.1961-03-05.china-leadership`, `cal.1961-03-07.china-leadership-2`, `cal.1961-03-27.china-leadership-4`, `cal.1961-04-08.china-leadership-3`, `cal.1961-04-10.china-leadership-2`, `cal.1961-04-23.china-leadership-4`, `cal.1961-07-25.china-leadership`
- Secondary to primary (1): `cal.1962-01-13.china-2`
- Secondary to none (1): `cal.1961-07-04.china-leadership-2`
- Secondary, also changed (5): `cal.1961-07-19.china-leadership-2`, `cal.1961-08-07.china-leadership-2`, `cal.1961-10-11.china-leadership`, `cal.1962-01-03.china-leadership-2`, `cal.1962-03-01.china-leadership-4`

## The entries found

The lists missed entries whose words the lists' search did not use. I searched the calendar for January 1960 to March 1962 two ways. First, by the names of ministers, works, mines, ports and places that the threads' entries name, across every thread. Second, by words for trades, plants, mines and transport, in English and Chinese, across China's threads, keeping only entries no list held. I read the 348 entries this gave, each line whole. I added 99, each to the tsv of its date's batch, with basis "AUDIT: found".

Most were held as Finance and economy, where a sector or Industry is the chief business. They fall in a few groups:

- Plant news from the papers and archives: the Qinghua Tool Plant's management and output (1960, 18 rows, in Industry, as the Center's papers on factories and their management); Shanghai plants' new machines of March 28, 1960; Tianjin and Taiyuan plants; Harbin and Chongqing plants losing workers in 1960.
- Wage reform in Peking's commune factories (July and September 1960), in Industry, with Organization kept where the entry had it.
- The Shenyang locomotive depot's recovery of February 1961, eight rows, in Railways and transport.
- Leaders at plants and mines held as Finance and economy or as the leaders' tour: Zhu De, Yang Shangkun, Chen Yun, Liu Shaoqi. Each takes the sector of the plant named.
- Mine disasters and floods held as China's famine: the Laobaidong explosion at Datong (May 9, 1960), the Badaojiang blast (March 1962), the flood that stopped Andong's mines and cut power lines (August 1960). Each takes its sector as primary, with China's famine in `also`. He Long's report on faulty rifles, fighters and gas masks (Sept. 13, 1960) takes Defense industry.
- Grain ships docking and unloading in February 1961 take Railways and transport in `also`, by mend 4 above.

I read and left out these, as their chief business is not a sector: the labor-and-rest directive for factories, schools and communes alike (May 15, 1960); teachers and students sent into factories (May 26, 1960); land taken by factories, a series of Nov. 15, 1960, which is capital construction; the building of the Gaojing power plant's pump houses (June 1960), also capital construction; Chen Yun's letters on rubber for handcarts (Oct. 20 and Dec. 20, 1960); Mao's meeting of ministers at Shanghai (Jan. 15, 1960), whose business the line does not give; Peng Dehuai's stay at a manganese mine (December 1961), whose business is his own case.

For batches E to H I searched no dates after March 1962, so I name no entries for them. The same kinds of entry (plant news held as Finance and economy, plant visits, mine disasters held as China's famine) may be missing there too.

## Is each tsv fit to apply?

- `ind-a.tsv`: fit to apply.
- `ind-b.tsv`: fit to apply.
- `ind-c.tsv`: fit to apply.
- `ind-d.tsv`: fit to apply.

The dry run of `tools/threads/apply_new.py` on the four refuses no row.

## What I disregarded under R0

Nothing. The brief gave sources and the assignment only. The words that found the readers' candidates limited nothing, and I searched past them.
