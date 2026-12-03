# Central Committee documents, January 1961: the audit

This is the audit of `inbox/2026-12-03-cc-wenjian-1961-01.yaml`. That patch is the reader's work on the January documents in *Zhonggong Zhongyang wenjian xuanji*, vol. 36 (card `w.zhonggong-zhongyang-wenjian-xuanji`). Claude (Opus) did the audit on Dec. 3, 2026. The patch was corrected in place, and `./bib patch-check` shows 0 errors.

## What was read

- The volume's 37 January documents are on printed pp. 1–191. The printed page is the file page less 24, as the reader said. Every page was read from its image at 105 dpi. A machine reading of each page was used to find the places to look, and every figure in a line was checked against the image. Names, and any figure in doubt, were read again at 200 dpi: pp. 157, 167, 169, 171, 173, 179, 181, 182 and 183.
- The calendar's entries were read for every day the patch touches, from June 1960 to January 1961. So were the ledger and the open patches in `inbox/`. Those patches are the FRUS readings of late 1960, and none of them touches China's internal record.

## Counts

- The reader's patch had 201 ops: 10 place-keys, 138 adds (9 of them with `follows`), 32 cites, 18 add-words, 2 `follows` ops and 1 `names` op.
- The corrected patch has 219 ops: 10 place-keys, 148 adds (14 of them with `follows`), 32 cites, 19 add-words, 5 `follows` ops, 4 edits and 1 `names` op.
- Of the reader's 138 adds, 124 are kept. The `c` line was rewritten or corrected on 57 of them, and another field was changed on 10 more.
- 14 adds were struck, and each one's ledger claim was dropped:
  - cal.1960-09.china-economy. It is the same forwarding as cal.1960-09-27.china-economy-2, which is in the tree. That entry now has an add-words op instead.
  - cal.1960-12-30.china-economy-3 (Sichuan). It was replaced by two dated entries, one for the Chongqing conference in October and one for the Sichuan telephone conference in late November.
  - cal.1961-01-14.china-economy. This was Li Fuchun's report to the Ninth Plenum. Under ruling 114 one sitting is not split by speaker, and the plenum entry keeps the cite.
  - cal.1961-01-24.china-famine-2 and -3. The notice names Peking, Tianjin and Shanghai together, so there is one entry, -1, placed at all three cities.
  - cal.1960-11-15.china-economy-36 (Liaoyuan). The record gives Siping's and Liaoyuan's ruling as one statement, so -35 now names both cities.
  - cal.1960-11-15.china-economy-13 (Tianjin). The page dates this check to early July 1960, so it is re-entered as cal.1960-07.china-economy.
  - cal.1961-01-27.china-agriculture-9, -10, -15, -18 and -19. Where the report gives one statement for several provinces together, one entry now names all of them. This follows the December audit.
  - cal.1961-01-25.china-twelve-articles. The committee sent its three men before the stage began, so the entry is re-entered "By Dec. 20" as cal.1960-12-20.china-twelve-articles.
  - cal.1961-01-25.china-twelve-articles-13. The refund was made in the work team's first days, so it is re-entered as cal.1960-12.china-twelve-articles ("Dec., late").
- 24 adds are new, and each is claimed in the ledger:
  - cal.1960-07.china-economy
  - cal.1960-10.china-economy-6
  - cal.1960-11.china-economy-3 and -4
  - cal.1960-11-15.china-economy-45, -46 and -47
  - cal.1960-12-17.china-propaganda
  - cal.1960-12-20.china-twelve-articles
  - cal.1960-12-30.china-economy-7
  - cal.1960-12.china-twelve-articles
  - cal.1961-01-01.china-famine
  - cal.1961-01-02.china-famine and -2
  - cal.1961-01-05.china-famine-2
  - cal.1961-01-07.china-propaganda-3, -4 and -5
  - cal.1961-01-23.china-agriculture-3
  - cal.1961-01-23.china-famine-3
  - cal.1961-01-25.china-twelve-articles-20, -21, -22 and -23
