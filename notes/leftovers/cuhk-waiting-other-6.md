# Run waiting-other-6 (Sonnet reader): *Renmin ribao*, the issue of Oct. 4, 1963, from the pages left by the waiting-other-4 audit

R0 governs this note. Nothing was set aside on a ground of scope, kind of event or importance, and nothing in the brief or the message was disregarded. Patch `inbox/2026-12-10-cuhk-waiting-other-6.yaml` (patch-check: 0 errors, 136 warnings, of the kinds under "For the merger"). Dating file `notes/nyt/dating-2026-12-10-cuhk-waiting-other-6.tsv`. Copy for every page: cn.govopendata.com, cited with date and page. Nothing merged, built or committed.

"Merge 2026-12-10-cuhk-waiting-other-4" was not in `git log --oneline -40` when this patch was written. So the patch writes no op on an entry that run adds or edits. Its ops touch six tree entries of Oct. 3, 1963, none of them in the patches of runs 4 or 5.

## Read

- *Renmin ribao*, Oct. 4, 1963, pp. 1, 2, 3 and 4: the whole issue, every article and caption, read from the page text. This is the first issue of the list "Oct. 4 to 31, 1963". It reports Oct. 3 (and Sept. 28 to Oct. 2 in the foreign dispatches). The issue has four pages.
- The tree's entries of Sept. 28 to Oct. 5, 1963 (`./bib find` by date range and by name) and the ledger for Oct. 1 to 3, and the patches of runs 4 and 5, for each item before it was written.
- Each new entry was checked against both runs' patches for the same day. Run 4 holds Oct. 1 and 2 items from the papers of Oct. 2 and 3. Run 5 holds Oct. 2, 1963, p. 1 only. No item of Oct. 4, 1963 is in either.

## What the patch holds

- 75 new entries; 7 `cite`, 5 `add-words`, 5 `names` and 2 `check` ops on six tree entries.
- The Indonesian Cooperation Parliament delegation under Lukman (Oct. 3): arrival at Shenyang, the rally at Anshan, Huang Oudong's banquet; the departure from Peking, with Zhu De's and Lukman's farewell, is put into the tree's `cal.1963-10-03.china-leadership-6` (cite of pp. 1 and 2, words, names).
- Peking, Oct. 3: Dong Biwu with the women's delegations and with the Indonesia–China Friendship Association; Tan Zhenlin with the Ghanaian union and Tanganyikan agricultural delegations; Lu Dingyi with the Somali delegation and Zhang Xiruo's banquet for it; Wu Defeng's luncheon for Wirjono; Wu Lengxi's luncheon for Cuban journalists and Guo Moruo's audience of the editor of *Mundo*; the CPPCC reception for overseas Chinese; Liu Changsheng's reception for the Africans; the China–Latin America and China–Cuba associations' reception; the Korea–China Friendship Association delegation's departure; the Cambodian table-tennis match with He Long; the Chinese Buddhist Association's Jianzhen service and the committee's reception for the Japanese delegations.
- Oct. 2: the youth and students' reception with Tan Zhenlin; Nan Hanchen's luncheon for the DRV Chamber of Commerce; the Ghanaian deputy ministers' departure; the two Belgian unionists' arrival.
- Cites and words on the tree's Algerian talks and luncheon (`-2`), the Pakistani ambassador's dinner (`china-zhou-foreign`), the sports delegation (`china-leadership`), Chen Yi's go banquet (`-7`) and game (`-8`). A Check on the first two says what the paper reports of them and what it does not.
- Eighteen messages for National Day, each its own entry, by its own date (Sept. 24 to Oct. 1): eleven foreign ministers' and heads of state's, seven parties' (Canada, France, Japan, the Brussels federation of Belgium, Israel, the PKI's Njoto, Peru).
- Twenty-four National Day receptions of Chinese embassies, each its own entry: Colombo, Jakarta, Phnom Penh, Kabul, Kathmandu, Rangoon, Karachi, Vientiane, Damascus, Baghdad, Sanaa, New Delhi, Algiers, Cairo, Khartoum, Dar es Salaam, Mogadishu, Conakry, Bamako, Accra, Rabat, Kampala, Bucharest, Prague.
- Also: the Hong Kong meeting and the Xinhua branch's cocktail party and the Macao meeting (Oct. 1); *Pravda*'s and *Krasnaya Zvezda*'s articles of Oct. 1; the Cuban edition of *On Protracted War*; Castro's speech of Sept. 28; the Moscow exhibition of the communes (Sept. 30); the Indian aircraft of Sept. 29; Tibet's harvest.

