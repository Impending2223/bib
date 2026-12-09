# Audit of the industry threads, batches ind-e to ind-h

The second Opus audit of the rows the readers wrote for the new industry and transport threads: `ind-e.tsv`, `ind-f.tsv`, `ind-g.tsv` and `ind-h.tsv`. Another auditor took ind-a to ind-d. The audit follows its brief, `notes/briefs/threads-new-audit-ind-2.md`, with the one rule for every batch (the session, Dec. 7; ruling 137 amended).

## What I read

- The brief, CLAUDE.md, `notes/guide/brief.md`, rulings 58 to 62, 132 and 137, the new threads and their parents in `lists/cal/th.yaml`, and the four readers' briefs and notes.
- Every row a reader put in a new thread as primary: 48 in ind-e, 71 in ind-f, 59 in ind-g, 36 in ind-h. Each entry whole, its line and its note.
- Every row a reader named as undecided or a close call.
- A random sample, seed 20261207, of 40 rows put in as secondary and 40 rows left out, in each batch.
- Every row left out that held "Finance and economy" as primary or in also: 92 in ind-e, 72 in ind-f, 41 in ind-g, 44 in ind-h. This was to find the faults under rule (b) and rule (d).
- Every row in the four batches whose line names natural gas, air lines, civil aviation, air transport, ships or shipyards, the Fifth or Sixth Ministry of Machine Building, the Tanzania–Zambia railway, or a reception of conference delegates. This was to find each fault of a kind that repeated.
- Every row that moved an entry off its old primary without keeping it, in ind-g and ind-h.

## The check by script

- Each tsv has one row for every id of its list, and no id twice. No id has been combined away since the lists were made.
- Every slug is in `th.yaml`. No row holds its primary in also. No also has a space or a repeated slug.
- Before the mends, 32 rows put a thread beside one above it: 30 rows of ind-e kept a sector beside "Finance and economy", and two rows (cal.1963-08-29.china in ind-e and cal.1966-06-01.china in ind-g) put "Railways and transport" beside China. After the mends, no row does. The pairs that remain were held by the entries before (Hanoi and Vietnam, and the like), and `tools/threads/apply_new.py` lets those stand.

## The counts

The rows of the lists, before and after the audit:

| Batch | Rows | Primary, readers | Secondary, readers | Out, readers | Primary, now | Secondary, now | Out, now | Rows mended |
|---|---|---|---|---|---|---|---|---|
| ind-e | 425 | 48 | 94 | 283 | 53 | 96 | 276 | 50 |
| ind-f | 425 | 71 | 72 | 282 | 67 | 92 | 266 | 27 |
| ind-g | 425 | 59 | 73 | 293 | 47 | 91 | 287 | 22 |
| ind-h | 425 | 36 | 125 | 264 | 16 | 152 | 257 | 27 |

The rows found and added (step 4): 18 in ind-e (14 primary, 4 secondary), 42 in ind-f (27 primary, 15 secondary), 16 in ind-g (8 primary, 8 secondary), 9 in ind-h (all secondary). Each has the basis `AUDIT: found`.

Each new thread, primary and then secondary, in all the rows of each tsv after the audit, the rows found included:

| Thread | ind-e | ind-f | ind-g | ind-h |
|---|---|---|---|---|
| Industry | 13 / 43 | 28 / 38 | 8 / 32 | 7 / 16 |
| Chemicals | 13 / 12 | 9 / 7 | 7 / 1 | 1 / 2 |
| Coal | 6 / 5 | 2 / 0 | 3 / 5 | 1 / 24 |
| Defense industry | 3 / 14 | 11 / 11 | 1 / 4 | 1 / 34 |
| Electric power | 0 / 4 | 4 / 3 | 1 / 2 | 0 / 9 |
| Iron and steel | 8 / 7 | 9 / 15 | 11 / 10 | 1 / 14 |
| Light industry and textiles | 11 / 5 | 7 / 4 | 6 / 2 | 0 / 1 |
| Machine building | 2 / 12 | 13 / 7 | 7 / 8 | 0 / 6 |
| Oil | 8 / 5 | 3 / 10 | 4 / 12 | 0 / 7 |
| Railways and transport | 3 / 14 | 8 / 24 | 7 / 34 | 5 / 77 |

## The mends

Every mended row has a basis that begins `AUDIT:`, gives the reason, and ends with the reader's row in brackets.

### Rule (a): natural gas goes in Oil

- cal.1963-03-15.china-leadership-7 and cal.1963-05-19.china-leadership-8 (ind-e): Oil primary, Chemicals in also.
- cal.1963-03-29.china-leadership-7 and cal.1963-04-03.china-leadership-9 (ind-e), cal.1965-11-10.china-leadership-9 (ind-g): Oil added to also. A natural-gas chemical works keeps Chemicals and takes Oil too.

