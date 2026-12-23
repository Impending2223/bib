# Cankao xiaoxi 参考消息, Jan. 22-24, 1960 (reader, Claude, Dec. 22, 2026)

Patch: `inbox/2026-12-22-ckxx-1960-01-22-haiku.yaml` (126 new entries, 9 ops on existing entries: 8 add-words, 1 cite). Witnesses: `inbox/witnesses/2026-12-22-ckxx-1960-01-22-haiku.yaml` (18 rows, none read). People rows added to `sources/people.yaml`: `zaki-khairi`, `mohammad-hadid`. The Iraqi general's key is the existing `qassim-abdul-karim`, which the calendar already tags; no row for him was added.

## The copy

cn.govopendata.com, `/cankaoxiaoxi/1960/01/DD/P/`, full text of each page, fetched with curl. No page image on the site and no printed page numbers: the paper is cited by date and page (1 to 4). The copies were kept in a scratch directory, read there, and deleted after reading. Nothing was run from them.

## Pages read

Every item on each page, read against the page's own table of contents.

- Jan. 22, 1960: pages 2 (9 items), 3 (11), 4 (9). Page 1 is outside the brief.
- Jan. 23, 1960: pages 1 (8 items), 2 (10), 3 (12), 4 (18).
- Jan. 24, 1960: pages 1 (9 items), 2 (10), 3 (14), 4 (12).

122 items in all. Nothing was left unread on these pages. Jan. 25 was downloaded by mistake and not read.

## Cites held up (C29)

No cite to a page of Jan. 22 to 24 existed before this run. The cites this patch makes to entries already in the tree:

| entry | page | outcome |
|---|---|---|
| cal.1960-01-19.defense | Jan. 22, 3 | supports; words added (the Gates and defense items) |
| cal.1960-01-18.south-asia-3 | Jan. 23, 2 | supports; words added (Xinhua, New Delhi) |
| cal.1960-01-20.japan-and-korea-treaty | Jan. 23, 2 | supports; words added (UPI, Washington; the June visit) |
| cal.1960-01-21.congress | Jan. 24, 3 | supports; words added (Herter's remarks, USIS dateline) |
| cal.1960-01-21.china | Jan. 23, 1 | supports; words added (AP, Tokyo: Chen Yi's speech, the 83rd warning) |
| cal.1960-01-21.china-leadership-5 | Jan. 23, 1 | supports; words added (the People's Daily editorial on the State of the Union, UPI, Tokyo) |
| cal.1960-01-19.africa-algeria-morocco-2 | Jan. 23, 3 | supports; two add-words (Reuters, Tunis, Jan. 19: the factions; AP, Algiers, Jan. 20: Bousouf, Abbas, the army's expectations) |
| cal.1960-01-22.africa-algeria-morocco | Jan. 24, 3 | supports; words added (AFP, Paris, Jan. 22: the Élysée communiqué) |
| cal.1960-01-20.soviet-union | Jan. 23, 1 | supports; cite added on "The first such test." (AFP, Moscow, Jan. 21) |

The Deng chronicle cite on cal.1960-01-21.china-leadership-5 stands; the Cankao item adds the editorial's content.

## Passed over (C31): the rows below are outside the span

How the list was made: each item of the pages read was set against C9 and C10. Items below are outside the span (dated before Jan. 1, 1960) and so not entered; each row gives the date as the page gives it.

| page | date | event | ground |
|---|---|---|---|
| Jan. 22, 4 | Aug. 1, 1959 | a folding bicycle (Taiwan paper) | outside the span |
| Jan. 23, 4 | Dec. 18, 1959 | the Wankel engine (Die Zeit) | outside the span |
| Jan. 22, 4 | Dec. 26, 1959 | Balafrej's interview | outside the span |
| Jan. 22, 4 | Nov. 29, 1959 | the Taipei American School | outside the span |
| Jan. 22, 4 | Dec. 29, 1959 | six U.S. firms in Taiwan | outside the span |
| Jan. 22, 4 | Dec. 10, 1959 | a Taiwan councillor's interpellation | outside the span |
| Jan. 24, 2 | Nov. 1959 | New Democracy | outside the span |
| Jan. 24, 1 | Oct. 26, 1959 | a Venezuelan Communist's article (Faria) | outside the span |

## Leads (C32)

- Jan. 24, 3: a correction (更正) to the Jan. 21, 3 report on Tripoli: "United Nations" should read "NATO". Check the Tripoli entry before it is edited.
- The GE oil rig (Jan. 23, 4): the copy leaves the day open; entered as "By Jan. 23". The New York Times date is to be found.
- Rayburn's broadcast on the Soviet rocket (Jan. 22): the copy leaves the day open; entered as "By Jan. 22".
- Iran dispatch (Jan. 19): the dateline is broken after "19"; the entry is dated Jan. 19 with a Check.
- Time magazine cover (cited on the Jan. 19 entry): the issue date is not in the copy.
- Taipei meat ban (Jan. 22): the copy leaves the day open; entered as "By Jan. 22".
- Bandung conference: dated Jan. 25 in the copy; check that it was held as announced.
- Names given only in Chinese in the copy, to be checked against Latin spellings: Palmer, Hao Keng-sheng, Chang or Zhang Qianyu, Gaoshi, Huang Mingde, the Japanese scientists, the Burmese party leaders, Mahda, Marroquín Rojas, Rojo del Río, Dhebar and Deshmukh.

## Method

The copy's text was read page by page. Each item was set against the rules (C1, C10, C15, C25, C29, C31, C32). Items were entered as units; where an item repeated a unit already in the tree, it was folded into that entry as add-words. Claims were made in the ledger first (126 ids, no renames), then `./bib dupes ID` was run for each claimed id alone; each result was reviewed against its top candidates. Folded in on review: the Algeria reshuffle (into `cal.1960-01-19.africa-algeria-morocco-2`), the Renmin editorial (into `cal.1960-01-21.china-leadership-5`), the de Gaulle communiqué (into `cal.1960-01-22.africa-algeria-morocco`), and the two Reuters and AP reports of the China 1959 bulletin (one entry, `cal.1960-01-22.china-economy-1959-bulletin`).

`./bib patch-check` gives 0 errors and 182 warnings. The warnings are for the owner's or merger's decision:

- 54 "a duplicate of ...?" (the merge-time heuristic lists same-day entries). Each was reviewed on the dupes output and judged distinct, not merged.
- 33 `[cankao-source]`: a cite whose parenthetical is not an agency the checker knows (the USIS dateline, which the checker does not name, is one) or a dateline the checker cannot read.
- 19 untagged names (a surname alone or a title with no `name:` tag).
- 76 same-thread-day notes (the "also holds" lines).

## Disregarded under C1

None. Items of science, technology and features were kept as units. Crimes (Chicago police, the air-crash bomb, the Yale students) were kept as units under C10.
