# Zhonggong Zhongyang wenjian xuanji, vol. 35, November 1960: the audit

The patch audited is `inbox/2026-12-03-cc-wenjian-1960-11.yaml`; the reader's note is `notes/leftovers/cc-wenjian-1960-11.md`. I checked the contents pages (file pp. 13–23). Printed page = file page less 26, as the reader said. There are 35 documents dated in November, pp. 333–482; December begins at p. 483. I read every page from 333 to 482 as an image at 105 dpi, and read the figures again on the image. The patch is corrected in place. `./bib patch-check` shows 0 errors and 318 warnings. All the warnings are same-day "one event?" and "a duplicate of?" flags, settled below. `./bib fields --patch` shows no findings. `tools/daybook/leaveouts.py` finds no line on the reader's note or on this one.

## Counts

- The reader's patch: 242 ops (170 adds, 23 place keys, 21 cites, 11 added words, 9 follows, 6 edits, 2 names).
- The patch now: 270 ops (182 adds, 27 place keys, 15 cites, 10 edits, 10 added words, 24 follows, 1 names, 1 check).
- Adds checked: all 170. Changed: 151 of them; 5 left as written. Six of them were re-dated and renamed. Eight were struck. Twenty new entries were added.
- Cites, added words and edits checked: all. Four cites were folded into edits that set the note, so that the merge meets no conflict. One cite and one added-words op were dropped as covered by the line. Four edits are new: they expand lines that gave only a heading, or correct them.
- Every edit's base matches the tree's present rev.

## Struck

- cal.1960-09-13.china-army: a true duplicate of the tree's cal.1960-09-13.china-leadership-11, Peng Zhen's telephone conference on defense production. It is now a cite on that entry.
- cal.1960-11-06.china-twelve-articles-20 (Min county, October 1959) and -24 (the Linxia lake, November 1959): acts of 1959, out under R1 and ruling 121.
- cal.1960-11-09.china-twelve-articles-10: the Tonghaikou figures it gave (houses, autumn sowing, waste land, vegetable land) are already the tree's line of the report, cal.1960-11-09.china-agriculture. The one new item, the mess halls' move from three thin meals to "one dry, two thin", is added to that line by added words.
- cal.1960-11-12.china-economy-8, -10, -11, -12: these were not states at a place. They were the Liaoning directive's own measures: coal, pottery and ironware, firewood and timber, repairs. They are folded into an edit of the directive's line, cal.1960-11-12.china-leadership-8. The seven states of things the directive reports, and the order to the Shenyang paper mill, stay as entries.
- The added words on cal.1960-11-03.china-leadership-12 are dropped. The tree line already gives the four levels' settlement, it already runs past 150 words, and the reader's figures were misread (9,362 laborers drawn and 3,790 returned, not 93,352 and 37,790).

## Re-dated and renamed (ledger claims moved)

- The coal and pig-iron notice's three groups of provinces (doc 7) are October states, not Nov. 8 ones: now cal.1960-10.china-economy, -2 and -3.
- The Gansu standing committee's meeting on Zhang Zhongliang's call: now cal.1960-10-26.china-twelve-articles-2, Oct. 26, with "Check: the day".
- Linxia's Beiyuan commune levelling nine factories: March 1960, now cal.1960-03.china-agriculture-6.
- The Gansu committee's summer call for factories and offices to run farms: now cal.1960-06.china-agriculture-3, "June–Aug.".

## Added

- Anhui report (doc 2): seven entries split from the reader's lines or found anew: Hedong team's land, the Zhangmuqiao night soil, She county's Xianglian, Xiao county's Dushantou, Lujiang's meeting and its group head, Shucheng's group head, and Guangde's cadres. There is also a new entry for the Feixi county committee taking two tractors in March (cal.1960-03.china-agriculture-5).
- Gansu's first report (doc 15): three more entries split from the reader's lines: Jiuquan's Xifeng cadre, Yongfeng commune's small team no. 13, and the Huicheng auditorium.
- Engineering quality (doc 19): the Hangzhou on-site meeting on quality, "By Oct. 28", with a check on its day and year.
- Non-staple food (doc 18): the Center's two conferences on city non-staple food, at Shanghai and at Chongqing, both named in the report: entered "By Oct. 22", each with a check on its day and year. Added words on the tree's Oct. 10 conference of finance and trade secretaries say it also discussed city non-staple food (XXXV, 426).
- Mianyang summary (doc 17): Tonghaikou's 8,129 houses mended by Nov. 3. This is a figure of its own, distinct from the 9,000 the Tonghaikou report gives on Nov. 9.
- Cotton notice (doc 23): the State Council's approval of the picking and shipping prizes, "By Nov. 21".
- Gansu's fourth report (doc 34): the communes taking over the teams' small factories; the committee's order to merge the smaller teams; the Center's instruction of the first half of 1960 to strengthen the small teams; and the *Renmin ribao* editorial on Hubei's small-team experience. The last two are dated "Jan.–June".

## Corrections of fact (the page against the line)