### Rule (b): no thread beside one above it

- Five rows of ind-e kept a sector beside "Finance and economy" as primary where the entry is the plan or the economy as a whole. "Finance and economy" stays primary alone: cal.1962-03-19.china-leadership-4, cal.1962-03-20.china-leadership-8, cal.1962-05-20.china-leadership-7, cal.1963-02-11.china-leadership-10, cal.1963-02-19.china-leadership-5.
- Five rows of ind-e had "Finance and economy" primary and a sector as the chief business. The sector replaces it: cal.1962-08.china-leadership-10 (Oil), cal.1963-02-05.china-leadership-6 (Coal), cal.1963-04-01.china-leadership-7 (Chemicals), cal.1963-04-30.china-leadership-11 (Coal), cal.1963-10-15.china-leadership-7 (Light industry).
- Twenty rows of ind-e lose "Finance and economy" from also, the sector staying: cal.1962-05-20.china-leadership-4, cal.1962-06-06.china-leadership (Industry in place of Defense industry: building and arms together), cal.1962-06-10.china-leadership-3, cal.1962-06-16.china-leadership, cal.1962-06-18.china-leadership, cal.1962-06-19.china-leadership-2, cal.1962-06-24.china-leadership-2, cal.1962-06-24.china-zhou, cal.1962-10-04.china-leadership-7, cal.1962-10-19.china-leadership-2, cal.1962-11-19.china-leadership, cal.1963-01-21.china-leadership-10, cal.1963-02-10.china-leadership-2, cal.1963-02-27.china-leadership-6, cal.1963-03.china-leadership-6, cal.1963-04-25.china-leadership-11, cal.1963-10-28.china-leadership, cal.1963-12-11.china-leadership.
- cal.1963-08-29.china (ind-e) and cal.1966-06-01.china (ind-g), the air transport agreements with Pakistan and France: "Railways and transport" may not sit beside China, so it becomes primary. The country thread stays in also.

### Rule (c): air lines and civil aviation go in "Railways and transport"

- cal.1969-11-07.china-leadership-3 (ind-h), the air agreement with Iraq: Railways and transport added to also.
- cal.1964-11-04.china-leadership-4 (ind-f), the Indonesian air transport delegation: added.

### Rule (d): a sector's report heard by a body

- cal.1962-11-15.china-leadership-10 (ind-e): the NPC Standing Committee hears the Light, Textile and Chemical ministries. Its thread, Political and legal, is primary; Light industry and Chemicals in also.
- cal.1963-05-10.china-leadership-12 (ind-e): the NPC Standing Committee hears the First Ministry of Machine Building on industry. Political and legal primary; Industry in also.
- cal.1965-02-14.china-leadership-2 (ind-f): the Politburo hears Luo Ruiqing on military-industrial building. Defense industry added; "Finance and economy" dropped.

### Person threads, by ruling 59's order (episode, then person, then system) and ruling 137(4)

Where the reader put a sector primary over an act of Zhou, Mao or Liu, and the old thread was a holding place, the person's thread becomes primary and the sector goes in also.

- ind-f: cal.1964-06-20.china-leadership (Liu; Bomb kept in also for the missiles), cal.1964-09-22.china-leadership-6 (Liu).
- ind-g: cal.1965-11-24.china-leadership-2 and cal.1966-05-04.china-leadership-2 (Zhou).
- ind-h: cal.1967-08-14.china-leadership-4, cal.1968-01-06.china-leadership-2, cal.1968-02-03.china-leadership-2, cal.1968-03-09.china-leadership-2, cal.1968-05-16.china-leadership-2, cal.1969-01-24.china-leadership (Zhou, Cultural Revolution); cal.1968-07-03.china-leadership-3 (Zhou, foreign, the thread the entry held); cal.1969-02-09.china-leadership-2, cal.1969-02-11.china-leadership, cal.1969-03-24.china-leadership (Zhou). cal.1969-12.china-leadership-5 goes to the army thread, the act being the Military Commission's.

### The Cultural Revolution's stage threads

Where the entry's business is the Cultural Revolution itself in industry or transport (the Center's rules for factories and rebels, armed fights and military control at mines and railways), the stage thread fits and stays primary, and the new thread goes in also. ind-g had kept the stage thread for its railway orders but made Industry primary for the like entries of November and December 1966. Those now keep the stage thread:

- ind-g: cal.1966-11-14.china-leadership-2, cal.1966-11-16.china-leadership-5, cal.1966-11-17.china-leadership-2, cal.1966-11-22.china-leadership, cal.1966-11-24.china-leadership-3, cal.1966-12-04.china-leadership, cal.1966-12-06.china-leadership-6, cal.1966-12-09.china-leadership (Red Guards); cal.1967-01-02.china-leadership-2 and cal.1967-03-18.china-leadership (Seizures of power). Industry or transport added in also to cal.1966-12-10.china-leadership, cal.1967-01-08.china-leadership-6 and cal.1967-02-18.china-leadership-5 (Defense industry).
- ind-h: cal.1967-06.china-leadership-3, cal.1967-08-21.china-leadership, cal.1967-10-29.china-leadership-2, cal.1967-11-09.china-leadership-3 (Wuhan); cal.1968-01-05.china-leadership (Class ranks). Sectors added in also to cal.1967-06-09.china-leadership-2 (military control of the railway offices), cal.1967-05-26.china-leadership-4 (the Urumqi power plant kept generating), cal.1967-07.china-leadership-19 (the Lianyuan steel plant's output stopped six weeks).

### The Third Front

Where a reader moved an entry on Panzhihua, the southwest railways or the Third Front's works off a holding thread to a sector, the Third Front becomes primary and the sector goes in also: cal.1964-09-04.china-leadership-4, cal.1964-09-08.china-leadership-4, cal.1964-09-10.china-leadership-4, cal.1965-07-30.china-leadership-7 (ind-f); cal.1966-03-31.china-leadership-8, and cal.1965-11-22.china-leadership-9, the Seventh Ministry's north Guizhou base, off "Finance and economy" (ind-g); cal.1968-03.china-leadership-2, cal.1968.china-leadership-82, cal.1969-10-28.china-leadership (ind-h).

### The missiles

The statement of Bomb holds "the missiles", and the statement of Defense industry says "The bombs and missiles are under Nuclear weapons". cal.1968-02-13.china-leadership-6 (ind-h), on surface-to-air and air-to-air missiles and torpedoes, goes back to Bomb as primary, Defense industry in also for the torpedoes. cal.1964-06-20.china-leadership (ind-f) and cal.1969-02-11.china-leadership (ind-h) keep Bomb in also for the missiles they name.

### Receptions of conference delegates

ind-f and part of ind-h left these out; ind-e put them in. They now take the conference's sector in also, or Industry where three or more industrial conferences are received: cal.1963-12-29.china-leadership-6, cal.1964-01-08.china-leadership-7, cal.1964-01-26.china-leadership-9 (Industry and transport), cal.1965-02-22.china-leadership-9, cal.1965-04-03.china-leadership-5, cal.1965-07-22.china-leadership-6 (Machine building, Electric power) in ind-f; cal.1965-12-25.china-leadership-5 and cal.1966-01-09.china-leadership-4 in ind-g; cal.1968-06-30.china-leadership-3 (Coal) in ind-h; cal.1963-10-10.china-leadership-7 (Machine building, Oil) and cal.1963-11-27.china-leadership-3 (Chemicals) in ind-e. Zhou's speech to the national industry and transport conference, cal.1965-02-25.china-leadership (ind-f), takes Industry the same way.

### Other mends

- China center never sits in also (rulings 59 and 61): cal.1964-01-16.china-leadership-5 and cal.1965-06-01.china-leadership-7 (ind-f). China leadership dropped from also after a move (ruling 59): cal.1964-07-16.china-leadership-7 (ind-f).
- Ships and shipyards go in Defense industry, as its statement says: cal.1964-07-02.china-leadership-9 (ind-f) and cal.1963-07-06.china-leadership (ind-e). The Fifth and Sixth Ministries of Machine Building made arms: cal.1963-09-28.china-leadership-8 (ind-e) keeps Defense industry only.
- The Tanzania–Zambia railway and the China–Tanzania shipping line go in Railways and transport, as ind-h put them: cal.1965-06-04.china-leadership-2 and cal.1965-02.africa (ind-f).
- Industry or a sector added where the line names the business and the reader left it out: in ind-e, cal.1962-05-26.china-leadership-5, cal.1962-06-20.china-leadership-9, cal.1962-07-03.china-leadership, cal.1962-10-06.china-leadership-2, cal.1962-12-24.china-leadership-2, cal.1963-06-30.china-leadership, cal.1963-07-01.china-leadership, cal.1963-08-13.china-leadership-2, cal.1963-09.china-leadership-2, cal.1963-09-06.china-leadership, cal.1963-09-08.china-leadership-4 (Light industry primary); in ind-f, cal.1964-09-11.china-leadership-3 and cal.1965-04-25.china-leadership-14 (Industry primary, off "Finance and economy"), cal.1964-12-05.china-leadership, cal.1965-02-09.china-leadership-5 (forest industry), cal.1965-03-11.china-leadership-2, cal.1965-08-11.china-leadership-3 (the farm-machinery trust); in ind-g, cal.1966-03-22.china-leadership-7 (coal miners' contracts); in ind-h, cal.1967-03-23.china-leadership-4 (Daqing), cal.1968-12-18.china-leadership.

## The entries found (step 4)

I searched the calendar's China entries in none of the eight lists, with names of persons (Bo Yibo, Gu Mu, Yu Qiuli, Lü Zhengcao, Wang Heshou, Zhao Erlu, Qian Zhengying, Kuang Renong and others), places (Daqing, Baiyin, Jinchuan, Dukou, Liujiaxia, Fuxin, Lianyungang and others), works and bodies (the Ministry of Communications, the Civil Aviation Administration, the Second Automobile Plant, the subway), and the Chinese words for works, plants, mines, ports, railways and aviation. I read each hit and added 85 rows:

- Inspections of named works by Zhu De, Peng Zhen, Peng Dehuai, Yang Shangkun and Chen Yi, filed under "Finance and economy", China leadership or China foreign. They go to the works' sector as primary, as the readers did with the like inspections. Where a numbered plant's product is not given, the row takes Industry. The inspections of ports and wharves (Lianyungang, Huangpu, Tanggu, Qinhuangdao) take Railways and transport. 49 rows.
- Civil aviation and air services: the air links with Pakistan, Indonesia, Afghanistan and France, Peking airport, the Soviet aviation agreement, China's first long international flight, and the army's taking over of civil aviation in 1967. Railways and transport in also. 20 rows.
- The other 16: the Yuejin inquiry and the ocean ships' safety (the Ministry of Communications), the Xingang port under military control, the Sichuan natural gas plan (Oil), the Liujiaxia station and its line (Electric power), Zhao Erlu's report on the Third Front's power, the Second Automobile Plant's site, the Peking subway, the Center's paper on the Shenyang Smelting Works' management (Industry), Mao on the Erqi works, the model enterprises received by Zhou.

The rows found that date to ind-a to ind-d are not mine, so I add none of them. They are of the same kinds, chiefly inspections of works filed under "Finance and economy" or China leadership: cal.1960-01-22.china-leadership-6, cal.1960-03-11.china-leadership-7, cal.1960-04-28.china-leadership-18, cal.1960-05-14.china-leadership-4, cal.1960-08-07.china-leadership-5, cal.1960-09.china-leadership-10, cal.1960-10-26.china-leadership-4, cal.1960-11.china-leadership-24, cal.1960-11-04.china-leadership-7, cal.1961-01-28.china-leadership-13, cal.1961-02.china-leadership-18, cal.1961-02-02.china-leadership-2, cal.1961-02-09.china-leadership-7, cal.1961-02-20.china-leadership-7, cal.1961-04.china-leadership-24, cal.1961-04-08.china-leadership-12, cal.1961-04-18.china-leadership-10, cal.1961-04-25.china-leadership-6, cal.1961-04-25.china-leadership-7, cal.1961-05-02.china-leadership-8, cal.1961-05-05.china-leadership-10, cal.1961-05-05.china-leadership-12, cal.1961-07-26.china-leadership-3, cal.1962-02-12.china-leadership-7. My search for those years was narrower than for my own, so there may be more.

## Close calls left as the readers had them

- Leaders sent to squat at works in 1969 (Chen Yun at the Jiangxi machinery works, Chen Yi at the Shijiazhuang rolling stock works, Nie Rongzhen's and Ye Jianying's reports) stay out: the brief's own example puts a leader squatting at a factory out. Zhu De's inspections of the Peking chemical, knitwear and rolling stock works in May 1969 (cal.1969-05-26.china-leadership-4, cal.1969-05-28.china-leadership-3) stay out with them, though in earlier years like inspections are in.
- cal.1969-11-05.china-leadership, the posts and telecommunications reform, stays out: posts and telegraph are not plainly transport.
- cal.1967-05.china-leadership-8, the army's control of the ministries, stays out: it names every ministry, not chiefly industry's.
- Plan sittings that name no sector's targets stay in "Finance and economy" alone (cal.1964-10-13.china-leadership-5 and the like).
- cal.1969-10-28.china-leadership and cal.1969-12-17.china-leadership hold `economy`, the United States' economy thread, in also. The entries held it before the batches. I left it.

## Fit to apply

- `ind-e.tsv`: fit to apply. 425 rows of its list and 18 rows found.
- `ind-f.tsv`: fit to apply. 425 rows of its list and 42 rows found.
- `ind-g.tsv`: fit to apply. 425 rows of its list and 16 rows found.
- `ind-h.tsv`: fit to apply. 425 rows of its list and 9 rows found.

The rows found are not in the lists' id files; the tool applies a tsv's rows, so they go in with the rest. No row puts a thread beside one above it that the entry did not hold before.
