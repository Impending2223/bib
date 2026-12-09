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