- Doc 2: Xiangshan attendance 7,000 to 9,000; Gaohao 15 percent; the Feidong team fetches night soil from the steel plant, not the reverse; the Lujiang and Shucheng quotations were given to the wrong county.
- Doc 5: the Qinghai committee's fish was 50,000 jin, not 500,000.
- Doc 15: Sanbao commune, not Chengbao; 763 draught animals, not 663; small team no. 13, not thirteen teams; the three-level meeting opened Nov. 6.
- Doc 17: Pengchang's cotton in 1958 was 1.635 million jin, and its grain sold in 1959 was 10.81 million. The line now gives 1960's figures with their comparisons. Also: Duyao district, not Dujiao; the poster speaks of sending people down to the lake, not of draining it. Hongqi team, not Hongxing. Wu Debao's goods were worth over 300 yuan. Wang Qizhen earned 8 yuan, not 8 fen. Chen Daihua's name for himself after 1958 was the man in the way. Liuli team made 67 loads of baskets in a month and more. Tonghaikou trained 490 young oxen, not 479. The Oct. 30 meeting was in the evening. No hour is given for Wu Yuying.
- Doc 18: the report is dated Oct. 22 and is printed (it is not "By"). It says the "public and private together" hog policy is to go on. The tree line, from Chen Yun's chronology, says the report changed the policy; that line now carries a Check.
- Doc 19: the Building Ministry's count was 6,968 accidents, 30 percent of them from broken rules. The report's proposals as the reader gave them are not on the page; the line now gives the page's causes and asks.
- Doc 20: the notice's figures, set into the tree's heading line by an edit.
- Doc 22: the forwarding says nothing of a pattern for other trades. It calls for exposing thieves.
- Doc 23: the slowest province had done 19 percent, not a little over 10. Zhejiang's 93 percent was of its purchase task, not of its picking, and Zhejiang is the place, not Hangzhou. The notice's four tasks were rewritten from the page.
- Doc 24: the brief's figures are given in the Center's forwarding at p. 443; the brief is not printed.
- Doc 27: the forwarding's day is Nov. 23, not "By Nov. 23".
- Doc 28: Liaoning's coal stock of just over a million tons at the year's end is a forecast, not a fact.
- Doc 32: the Hebei committee's place is Tianjin, then the provincial capital, with "Check: the place".
- Doc 34: Gansu's fourth report was first printed in *Wenxian* XIII (1996), so every entry on it now reads "Made public: 1996". The April supply rule says nothing of the shares staying as they were. Dingxi's squares were entered twice; one is removed. The pig farms, the *Gansu ribao* editorial and Xili's 27 bases follow a conference of November 1959 and may fall before 1960; each now carries that Check. Mao's instruction is placed by the report at Beidaihe in June. The conference there met in July and August, so the entry asks for a check of the meeting and the day.
- Doc 28 and doc 20: the Liaoning directive and the grain-shipping notice were first printed in *Wenxian* XIII (1996), and their entries say so.

## Lines (R8a, ruling 114)

Lines that ran from 140 to 210 words are now about 100 to 130, counting the Chinese characters. These include the Anhui report, the Twelve Articles' added words, Li Xiannian's outline, the Gansu reports, the foreign-trade report, the Mianyang, Tonghaikou, Liaoning, Hebei, commune-industry, finance, cadres and hog lines, and the Center's comment on Gansu. Eleven of the reader's lines and edits still count 115 to 140 words. Each sums a record with many figures, and cutting further would drop a figure the record gives. In every Center line the document's form is gone.

The tree's own Mianyang line (cal.1960-11-03.china-leadership-12) runs to about 170 words. It is not the reader's. Its cuts tie it to Yang Jisheng and the 1981 compilation, and it wants its own edit to shorten it.

## The day's order

Every report that tells items "By" its day now follows those items. This covers the Anhui, Gansu (first and fourth), Mianyang, Tonghaikou, non-staple, engineering-quality and Liaoning records, the grain notice and the edema forwarding. Every forwarding follows its report. Every forward "See" to a later day or to the same day's report is struck.

## Texts not printed

For each text the reader lists as not printed, the volume prints only the Center's covering document. Some of those documents quote or sum up the text: the People's Bank report (its gist), the Shanxi defense report (its findings), the Jiangsu urgent notice (its plan), Xie Fuzhi's report (named only), the five-man group's notice (its targets), the Posts report (two figures), the Agriculture Ministry's brief (its figures), the Qinghai rules (two clauses), the Ningxia letter (what it corrected), the commune-industry report (its policy line), the Finance Ministry's request (its gist), the Baoding report (the Hebei forwarding's account), the Tibet directive (its 10 percent rule) and Qi Yanming's extract (named). Nothing at all of the rope-traction report or of the Kaifeng and Jinan materials is printed.

## Duplicate flags at the merge

Every "a duplicate of?" flag the patch-check prints is a different event on the same day or in the same month. All should be settled with `--take keep`. They are: the items of one report against one another and against the report; the Gansu acts of 1960 against other entries of the same month (Hunan, Liaoning and Henan matters, the April and August famine entries); the engineering faults against Zhu De's Oct. 28 visit to a chemical plant; Liuli team's soybeans against Zhou Enlai's Oct. 31 revision; the Jiangsu, Tibet, Hebei and Baoding entries against other same-day entries; and the Peking, Tianjin and Shanghai grain stocks against the tree's grain notice. None is the same event. The one true duplicate found (the Sept. 13 conference) is already a cite.

## What waits

- The day and year of the Shanghai and Chongqing conferences, which may fall before 1960; their entries carry the Check.
- The tree's Nov. 26 Baoding line still says the day of the Hebei forwarding is not given. The volume gives it as Nov. 16, and an edit of that note is left to a pass that can reword it.
- The Nov. 2 telephone conference: the grain notice says the Secretariat called it, and a Check asks whether it is the one Tan Zhenlin spoke to.

## Under R0

I disregarded nothing in the brief: it narrowed nothing. R0 decided two things. Every undated meeting, approval and editorial the reports tell is entered, "By" the report's day or by the loose date the report gives, with a Check. The one Tonghaikou entry struck was struck as a duplicate of the tree's line, the ground R0 allows; its one new item went into that line.

## Time

By the shell's clock this session's part of the audit ran to about 08:25 UTC on Dec. 3. The work began before a context reset, so the true span is longer than the clock shows. I cannot see the token count.