## Dates taken from reports (R15a)

- The 11 receptions at Colombo, Jakarta, Phnom Penh, Kabul, Kathmandu, Rangoon, Karachi, Vientiane, Damascus, Baghdad and New Delhi: the dispatch of Oct. 2 gives Sept. 30 or Oct. 1 for each, with no more. `when: Sept. 30 or Oct. 1`, `date` Sept. 30, a Check on the day.
- The reception at Sanaa is dated by its own "Sept. 29, in the evening"; the others by the day the dispatch gives (Sept. 30 or Oct. 1, and for Algiers, Rabat, Kampala, Bucharest and Prague, the evening of Oct. 1).
- The Cuban edition of *On Protracted War*: "By Oct. 2", from "recently" in a Havana dispatch of Oct. 2. Tibet's harvest: "By Oct. 3", Lhasa dispatch of Oct. 3, the harvest still under way.
- Castro's speech: the paper's dispatch of the 29th says "last night"; dated Sept. 28 with a Check. The Belgian unionists: "yesterday" in a dispatch of Oct. 3, so Oct. 2.
- The Latin America cocktail party: the paper says both "this afternoon" and "tonight"; no time field is set, and the Check says so.
- The Anshan rally has no hour; `ok:fields-time` for the "morning" of the delegation's arrival that stands in the line.
- The Indian aircraft of Sept. 29: "about 12:30" in Peking time, set `time_approx`. The place of the act is not set, since the dispatch names districts and no one place.

## Disagreements and checks

- The tree's entries for the Algerian talks (`cal.1963-10-03.china-leadership-2`) and the Pakistani dinner (`cal.1963-10-03.china-zhou-foreign`) carry "Made public: 1993" and a visibility tag. The paper of Oct. 4 reports both events, but not what the line records (the loan; Zhou's remarks on the three-power treaty and Bandung). Both are left as they are, with a Check that says so, on the default taken for Zhou and Son Sann in the audit of run 4.
- The tree's Oct. 21 entry on the Belgian unionists gives "Camille Gouzée" and "Marcel Demaret" from the Zhou chronology and the characters 卡米勒·古塞 and 马赛尔·德马特, the paper's characters. The Oct. 2 arrival uses those names, with a Check.
- The tree's key `liu-jiping` holds 刘冀平; the paper's Liu Jiping at Zhang Xiruo's banquet is 刘季平. The characters differ, so the line names him with no tag, and a Check asks whether he is the tree's man (`ok:name-untagged`).

## Names with no name key (for `sources/people.yaml`; the brief bars this run from editing `sources/`)

Chinese, polity prc: Zhang Su 张苏; Huang Oudong 黄欧东; Yuan Zhen 袁振; Shi Liang 史良; Di Zicai 狄子才; Song Chuan 宋川; Zhang Xiruo 张奚若; Zhao Boping 赵伯平; Zhang Jie 张杰; Meng Ying 孟英; Wu Qing 吴青; Yang Xiandong 杨显东; Shi Lide 史立德; Gong Dafei 宫达非; Li Menghua 李梦华; Han Su-dong 韩秀东 (dprk); Li Dequan 李德全; Wei Chuantong 魏传统; Zhang Zhixiang 张致祥; Wei Zhenwu 魏震五; Chen Weiji 陈维稷; Zhang Zhirang 张志让; Wang Weigang 王维纲; Wu Xinyu 武新宇; Zhang Youyu 张友渔; Shen Zijiu 沈兹九; Zhu Lin 朱霖; Li Bingquan 李炳泉; Yang Ji 杨骥; Yang Hansheng 阳翰笙; Zhou Erfu 周而复; Xie Bingxin 谢冰心; Nan Hanchen 南汉宸; Huang Jieran 黄玠然; Burhan 包尔汉; Awang Jiacuo 阿旺嘉错; Kalazang 噶喇藏; Juzan 巨赞; Zhou Shujia 周叔迦; Xu Guangxiao 徐光霄; Zhu Ziqi 朱子奇; Ke Zhengping 柯正平; Liang Pei 梁培; Tan Liming 谭立明; Luo Boxin 罗柏心; Wang Kuancheng 王宽诚; Liang Weilin 梁威林; Chen Pishi 陈丕士; the ambassadors Xie Kexi 谢克西, Hao Ting 郝汀, Zhang Shijie 张世杰, Zhang Yue 张越, He Ying 何英, Gu Xiaobo 谷小波, Lai Yali 赖亚力, Yang Qiliang 杨琪良, Zhong Xidong 仲曦东, and the chargés Li Qiangfen 李强奋, Chen Zhaoyuan 陈肇沅, Shi Gu 施谷.

