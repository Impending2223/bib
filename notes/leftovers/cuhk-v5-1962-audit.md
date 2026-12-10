# Audit of the v5-1962 runs on Qian Xiangli, *Lishi de bianju* (Dec. 9, 2026)

Patches: `inbox/2026-12-09-cuhk-v5-1962.yaml` (pp. 244–294), `inbox/2026-12-09-cuhk-v5-1962b.yaml` (pp. 1–150), `inbox/2026-12-09-cuhk-v5-1962c.yaml` (pp. 151–245). All three pass `./bib patch-check` with 0 errors. The book's printed page is the PDF page less 10.

## What was audited, and what is left

Audited: printed pp. 1–150, every page and footnote, against every op of v5-1962b. Also audited: the six people rows v5-1962c added (pp. 182–186, 203), the repeats between the three patches, and the repeats between the patches and the tree.

Left: printed pp. 151–293. The ops of v5-1962c and of v5-1962 on those pages were not checked against the page. Only their repeats were settled (below). They need an Opus audit of their own, pp. 151–245 for v5-1962c and pp. 151–293 for v5-1962's cites.

## What was checked

For each new entry: the date, the time, the place, the words, the names and the tags. For each cite: the pinpoint and the part of the line the page supports. Also checked: each Check against R35–R43, each "Made public:" against R27, and the characters against the page (R19a, R21). The book prints traditional characters. The new entries now carry them in that form.

## Changes to the new entries (v5-1962b)

- July 30, 1960, Peking grain coupons (p. 36): the line now says the city begins issuing coupons and rationing grain. The "See" that pointed forward to Aug. 8 is now a link inside the Check.
- Dec. 28, 1960, the Xinhua report (pp. 35, 121): the line now gives the report's figures from the page: 900 million mu struck, over half the farmland; 300 to 400 million badly; drought on 600 million; four provinces over 60 percent hit, for six or seven months. The pinpoint is now the body, pp. 35 and 121, not n.22. Li Chen's *Shilu* is now its card under "To check:". "Check: the day" is gone; the book gives the day on both pages.
- Dec. 22, 1961, Liu Shaoqi to the drafting group (pp. 67–68): the line now names Wu Lengxi's recollection as its source (R24). Made public: 1996, from Wu Lengxi's article.
- Dec. 31, 1961, the revised parts sent to Liu and Deng (p. 69): Zhang Suhua's view that this was the true first draft was a Check. It is now a Commentary gloss (R19b). Made public: by 2008.
- Jan. 1, 1962, Hu Sheng joins (p. 69): the line names Hu Sheng's recollection. The supper is now an evening `time_range`. The Check is dropped. The "See" that pointed forward to Jan. 2 is dropped.
- Jan. 6, 1962, Liu on the draft (p. 70): the line names Hu Sheng's recollection and diary, and Hu Sheng as the man Liu asks. The guessed clock time is now an afternoon `time_range`. The Check on Jan. 7 and 8 was not a disagreement; those days are now in the line.
- Jan. 8, 1962, Liu's note to Hu Sheng (p. 70): the page gives midnight on the 8th. The entry now has `time: 1962-01-08T16:00Z`, and the line adds "to be revised again tomorrow". The Check is dropped.
- Jan. 9, 1962, Yang Shangkun to Mao (p. 71): the line now says Deng asks how the Secretariat's report and its annexes are to be handled, and that the delegates arrived the day before. Zhang Suhua is now the card under "To check:". Made public: 2006. The Check on the third part stays.
- 1960, Yu county (p. 37): the page says spring. The entry now has `at: before 1960-03-20`. The line names Hu Kaiming's recollection. Jia Wenping is now the card. "Check: the day" is dropped.
- Dec. 16, 1961, Deng on an outline (p. 69): the forward "See" is gone. The Check now asks whether this was the Secretariat's sitting of that day, `cal.1961-12-16.china-leadership-3`.
- 1961, the mess halls broken up (p. 90): the page puts it after the June revised draft. The entry now has `at: after 1961-06-15`. Bo Yibo is now the card. Made public: 1993.
- Jan. 1962, the army delegates (p. 140): the line names Wu Faxian's recollection and adds his words on leaving the talking to the local cadres. Wu Faxian's memoir is now the card. Made public: 2006.
- Feb. 1962, Tao Lujia (p. 145): characters made traditional. It now points back to `cal.1962-02.china-leadership-4`, whose part {1} names Tao's speech in passing.
- Dropped as duplicates of the tree, with their ledger claims released:
  - `cal.1961-12-20.china-mao` (pp. 55–56) is the evening talk already in `cal.1961-12-20.china-leadership`, parts {4} and {5}. Its new matter is now an `add-words` there.
  - `cal.1962-01.china-seven-thousand-3` (p. 90) is Mao's "four highs" words, already part {5} of `cal.1961-12-20.china-leadership`. It is now a cite there, p. 90 and n.53. *Mao Zedong zhuan, 1949–1976*, II, 1188 and 1190, is added under "To check:".
  - `cal.1960.china-famine-hebei` (p. 37) is the four-liang rule already in `cal.1960.china-leadership-30`. Hu Kaiming's words are now an `add-words` there. A Check notes that his account was printed in 1995, before the 2008 that the entry gives as the year made public.

## Changes to the cites (v5-1962b)

Where the page bears out only part of a line, the cite now names that part with `on:` or a parenthetical. Where the page adds a fact the line lacks, the fact is now an `add-words` with its page.

