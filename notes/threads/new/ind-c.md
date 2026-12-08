# Industry and transport threads: the first reading (batch C)

What I read: all 425 entries of `notes/threads/new/ind-c-ids.tsv`, each line and each note, in date order from Sept. 30, 1960 to March 1961, with the thread and `also:` each now has, and `lists/cal/th.yaml` for the thread statements, parents and slugs. All 425 ids were found; none was combined away. The decisions are in `notes/threads/new/ind-c.tsv` (425 rows). Nothing in `lists/`, `th.yaml` or `sources/` was changed.

How I decided: an entry goes in where the line or note says what the industry, mine, plant, ministry, railway or port did or was told to do. A leader's visit counts where the entry names the kind of plant (steel, chemical, machine tool, power station). A place that is only the scene (a station where grain was stolen, a canteen, an exhibition shown to a guest) does not. A thread is added to `also:` only where the entry's own business reaches it; an old `china-economy` is dropped from `also:` wherever a sector, Industry or Railways and transport goes in, since they are its children. Where a sector is added, Industry is not.

Counts, entries with the thread as primary: Industry 30; Railways and transport 28; Light industry and textiles 21; Defense industry 19; Coal 19; Machine building 12; Iron and steel 11; Chemicals 9; Electric power 3; Oil 2. Total 154.

Counts, entries with the thread as secondary (in `also:`): Coal 18; Machine building 16; Iron and steel 14; Railways and transport 13; Industry 12; Chemicals 4; Light industry and textiles 3; Electric power 3; Defense industry 3; Oil 2. Total 88.

Counts, in all: 210 entries are in one or more of the new threads (154 as primary, 56 only as secondary). 215 entries are out, and keep the thread they have, with only `china-economy` taken out of `also:` where a new thread went in beside it.

Primary changes: every entry whose present thread was `china-economy` and which is in a new thread takes the new thread as primary, except the secondary ones that were already filed under a thread that fits (Zhou Enlai, Mao, famine, agriculture, and the like). Entries filed under `china-leadership`, `china-army` and `china-foreign` for want of a better place (Zhu De's and Chen Yun's plant visits, the military-factory quality reports of Nov. 9, 1960) also move to the sector. Two defaults I took: a plant visit that names the kind of plant is in; a report on shipping coal and pig iron is primarily Railways and transport, with Coal and Iron and steel secondary.

Kinds of entry the words found that are not the threads' business (counts are approximate, since I grouped the basis lines by hand):
- 51: grain, rations, edema, relief, theft and cruelty of the famine years, where a plant, mine or station is only where it happened.
- 37: plenums, conferences and speeches on the whole economy, the market, prices, revenue, foreign trade plans and the workers' bonus.
- 34: guests and foreign dealings (a delegation received, an exhibition shown to a guest, the Albania and Vietnam aid agreements, the Moscow meeting).
- 31: theory, writing, sightseeing and tours (articles, poems, a garden visit, a rally speech, a newspaper column).
- 30: farm work, communes and rural policy (winter wheat, irrigation, tractor repair, farm tools made by communes, labor sent to farming).
- 17: land taken for building and reservoirs (the Construction Commission's report of Nov. 15, 1960 lists plants and reservoirs only as places where land was wasted), and the Sanmenxia resettlement level.
- 15: other single cases (the posts and telecommunications corruption report, Party appointments, the NPC Standing Committee's many acts, the Gansu levelling cases, police on train robbers).

Entries I could not settle, with the way I took them:
- `cal.1960-10-04.china-economy`: the blue-asbestos group of the Geology Ministry, a mineral raw material for defense and atomic goods. Put in Industry; Defense industry and Iron and steel are the other readings.
- `cal.1961-02-22.china-economy` and `cal.1961-02-22.china-economy-2`: the Sanmenxia resettlement water level, reported by the Water Conservancy and Electric Power Ministry. Left out, as resettlement and flood control; Electric power is the other reading. `cal.1960-10-24.china-leadership-9` (Chen Yun inspects the Sanmenxia dam works, no power named) is left out on the same ground.
- `cal.1960-12-27.china-economy-2`: construction in the Hexi Corridor suspended for want of transport and grain. Left out; Industry (capital construction of plants) or Railways and transport are the other readings.
- `cal.1961-01-24.china-famine-4` and `cal.1961-01-30.china-leadership`: grain shipping notices that name the Railways and Communications ministries, and the ports for imported grain. Put in Railways and transport as secondary; the grain shipping notices of Nov. 17, 1960 and Dec. 13, 1960 (`cal.1960-11-17.china-leadership-9`, `cal.1960-12-13.china-economy`, `cal.1960-12-13.china-economy-2`) name no carrier and are left out, so the same business is treated differently by what the line says.
- `cal.1960-10.china-leadership-20`: Chen Yun hearing the Anhui committee on farming, with the Chemical Ministry on an ammonia works. Kept in famine, Chemicals added, `china-economy` dropped as Chemicals' parent.
- `cal.1961-01-27.china-leadership-2`, `cal.1961-01-25.china-leadership-5` and `cal.1961-02-19.china-leadership-5`: the Secretariat or Peng Zhen on coal and timber (or steel and coal) together. Put in Industry, since a sector cannot sit beside its parent; Coal alone would be the other reading.
- The 1961-01 to 1961-02 entries on Zhu De's visits to a single plant without a stated product (for example `cal.1961-02-07.china-leadership-8`, `cal.1961-02-21.china-leadership-6`) are left out.
- Industry as primary for the Center's industrial notices, and Machine building for the "farm tools" and "tractor output" entries as secondary only, are judgments on whether farm machines are industry or farming; the ruling-61 default (agriculture thread primary) is kept.

Disregarded under R0: nothing in the brief or the ids file limited what I read; I treated the word list in `ind-c-ids.tsv` as a finder only and read every line and note.