Foreign: Behar Shtylla 贝哈尔·什图拉 (al); Dugersuren 杜格尔苏伦 (mn); William Gopallawa 威廉·高伯拉瓦 (lk); Leimena 莱梅纳, Abdulgani 阿卜杜加尼, Saleh 萨勒, Arudji Kartawinata 阿鲁季·卡塔威纳塔 (id); Nhiek Tioulong 涅·刁龙 (kh); Ali Ahmad Popal 阿里·艾哈迈德·波帕尔, Shah Wali Khan 沙阿·华利汗 (af); Prince Basundhara 巴松德拉, Surya Bahadur Thapa 苏里雅·巴哈杜尔·塔帕 (np); U Thi Han 吴蒂汉 (bu); Aziz Ahmed 阿齐兹·艾哈迈德 (pk); Hassan al-Amri 哈桑·阿姆里, Abdul Latif Dayfallah 阿卜杜勒·拉蒂夫·德伊法拉 (ye); Pandit Sundarlal 森德拉尔 (in); Yusuf Sibai 优素福·西巴伊 (uar); Ibrahim Abboud is tagged; Allal al-Fassi 法西 (ma); Alexandru Drăghici 亚历山德鲁·德勒吉奇, Ştefan Voitec 斯捷凡·沃伊捷克, Avram Bunaciu 阿夫拉姆·布纳丘, Eduard Mezincescu 爱德华·米辛契斯库 (ro); Zdeněk Fierlinger 费林格, Císař 契萨尔 (cs); Kuznetsov 库兹涅佐夫 (ussr); Wirjono Prodjodikoro 维尔约诺·普罗佐迪科罗 (id); Inoue Yasushi 井上靖, Saionji Kinkazu 西园寺公一, Onishi Ryokei 大西良庆 (jp); Camille Gouzée and Marcel Demaret (be); Pino Santos 皮诺·桑托斯 (cu).

Names the paper gives only in characters, written as quoted pinyin with a Check (R59.5): "Xinji Pulatuodihaer" 辛吉·普拉托迪哈尔; "Sufulei Youshufu" 苏弗雷·尤淑夫; "Kezhangjiji" 科章吉济; "Bengjiaming Annan Bendumu" 本贾明·安南·本顿姆; "Midumen" 米杜门; "Duoli" 多里; "Sushanduo Dituopuluozuo" 苏山多·蒂托普罗佐; "Luyisi Gemaisi Wanguimei" 路易斯·戈麦斯·万圭梅, "Nigulasi Peileisi" 尼古拉斯·佩雷斯 and "Likaduo Malin Gangsalaisi" 理卡多·马林·冈萨雷斯; "Yang Wenpiao" 杨文漂, "Ruan Dai" 阮代 and "Ruan Jun" 阮筠 (Vietnamese names); "Jingang Xiuyi" 金刚秀一 and "Andeng Gengsheng" 安藤更生 (Japanese names, read from the kanji by pinyin); "Fang Fengsawan" 方·丰萨万 (Laos). The Brazilian "General Laite" 莱特将军 is written the same way.

## Works with no card

None. The patch cites `w.renmin-ribao`.

## Defaults taken (for `notes/minor-rulings.md`)

- Each embassy's reception, each message, each of the Peking audiences and banquets is its own entry (R17), though several share one dispatch. A dispatch of twenty receptions is twenty entries.
- A reception whose day the dispatch gives only as one of two, Sept. 30 or Oct. 1: dated Sept. 30 with `when: Sept. 30 or Oct. 1`.
- The National Day messages are dated by the date line each prints, not by the paper's day.
- The Algerian talks and the Pakistani dinner keep "Made public: 1993" (above).
- *Pravda*'s and *Krasnaya Zvezda*'s articles are entered from the paper's account of them; the articles were not read, and the Checks say so. They have no order between them.

