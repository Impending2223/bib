# Zhonggong Zhongyang wenjian xuanji, vol. 36, April 1961: audit note

The audit of the Sonnet reader's patch `inbox/2026-12-03-cc-wenjian-1961-04.yaml` (Opus, Dec. 8–9, 2026). The patch has been corrected in place. I read every page of the month's documents (printed pp. 388–524) as images at 105 dpi, the figures again where they were in doubt, and the names Jiao Guonai and Chi Biqing at 200 dpi. The reader's page landmarks match the file (file page = printed page + 24).

## Time

Begun 01:09 UTC Dec. 8. The usage limit stopped the work during the rewrite of the patch; it was taken up again on Dec. 9 and finished about 01:30 UTC. About six hours of working time in all. I cannot tell the tokens.

## What was read

- The contents and all of pp. 388–524: 23 documents dated in April, as the reader counted. None missed.
- The calendar's China entries for every day the patch touches, and for the earlier events the documents name (the Ninth Plenum, the national planning conference of November 1960, Deng Xiaoping's railway meetings of January and March, the Shanghai field conference of March 1960, Jiangyou, the Culture and Education conference of November 1960, Gu Mu's inspection); the ledger; the open patches in `inbox/`, which do not overlap this one.

## Counts

- The reader's patch: 101 ops: 79 adds, 12 cites (its report says 11), 9 add-words, 1 edit.
- The patch now: 117 ops: 90 adds, 12 cites, 11 add-words, 2 edits, 1 check, 1 `names` op. 38 `follows` links.
- Adds: 14 of the reader's struck (below), 2 re-claimed under ids that match their dates, the rest kept, most of them changed; 25 new, each claimed in the ledger (27 claims with the 2 re-claimed).
- Cites: 11 of the 12 kept, 1 struck (Deng's drafting of Apr. 19); 1 new (Gu Mu's inspection, on the tree's entry). Add-words: 9 kept, 4 of them rewritten; 2 new. Edits: the reader's Apr. 9 edit rewritten; 1 new (Gu Mu's inspection).
- `./bib patch-check`: 0 errors, 145 warnings (same-day "one event?" notices, which are all distinct events; polity tags). `./bib fields --patch`: 90 entries, 0 findings. `leaveouts.py`: 0 lines on the reader's note and on this one.

## Struck, and the ledger claims dropped

- `cal.1961-04-02.china-economy-2` to `-9`: the parts of the Planning Commission's report of Apr. 2, one document. Its substance and figures are now in the added words on `cal.1961-04-02.china-leadership-8` (ruling 114).
- `cal.1961-04-04.china-economy` to `-4`: the parts of the five-man group's report of Apr. 4. Folded into the added words on `cal.1961-04-04.china-leadership-12`. The Shanxi and Heilongjiang finding (`-5`) stays, placed at both provinces.
- `cal.1961-03-25.china-agriculture-6`: the Huohua rules, part of the Nanchong report of Mar. 25 (`-4`), folded into it.
- `cal.1961-04-25.china-famine`: Gu Mu's inspection, a duplicate of the tree's `cal.1961-04.china-leadership-15`. Now a cite and an edit on that entry.
- `cal.1961-04-20.china-famine` and `cal.1961-04-10.china-famine-2`: kept as entries but re-claimed as `cal.1961-04-25.china-famine-3` (Pangjiabao) and `-4` (Shijingshan), since both are dated Apr. 25.
- The cite on `cal.1961-04-19.china-leadership-12` (Deng drafts the comment): the volume prints the comment as issued, which is the reader's `cal.1961-04-19.china-agriculture`, as the February audit settled for such cases.

All 16 claims were dropped with `./bib ledger drop`.

## What the audit corrected

- Heavy equipment last year: 850,000 tons, not 800,000 (p. 405). Coal mines handed over: 37.65 million tons, not 37.75 (p. 409). New materials: 350 million, not 360 million (p. 412). These figures now stand only in the report's added words, or were cut there for length.
- Paid staff sent down: 1.606 million, not 1.506 (p. 423). Communes: 7,869, not 7,879 (p. 429). Both were in struck lines; the figures kept in the added words are checked.
- The Center's line of Apr. 9 on small projects: "over 2.35 billion", as the comment has it (p. 401); the report itself gives 2.36 (p. 414). The report's figures (21.6 billion less than 1960, 1,096 projects, 739 fewer) moved from the Center's line to the report's.
- The key schools: the three excepted are those first under the Military Commission, not the Defense Science Commission (pp. 502, 506).
- Jilin's railway trees include locusts (p. 390). Yingxi's economic crops: "up 3.6 times on 1957" (p. 456).
- The grain reward: 1.715 billion *jin*, a provisional figure; sales over the quota earn more grain, sales short of it less (p. 394). The coal-saving comment went to the province and army level (p. 396). The graduating class: 100,000-odd (p. 398).
- Pangjiabao: the three young workers who went to Hailar were of the 3rd pit, not the 1st (p. 510). The liquor and the technical-school apprentices are general to the three plants, not Pangjiabao's; the Jingxi miners' two *jin* of spirits a month is Jingxi's (p. 511). The words on most leavers being underground hands and going home are general and now stand in Gu Mu's report.
- Shijingshan: the tree's `cal.1961-04.china-leadership-15` (from Yang Jisheng) named the Shijiazhuang steelworks. Gu Mu's text has 石钢, the Shijingshan works. An edit (`kind: correct`) fixes it, cuts the line to the inspection, and the plants' figures stand in their own entries, Yang cited on Longyan's and Shijingshan's.
- The Economic Commission (Apr. 10): "not low" is the Center's judgment, now in the Center's line only.
- The Jia–Liu letter: split into the letter (Apr. 17), the Center's telephone conference (Apr. 16, afternoon), the Shanxi committee's discussion the same day, Chi Biqing at Xishan, and Taiyuan Steel. "Small and medium pits" now reads "small and medium modern pits" (中小洋群).
- The railway directive: An Ziwen's speech is its own entry; Deng's instruction is named in the directive's line, with a check on the tree's Jan. 24 entry; the directive line trimmed. The Hebei directive's "model" is the Center's word, now only in the Center's line. The Huohua report's vote and the 76 percent are their own entries.
- Places: the Center's own acts carry no place, as in the earlier audits (the reader had put Peking on five). Hebei's committee is placed at Tianjin, then its seat. The railway losses at Zhoucun, Changsha and Peking and in Jilin are placed. The vice-ministers' work groups are placed at Harbin, Hohhot and Lanzhou.
- Name tags: Mao on the three entries on his sayings; An Ziwen and Deng on the directive; Liu Mingyi added to `cal.1961-04-30.china-leadership-6`, which names him; Zhang Aiping taken off the Center's defense line, which does not name him. Register rows for Jiao Guonai 焦国鼐, Chi Biqing 池必卿 and Du Xiyun 杜锡云 were added at the end of `sources/people.yaml`. The Zihe salesman surnamed Wang has no tag (ruling 131).
- Lines: every line was brought toward 100 words. A few run to 105–116 words counted with their Chinese, nearly all figures or lists of measures (the railway directive, the Yingxi state, the equipment and foreign-trade lines).

## Entries added

- November 1960: the national planning conference classes projects by scale and plans 5.02 million staff cut (pp. 404, 423), with a Check on whether it is the Ninth National Planning Conference.
- By Apr. 4: Heilongjiang and six other provinces find 551,000 staff unreported (p. 424).
- By Apr. 11: the Shanghai No. 5 Steel Plant's breach of discipline (p. 437).
- Sichuan: the Huohua work group of February (pp. 460–461); the members' vote, with Du Xiyun's words, by Mar. 17 (p. 462); Nanchong's 76 percent, by Mar. 17 (p. 459); the Yingxi work group's month of work, by Mar. 25 (p. 445); the Yingxi brigades' congresses and oath rallies, by Mar. 25 (p. 458); the two reports printed in the press, by Apr. 5 (p. 446).
- Railways: the 1960 campaign against bureaucratism and graft (second half of 1960, p. 472); the safety and punctuality campaign from January 1961 (p. 470).
- Mao's sayings: the two magazines' no. 24 of 1960 (p. 479); other Heilongjiang papers from the summer of 1960 (p. 480).
- People's Bank: Jiangyou's and the Shanghai conference's experience spread in 1960 (p. 483); wage-fund control tried in 1960 (p. 487); the Bank and the Finance Ministry agree on quota working capital, by Apr. 8 (p. 486).
- Education: the Health Ministry's supplement to the health standards, by Mar. 17 (p. 498); the Qingdao conference of July 1960 on defense specialties (p. 504); the key schools' conference of January 1961 (p. 502).
- The plants: the Pangjiabao forum held by Gu Mu's group, by Apr. 25 (pp. 509–510); Pangjiabao's situation teaching in February (p. 509).
- Shanxi: the telephone conference, the Shanxi committee, Xishan and Taiyuan Steel (pp. 514–516), as above.
- Added words: the Planning Commission's 16.7 billion at the Ninth Plenum on `cal.1961-01-14.china-leadership` (p. 403); the Sichuan conference's called-in cadres and its turn to the Sixty Articles on `cal.1961-03-28.china-agriculture` (pp. 444, 447).

## The day's order

- The railway report follows its 13 losses; the five-man group's 551,000 sits with Shanxi and Heilongjiang's finding.
- The Finance Bureau's inspection follows the No. 5 Steel Plant's breach; the Shanghai committee's forwarding follows the inspection.
- Yingxi's report follows the work group's month of work; the brigades' rallies follow the Yingxi state; the Bank's report follows its agreement with the Finance Ministry; the enrolment report follows the health supplement.
- Gu Mu's report follows Pangjiabao's state, Shijingshan's and the forum; the Shanxi committee follows the telephone conference; the Jia–Liu letter follows Xishan and Taiyuan Steel.
- Links across days were taken out where patch-check found them (the Huohua report and the Sichuan comment no longer follow the Mar. 17 entries; the order is plain from the dates).

## Texts the reader lists as not printed

- The Ma'anshan report (p. 442), the defense-industry report and its table (p. 431), the Defense Industry Commission's report (p. 433), the Economic Commission's opinion (p. 434), the two finance-discipline reports (p. 437), Xi'an's report and Shaanxi's comment (p. 439), the Hebei directive and the Foreign Trade Ministry's figures (p. 521): the volume prints no part of any. It prints only the Center's comment, which names each and gives some of its points.
- The coal-saving report (p. 396), the grain-reward table (p. 394) and the Planning Commission's eight tables (p. 417): no part printed.
- The Planning Commission's and the five-man group's reports are printed whole, first in *Wenxian* XIV (1997).

## For the merge

- No combines. All the same-day "one event?" flags are distinct events (`--take keep`), the tree's same-day entries included (Chen Yun at the Pingtan, Zhu De at Chengdu, the Secretariat of Apr. 10, Peng Zhen on production, the Gansu report, Yang Shangkun at Anguo, the fires, Chen Yun's fertilizer forum).
- The edit on `cal.1961-04.china-leadership-15` changes a line with a claim map from Yang Jisheng; the merge should check that the map still reads right.

## What waits

- Checks on the entries, for other records to settle: the days of the reports and states entered "By" the forwarding's day, and the places of the ministries, set at Peking (ruling 126).
- Whether the national planning conference is the Ninth; whether Deng's instruction is that of Jan. 24; the subject of the telephone conference of Apr. 16.
- Under R0 nothing was disregarded but what R1 excludes: the 1955 cooperative-fund loans and the Bank's credit system of 1958 stand only as figures in the lines, before the span.
