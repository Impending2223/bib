# Industry and transport threads: the read of the ind-h list

I read all 425 entries of `notes/threads/new/ind-h-ids.tsv`, each line and each note, against the statements of Industry, its eight sectors and Railways and transport in `lists/cal/th.yaml`, and against rulings 58 to 62, 132 and 137. The words that found the entries decided nothing. Every id was found; no row is left out. The result is `notes/threads/new/ind-h.tsv`, one row for each of the 425 entries.

## Counts

In the threads: 161 entries. Out: 264 entries. The first number is entries with the thread as primary, the second entries with it as a secondary thread.

- Industry (`china-industry`): 11 primary, 11 secondary.
- Chemicals: 1 primary, 2 secondary.
- Coal: 5 primary, 17 secondary.
- Defense industry: 6 primary, 29 secondary.
- Electric power: 1 primary, 4 secondary.
- Iron and steel: 2 primary, 12 secondary.
- Light industry and textiles: 0 primary, 1 secondary.
- Machine building: 1 primary, 4 secondary.
- Oil: 1 primary, 5 secondary.
- Railways and transport (`china-transport`): 8 primary, 67 secondary.

An entry in two threads counts once in each. Where a new thread became primary, the old primary thread was a holding place that did not fit (the Wuhan, class ranks, army and bomb threads for entries on a coal letter, the Anshan control order, the Liujiaxia station, a missile meeting and the like), and it is not kept as a secondary thread. Where a row names a sector, "Industry" and "Finance and economy" are dropped from `also`; where it names Industry or Railways and transport, "Finance and economy" is dropped. No row holds a thread beside its own parent or child.

## Kinds of entry the words found that are not the threads' business

These 264 entries stay as they were. The counts are of my grouping by the plain words in the `basis` column.

- 89: factional fights, armed fights, seizures of arms, attacks and sieges, in cities, mines, plants and stations. Where the entry says only that a plant, mine or station was the place, it is not an industry entry.
- 77: army, Party and state organization, congresses and plenums, schools and education, propaganda teams, statues, badges, lists of ministries and sectors named in passing, army meetings where defense industry is one item among several, and receptions that name a coal, railway or defense conference only as the audience.
- 46: foreign visits, delegations, talks and statements, including trade delegations and guests shown round a mill.
- 40: persecution, purges, cases, suicides and the "May 16" hunt, including at the Daqing and Yumen fields.
- 12: leaders squatting at, laboring at or visiting a plant or mill.

The bombs and missiles stay under Nuclear weapons: the Second Ministry, the nuclear tests and the research under it are out. Surface-to-air and air-to-air missiles, torpedoes and aircraft are Defense industry (ids such as `cal.1968-02-13.china-leadership-6`).

## Entries I could not decide cleanly

These went in on a close reading; each could go the other way. All sit in `ind-h.tsv` as secondary threads except where noted.

- `cal.1967-03-23.china-leadership-4`: Zhou to Daqing's workers' delegates. Left out: the talk is on cadres and slogans.
- `cal.1967-04-23.china-leadership-3`: Red Guards in the Chengdu Railway Bureau. Left out as a Red Guard fight in an office.
- `cal.1967-05-02.china-leadership-4` and `cal.1969-03.china-leadership-4`: Mao badges made in factories. Both left out.
- `cal.1967-05-28.china-leadership-4`, `cal.1968-08-18.china-leadership`: a shipping delegation received, no business stated. Left out.
- `cal.1967-07.china-leadership-19`: fighting stops a steel plant for six weeks. Left out as a fight in a plant; stoppage of output is the only industry fact.
- `cal.1967-07-19.china-leadership`: the Changsha railway problem. In, Transport, as a stoppage of traffic.
- `cal.1967-08.china-leadership-48`: Shaanxi markets and the timber black market. In, Industry (timber).
- `cal.1967-12-16.china-leadership`, `cal.1968-02-03.china-leadership`, `cal.1968-05-06.china-leadership-2`: a secretary fetches a coal brief or bulletin. In, Coal.
- `cal.1968-05-28.china-leadership-3`: Sichuan delegates; Third Front building near stopped. Left out; industry is one of several matters.
- `cal.1968-06-08.china-leadership`, `cal.1968-06-27.china-leadership`: the Liuzhou railway among other business. In, Transport.
- `cal.1968-06-28.china-leadership-2`: Zhou on China's dams and water-works planning to an Albanian delegation. In, Electric power.
- `cal.1968-07-24.china-leadership-3`: Guangxi factions, with the Liuzhou line "the key". Left out.
- `cal.1968-08-05.china-leadership-4`: liaison meetings that take up defense and metallurgical conferences among other items. In, Defense industry and Iron and steel.
- `cal.1968-08-22.china-leadership`: Mao on Czechoslovakia, with oil of Sichuan and western Hubei to be tried. In, Oil.
- `cal.1969-03-03.china-leadership-4`: copper found in western Sichuan. In, Iron and steel (the nonferrous metals).
- `cal.1969-01-29.china-leadership`: posts and telecommunications, railways and weather. Left out; posts and telecommunications and weather are not in these threads' statements.
- `cal.1969-06-10.china-leadership`, `cal.1969-11-05.china-leadership`: reorganizing the State Council's ministries. Left out.
- `cal.1969-10-01.china`: the Peking metro trial runs. In, Transport, as primary. The statements name railways, roads, rivers, ports and shipping; a city line seemed to belong.
- Air transport (`cal.1969-11-07.china-leadership-3`) is left out for the same reason: air is not in the Transport statement. If the owner wants air in, that entry and a few others go to Transport.
- Entries on the Tanzania–Zambia and Guinea–Mali railways: those under Zhou's foreign business keep it as primary with Transport added; `cal.1968-04-08.china` and `cal.1969-11-14.china` (filed under the top-level China thread) go to Transport as primary.

## Disregarded under R0

Nothing in the brief or the id list was set aside. I did not use the words that found the entries as a test, and I did not leave out an entry for being small or marginal; the marginal ones above are in. The brief's own rule that a plant as a mere place is not an industry entry, and the nuclear exclusion, I applied.
