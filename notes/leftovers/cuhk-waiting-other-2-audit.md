# Audit of run waiting-other-2 (Opus, Dec. 10, 2026)

Patch `inbox/2026-12-10-cuhk-waiting-other-2.yaml`, corrected in place. `patch-check`: 0 errors, 76 warnings, all of the kinds listed under "For the merger". The patch now holds 40 new entries, 57 `add-words`, 56 `names`, 52 `edit`, 4 `check`, 1 `cite` and 1 `follows`. Ledger: two new ids claimed (`cal.1962-10-06.china-united-front-2`, `cal.1964-11-16.china-army`); one claim released (`cal.1963-09-03.china-zhou-foreign`, a duplicate). The dating TSV, `notes/nyt/dating-2026-12-10-cuhk-waiting-other-2.tsv`, has the time words the reader left out, and rows for the new and moved ops.

## What was read

- Every *Renmin ribao* page the patch cites, 69 pages, read again at cn.govopendata.com. Every article the patch enters or cites was checked against its op.
- The tree's entries the patch touches (`./bib show`), and the tree's entries of the same days (`./bib ledger find`), to look for duplicates.
- Nothing else. No page or record the reader did not read was read to settle anything. The one name found outside the pages (Hoàng Bắc) comes from an entry already in the tree.

## The two disagreements

- **The Cambodian delegation at Guangzhou: Mar. 11, 1964.** Xinhua's Guangzhou dispatch of the 11th says the plane came "this afternoon" and landed at 5:20 p.m. Huang Yongsheng's welcome banquet was the same evening, on the same page. The reader had cited that banquet to the next day's paper; the cite now names the right page. Huang's farewell banquet was the evening of Mar. 12 (Mar. 14, p. 1). That is the banquet the last audit's note meant, so it does not move the arrival. The Hanoi stop was the same day, and the Guangzhou arrival now follows it.
- **Luo Ronghuan's cremation: kept on Dec. 18, 1963, with a Check on both entries.** Xinhua's dispatch of the 18th says the body was cremated "today". Yang Shangkun's diary has the body taken to the crematorium at 5:30 p.m. on the 17th. Neither record settles it.
- The reader's cremation entry also held the arrival of the ashes at the Cultural Palace. That act is already in the tree (`cal.1963-12-18.china-leadership-3`, Yang there at 9 p.m.). Its sentence is moved there as `add-words`, so the new entry holds only the cremation and the farewell at the crematorium.

## The time words: the form used

- No additive op carries a "The words:" sentence. `check` needs "Check:", and `primary` needs a link and puts its sentence first.
- So each existing entry the paper times takes an `edit` with its `base`. The edit sets `n` with "The words: 今晚 (Feb. 15, 1963, 1)." before "Names:". Where the note already has a "The words:" sentence, the new words are joined to it after a semicolon. Where the paper gives an hour, the edit also sets `time` and takes out the old range; where it gives only a part of the day and the entry has no time, it sets the range.
- Each edit stands before the additive ops on its entry, so it applies first. This is the form the last audit used for `cal.1964-10-11.china-leadership-8`.
- `patch-check` warns "sets only n" on each of these edits. The warning is expected: no additive op can do it.
- Hours set from the paper: Sept. 30, 1962, 7:20 p.m.; Oct. 1, 1962, 10 a.m.; Dec. 31, 1962, noon and 6:40 p.m.; Jan. 3, 1963, 4 p.m.; Jan. 5, 1963, 9:20 a.m.; Feb. 12, 1963, 12:45 and 7:30 p.m.; Feb. 14, 1963, 3:15 p.m.; Feb. 15, 1963, 4:20 p.m.; Sept. 3, 1963, 9 p.m.; Sept. 30, 1963, 10:50 a.m. and 7 p.m.; Dec. 23, 1963, 2:30 p.m.; Mar. 15, 1964, 4 p.m.; May 1, 1964, 10:30 a.m.; May 16, 1964, 6 p.m.; May 18, 1964, 3:20 p.m.

## Duplicates and one act per entry (R17)

