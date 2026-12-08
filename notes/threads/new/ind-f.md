# China's industry threads: the entries the words found (ind-f)

## What I read

I read all 425 entries of `ind-f-ids.tsv`, the whole line of each and the note of each. The notes were cut to their first 380 characters in my reading, since they are mostly citations; the lines were read whole. No id was missing: every entry was found, and none had been combined away. I changed nothing in `lists/`, `th.yaml` or `sources/`. The result is in `notes/threads/new/ind-f.tsv`, one row per entry.

## How I decided

- An entry is in where its business is a sector's or industry as a whole: a ministry's report, a works' output, the trusts, the Seventy Articles, the conferences on industry and transport, the design revolution, the Panzhihua mine, the railways of the Southwest, the Peking subway.
- A leader's inspection of a named plant counts where the entry says what the plant made (steel tube, tractors, a refinery). The present thread was "Finance and economy" for most of these, and that thread's own statement lists "the inspections of plants", so I let the sector replace it as primary.
- A person's thread (Mao, Zhou, Liu) or an episode (Third Front, Models) is not a holding place. There the new thread went into `also:` and the primary stayed.
- Where "Industry" or a sector went in beside "Finance and economy" in `also:`, I took "Finance and economy" out of `also:`, since the two are parent and child.
- Where the primary moved off a thread that is not "Finance and economy", the old primary went into `also:`, except for four entries whose old primary did not fit (a bomb thread on an exhibition of defense products, an opera thread on Daqing, two general threads on the Peking subway and a shipping agreement).

## Counts

In: 143 entries. Out: 282 entries.

| Thread | As primary | As secondary |
| --- | --- | --- |
| Industry | 21 | 28 |
| Chemicals | 6 | 6 |
| Coal | 2 | 0 |
| Defense industry | 5 | 8 |
| Electric power | 4 | 1 |
| Iron and steel | 10 | 13 |
| Light industry and textiles | 4 | 3 |
| Machine building | 7 | 5 |
| Oil | 3 | 10 |
| Railways and transport | 9 | 5 |
| Total | 71 | 79 |

The primary thread changed on 71 rows. The 79 secondary placements fall on 72 entries; some entries take two new threads.

## The kinds of entry the words found that are not the threads' business

- Foreign visits and foreign business, 90: a guest shown round a works or an exhibition, talks with a foreign leader that mention industry, aid abroad, trade deals, a foreign delegation.
- Other matters that name a plant, a ministry or a word of industry in passing, 142: Cultural Revolution politics, the four cleanups, leaders' trips and poems, forestry, water conservancy at Sanmenxia, labor and education systems, a trade union's meetings.
- The whole economy or general planning with no sector, 37: the year's results for grain and steel together, the Third Plan, the budget, a tour report of a leader, the devolution of power.
- Receptions and photographs of members of several conferences, 6: the industry and transport conference is one of five or six.
- Bombs, missiles and the Joint Institute for Nuclear Research, which stay under Nuclear weapons, 7.

## What I could not decide

Each of these has a row; the choice is the one in the row.

- `cal.1964.china-leadership-34` (the second devolution of power over investment and the "five small" industries): out, as general economic administration.
- `cal.1965-02-09.china-leadership-5` (Liu on forest industry and resources in the long-term plan): out, as forestry.
- `cal.1965-06-03.china-leadership-6` (Yang Shangkun with a Gansu official on Gansu's industry) and `cal.1965-07-24.china-leadership-6` (Yang told of the meeting of the industrial departments): in as "Industry", but the lines say very little.
- `cal.1965-08-11.china-leadership-3` (Zhou on the farm-machinery company, allocation of goods and capital construction): out, as mixed.
- `cal.1965-02-25.china-leadership` (Zhou's speech on the world situation to the industry and transport conference): out, since its subject is the world situation.
- `cal.1964-07-03.china-leadership-6` (Deng at Anshan, the Seventy Articles and the Anshan Constitution): "Industry" rather than "Iron and steel".
- `cal.1965-04-13.china-leadership-15` (Zhu De at the third research institute of the Fifth Ministry of Machine Building): "Defense industry", on the ministry's number alone; the line does not say what it made.
- `cal.1964-03-06.china-leadership-2` (Zhou and Chen Yi at the light and chemical industry exhibition hall): both Light industry and Chemicals, as secondary.
- `cal.1964-10-23.china-leadership-3` (Mao on Chen Boda's talk at a forum on the electronics industry): "Industry"; electronics could instead go to Defense industry.
- `cal.1964-01-08.china-leadership-7` and the other receptions of conference members (six in all): out. If the owner wants the national industry and transport conference's reception kept, they would go to "Industry".
- `cal.1965-03-11.china-leadership-2` (long-term planning for twelve ministries): "Industry"; it also holds geology, posts and railways.
- Air transport and the shipping agreement of `cal.1965-07-24.china`: I put them in "Railways and transport", though its statement names railways, roads, rivers, ports and shipping and not air lines (`cal.1964-11-06.china`, `cal.1965-07-24.china`).
- Entries whose business is the Daqing campaign as a model (about ten) went to Oil as secondary. If the owner wants those under Models only, drop the Oil placements on the rows whose basis says "Daqing".

## What I disregarded under R0

The word "scope" in the id list's description, and the list's own words as a limit: I read each entry on its own and did not hold any entry out because it was only found by a word.