- Cites: 1 was struck, the cite on cal.1961-01-05.china-leadership-5 (Mao's draft), because the volume prints the Center's notice, not his draft. 1 was added, on cal.1960-06-14.china-propaganda. 3 had their wording changed.
- Add-words: 1 was struck, on cal.1961-01-21.china-leadership-11. It put Zhou's revision of the outline, a second act, into the Center's line. That revision is now its own entry, and the outline's proposals moved to Nie's line. 2 were added, on cal.1960-09-27.china-economy-2 and cal.1961-01-25.china-leadership-9. The rest were cut to what is new against the tree's line, most to 40–70 words.
- Edits: 4 were added.
  - Three change "Made public: 2023" to 2013. They are on cal.1961-01-01.china-leadership-2, cal.1961-01-03.china-leadership-9 and cal.1961-01-27.china-leadership-6. Vol. 36 printed those texts ten years before the Mao volume did.
  - One, `kind: correct`, is on cal.1961-01-20.china-leadership-13. The 1.5 billion *yuan* is paid in cash within three to five months (三五个月, p. 108), not "three or four".
- Follows: 3 ops were added. One takes out the link from cal.1961-01-15.china-leadership-10 to -9: vol. 36 prints the two in the other order, so the printed order proves nothing. One sets the science commissions' meeting before the Dec. 17 forum. One sets the sending of the three men before the work team's entry on Dec. 20.
- Place-keys:
  - `jining` was struck. It duplicated the gazetteer's `jining-shandong`.
  - `longxi` became `longxi-fujian` and `liangshan` became `liangshan-shandong`. This keeps them apart from Longxi in Gansu and Liangshan in Sichuan.
  - `shaowu` was added. The entry is about Shaowu county, not Nanping.

## Figures and names corrected

- Winter wheat sown was 346 million *mu*, not 340 million (p. 171). The half laborer's manure at Damafang was one and a half *fang*, not one (p. 173). Mudanjiang took over 6,570 *mu*, not 4,570 (p. 169).
- The land report puts the land left waste at about 25 percent, not 20 to 25 (p. 161). Waste land of over 300 *mu* already needs the provincial committee's approval; the report proposes the same for farmland of over 100 *mu* (p. 164).
- Fushun has 139 kinds, not 130. Hong Kong and Macao exports, and yarn and cloth (Doc 2), were corrected from the pages.
- 牛佩琮 is Niu Peicong, not Niu Peizong (p. 157). The `names` op now tags `niu-peicong`, and a row for him has been added. The reader's row `niu-peizong` (line 1962 of `sources/people.yaml`) is a misreading. This audit may only append rows, so that row should be removed at the merge.
- 埠湾 is Buwan, not Fubian. 大赉 is Dalai, not Dasai. 湘乡铝厂 is an aluminum plant, as the reader had it.
- The Coal Ministry's report was not copied to the four commissions; the Center's reply was. The State Economic Commission set the provisional paper figure, not the Planning Commission. The "copy to" now sits in the Center's line.
- The Jan. 16 approval of the paper proposal no longer carries the proposal's own dates.

## Lines brought to about 100 words

The rich lines were cut to 90–110 words. They are the reports on college students, retained profit, union funds, grain shipping and the winter crops, and the Center's lines on small granaries and on rail theft. The Center's lines that join a tree entry now hold only what the tree's line lacks. Four lines still run to about 125–135 words once joined, because their records are long and mostly figures: the management rules, the work conference minutes, the science report and the land report.

## Missed events now entered

- The Hebei and Henan materials on the small granaries reach the Center "By Jan. 23".
- The Hunan provincial committee comments on its department's report and sends it on. This is the committee's own act (R17), apart from the department's report.
- The science documents give four more acts:
  - the local science commissions' heads meet "By Dec. 17";
  - Zhou and Li Fuchun agree to Nie's outline, and Zhou revises it;
  - the Central-South sets up one academy of sciences for the region;
  - the Academy of Sciences drafts a plan for theoretical research.
- The land report rests on three things, each now entered "By Nov. 15": the Premier's instruction to inspect; surveys at seven named places; and the eight provinces' reports, whose summary is the report's annex.
- The Tonghaikou report gives four more items:
  - the members' accounts of Guo Zhenxiao and Tan Zhongshun of Guanlu, and of Deng Jide of Sida brigade;
  - the transfers of cadres since the autumn of 1959;
  - the class lines redrawn and the purge.
- The Tonghaikou report's own line had no substance. It now has the three waves of the stage and how the worst cases were handled.
- The eighth small team's three returning cadres are now named: Xia Guangbiao, Xiao Jiuying and Zhu Shengyan.
- The deputy director's removal of nine cadres in 1958 was taken out of the Buwan entry under R1. It falls before the calendar's first year, 1960. The Federation's handing down of union finance after the Chengdu conference of 1958 is left out on the same ground.

## People and places

- 7 rows were appended to `sources/people.yaml`, each with its characters as read at 200 dpi: guo-zhenxiao 郭珍孝, tan-zhongshun 谭中顺, deng-jide 邓继德, xia-guangbiao 夏光彪, xiao-jiuying 肖久英, zhu-shengyan 朱胜炎 and niu-peicong 牛佩琮.
- The reader's 16 rows were checked against the pages, and all but niu-peizong are right.
- The reader's Tonghaikou entries named persons with no `name:` tag and no "Names:" line. These are Yang Yuanhui, Wang Shidong, Qian Xuanfu, An Yunbing, Gu Shaoxiu, Wang Zhenguo and Tang Shaogao, and the three Wangs. All are now tagged. The paper proposal now tags Mao, whose works it names.
- Every report by a ministry or a national body with no place in the record is now placed at Peking with "Check: the place". That covers the Education, Finance, Federation, Coal, Geology, Railways and Public Security reports, the Agriculture report and the Science Commission's act.
- The Center's lines that name places only as subjects are tagged `ok:fields-place`. `./bib fields --patch` finds nothing.

## Duplicates

- True duplicates were settled in the patch itself:
  - Li Fuchun's report, struck into the plenum entry's cite;
  - the September 1960 Light Industry forwarding, struck into cal.1960-09-27.china-economy-2;
  - the three-city and two-city statements, each joined into one entry.
- The Center's Jan. 31 forwarding of the Agriculture report (cal.1961-01-31.china-agriculture) stands beside the tree's cal.1961-01-27.china-leadership-10. That tree entry is Peng Zhen's drafting, from his *nianpu*, which says the forwarding was issued Jan. 29. Vol. 36 dates it Jan. 31. Both are kept, and the add carries "Check: the day". The cite on the tree entry now stands for the comment's terms only.
- Every duplicate flag patch-check raises is a distinct event and should be settled `--take keep`. That covers each "a duplicate of X?" flag and each "one event?" flag. They are distinct for one of these reasons:
  - they are the same day's other acts: a report and the Center's reply, a state at a named place and the report that tells it, or a committee's forwarding and its department's report;
  - they are tree entries on another act. Examples: Chen Yun at Sanmenxia beside the Geology report; the Jiuquan report beside the Gansu forwarding; the Tianshui report beside the small granaries; Yang Shangkun's relay of the plenum beside the Jiangxi reply.
  - None of the flagged pairs tells the same act.

## Texts not printed

For each text the reader listed as not printed, this is whether the volume prints any part of it.

- The Coal Ministry's report of Jan. 10. Not printed. The reply gives its request, the cut from 650,000 to 600,000 tons a day, and the fact that it proposed six measures. The measures themselves are not given.
- The Jiangxi committee's report of Jan. 10. Not printed. The reply gives only its subject.
- The Geology Ministry's report of Oct. 24, 1960. Not printed. The reply gives its title and the fact that it had five measures.
- The Railways and Public Security reports. Not printed. The directive gives the finding of frequent theft and that the Public Security group's proposals were found correct.
- The Shanghai department's report and the committee's forwarding. Not printed. The directive gives the subject and the Center's own orders.
- The Hunan department's report and the committee's comments. Not printed. The Center gives the province's method of review.
- The *Wenhui bao* article. Not printed. Only its title is given.
- The first quarter's grain plan, an annex. Not printed. The notice gives its total, 4.09 billion *jin*.
- The purchasing-power targets by region, an annex. Not printed (p. 132).
- Also not printed, though the reader did not list them:
  - the Education Ministry's table of enrolment;
  - the Finance Ministry's table of profit shares;
  - the Agriculture Ministry's separate report on farm tools;
  - the Hebei and Henan materials;
  - the eight provinces' reports, of which only the summary is printed.
- The Construction Commission's annex is printed in full (pp. 165–169).

## Checks run

- `python3 tools/daybook/leaveouts.py` was run on the reader's note and on this one. It found no leave-out lines on either.
- `./bib patch-check`: 0 errors, 275 warnings. The warnings are the duplicate flags above and the polity tag notices.
- `./bib fields --patch`: 148 entries, 0 findings.

## What waits

- The row `niu-peizong` in `sources/people.yaml` should go at the merge (see above).
- Several things carry a Check:
  - whether 四大 is Sida brigade's name or a number;
  - whose eighth small team it is;
  - whether 黑龙江、辽宁铁路几个单位 means Heilongjiang, Liaoning and the railways, or those provinces' railway units;
  - the day and the place of each forwarded report that the Center dates only by its own act, which is entered "By" the forwarding with "Check: the day" and, for a ministry, "Check: the place".
- cal.1961-01-03.china-leadership-9 in the tree still holds Wu Zhipu's telephone call of Jan. 1 and the bureau's comment of Jan. 2. Those are now entries of their own. The tree line was left as it is, because the Mao volume's cite stands on it.

## Time

The month took from about 10:55 to about 11:50 UTC, Dec. 3, 2026. That includes a break when the session's context was summarized. The number of tokens used is not known.

## R0

Nothing in the brief narrowed what counts as an entry, and nothing was disregarded under R0. Only R1 took anything out: two acts of 1958, which fall before the calendar's span.