- Sept. 22, 1961, Liu with Montgomery (p. 29 n.14): the page is the dialogue on three years of drought, which the line lacks. The cite became an `add-words` of the dialogue. The printed record is under "To check:".
- Sept. 23, 1961, Mao with Montgomery (pp. 28–29 nn.12–13): an `add-words` with Mao's words on the drought in the three Yangtze provinces and the flood of 1954. The record is under "To check:".
- May 2, 1961, Liu at his home village (p. 32 n.17): the page has only the Anhu pond and Li Guisheng. This is now an `add-words`, attributed to Wang Guangmei's recollection.
- Sept. 7, 1960 (p. 36): `on:` the rations. A new Check: the page has 380 jin at most for the harvest places, where the line has 400.
- May 28, 1960 (p. 37): a parenthetical, the directive and its day.
- Aug. 10, 1960 (p. 38 n.31): `on:` parts {1} and {2}. An `add-words` gives the directive's words on food as the people's heaven.
- Nov. 14, 1960: pinpoint 39–41. Pages 39–40 support the directive; p. 41 supports Zhou's group.
- Dec. 4, 1960 (p. 40): an `add-words`, 26,400 machines grinding day and night.
- Aug. 1, 1960 (p. 41): n.38 belongs to the grain imports, so it is dropped. The Check is reworded without "baiyutan" (the book prints *Baixitan*). An `add-words` gives the three classes of supply.
- Oct. 29, 1960 (p. 47 n.54): the page has only Zhou's words on the famine. The cite became an `add-words` of those words.
- The Nov. 13, 1961 `add-words` was on the wrong entry. The three grain plans were made at the meeting of Nov. 10 (pp. 52–53), so the words moved to `cal.1961-11-10.china-leadership`. The Nov. 10 entry also gets names (Deng, Ke Qingshi, Tao Zhu) and Zhang Suhua, 19–21, under "To check:".
- Nov. 12, 1961: the Check misread the page. The book has Deng report to Mao two days after Nov. 10, which is Nov. 12, as the entry has it. The Check is removed. A cite at p. 53 is added.
- June 18, 1960: the Check said only that the page quotes the summary without a day. That is not a detail to verify. The Check is removed and the cite kept.
- Dec. 20, 1961 (p. 55): the cite is now `on:` the conference's span and agenda. An `add-words` gives Mao's talk with Deng (pp. 55–56 n.5).
- Dec. 14, 1961, Wuxi (pp. 56–57 n.6): an `add-words` with the Jiangsu figures, the three days at Wuxi, and Mao's words there.
- Pinpoints corrected to the body of the page: Nov. 10 (p. 52), Nov. 16 (pp. 51–52), Dec. 21 (pp. 66–67), Dec. 19 (p. 68).
- Jan. 11, 1962: the Check on the hotels was not a disagreement. It is now an `add-words` (pp. 51, 80).
- Jan. 11, 1962, the Secretariat (`-5`): an `add-words` of Mao's words relayed at the meeting (p. 91 n.54).
- Jan. 17, 1962: a parenthetical names what pp. 80–81 support.
- Jan. 19, 1962: the cite is now `on:` Chen Boda's part (p. 94 n.58). An `add-words` gives Zhou's speech (p. 93 n.57).
- Jan. 21, 1962 (pp. 95–96 n.59): the page has the speakers, not the hours. The cite became an `add-words` of Liu's, Bo's, Deng's and Peng's points. A new Check: the Deng nianpu gives "one red banner fewer" to Deng, while Qian gives it to Liu.
- Nov. 28, 1960, the Gansu comment: its two cites (p. 91 n.55; p. 130 n.72) are now each `on:` the comment. The cite at p. 130 on `cal.1960-11-28.china-leadership-7` is dropped, because n.72 is the Gansu comment, not Zhejiang's.
- Jan. 26, 1962 (p. 106): the page does not bear out the line's details. The cite became an `add-words`: the Standing Committee passes the second draft.
- Jan. 27, 1962 (pp. 104–115): the bare cite of a twenty-part line now has a parenthetical saying what the pages support. An `add-words` gives the outline handed to Mao backstage, and Liu's and Mao's words that are not yet in the line.
- Jan. 29, 1962 (pp. 116–123): the cite is now `on:` Lin's parts {3} and {4}. An `add-words` gives the three hours and Lin's words on disasters and the "tuition fee".
- `cal.1962-01-29.china-leadership-2` (Mao to Luo Ruiqing): p. 116 does not have it, so the cite is dropped.
- Jan. 30, 1962, Mao's speech (pp. 127–133): a parenthetical. An `add-words`: two hours; Mao on his own weak grasp of economics.
- Mar. 20, 1962: a parenthetical.
- Apr. 7, 1962: `on:` the letter. The Check (afternoon against 9 p.m.) stays.
- Feb. 12, 1966 (p. 128): `on:` the issue. A new Check: the book has Feb. 13.
- June 12, 1961 (p. 130): a parenthetical. The page is Mao's own later word on his self-criticism that day.
- Jan. 30, 1962, evening (p. 138): `on:` parts {1} and {2}. An `add-words`: the conference kept over the Spring Festival, and who goes to which group. A new Check: the page gives 10:30 p.m.
- Jan. 30, 1962, Liu at the Anhui group (pp. 138–139): `on:` part {1}. An `add-words`: three visits, and the Anhui cadre figures. A new Check: the book sends the Standing Committee to the groups on Jan. 31.
- Feb. 6, 1962: Deng's part is `on:` p. 147. Ke Qingshi's East China figures are an `add-words` on `-2` (p. 141).
- Feb. 7, 1962, and Feb. 1962 (`-2`, `-4`, `-6`): parentheticals and pinpoints. A new Check on `-6`: the book gives Feb. 9.
- Jan. 1962 (`-5`), Ye Fei: the Check now says the book's self-criticism of Feb. 3 is on other matters, and asks whether it is the same one.
- Feb. 8, 1962: the Check was not a disagreement, so it became a cite `on:` the departure, plus "away nearly a month and a half".
- Feb. 1962 (`-8`): the Check ("nearly a month and a half" against two weeks at Shanghai, then Hangzhou) is no disagreement. It is removed.
- Chen Yun (`cal.1962-02-08.china-leadership-3`, `cal.1962-01.china-leadership-3`): parentheticals and notes. An `add-words` gives his stated reason for not speaking (p. 148).

