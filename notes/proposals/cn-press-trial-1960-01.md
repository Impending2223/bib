# The Chinese press, Jan. 6–12, 1960: the trial run

Nov. 29, 2026. *Renmin ribao* and *Cankao xiaoxi*, read from the full Chinese text on cn.govopendata.com, for the calendar's first week.

## What was read

- *Renmin ribao*: all 8 pages of each of the seven days, 56 pages.
- *Cankao xiaoxi*: all 4 pages of six days, 24 pages. The site has no issue for Jan. 11. Every page of that day returned "not found", on two tries.
- Each day had a Sonnet reader, then an Opus audit, then the merge. The audits read every page again themselves.

## What the calendar gained

- 971 calendar entries now cite one of the two papers. Nearly all are new; the rest are entries the calendar already held, now with the paper cited.
- 287 of them are dated Jan. 1–5, under your ruling for this batch. The January section now opens on Jan. 1.
- Planned events are entered on their own later day or month, each with "Check: that it took place as announced".
- The largest threads: China's economy (125), agriculture (108), foreign relations (70), South Asia (65), propaganda and culture (60), Indonesia (44), the Soviet Union (40), the anti-Jewish incidents (40).
- New threads, on your word: Thailand, Malaya, Burma, the Philippines. North Korea goes under Korea, whose statement now reads "Korea: the South's governments, the alliance; the North."
- A new card: `w.cankao-xiaoxi`.
- `./bib check`: 0 errors, 1,987 warnings (1,952 before the batch). Not yet built or published: the branch is `ccr-eb159063-f0l6pt`, not `main`.

## What the audits caught

- Readers passed over items as "no day", "1959 results", "analysis", "a feature" or "a plan". The audits entered them. A report dates what it reports (R15a), and a month is a date (R15).
- Readers kept planned acts inside their announcement's entry. The audits split them out, as the brief requires.
- Readers cited the paper under entries it did not bear out. The audits struck those cites.
- The papers' names: readers wrote *Renmin Ribao*. The tree writes *Renmin ribao*, and the audits made it so throughout.
- Duplicates between days: the same event reported on several days, entered by several readers. The audits folded most of them. Two were combined at the end: the State Department's comment on the Soviet rocket, and Russell on the Atlas.
- Hours: the Hanoi rally had been put on Saigon's clock. It is now on Hanoi's.

## Points for you to rule on

- **Poems and films.** The Jan. 10 audit entered a poem ("Homeward Dream") and a film synopsis (*Five Red Clouds*) as the paper's acts of the day. Another audit passed over a poem on a play as art (R18). They do not agree. The default taken: both stand as the audits left them.
- **News photographs.** Two audits entered captions that report an act or a present condition. Photographs of art or recreation were passed over.
- **Production reports.** Plant, farm and city reports are entered, dated "By" the report's day. They are many: they make up most of the China economy and agriculture threads.
- **Audits adding entries.** Your Nov. 28 rule says an audit never makes the first reading. The audits here entered items the readers had read and ruled out. I took that as correcting a ruling, not a first reading. If you read the rule more strictly, those entries go back to a Sonnet reader.
- **County names.** 屯长县 and 西礼县, as the page prints them: likely merged counties of 1958–61, Tunliu with Zhangzi, and Xihe with Li. Each carries a Check.

## For the next batch

- The site's address pattern is `/renminribao/YYYY/MM/DD/<page>/` and `/cankaoxiaoxi/YYYY/MM/DD/<page>/`. A plain fetch works.
- One reader a day is about right. A day took a Sonnet reader 15 to 45 minutes, and an audit 15 to 30.
- Readers should be told the tree's form of the papers' names, and that a newspaper goes under an existing entry by `primary`.
- Merging day by day leaves many "possible duplicate" flags, 30 to 150 a day. The audits read every pair. All but a few were distinct.
