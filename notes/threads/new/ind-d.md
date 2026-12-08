# Industry threads, list D: the placing

What I read: all 425 entries of `notes/threads/new/ind-d-ids.tsv` (calendar entries of March 1961 to March 1962), each line whole, and the notes where the line left a doubt (rows 4, 15, 35 and 170). I read the new threads' statements in `lists/cal/th.yaml` and rulings 58 to 62 and 137. No id was missing: every row of the list was found, so no row is left out of `ind-d.tsv`. I changed nothing in `lists/`, `th.yaml` or `sources/`.

Result: 206 entries are in an industry or transport thread and 219 are out. The placing is in `notes/threads/new/ind-d.tsv` (425 rows, the header `id primary also basis`).

Counts, by new thread (as primary, as secondary):

- Industry (`china-industry`): 53 primary, 42 secondary.
- Railways and transport (`china-transport`): 8 primary, 6 secondary.
- Coal: 18 primary, 7 secondary.
- Chemicals: 14 primary, 3 secondary.
- Light industry and textiles: 17 primary, 7 secondary.
- Machine building: 7 primary, 4 secondary.
- Iron and steel: 8 primary, 4 secondary.
- Oil: 4 primary, 0 secondary.
- Defense industry: 0 primary, 7 secondary.
- Electric power: 0 primary, 2 secondary.
- Out: 219. In: 206 (129 with a new primary thread, 77 with a new secondary thread only).

How I decided:

- A new thread became the primary thread only where the entry's present thread was `china-economy` or another thread that does not fit it, and the industry business was the chief one. Every entry that was under `china-economy` and is in takes a new thread as primary, since `china-economy` is the parent of every new thread. No entry is left with `china-economy` as primary and a new thread beside it. Where a new thread was added and `china-economy` was in `also`, it was dropped, and where a sector was added `china-industry` was not put beside it.
- Entries whose business is several sectors, or timber and coal together, take "Industry" alone, since it is the parent of the sectors.
- Forestry and timber entries (Liu Shaoqi's forestry tour of July to August 1961, the forestry ministry's reports, the directive on timber) go to "Industry", as ruling 137 says. Where the entry's primary thread is a person's, "Industry" is secondary.
- A leader's inspection of a named plant that makes something (Zhu De at the Luoyang tractor works, the Neijiang chemical works) is in, with the sector as primary, because the entry says what the plant made. A plant named only as a stop on a rural inquiry (Yang Shangkun at the Xushui iron works and chemical works) is out.
- Handicraft cooperatives, the Handicrafts Administration and the Thirty-five Articles on handicrafts are in Light industry and textiles, since that thread's statement names the handicrafts.
- The Secretariat's and the Central Work Conference's sittings on the industrial regulations (the Seventy and Eighty Articles), the directive on industry and the industrial plan are in "Industry". Sittings and speeches on mixed business with industry as one item among several are secondary only where the line names it as a business of the sitting.
- The National Defense Industry Office is Defense industry as secondary; the entries stay under their present threads (Army, Nuclear weapons).

Kinds of entry the words found that are not the threads' business (out, with counts):

- Other business of the Center, the communes, grain, markets, the famine, the conferences and the leaders' private days, where the industry word is only a passing mention: 158.
- Foreign business (talks, banquets, delegations received, foreign works or exhibitions shown to a guest, foreign aid, the Laos talks): 34.
- A leader's visit, outing or arrival where the place or plant is only the setting: 14.
- The plan as a whole (capital construction, the 1962 plan, the eight tasks for 1962, the central finance group's remarks), not an industry's business: 6.
- The bombs, the atomic energy industry and the high-technology defense principles, which stay under Nuclear weapons: 3.
- Trade statistics and protocols: 2.
- Cloth rationing: 1.
- A trade union delegation: 1.

Entries I could not settle (I took the placing shown; the owner or the audit may change them):

- `cal.1961-04-17.china-leadership-12`: Zhu De at the Longchang natural gas field. Placed in Oil as primary, though the Oil statement names oil fields and refineries and not gas.
- `cal.1961-07-03.china-leadership`: the Secretariat on cutting the town population and also on putting industrial enterprises in order. Placed in "Industry" as primary.
- `cal.1961-07-21.china-leadership-6`: Deng Xiaoping at Harbin on coal at 250,000 tons a day and on food. Placed in Coal as primary.
- `cal.1961-08-07.china-leadership`: the Secretariat of Aug. 7 to 11 on military industry, the plan, commerce and prices. Placed in "Industry" as primary.
- `cal.1961-03-28.china-leadership-8`: Peng Zhen with the coal and forestry ministries. Placed in "Industry" as primary, so as to hold both.
- `cal.1961-03-27.china-leadership-11`: Zhu De at the Sanmenxia reservoir, a power dam. Left out because the entry names no power.
- `cal.1962-02-18.china-leadership-2`: Zhou Enlai on chemical fibers with the textile minister. Given both Light industry and Chemicals as secondary.
- `cal.1961-06-20.china-leadership-2`: Zhou's cable to Kim Il Sung on study teams to Korean plants for vinylon and iron. Given Iron and steel and Chemicals as secondary.
- `cal.1961-04-14.china-leadership-7`: the Secretariat on Sino-Soviet economic relations and labor sent to coal, timber, transport, chemicals and nonferrous metals. Left out, the Soviet business being chief.

What I disregarded under R0: nothing in the brief or the list limited the work. The words that found the entries decide nothing; 219 entries the words found are out because the entry's own business is elsewhere.