The other cites were checked against their pages and stand: Mar. 3, 18 and 23, 1960; Sept. 2, 1960; Nov. 3, 1960; Sept. 29 and Oct. 7, 1961; Dec. 13, 1961; Jan. 8, 9, 10 and 16, 1962; Jan. 18, 1962; Jan. 31, 1962; Feb. 13, 1962; Apr. 10, 1962; July 1962; June 1966. Their Checks also stand.

## The people register (v5-1962c)

The six rows were checked against pp. 184–186 and 203: Wang Guanlan 王觀瀾 (203), Yang Mushui 楊木水 (184), Qian Nengrang 錢能讓 (183–84), Feng Zhilai 馮志來 (185), Chen Xinyu 陳新宇 (186), Yang Weiming 楊偉名 (186). Each row's characters match the page. The rows are in the simplified form their neighbors use, and their fields match their neighbors' fields. Nothing in `sources/` was changed.

## Repeats settled between the patches

- v5-1962 cited `cal.1962-03-13.china-leadership` at p. 160 and `cal.1962-08-16.china-leadership-2` at p. 193. v5-1962c cites both at the same pages with fuller notes. v5-1962's two cites were dropped.
- v5-1962 cited `cal.1962-05-07.china-leadership` twice with the same item. One was dropped.
- The other entries that two patches touch are cited at different pages: `cal.1962-05-11.china-leadership-3`, `cal.1962-06-16.china-leadership-2`, `cal.1962-08-02.china-leadership-2`, `cal.1962-08-06.china-leadership`, `cal.1962-08-09.china-leadership`, `cal.1962-01-27.china-leadership`, `cal.1962-02-07.china-leadership`, `cal.1962-02-13.china-leadership-3` and `cal.1962-02.china-leadership-6`. They stand as separate items. They still need the audit of pp. 151–293.

## What the merger must do