- **Sept. 3, 1963: struck as a duplicate.** The reader's entry of Zhou receiving the team heads is the tree's `cal.1963-09-03.china-leadership-3`. The new entry is gone and its claim released. The leaders the paper names there go onto the tree's entry as `add-words`.
- **Oct. 6, 1962: split.** Li Weihan, Chen Shutong and Lin Feng's reception of the minorities' heads, and the evening the NPC office gave afterward, are two acts. The evening is the new entry `cal.1962-10-06.china-united-front-2`, which follows the reception.
- **Nov. 16, 1964: moved.** The reader added to Peng Zhen's reception of the militia delegates that Lin Biao, He Long and Xu Xiangqian gave instructions and Peng and Luo reported. Those were acts of the conference, not of the reception, and Luo is not named at the reception. They are now the new entry `cal.1964-11-16.china-army`, "By Nov. 16", since the paper says the conference was held "lately". The reception keeps only the leaders the paper names there.
- **May 1, 1964: rewritten.** The paper has Liu, Zhu and Zhou at the Cultural Palace at 10:30 a.m., with Peng Zhen. That is the tree's `cal.1964-05-01.china-leadership-9`, which now takes the hour and Peng. The reader's new entry now holds only the other leaders going each his own way to four parks. It overlaps the tree's entries of Yang, Deng and He Long at Beihai and Jingshan, and of Chen Yi at the Summer Palace. It is kept as the paper's account, with a "See" to both.
- **Feb. 12, 1963, for the session.** The tree's line holds two acts: Sihanouk's arrival, and Liu's meeting with him that evening. This audit adds the landing hour but does not split the tree's entry.
- **May 16, 1964, for the session.** The tree's `cal.1964-05-16.china-leadership` spans Abboud's whole visit, May 16–20. The new entries of May 16 (the meeting and the banquet) are separate acts.
- The other new entries each hold one act.

## Errors of fact corrected (R59)

- Jan. 1, 1964: Zhu Ming was a lieutenant general and former political commissar of the Signal Corps, not a vice-minister of communications. He Long and Luo head the list of his funeral committee; the paper does not call them its heads. The Check is gone.
- Jan. 4, 1963 (tree line): the Burmese reception was at the Peking Hotel, not the embassy. An `edit` with `kind: correct`, and a cite on the corrected words.
- Jan. 5, 1963: 9:20 a.m. is when they reached the airport, not when they left. "In the cold" is dropped.
- Feb. 8, 1963: the words about sharing life and death were Luo's, not "Kim and Luo". Kim's backing of China on Taiwan and India is added.
- Feb. 13, 1963: the "China–Cambodia Friendship Association", not "Cambodia–China"; the opera is named.
- Feb. 15, 1963: the games were table tennis, volleyball and basketball. The tree's line says "a basketball exhibition", so a Check is added.
- Feb. 18, 1963: He Long's speech now names the two decisions he condemned (the Olympic committee's bar on Indonesia; the Asian Table Tennis Federation's admission of Taiwan at Manila). The reception was at the Peking Hotel; Lin Feng was there.
- Feb. 22 and 23, 1963 (Moscow): the Check on the day is struck, because the page gives Feb. 22. The tags `polity:prc` and `also: china-polemic` are dropped, since no Chinese actor appears. The Central Committee secretary is written "Jituofu" 季托夫 with a Check, not "Titov", and is not tagged: the key `titov-gherman` is the cosmonaut.
- Oct. 28, 1962: Liu Ningyi and Yang Mingxuan also spoke, with the Cuban chargé.
- Oct. 25, 1962: "in full" is dropped, and so is what the line already said. Jong backed a negotiated settlement with India; the reader's "backs it against India" went beyond the page.
- Nov. 4, 1962: "Yi" had nothing in the line to point back to; he is now named as the delegation's head. Chen Shutong was there, and Zhou also backed Castro's five demands.
- July 21, 1963: Chen Yi is already in the tree's line, so he is not added again.
- Sept. 3, 1963: the closing began at 9 p.m.; Li Tianyou gave the cups and Liu Zhijian the closing speech.
- Sept. 14, 1963: the students were held in Trans-Baikal on Sept. 9 (five) and at Naushki on Sept. 10 (two). Xiao Hua and Zhang Zongxun sat in.
- Sept. 30, 1963: the Algerian military delegation landed at 10:50 a.m. More than 1,800 foreign guests came to the National Day reception, and Mao and the others came before it ended.
- Dec. 23, 1963: Yang Shangkun was named twice at Peng's banquet; Guo Moruo, Chen Shutong and Lin Feng are added.
- Feb. 8, 1964: the title is "model of love for the people", given after Xie Chen's death, by order of the Defense Ministry; Yang Yong read the order. The Check on the day is gone: the dispatch says the 8th.
- Mar. 11–13, 1964: the plant is 兴华, not 星华; Wen Yucheng is 温玉成, not 文玉成. The commune and plant are placed, and the Check is gone.
- Mar. 19, 1964: Ouyang Hai gave his life to save a train, not to stop one. The paper says the inscriptions were written "lately" (最近).
- Apr. 17, 1964: Zhu Huizhao was an air force lieutenant general and former head of civil aviation; the Check is gone.
- May 6, 1964: the paper gives May 6 and 7, so `when` is "May 6–7".
- May 10, 1964: the paper names Zhou, He Long, Lu Dingyi, Nie Rongzhen and Luo at the closing. The tree's line, from Teiwes, also has Liu, Zhu and Deng; a Check is added. The add-words now give the closing's place and figures instead of repeating the names.
- May 16, 1964: the banquet's hour is exact, so `time_approx` is dropped; the Check on Sudanese ministers the line does not name is dropped.
- Oct. 11, 1964: the exhibition and the museum are named as the paper names them; the arrival follows the tree's send-off at Peking.
- Nov. 10, 1964: the exhibition was on how the three soldiers studied Mao's works; the Check is gone.
- Nov. 14, 1964: Chen Yi is not on the page; Liu, Zhu and Deng are already in the tree's line. The add-words now name the others at the airport and those who came back with Zhou.
- Burhan is written "Burhan 包尔汉", as the tree writes him, not "Burhan Shahidi". Characters are added at the first mention of each Chinese name in the add-words.