## Not done; where the next reader starts

- The issue of Oct. 4, 1963 is done, whole. **The next reader starts at Oct. 5, 1963, p. 1** (six pages; the Zhou and Chen talks with the Algerian delegation, the founding of the China–Japan Friendship Association, Mao, Liu, Zhou and Zhu De with the minority groups' and PLA delegations, Peng Zhen and the technical cooperation activists, Zhou's gift of the film of *Dream of the Red Chamber* to Kim Il Sung, the Pakistani delegation, He Long and the Guinean table-tennis team, Guo Moruo and the Japanese delegations, Tan Zhenlin and the Pakistani engineers; p. 2, the National Day rallies and the Sino-Japanese friendship meeting speeches, Nan Hanchen's reception for the Japanese industrial exhibition, the Jianzhen memorial; p. 3, Aidit's interview; p. 4, the embassies' receptions in Europe; p. 5, the Algerian decrees and Ben Bella's dismissal of Hadj, the army's rally for the Algerian military delegation, the Cuban ambassador's reception, the Czechoslovak army's anniversary; p. 6, the poems). Oct. 6 to 31, 1963 follow.
- On the Oct. 4 issue: the Chen Yi photograph of Oct. 1 (the trade-union delegations, p. 4) bears on the tree's `cal.1963-10-01.china-leadership-13`, which run 4's patch edits. A cite of that page waits for the merge of run 4.
- Not reached, still waiting for a Sonnet reader, from the audit's list: the rest of Oct. 1 to 3, 1963 (the cites on run 4's entries); May 1964 (the Oct. 1964 items), Sept. 25 to Oct. 3, 1964 and Nov. 16, 1964 as the audit lists them; the DRV trade unions' communique of Mar. 12, 1964 (try pp. 4 and 5); the *PLA Daily* editorial of Nov. 18, 1964; Nie Rongzhen and the Tirana University delegation and Chen Pixian's banquet, Mar. 12, 1964, 3. This run read none of them.

## R59 check

1. Nothing was passed over on a ground R18 does not give. Every item of the four pages is an entry or a cite on an entry.
2. Room: the run stopped at the end of an issue; the pages left are named above.
3. Each item was searched for in the tree by name and date range before it was written. The tree held the Algerian talks, the Pakistani dinner, the sports delegation, Chen Yi's banquet and game, Peng Zhen's departure with the delegation (all cited); it did not hold the rest.
4. One act an entry: arrival, rally and banquet of the Lukman visit are three; the service and the reception for the Buddhist delegation are two; a luncheon and a later audience are two.
5. Foreign names the paper gives in characters only are quoted pinyin with a Check; Latin forms are used where the tree already has them or the office-holder is certain from the page (the ministers, premiers and party heads named by office).
6. Tags: searched `sources/people.yaml` and the tree's tags for each name; the persons with none are listed above. `ok:name-untagged` is on the Belgian Communist message and the Karachi reception, each of which names a person with no key.
7. `Names:` lists the tagged persons of each line; one `Names:` sentence.
8. Duplicates: see "For the merger".
9. Pinpoints: the printed page of the issue.
10. Places: acts of the Center have no seat set; Peking is set where the paper's dateline gives it; the Indian aircraft entry has no place.
11. "Made public": none added.
12. The span: all dates are within Jan. 6, 1960 to Jan. 19, 1970.

## For the merger

- Merge after run 4's patch. Bases: none; the patch has no `edit`.
- Same-day warnings ("one event?", "a duplicate of?"): `--take keep` for each. None is a duplicate. The nearest are the tree's `cal.1963-10-03.china-leadership-6` (Peng Zhen with the delegation from Peking) and this patch's arrival at Shenyang, the same journey from its two ends; and run 4's Oct. 1 and 2 entries of the embassies' and the trade unions' receptions, which are other days' events.
- Entries tagged `ok:` for a warning: `ok:fields-time` (the Anshan rally), `ok:fields-place` (the Indian aircraft; the Japanese Communist Party's message, which names the Moscow Declaration), `ok:polity-tag` (the women's delegations; the Belgian unionists), `ok:name-untagged` (the Brussels federation's message, Karachi, Zhang Xiruo's banquet).