- Merge v5-1962b first, then v5-1962c, then v5-1962. v5-1962's `cal.1962-07-26.china-united-front` must land before v5-1962c's entry of Aug. 27, 1962 is given its "See" back to it. That "See" was not written here.
- Same-day warnings in v5-1962b. Each is a distinct event; take `keep`:
  - `cal.1960-07-30.china-famine` (the coupons; the tree's entry is Qi Yanming's report);
  - `cal.1960-12-28.china-famine` (the Xinhua report; the tree's entries are other reports);
  - `cal.1960.china-famine-yuxian`;
  - `cal.1961.china-sixty-articles`;
  - `cal.1962-01-06.china-seven-thousand`;
  - `cal.1962-01-08.china-seven-thousand` (Liu's note to Hu Sheng, not his drafts to Mao);
  - `cal.1962-01.china-seven-thousand-2`;
  - `cal.1962-02.china-seven-thousand` (Tao Lujia's own speech).
- A possible combine, for the merger to judge: `cal.1961-12-16.china-seven-thousand` may be the Secretariat's sitting in `cal.1961-12-16.china-leadership-3`. Its Check asks that question.
- The v5-1962c and v5-1962 warnings were not audited. They wait for the audit of pp. 151–293.
- The cites v5-1962c owes on entries that exist only in `inbox/2026-12-09-cuhk-v4-1961b.yaml` were not written, because those entries are not in the tree. After v4-1961b lands, cite each from Qian Xiangli:
  - `cal.1961-10.china-united-front`, p. 218 (the Panchen's tour from Oct. 1961);
  - `cal.1961-12.china-agriculture` and `cal.1961-12.china-agriculture-2`, p. 184 (Yang Mushui's letter and Ma Yinchu's journey home; the book says "early winter" of 1961, with Ma still president of Peking University);
  - `cal.1961-06-01.china-propaganda` and `cal.1961-06-08.china-propaganda`, p. 230 (the Xinqiao symposium and the film conference);
  - `cal.1961-06-16.china-zhou`, p. 231 (Zhou's evening visit to Huang Zongying);
  - `cal.1961-08-01.china-propaganda`, p. 234 (the Center sends the Ten Articles).
- Before merge, also check v5-1962c's `cal.1960.china-propaganda-4` (Ma Yinchu forced out, p. 230). The tree's `cal.1960-03-31.china-leadership-7` has him already out by Mar. 31, 1960. The new entry may need `at: before 1960-03-31`, or a Check.

## What waits for a Sonnet reader (v5-1962b, pp. 1–150)

Each item below is dated, or is commentary that belongs in a gloss. None was entered. Where the run passed an item over, its ground was not one of R18's: "counts, not acts", "leads" and "judgments" do not take an item out.

- p. 1–2: the 1962 exodus from Guangdong to Hong Kong (117,000 attempts, 39,000 out).
- p. 3: U.S. intelligence reports on the refugees, 1962.
- p. 6: the CPSU's notice of Feb. 6, 1960 on India (n.4).
- p. 7 n.5: the *Peking Review* editorial of Aug. 17, 1962.
- p. 9: CINCPAC's report of Jan. 1961 on a Chinese bomb by the end of 1962.
- pp. 10–11: Oct. 16, 1964, the test; Zhou tells the cast of *The East Is Red*.
- p. 13: Montgomery's questions at Taiyuan, Baotou, Xi'an and Sanmenxia, Sept. 1961.
- pp. 14–15: the CIA memorandum of Mar. 19, 1964 on the succession.
- p. 28: the Shandong floods of 1960 and 1961; the Jiangsu typhoons of 1961.
- pp. 29–35: the disaster figures by season for 1960 and 1961.
- p. 37: the May 1960 grain transfers at half the plan; the cities' stocks of about three days. The run's ground was "a count".
- p. 38: the Zhangjiakou figures of 1960. Also Wuhan stopping the Sichuan grain boat, and the Center's rebuke (n.30). The run called this a lead, but it is dated 1960.
- pp. 38–39: about Oct. 1960, the Center forwards the summary of the five provinces' agriculture secretaries (n.32). The run called this a lead, but it is dated.
- p. 39: the grain output of 1960; Wuwei county's list of 32 food substitutes.
- p. 40: Hu Kaiming's driver, Dec. 1960.
- p. 41: the grain imports of 1961, one million tons (Zhou and Chen Yun).
- pp. 43–46: the 1960 population figures for the country, Anhui, Henan and Xinyang are dated entries. The scholars' later estimates are Estimates gloss. The run's ground was "counts, not acts".
- p. 47: Liu asks Huang Yan at the conference how many died in Anhui.
- p. 58: the grain figure of 1960.
- p. 62: Tian Jiaying proposes a charter, Feb. 1961; the Sixty Articles' steps of 1961. These are cites owed on tree entries.
- p. 65: Zhou's four phrases at the work conference of Dec. 1961. They are not in the line of `cal.1961-12-20.china-leadership`.
- p. 74: Mao with Li Xuefeng and others, Aug. 1964 (n.36). The run called this a lead, but it is dated.
- pp. 74–77, 87–89, 105, 114, 129–130, 146: later recollections and the author's judgments, for Commentary gloss (R19b). They come from Wang Dongxing, Hu Sheng, Wu Lengxi, Wang Ruoshui, Deng Liqun, Zhang Suhua and Deng Xiaoping (1980 and 1992). The run struck them as "judgments".
- p. 90: Mao at the Central Work Conference before the Ninth Plenum, on the planning faults (Dec. 1960–Jan. 1961).
- p. 92: Mao's talk with Balluku, 1967, on the conference. The run called this a lead, but it is dated. Also the 1966 edited text of Mao's Jan. 30 speech.
- p. 94: Zhou's letter to Mao from Hebei on the mess halls (1961), which Mao sent round.
- pp. 97–103: the delegates' points in the group discussions of January 1962.
- p. 116: Mao's poster of 1966 on Liu's "1962 right deviation". This is a cite owed on the poster's entry.
- p. 117: Lin's draft by Luo Ruiqing's group, set aside; Zhang Yunsheng's recollection of Lin's slips.
- p. 120 n.68: Wu Faxian on Lin at first unwilling to speak.
- pp. 127–128: Feb. 1966, Wang Renzhong's letter to Mao and Mao's comment to Peng Zhen and others.
- p. 137: the Yi–Tacheng exodus of 1962.
- p. 138 n.81: the Fujian delegates' remarks on the evening of Jan. 30.
- p. 144: the Xinyang prefectural secretary arrested.
- p. 148: Chen Yun gives his reason at the Xilou meeting a month later.
- p. 149: Wu Faxian on Lin speaking after urging; Lin's words afterward; Mao's words relayed by Liu Yalou.

Also from v5-1962c's own "Passed over", for the reader of pp. 151–245:
- Liu's self-criticism of 1966 (p. 208) is in the span and is an event. It was struck as "later commentary".
- The Culture Ministry's regulations and the list of works of 1963 (pp. 240–41) were passed over as "a list of titles". That is not an R18 ground.
- The Sino-Soviet events of 1960 that p. 245 lists are in the tree, and their cites are owed.

## Persons named with no name key

- Li Guisheng 李桂生, Liu Shaoqi's boyhood friend at Tanzichong (p. 32). He is named in the `add-words` on `cal.1961-05-02.china-leadership`. Row: `li-guisheng: {name: Li Guisheng, chars: 李桂生, polity: prc}`.
- Zhang Yunsheng 張雲生, Lin Biao's secretary (p. 116), for the reader of that page. Row: `zhang-yunsheng: {name: Zhang Yunsheng, chars: 张云生, polity: prc}`.

## Works Qian cites with no card

A search of `works/` found no card for these:

- Yao Jin, *Yao Yilin baixitan* (1998), pp. 37 n.28 and 41 n.38. v5-1962b spelled it "baiyutan".
- Huang Zheng, *Wang Guangmei fangtanlu* (2006), p. 32 n.17. The card `w.huang-zheng-fengyu-wuhui` is a different book.
- Xiong Xianghui, *Wo de qingbao yu waijiao shengya* (1999), p. 13 n.8.
- Wu Lengxi, "Tong Tian Jiaying gongshi de rizi (zhong)," *Dang de wenxian* 1996, no. 5, p. 68 n.23.
- The records of Mao's and Liu's talks with Montgomery, *Dang de wenxian* 2003, no. 1, pp. 28–29 nn.12–14.
- *Zhongguo zhongda ziran zaihai yu shehui tuji*, pp. 30 n.15, 42 n.39.
- *1949–1995 Zhongguo zaiqing baogao* (1995), and Chen Donglin's article in *Dangdai Zhongguo shi yanjiu* 2004, no. 1, p. 31 n.16.
- *Huang Kecheng huiyilu* (1989), p. 89 n.51. The card `w.kecheng-huang-kecheng-zishu` is the *Zishu*.
- Yang Jisheng, "Wo qinli de guacaidai shenghuo," *Yanhuang chunqiu* 2002, no. 7.
- *Yang Weiming wencun* (pp. 186–89 nn.5–8) and *Nanda bainian shilu* (p. 240 n.3). v5-1962c named both, and the search confirmed neither has a card.

v5-1962c named Cong Jin (p. 240 n.4) as having no card, but the card `w.jin-1949-1989-niande-zhongguo` probably answers it. The title in n.4 should be checked against it. Cards exist for these works, which earlier runs had treated as uncarded:
- Zhang Suhua (`w.zhang-suhua-bianju-qiqian-ren-dahui-shimo`);
- Jia Wenping (`w.wenping-zhenli-yu-mingyun-truth`);
- Teng Wenzao (`w.wenzao-guanyu-qiqian-ren-dahuide`);
- Li Chen's *Shilu* (`w.cheng-zhonghua-renmin-gongheguo-shilu`);
- Bo Yibo (`w.yibo-ruogan-zhongda-juece-yu-1991-93`);
- *Mao Zedong zhuan, 1949–1976* (`w.xianzhi-mao-zedong-zhuan-1949`);
- *Zhou Enlai zhuan, 1949–1976* (`w.zhou-enlai-zhuan-1949`);
- Wu Faxian (`w.wu-faxian-suiyue-jianan`, whose card is the 2007 printing; Qian cites the 2006 one);
- Lin Zhijian (`w.xin-zhongguo-yaoshi-shuping`);
- *Renmin ribao huiyilu* (`w.renmin-ribao-huiyilu-1948`);
- Chen Yun's *Wenxuan* and *Zhuan*.

## Still open in v5-1962c and v5-1962 (for the audit of pp. 151–293)

- Their new entries print simplified characters. The book prints traditional, so they should be converted (R21).
- Their private acts need "Made public:" lines.
- v5-1962c's place key `canton` should be checked against the gazetteer.
- The Check v5-1962 puts on `cal.1962-08-02.china-leadership-2` (p. 272, Qian Nengrang's name) should be checked together with v5-1962c's cite of pp. 182–84.
- v5-1962's four cites on `cal.1962-08-09.china-leadership` (pp. 189, 273, 274–75, 281) and v5-1962c's cite at p. 194 should be checked against their pages.

## Audit of pp. 151–293

Opus audit, Dec. 9, 2026, of v5-1962's ops on pp. 151–293 (patch `2026-12-09-cuhk-v5-1962`, tagged A) and all of v5-1962c (patch `2026-12-09-cuhk-v5-1962c`, tagged C). Every page from 151 to 293 was read against the ops. Both patches now pass `./bib patch-check` with no errors. Their remaining warnings are the merge's duplicate questions, listed under "For the merger".

### Points settled

- Characters. Every new entry in both patches now prints traditional characters, as the book does. A few were chosen by sense, not one for one: 覆示, 關係, 布穀鳥, 當塗, 戶縣, 一葉知秋.
- Titles read from characters (ruling 77). Essay, play, film, report and notice titles are now quoted in roman before the characters, not in italics: for example "Ban shehuizhuyi lun" 《半社會主義論》 and "Jida he ta de fuqin" 《吉達和她的父親》. Newspapers and periodicals stay in italics.
- "Made public:" lines. Each new entry that records a private act now has one. Where the book is the first open record, the line is "Made public: [[w.qian-xiangli-lishi-de-bianju]], page (2008)". Where Qian cites an earlier open work, the line names that work and its year, "cited by" Qian's page and note, and the work also goes under "To check:". This applies to the Sichuan chronology (2000), *Chen Yun zhuan* (2005), the first edition of *Chen Yun nianpu* (2000), Jia Wenping (1995), and Yang Weiming's collected writings (2004).
- The place key `canton`. It is the gazetteer's key for Guangzhou, used 283 times in the tree. It stays.
- Qian Nengrang. The book prints the name 錢能讓 (Qian Nengrang) on pp. 182 and 272. The Mao manuscripts volume the tree cites prints 钱让能 (Qian Rangneng). The tree's form stays. The Check on `cal.1962-08-02.china-leadership-2` now says both.
- The Aug. 9 cites. Each now names the part of the line it supports. The cite at p. 189 supports Hu Kaiming's naming. The cite at p. 194 supports the same part. The cite at p. 281 supports the part on the core group's speeches. The cite at p. 273 supports the meeting. Pp. 274–75 were not a cite of anything in the line, so they became new words: where go-it-alone comes from. P. 270 adds Mao's words on pressure.
- Ma Yinchu. The book gives 1960 only. The revised *Chen Yun nianpu* has him out of the presidency by Mar. 31, 1960, so the entry now has `at: before 1960-03-31` and a Check that says so. The book's p. 184 still calls him president in the winter of 1961; that Check stays.
- Cong Jin. The book's n.4 on p. 240 names his *Quzhe fazhan de suiyue* (Henan renmin, 1989). That is the second volume of the work whose card is `w.jin-1949-1989-niande-zhongguo`. It needs no new card.
- Chen Yi's two talks on p. 237. v5-1962c cited p. 237 on two tree entries that record other events: a dinner on Mar. 22, 1961, and the Mei Lanfang memorial of Aug. 10, 1961. The book's events that day are Chen Yi's talk to the drama forum at the Ziguang Ge and his talk to Peking graduates. Both cites were dropped. The Check on Mar. 22 stays. The two talks wait for a reader.
- The July 26 Secretariat meeting. The book does not bear it out, so A59's cite was dropped. Its Check stays: the book has the work conference open July 25.

### What changed in v5-1962 (A)

- New entries. A0, A3–A14 converted to traditional characters and given "Made public:" lines. A0 also names Chervonenko, with his name tag. A6 adds pp. 201–02. A7 gives the request's title in characters. A8 corrected: Li Jiantong was the wife, not the widow, of Liu Jingfan, who was living.
- Two new entries dropped as duplicates. A1 (the submarines, May 1961) is the same event as `cal.1961-05.soviet-union`. It is now a cite at p. 252, new words on the eight submarines, and a Check that p. 253 puts the withdrawal in March. A2 (the end of aid to Albania) is `cal.1961-05.soviet-union-2`. It is now a cite at p. 253. Both ledger claims were released.
- Cites given narrower parentheticals or a part of the line: A19, A23, A27, A29, A43, A57, A61, A64, A65, A66, A69, A71, A73–A75, A78, A79, A81, A82, A84, A86, A87, A96–A98, A100, A101, A103–A107, A113, A115, A117, A121–A125.
- A85 is now two cites on `cal.1962-08-24.china-leadership-3`. P. 278 supports the letter, which went to Yang Shangkun. P. 279 supports the phrase, which the book puts on a note Kang Sheng passed to Mao at the plenum on Sept. 24.
- Dropped: A59 (see above); A88, because A89's Check covers it (the book gives the east wind words to the core group of Aug. 11); A94, because A95's Check covers it (the book dates the review groups Sept. 27); and A114's planned words, because `cal.1962-03-13.china-leadership` already has them.
- A70 became new words on Aug. 9 (pp. 274–75).
- A62's Check reworded, as above.
- New words, each a part of its own with its page: Chen Yi on Soviet relations, Mar. 11, 1961 (249); the wreath taken away (255); Zhou leaves Moscow early and speaks to Khrushchev at parting (255–56); Mao's Mencius words (268); on Aug. 5, Ke Qingshi on "Hai Rui baguan" and Mao on Peng (276); on Aug. 9, Mao on pressure (270) and on where go-it-alone comes from (274–75); on Aug. 13, four sets of words (274, 276, 281, 282); on Sept. 8, Kang Sheng's question and bulletin no. 72 (278); on Sept. 24, Kang Sheng's note (279); on Sept. 25, Mao on Deng Zihui (275); on Sept. 26, Mao on the two roads (284–86); on Feb. 21, the attendance and Liu's order (153–54); on Feb. 23, Chen Yun's figures (156–58); on Apr. 19, Liu signs the notice (166); on May 7, the attendance (167) and the cut of 10 million (174); on May 9, Deng Zihui (172); on May 11, Zhou (171) and Liu (168–70); on May 28, 1960, Mao to Jespersen (269).
- New Check on `cal.1962-09-24.china`: the book (p. 287) puts Chen Boda's speech, with an interjection by Mao, in the afternoon; the entry says there was no afternoon sitting. The line says class struggle is to be spoken of "every day". The book's list is every year, every month, every plenum and every congress; the merger should know the line's source for "every day" is not this book.
- New cite and Check on `cal.1962-09.china-leadership-4`: the book (p. 279) puts Mao's words on Sept. 24, added to Kang Sheng's note.
- Cites the tree was owed (pp. 246–293): `cal.1960-08-27.china-leadership` (250); `cal.1961.soviet-union`, `-2`, `-3` (253); `cal.1961-10-17.berlin-and-vienna` (254); `cal.1962-07-06.china-leadership-7` (267); `cal.1967-02-03.china-leadership` (269); `cal.1962-09.china-leadership-10` (277); `cal.1962.china-leadership-16` (275); `cal.1962-09-29.china-leadership-6` (282–83); `cal.1965-05.china-leadership-4` (289); `cal.1961-11-13.china-agriculture` (290); `cal.1963-02-08.china-four-cleanups` (293).

### What changed in v5-1962c (C)

- New entries. All converted to traditional characters. "Made public:" lines added to C1–C3, C5, C7, C9–C13, C15, C19, C22–C25, C28, C30, C31, C33, C36–C39, C41, C45.
- Corrections to new entries, each from its page: C0 (the date, above); C1 (the slogans); C4 (the capital-construction staff; the source, p. 173 n.28); C6 (Deng Zihui talks with Liao Luyan, Chen Zhengren and Wang Guanlan; it does not say they went with him); C8 (the purpose of the science conference; Zhou and Chen Yi did not arrive that day, so their names and tags are out); C9 (the four sites, with their characters; Tian is to ask Liu for instructions and men); C10 (Liu's words on cotton coats; place Peking); C11 (what Chen Yun told his staff); C12 (the source, *Chen Yun zhuan*, p. 166 n.23); C13 (the source, the 2000 *Chen Yun nianpu*, p. 165 n.21); C15 (the essay's words on the commune); C17 (the commission's full name); C18 (Xu Bing presides; Li Weihan speaks); C19 (the targets and the method); C20 (Chen agrees); C22 (the investment later raised to 6.76 billion, p. 176); C23 (pp. 214, 216–17); C25 (the instruction's words); C26 (the report's title and its finding); C28 (the brigade is Liuhe 劉合, not 刘河; Wanglou commune; Chengguan district; on Deng Zihui's order); C29 (the finding); C31 (colleagues advise him to hold back; he refuses); C38 and C39 (place removed: the book does not give it; Jia Wenping as the first open source); C40 (the films' titles; the book has August); C45 (`at: after 1960-06-30`); C54 (the plays' titles).
- Checks removed from new entries where the page answers them: C4, C8, C9, C15, C19, C25, C30, C31, C38.
- Two new entries dropped as duplicates. C21 (the cut of 10 million) is now new words on `cal.1962-05-07.china-leadership` (174). C42 (the screening figures) is the same as `cal.1962-08.china-retreat-1962-2`; it is now a cite and new words there (212). Both ledger claims were released.
- C12 no longer says that Chen Yun objected. `cal.1962-04.china-leadership-9` already records that. It now has a cite at p. 166.
- Cites given narrower parentheticals, body pages instead of note numbers (R35a), or a part of the line: C57, C58, C67, C74, C77, C78, C81–C85, C88, C92, C94, C106, C109, C113, C117–C121, C128.
- Dropped: C60 and C66 (wrong events, above); C122, because the book gives no month, only that the letter came after Mar. 20.
- New words, each with its page: Hu Yaobang's four dangers (181); Zhu De's words (223 n.1); Zhou and Chen Yi at Guangzhou (236); Chen Yun's order of materials and his soybean ration (162–64); Liu's question and the directive (160–61); Liu's eight causes and Zhang Zhizhong's reply (213); Liu's and Deng's interjections on screening (211–12); Chen Yun's talks with Liu and Deng (204); the Secretariat meeting on Anhui (202–03); the Finance Group report's figures (168–69); Ge Qi's proposal (192); at the Xinqiao Hotel, those who joined and Huang Zongying's account (231).
- Cites the tree was owed (pp. 151–245): `cal.1961-10.china-united-front` (218); `cal.1961-07-11.china-leadership-4` (218, with the book's note that the United Front Work Department called it); `cal.1962-03-05.china-leadership-2` (219); `cal.1962-08-22.china-leadership` (225); `cal.1965-09-23.china-leadership` (225); `cal.1961-06-01.china-propaganda` and `cal.1961-06-08.china-propaganda` (230); `cal.1961-06-16.china-zhou` (230–31); `cal.1961-08-01.china-propaganda` (234); `cal.1962-03-04.china-leadership-8` on its place (237); `cal.1960-04-16.china-leadership`, `cal.1960-06.china`, `cal.1960-06-24.soviet-union`, `cal.1960-07.china`, `cal.1960-11-05.soviet-union` (245).

### For the merger

- Merge v5-1962 and v5-1962c with the other v5 patches in the usual way.
- The merge will flag these new entries as possible duplicates. Each was read against the tree entry it names, and each is distinct: take `keep`. In v5-1962: `cal.1961-03-11.china-foreign`, `cal.1962-07-01.china-leadership-9`, `cal.1962-08.china-retreat-1962`, `cal.1962-09.china-tenth-plenum`, `cal.1962-10.china-mao`. In v5-1962c: every entry the patch-check names, from `cal.1960.china-propaganda-4` to `cal.1963.china-propaganda`.
- `cal.1962.china-leadership-6` (the Center approves reports on overseas Chinese, minorities and united front work, 1962) may sum up the approvals that C25 and C17 record. It was left as it is.
- C64's p. 234 dates the Center's issue of the Fourteen Points June 19. The tree has July 19. The book seems to be wrong, but the Check (C65) stays for a reader.

### Waiting for a Sonnet reader

These are events on pp. 151–293 that no entry records. They are listed with their pages and not entered.

- p. 219: the guards send the Chenzhou woman worker to the Public Security Ministry, her account is found true, and she is sent home (after C1).
- p. 214: Xu Bing's summary report at the close of the united front conference, May 21 (after C18).
- p. 278: the Workers' Publishing House prints sample copies of *Liu Zhidan* (after A8).
- p. 153: the deficits of 1958–61; Li Xiannian's explanation (153–54).
- p. 155: Chen Yun at the work conference of May 1961 on cutting the town population (155–56 n.8); the policy of high-priced foods (n.7).
- p. 159: the Secretariat decides to relay the Feb. 26 speeches whole; Liu agrees to forward them in the Center's name.
- p. 161: Li Fuchun first named head of the Finance Group; Chen Yun declines after Mar. 13, and Liu's reply (n.15).
- p. 165: Chen Yun's talk, revised by him, printed for a small circle.
- p. 166: Liu visits Chen Yun at home.
- p. 168: Xie Fuzhi and Lin Feng at the plenary of May; Zhu De on rural work on the last day.
- p. 174: Zhou's words on the move of town people (n.31); the 1961 decision to cut 10 million town people.
- pp. 175–77: Mao's remark on the people; the Center's decision on keeping, shrinking, merging, closing or changing plants; the emergency measures.
- p. 178: Deng Xiaoping at the May conference on grain and cotton from the teams.
- pp. 185–86: Feng Zhilai's second essay; Peking's letter to the local Party.
- p. 189: Yang Weiming dismissed as team accountant.
- pp. 191–93: Hu Kaiming's report on Guoleizhuang; the North China Bureau's rural forum at Beidaihe, July 1962; Hu's essay on reporting truthfully (n.21).
- p. 196: Tian Jiaying's plan for a rural policy paper.
- pp. 198–200: Deng Zihui's tour: Changsha, Wuming county, Nanning, the land-reclamation conference, Guilin with Zhang Yunyi, Longsheng, Xinyang, Zhengzhou with Liu Jianxun, Shijiazhuang with Liu Zihou.
- pp. 201–02: Li Genfa's letter and Deng Zihui's reply; Deng's talks of June and July at the Logistics Department, the PLA Political Academy and to sent-down cadres; the Party School's bulletin; Wu Nianci's letter.
- p. 204: Tian phones Mao at Handan, early July.
- pp. 205–07: Mao's criticism spread on the morning of July 7; Chen Yun's remark to his staff; Deng Zihui sends Mao his report and the Fuliji report, July 18; the first draft of July 17; the 61 later reports; Tao Zhu and Wang Renzhong's record of Longsheng.
- p. 208: Liu's self-criticism of October 1966.
- p. 210: Mao on screening at the Peking work conference of May–June 1961.
- p. 213: Zhang Zhizhong's reply (now new words on Mar. 21; check that it needs no entry of its own).
- pp. 215, 217: the Center approves the united front conference's paper on rehabilitation; it approves the nationalities conference's report; the self-examination of the United Front Work Department's and the Nationalities Commission's Party groups.
- pp. 218–19: Yang Jingren sent to Tibet, end of 1960; the Qinghai three-level cadres conference and its figures; Li Weihan presides over four papers on the Panchen Lama's report; the four groups in Tibet.
- p. 235: Nie Rongzhen's talks with scientists.
- p. 237: Chen Yi to the drama forum at the Ziguang Ge, Mar. 22, 1961; Chen Yi to Peking graduates, Aug. 10, 1961.
- pp. 240–42: Nanjing University's cuts in specialties (n.3); the films of 1961–63; Ke Qingshi keeps Chen Yi's speech from Shanghai (n.5); the Propaganda Department's heads disagree.
- p. 246: the *Renmin ribao* editorial after Dec. 9, 1960.
- p. 248: the Chinese delegation to Moscow for the anniversary; gatherings in 13 cities.
- p. 249: Khrushchev receives the Chinese trade delegation, August 1961.
- pp. 250–51: China repays the Soviet loans a year early; the vinylon plant bought from Japan; 65 plants from the West.
- p. 252: Albania put out of Comecon and the Warsaw Pact; the Soviet-Yugoslav trade agreement, March 1961; the Yugoslav foreign minister in Moscow, July 1961.
- p. 254: the Congress's decision to move Stalin's body; Molotov, Malenkov, Kaganovich and Bulganin expelled.
- pp. 256–57: the CPSU's draft Programme published.
- p. 260: Mao on the 22nd Congress (n.12); *Renmin ribao* prints both sides of the Soviet-Albanian quarrel.
- p. 262: Wang Jiaxiang on international questions at the May conference; his two essays.
- p. 264: the World Peace Council's medal; the call of five parties for a new conference.
- p. 265: grain to Albania, end of 1960; aid pledged by early 1962.
- p. 266: Mao's anger at the delegation to the disarmament congress; Wang Jiaxiang no longer runs the International Liaison Department.
- pp. 270–71: Peng's letter passed by Deng to Mao, and Mao has it printed for the Politburo members in Peking.
- p. 272: the work conference opens July 25 and spends ten days on three papers.
- p. 276: Mao on Chen Yun after the meeting; Jiang Qing on "Hai Rui baguan" to Mao (compare `cal.1962-07.china-leadership-11`).
- p. 278: the self-criticisms of Huang Kecheng, Zhang Wentian, Zhou Xiaozhou, Tan Zheng, Deng Hua, Gan Siqi and Hong Xuezhi; Xi Zhongxun's talks with Li Jiantong, spring 1960; Yan Hongyan's phone call and Kang Sheng's ban on the novel.
- p. 279: the groups criticize the novel in mid-September and make Xi, Jia Tuofu and Liu Jingfan a group; Mao on Peng's release, Dec. 21, 1974.
- p. 281: Mao sends Chen Yi's bulletin to Jiang Qing.
- p. 286: Mei Xing on Tian Jiaying, one night at Beidaihe.
- p. 287: Zhou at the plenum, Sept. 25 (A102's Check); Shanghai prices of 1965 (n.2).

### Persons named with no name key

- Wang Guanlan, Feng Zhilai, Chen Xinyu and Yang Weiming, tagged in v5-1962c, already have rows in `sources/people.yaml`.
- Named in new words, with no row and no tag: Ding Yi, Chen Liting, Shen Fu and Huang Zongying (p. 231); Ge Qi (p. 192); Gao Gang (p. 278). Rows for the reader who enters their events: `ding-yi: {name: Ding Yi, chars: 丁一, polity: prc}`, `chen-liting: {name: Chen Liting, chars: 陈鲤庭, polity: prc}`, `shen-fu: {name: Shen Fu, chars: 沈浮, polity: prc}`, `huang-zongying: {name: Huang Zongying, chars: 黄宗英, polity: prc}`, `ge-qi: {name: Ge Qi, chars: 葛启, polity: prc}`, `gao-gang: {name: Gao Gang, chars: 高岗, polity: prc}`.

### Works Qian cites with no card (pp. 151–293)

- *Yang Weiming wencun* (2004), pp. 186–88 nn.5–11. C36 and C37 name it in words, with no card.
- *Nanda bainian shilu* (2002), p. 240 n.3.
- *Guowai zhonggong dangshi yanjiu dongtai* 1996, no. 3, p. 247 n.3.
- *Zhu De nianpu* (2006 edition), II, 1824, p. 223 n.1. Cards exist only for the 1986 and 2016 editions.
- *Zeng Xisheng zhuan*, p. 181 n.3.
- Wang Yanqian's history of prices, p. 287 n.2.
- Tan Qilong, on Shandong's adjustment, p. 176 n.32.
