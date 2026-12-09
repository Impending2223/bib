# Zhonggong Zhongyang wenjian xuanji, vol. 36, February 1961: audit note

The audit of the Sonnet reader's patch `inbox/2026-12-03-cc-wenjian-1961-02.yaml` (Opus, Dec. 3, 2026). I read every page of the month's thirty-two documents (printed pp. 192–314) as images at 105 dpi, and doubtful figures again at 200 dpi. The reader's page landmarks match the file (file page = printed page + 24).

## Counts

- The reader's patch: 194 ops: 153 adds, 16 cites, 11 add-words, 3 checks, 11 place-keys, no edits; 36 `follows` links.
- The patch now: 198 ops: 163 adds, 11 cites, 10 add-words, 1 check, 11 place-keys, 2 edits; 54 `follows` links.
- Adds: 151 kept, 88 of them changed (71 lines rewritten or trimmed, the rest in date, place, note or tags); 2 struck; 12 new. One add moved to a new id under its right date (`cal.1961-02-17.china-famine` is now `cal.1961-02-01.china-famine-2`), claimed and released in the ledger.
- Other ops: 5 cites struck and 1 folded into an edit; 7 add-words rewritten, 1 struck (it repeated the tree's line) and 1 folded into the same edit; 3 checks settled and struck; 1 place-key changed. New: 1 cite, 1 add-words, 1 check, 2 edits.
- `./bib patch-check`: 0 errors. `./bib fields --patch`: 0 findings. `leaveouts.py`: 0 lines on the reader's note and on this one.

## What the audit corrected, by kind

- Figures misread. Silver sold: 60 million taels decided at Beidaihe, not 50 (doc. 12). Hunan's refund cash: 160 million *yuan* with the prefectures' and counties' money, not 150 (doc. 16). Tractors counted in mixed units, not standard units (doc. 6). Shaanxi's field work: "68 percent less than last year", not "68 points behind" (doc. 19). High-priced cakes for 130 million townspeople, not 1.3 billion; and the sugar sums, which the added words had wrong (doc. 32). Shanxi's grain fires: the first twenty days of November, not the first ten (doc. 25). Payment of the time notes: after the Spring Festival, not "after the end of spring" (doc. 18).
- Names and readings. The Nanjing flour mill is the Youheng mill 有恒面粉厂, not "Hengmian" (doc. 25). The militia's crimes are raiding homes, seizing grain, rape and robbery on the roads, not "beating on the roads" (doc. 1). The railways' Party secretary is "as a rule" the political commissar, not the "first secretary" (doc. 5).
- Who did what. Shaanxi reported to the Northwest Bureau, copied to its own prefectures and counties, not to the Center (doc. 19). The Liaoning and Fushun committees each commented on the Shengli report: two acts, now two entries (doc. 30). The Commerce Ministry, the Rural Work Department, the Finance Ministry, the State Economic Commission and the Planning Commission each did an act the reader had folded into another body's line; each is now its own entry.
- "Made public". The reader gave 2013 for every document. Wenxian XIV (1997) prints docs. 2, 5, 11 and 12 first, so those entries now say 1997 with the pages. The other documents are not in Wenxian XIV, and 2013 stands for them.
- Place fields. The Center's lines that name provinces only as addressees or subjects lost their `place` and took `ok:fields-place`. Ministry reports with no place given take Peking with "Check: the place" (ruling 126).
- One statement for several places. The high-priced sweets in the villages of Peking, Tianjin, Shanghai, Fuyang and Lu'an stay one entry, as the record gives them in one sentence (the January precedent).
- Name tags. Every person named is tagged. The reader's register rows (Li Yongchuan, Fu Qiutao, Mao Shuying, Li Li) are at the end of `sources/people.yaml`; I added none. The Central-South Bureau's instruction was addressed to "the Chairman", so that entry now tags Mao Zedong (ruling 130).

## Duplicates

- The Center's decision on the refund money (doc. 18) is the Central Work Conference's minutes, issued Jan. 20 (`cal.1961-01-20.china-leadership-13`), which give the same 1.5 billion in cash and 1 billion in notes. The add is struck and is now a cite on that entry.
- The Center's notice of Feb. 20 on grain losses (doc. 25) is already `cal.1961-02-20.china-leadership-6`, a line from Dikötter that began with the document's number. An edit (`kind: correct`) now gives the notice's substance, moves the number to the note, and cites vol. 36. The reader's cite and added words are folded into it.
- The 60 million taels of silver decided at Beidaihe join the conference's decisions (`cal.1960-07-05.china-leadership-6`) as added words, not as a new entry.
- Cites struck because the pages do not bear out the line: on Liu Shaoqi's draft of the Panyu comment (`cal.1961-02-10.china-leadership-2`) and Zhou Enlai's revision of the construction notice (`cal.1961-02-22.china-leadership-2`). Vol. 36 prints the notices as issued, not the drafts (R17; the January precedent). Also struck: the cites on the Secretariat's meetings of Feb. 14 (coal) and Feb. 21 (the Shengli mine). The documents are later and do not record those meetings.
- No other add has a twin in the tree, the ledger, the January patch or the open FRUS patches.
- The merge: every "a duplicate of ...?" flag patch-check prints (126) and every "one event?" warning (142) is a distinct entry: settle all with `--take keep`. They share a day and thread only. None is a true duplicate.

## The reader's three checks

- `cal.1961-02-02.china-leadership-9`: the line said the Center issued the colleges notice in June. Vol. 36, p. 226 prints it dated Feb. 6. An edit (`kind: correct`) strikes "the Center issues it in June", points to the Feb. 6 entry, and adds a Check on what Peng's chronology gives.
- `cal.1961-02-26.china-leadership-6`: Peng's draft of Feb. 26 has another title (on balancing grain) and words the Feb. 13 notice lacks. It is a later notice. The line stands. The check is struck, and so is the forward link from the Feb. 13 entry.
- `cal.1961-02-22.china-leadership-2`: Zhou revised the draft on Feb. 22, and the Center issued the notice on Feb. 23. The two acts are two entries (R17). The line stands, and the check is struck.

## Entries added

- Li Li's report on Panyu, by Feb. 7 (ruling 126 as amended); the Panyu work stays its own entry.
- The Rural Work Department's allotment, and the Finance Ministry's sending down, of the refund cash and notes, by Feb. 4.
- The State Economic Commission's list of plants assured coal, by Feb. 19.
- The Center's planned directive on closing plants, after Feb. 19, with "Check: whether sent".
- The work groups sent to the defense plants after the defense industry's conference, by Feb. 9.
- The Center's charge to the Planning Commission for the year's construction plan, by Feb. 23.
- The Liaoning committee's comment on the Shengli mine, by Feb. 25.
- The Education Ministry's report to the State Council, by Aug. 30, 1960.
- The Commerce Ministry's planned notice on the cloth-coupon figures, after Feb. 6.
- The Hebei, Shandong and Henan spring irrigation conference, by Feb. 7.
- The Qingxi brigade's manure methods at Shaoshan, by Jan. 31.

## Lines and their length

Readers had let lines run to 150 words, and 22 of the reader's ran past 125. Every line is now at or under about 110 English words, glosses aside. The longest (about 105–112) carry figure-heavy records: the trade plan, the Culture and Education Group's plan, the coal and construction notices, the time notes and the college students. "Some" or "most" acts with no place, and figures for the whole country, went into the report's own line. One example: the defense industry's idle plants are now in the Commission's line, and that separate add is struck.

## The day's order

`follows` now runs each day's chain as the records show it. The act comes first, then the report that tells it, then the forwarding body's comment, then the Center's issue. This covers Panyu, the time notes, Shaanxi, the currency notice, the army's land, coal, the miners' rations, the defense plants, construction, Peking's rations and the Shengli mine. A month-dated entry has no link to a dated day (`day-order`).

## Texts the volume does not print

The volume prints none of the texts the reader put behind "To check:". It gives only what the Center's or the forwarding body's own text says of each, on the pages cited:

- the Health Ministry's separate drug report;
- the Shandong report on migrants;
- the three Henan papers on Dawang and Luoyang (only the Center's comment, p. 225);
- the Water and Power Ministry's reports on the irrigation conference and on Sanmenxia;
- Li Li's report (only the Bureau's account of it, p. 261);
- the adjusted coal plan and the Commission's list;
- the Center's decision on miners' rations;
- the defense conference's papers;
- the Construction Commission's plan of Dec. 20 and the Planning Commission's notice of Jan. 23;
- Peking's opinion on heavy laborers' rations;
- the Fushun work group's report and the two committees' comments;
- the Education Ministry's report of 1960.

## Place keys

The reader's keys for Basuo, Changyi, Gaoyou, Suihua, Zhongshan, Shunde, Suichang, Changde, Pengze and Lu'an are new and stand. The Huangpu key is now `huangpu-guangdong`, to keep it apart from Shanghai's Huangpu. Fenxi has no key; its entry takes Shanxi, with a Check. 长屯县 is entered as printed, with a Check naming Tunliu 屯留 and Changzhi 长治 as possible readings.

## What waits

- The Checks now in the patch on days, places and the planned acts.
- Peng's chronology, IV, 99, for the day of the colleges notice.
- Whether Zhongfa [61] 145 is the Feb. 20 notice.
- The 1983 education chronicle, for whether it printed doc. 11 before 1997.
- Whether the Fu Qiutao inspection is MacFarquhar's work team in Henan (`cal.1960-12.china-leadership-8`).

## Time and R0

The month took from about 12:36 to 13:20 UTC on Dec. 3, 2026, by my log, across one break in context. I cannot tell the tokens. Under R0 nothing was disregarded: the brief limits nothing, and nothing was left out on any ground but R1 (the 1957 abolition of the railways' political departments, as the reader found).