## Names

- 黄北, the DRV chargé (Dec. 19, 1963): Hoàng Bắc. The tree's entry of Feb. 9, 1965 gives this form from the editors' note to Yang's diary (II, 508); the new entry cites it.
- 文进勇 and 双豪 (Dec. 22, 1963): Văn Tiến Dũng and Song Hào, known by their offices, and tagged. 黄文泰 (Mar. 11, 1964): Hoàng Văn Thái, tagged.
- Not found in any record read: the Cuban chargé "Peideluosu" 佩德罗苏 (the tree's entry of Oct. 26, 1962 gives the longer form 雷希诺·佩德罗苏·阿尔达玛 in characters only); the CPSU secretary "Jituofu" 季托夫; the Cambodian chargé Jin Song 金宋 (written as the tree writes him); the DRV attaché "Chen Yujian" 陈玉坚; the DRV Vice Foreign Minister "Huang Wenjin" 黄文进. Each keeps its Check.
- For the session, not from a record: 季托夫 is probably Vitaly Titov, a Central Committee secretary in 1962–65, and 黄文进 may be Hoàng Văn Tiến. Neither is in the patch.

## For the merger

- Merge order: this patch alone. No other patch in `inbox/` touches its entries. The run waiting-other-3 (`inbox/2026-12-10-cuhk-waiting-other-3.yaml`) adds the same words to `cal.1964-01-02.china-leadership-6` and `cal.1964-10-25.china-leadership-6`, so this patch's ops on those two entries were taken out. For that run's audit: Chen Yi was in Albania on Jan. 2, 1964 and is not at the Cuban reception. The page names Liu, Deng, Peng Zhen, Li Fuchun, He Long, Kang Sheng, Luo, Guo Moruo and Chen Shutong.
- Bases (the `edit` ops; refresh from `./bib show` if anything merges first): 1962-09-15 2a2acc88; 1962-09-30-2 f94444e7; 1962-10-01 (china) d38d45e7; 1962-10-28 (china) 37c4ebbf; 1962-11-04 4ccc7f4d; 1962-11-04-2 25c1427d; 1962-11-05-4 74a16058; 1962-12-31-2 4a6ffe5f; 1962-12-31-3 3fcbccb3; 1963-01-03-3 7e86d7c6; 1963-01-03-4 df69900f; 1963-01-04-3 ff155258; 1963-01-04-4 debcf80c; 1963-01-05-4 f0aa0cbb; 1963-02-12 8fc69763; 1963-02-12-2 84d25d13; 1963-02-13-4 ed91923a; 1963-02-14 3504e39e; 1963-02-14-2 69160193; 1963-02-15 c0189450; 1963-02-15-5 dcaed415; 1963-02-15-6 1a3fbcbb; 1963-02-18-2 51055468; 1963-02-18-3 646481d0; 1963-04-30-5 498c08e3; 1963-05-06-7 c281ae6d; 1963-07-21 01bcd2c3; 1963-09-03-3 f18433bd; 1963-09-09-2 279c01d9; 1963-09-14-2 f68770d0; 1963-09-28-2 ab542ae7; 1963-09-30-7 015bbcd2; 1963-09-30-8 8073de1b; 1963-12-03-4 1ec3fd5e; 1963-12-18-3 d5f83bcd; 1963-12-23-8 3bf64c45; 1963-12-23-10 283c72b9; 1964-01-05-3 c1e2182b; 1964-03-15 fd836572; 1964-04-30-6 18895403; 1964-05-01-9 ea493c08; 1964-05-10-10 a3302742; 1964-05-16-3 67e37f11; 1964-05-18-9 aac79502; 1964-07-14 479ee843; 1964-09-30 b04a07d6; 1964-10-01 37b5be3d; 1964-10-02-2 c90e0228; 1964-11-14 80cf101e; 1964-11-16-10 f58f4d61; 1964-12-20-3 2f74bcdd; 1964-12-31-14 f99c148a. All ids are `cal.<date>.china-leadership[-n]`, except 1962-10-01 and 1962-10-28, which are `.china`.
- Same-day warnings: `--take keep` for every one. None is a duplicate: 1962-10-06 united-front and -2; 1963-02-13 china-foreign; 1963-02-22 soviet-union-2; 1963-09-03 china-army and -2; 1963-09-30 china-army, -2, -3; 1963-12-19 china-leadership-9, -10; 1963-12-23 china-leadership-17; 1964-01-04 china-foreign; 1964-02-08 china-army; 1964-03-11 china-army, -2; 1964-03-12 china-army, -2; 1964-03-13 china-army-4; 1964-05-01 china-leadership-11; 1964-05-16 china-leadership-8, -9; 1964-10-11 china-army, -2, -3.
- One `name-untagged` warning is left on purpose: Li Da 李达 on `cal.1963-09-03.china-leadership-3`. The key `li-da` may be the philosopher of that name, not the general.

## Persons with no name key (for `sources/people.yaml`)

- Jong Bong-gu (DPRK chargé, 1962), polity dprk.
- Burhan 包尔汉, prc.
- Yang Mingxuan 杨明轩, prc.
- Li Jukui 李聚奎, prc.
- Yi Chu-yŏn (DPRK trade delegation, 1962), dprk.
- Zeng Sheng 曾生, Pan Zhenwu 潘振武, prc.
- Wang Yiping 王一平, Li Guangren 李广仁, Rao Zijian 饶子健, prc.
- Zhu Huizhao 朱辉照, Xie Chen 谢臣, Ouyang Hai 欧阳海, prc.
- Li Menghua 李梦华, Zhao Zhenghong 赵正洪, prc.
- Liang Biye 梁必业, Chen Hao 陈皓, prc.
- Liao Chujiang 廖初江, Feng Fusheng 丰福生, Huang Zushi 黄祖示, prc.
- Chadli Bendjedid, Algeria.
- Hoàng Bắc 黄北, drv.
- Zeng Yongquan 曾涌泉 now has a key; the patch tags him.

## Works with no card

- None. The patch cites only `w.renmin-ribao` and, for one name, `w.yang-shangkun-riji`. This audit did not read the book's notes for these paragraphs.

## Waiting for a Sonnet reader

Items on the pages this patch cites that no op enters. Check the tree first with `./bib ledger find`.

- Sept. 9 and 10, 1963: the Soviet frontier authorities hold and expel the Chinese students (Sept. 15, 1963, 1).
- Sept. 29, 1963: the Algerian military delegation reaches Guangzhou and passes Wuhan (Oct. 1, 1963, 4).
- Sept. 9, 1963: Robert F. Williams at the reception (Sept. 10, 1963, 1).
- Dec. 17 and 18, 1963: the condolence cables from the Korean and Vietnamese parties, Nosaka, Choe Yong-gon, Trường Chinh and the Soviet Presidium (Dec. 20, 1963, 1).
- Dec. 19, 1963: Liu Bocheng, He Long, Nie Rongzhen, Luo Ruiqing and others at Luo Ronghuan's bier (Dec. 20, 1963, 1), if the tree's `cal.1963-12-19.china-leadership-8` does not hold them.
- Mar. 7 and 11, 1964: Souvanna Phouma ends his visit to Cambodia with a joint communiqué; the DRV trade unions' communiqué (Mar. 12, 1964, 3).
- Mar. 11, 1964: the anti-American demonstration at Phnom Penh, and the *Renmin ribao* editorial of Mar. 13 welcoming Lon Nol (Mar. 13, 1964, 3).
- May 1, 1964: the CPPCC's May Day meeting in the morning, and the foreign delegations' day (May 2, 1964, 1).
- Nov. 16, 1964: Lin Biao's order commending the air force unit that shot down the drone (Nov. 17, 1964, 1).
- By Nov. 17, 1964: the Hunan militia contest at Changsha, Ye Jianying there (Nov. 18, 1964, 1).
- Dec. 1964: Dong Biwu's banquet for Choe Yong-gon (Dec. 21, 1964, 1).
- The reader's own "Not done" list stays as it is. The run waiting-other-3 is reading it now.
