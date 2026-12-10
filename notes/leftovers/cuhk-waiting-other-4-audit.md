# Audit of run waiting-other-4 (Opus, Dec. 10, 2026)

Patch `inbox/2026-12-10-cuhk-waiting-other-4.yaml`, corrected in place. `patch-check`: 0 errors, 170 warnings, of the kinds listed under "For the merger". The patch now holds 98 new entries, 27 `cite`, 24 `edit`, 23 `add-words`, 20 `names`, 9 `follows` and 6 `check`. The dating file `notes/nyt/dating-2026-12-10-cuhk-waiting-other-4.tsv` has a row for each new or renamed entry.

Ledger: twelve ids claimed for the new entries (`cal.1963-10-01.china-foreign-6`, `-7`; `cal.1963-10-02.china-foreign-8`; `cal.1963-09-30.china-propaganda-2`; `cal.1964-05-09.china-foreign-3`, `-4`, `-5`; `cal.1964-09-27.china-army-5`; `cal.1964-11-16.china-army-4`; `cal.1964-03-11.cambodia`; `cal.1964-03-07.laos`, `-2`). Three claims dropped: `cal.1964-03-11.china-foreign`, `cal.1964-03-07.china-foreign` (both renamed to their threads) and `cal.1964-09-30.china-mao-foreign` (folded into the tree's entry).

## What was read

- Every *Renmin ribao* page the patch cites, read again at cn.govopendata.com: Sept. 10 and 15, 1963, 1; Oct. 1, 1963, 2, 4 and 5; Oct. 2, 1963, 1, 2 and 3; Oct. 3, 1963, 1, 2 and 3; Dec. 20, 1963, 1; Mar. 12, 1964, 3; Mar. 13, 1964, 3; Apr. 19, 1964, 3; May 2, 1964, 1; May 10 and 11, 1964, 1 and 3; June 13, 1964, 3; July 15, 1964, 1; Sept. 28, 1964, 4; Sept. 29, 1964, 2, 5 and 6; Sept. 30, 1964, 5; Oct. 1, 1964, 1, 3 and 8; Oct. 2, 1964, 1 and 2; Oct. 3, 1964, 4 and 5; Oct. 4, 1964, 4; Oct. 25, 1964, 5; Nov. 17, 1964, 1; Nov. 18, 1964, 1 and 3; Dec. 21, 1964, 1.
- The tree's entries the patch touches (`./bib show`, each base taken fresh), and the tree's entries of the same days, to look for duplicates.
- The day order of Sept. 27 to Oct. 2, 1964 (`tools/times/day_order.py`), read together with the patch's new entries. `leaveouts.py` was run on the reader's note.
- No page the reader did not read was read to settle anything.

## Dates taken from reports

- **Mao and the Burundi delegation, "By May 9".** The dispatch of the 9th gives no day and no place. The reader set Peking. The delegation was at Shanghai until the morning of May 8, then at Hangzhou until the afternoon of May 9; Mao was at Shanghai on May 9. The place is taken out, and the Check names the day and the place with that evidence. The forward "See" to May 10 is taken out.
- **Mao and the Kenyan delegation, "By May 10".** Kept. The Check now says the dispatch of the 10th gives neither day nor place, that the Chen Yi chronology (1028) enters it under May 10 with no hour or place, and where the delegation and Mao were.
- **The Laos–Cambodia communique, "By Mar. 7".** The paper's dispatch from Vientiane of Mar. 7 says Souvanna Phouma came home that afternoon, and that the communique was signed before he left Cambodia. The reader had the signing and the return in one entry. They are now two: the signing, "By Mar. 7", with no place and a Check on day and place; and the return to Vientiane that afternoon, which follows it.
- **The obstacle event, by "tomorrow".** The paper of Sept. 29, 1964, 6 sets the event for "tomorrow" in a dispatch of the 28th, and the paper of Oct. 3, 1964, 5 says the meet ran Sept. 27 to 29. No report of the event itself was found. The entry is dated Sept. 29, with both cites and a Check. The line keeps only what the pages bear.
- **The Nepalese delegation and He Long, by "yesterday".** A dispatch of Sept. 30 says "yesterday"; Sept. 29 is right. Kept, with the Check.
- **The Kaifeng visit of the Congolese delegation.** The reader dated it "By Sept. 27" and wrote in the line that the paper reports it before the Zhengzhou visit. That sentence is out of the line. The Check now gives the bounds: the delegation left Luoyang for Kaifeng on the afternoon of Sept. 25 (Sept. 28, 1964, 4), and was at Zhengzhou on the evening of Sept. 27.
- **"By Sept. 30", the minority delegations at Peking.** "By Sept. 30" is in `when`, and is taken out of `c` (R15a).
- **The Hunan militia contest, Oct. or Nov.** The tree's entry is under Oct. 1964, from the nianpu. The paper reports the contest as lately held, in a dispatch of Nov. 17. The month stays, with the reader's Check. The reader's added words are reworded to the page.
- **The minority groups' reception, May 8 or 9.** Deng's chronology has May 8; Zhu De's chronology and the paper have May 9. The entry stays on May 8, with the reader's Check. This is a default, recorded below. The added words are reworded to drop "by the paper's dispatch of the 9th", and Kang Sheng, whom the page names, is added.
- **Zhou's banquet for Son Sann, Oct. 1, 1963: 5 p.m. or "tonight".** The Zhou chronology of foreign affairs gives 5 p.m.; the paper says 今晚. Both may be true of one banquet. The tree's time stays, with the reader's Check.

## Time words

- The U.S. intrusions of Oct. 1 and 2, 1963 now carry the hours the Foreign Ministry gave, as time ranges with `range_basis: record`: the warship off the Changshan Islands, Oct. 1, 11:28 a.m. to 2:42 p.m.; the aircraft over the Xisha Islands, Oct. 1, 1:38 to 2:06 p.m.; the warship again, Oct. 2, 11:24 a.m. to 2:36 p.m.
- The Phnom Penh march of Mar. 11, 1964: about 9 a.m. to noon, in Phnom Penh time, from 清晨, 九时左右 and 中午.
- Chen Yi at the airport for the Burmese delegation, Sept. 28, 1964: the page gives 5:40 p.m. (下午五时四十分). An `edit` on the tree's entry sets the time, the place (Peking) and the words, and stands before the reader's `cite` and `add-words` on that entry.
- The Burundi delegation, May 9, 1964: the morning visit at Hangzhou and the afternoon flight to Peking are now two entries, each with its part of the day.
- The Korean technical delegation, May 9, 1964: the signing and Li Fuchun's reception in the afternoon, Mei Yi's banquet in the evening.
- The Oct. 2, 1963 reception (`cal.1963-10-02.china-leadership-2`): the `edit` now says "The time is the first day's", since the entry spans two days.
- The `edit` on the Bandung rally entry (`cal.1964-04-18.china-leadership`) had the dispatch's dateline among "The words"; it is taken out.

## Duplicates and one act per entry (R17)

- **Folded into the tree:** the reader's `cal.1964-09-30.china-mao-foreign`, Mao and the leaders receiving the military delegations. That is one of the five sittings of the day, which the tree already has in `cal.1964-09-30.china-leadership`. The reader's added words there are reworded to name all five sittings and who sat at each, from the page.
- **The tree's entry split, by `edit` (kind correct):** `cal.1964-09-30.china-leadership` held both the day's sittings with the foreign guests and the evening reception. The paper reports the reception apart, at 8 p.m. in the banquet hall of the Great Hall of the People. The tree's entry keeps the sittings, its morning time and the sources for them. The reception is the reader's `cal.1964-09-30.china-center`, which now takes the reception's sources from the tree's entry (the Zhou foreign-affairs chronology, 418; the Liu chronology; the 2001 foreign-affairs chronology, 365; and the reception parts of the Deng, Chen Yi and Zhu De chronologies). The tree's entry gains a Check on the hour: the foreign-affairs chronology gives the morning, but the paper's second sitting took in Prince Moulay Abdallah and Souphanouvong, who landed in the afternoon.
- **Split, the intrusions and the warnings:** the reader had each of the 262nd and 263rd warnings in one entry with the intrusions it answers. As the tree does elsewhere, each intrusion is its own entry ("Peking says"), and the warning, at Peking, follows them.
- **Split:** Tan Zhenlin and Lu Dingyi received the *Nhân Dân* delegation one after the other (先后). Two acts, two entries; Lu's follows Tan's.
- **Split:** the Congolese delegation's tour of Zhengzhou (By Sept. 27) and its flight back to Peking early on Sept. 28.
- **Split:** the Korean technical agreement's signing, Li Fuchun's reception of the delegation, and Mei Yi's farewell banquet, May 9, 1964. The banquet follows the signing. The page does not say whether the reception came before or after the signing, so no order is set between them.
- **Split:** Yang Yong's delegation back at Algiers on Nov. 16, 1964, from Constantine, Annaba, Batna and Sétif, is its own entry. Zbiri's banquet that evening follows it. The reader had the return in the Nov. 17 entry on Boumediene.
- **The six condolence cables for Luo Ronghuan** are six acts by six senders, on two days. They are rightly six entries.
- **The army championship of Sept. 27 to Oct. 2, 1964** is rightly several entries: the opening and the first event, the leaders' reception, the second event, the third, the closing, Luo Ruiqing's reception and the Defense Ministry's banquet. Each is a separate act on its own day or at its own hour.
- Every same-day warning was checked against the tree's entries of that day. None is a duplicate. The nearest are these, all distinct: Zhou's noon reception and luncheon for the Burundi delegation (tree, May 10) and Li Weihan's farewell banquet that evening (patch); Zhu De and the Swedish "Torch" youth delegation (tree, Oct. 2, 1964) and Deng Xiaoping's reception of five youth delegations (patch); Zhou and Chen Yi's talks with Odinga (patch) and Zhou at the signing and at the Kenyan ambassador's dinner (tree).
- **A lead, not acted on:** the tree's `cal.1963-09-30.china-leadership-2` holds two sittings, Zhou with the Algerian delegation at 2 p.m. and with Son Sann at 5:30 p.m. It is left as it is; it is listed here for a later split.

## Errors of fact corrected

- Li Weihan's banquet for the Burundi delegation: the reader gave Li the call for all Asian and African states to back one another until the roots of imperialism and colonialism are pulled out. The page gives it to the Assembly's president. Li spoke of the seed of friendship and of China's backing of the African peoples. Chen Qiyuan 陈其瑗, whom the page names, is added.
- The Phnom Penh march is a Cambodian act, not a Chinese one. It is now `cal.1964-03-11.cambodia`, in the thread `cambodia`, with the count (over 300,000, by Cambodian national radio), the gathering near the Golden Pagoda, Norodom Boulevard, the U.S. embassy and Information Service, and the British embassy, as the page gives them.
- The commentator's article of Mar. 13, 1964 is rewritten to the page: its title, Lon Nol's delegation invited by Luo Ruiqing, and its recall of the statement of Nov. 21, 1963. The reader's "arrives that day" is not on the page and is taken out.
- The Burundi delegation, May 8, 1964: it was seen off at Shanghai first and then arrived at Hangzhou; the line is put in that order.
- Bhashani's role and Sirik Matak's party: the reader's "The paper names ..." and "The paper reports ..." are reworded as plain statements of what happened.
- The Bandung rally: "the preparatory meeting at Djakarta" is "in Indonesia", as the page has it; "The paper prints the speech in full" is out; Afghanistan's ambassador Miskinyar spoke for the diplomatic corps, and is added.
- The July 14, 1964 rally on the U-2: the line now gives the 1,500 present, those who spoke and for whom, and those at the rally, as the page gives them.
- Chen Yi at the airport, Sept. 28, 1964: the reader wrote "Chen Yi receives at 5:40". The page says the plane landed at 5:40. "The Burmese delegation had stopped at Kunming that morning" is out of that line; the Kunming stop is its own entry, which the arrival now follows.
- The Pakistani and Nepalese arrival: "in the guests' same plane" is reworded: the two delegations came on one plane.
- The Hunan militia contest: the line now gives over 400 militia, picked from communes, factories, mines, schools and offices, twelve events, and Li Meirong 李美蓉 first in the women's basic rifle event.
- "Made public" is taken out of two tree entries, because the paper reported the act the next day: Mao and Robert F. Williams, Oct. 1, 1963 (2001), and the shooting down of the pilotless plane, Nov. 15, 1964 (2023). The tag `vis:only:prc` goes with it from both. The second `edit` also settles the Check "whether it was announced at the time", and the paper of Nov. 17, 1964, 1 is cited for the shooting down. "Made public: 1993" stays on Zhou and Son Sann (`cal.1963-10-01.china-leadership-4`): the paper reported the banquet, but not what Zhou said, which is what the line records.
- Forward pointers taken out: `cal.1963-09-09.china-army` to Sept. 14; `cal.1964-05-08.china-foreign` to May 9; `cal.1964-09-28.china-foreign` to the arrival that afternoon.
- Parentheticals: the cite of Oct. 2, 1963, 1 on Mao and Williams had one for the whole line, and it is gone (R26a). Those of Oct. 2, 1963, 2 on the rally and Oct. 1, 1963, 2 on the receptions are now "(Peng Zhen's speech)" and "(the two receptions)".
- Places: `place` taken out of the Lin Biao citation order (Nov. 16, 1964), which the page does not place, and set to Peking on the two warnings.

## Names (R19a, R59.5, ruling 77)

- Foreign names the paper gives only in characters, which the reader put into a Latin spelling of their own, are now quoted pinyin with the characters and a Check: "Suyuenuo Atemo" 苏约诺·阿特莫; "Pingye Sanlang" 平野三郎 and "Chuanlai Yiguan" 川濑一贯; "Jin Qixuan" 金启铉, "Wu Shengmo" 吴圣默, "Pei Jijun" 裴基浚; "Yiliyazi Laika" 伊利亚兹·莱卡; "Jin Jizhu" 金基洙; "Saiyite Fuqi" 塞伊特·福奇 and "Yang Bopeisiku" 扬·波佩斯库; "Pu Ke Wupadeyaya" 普·克·乌帕德亚亚; "Hao Lasi Yuruofu" 郝拉思·尤若夫; "Maliyan Kezihuofusiji" 马里安·科兹沃夫斯基, "Qiesiwafu Cimohe" 切斯瓦夫·茨摩赫, "Sitaheweiyake" 斯塔赫维亚克; "Aijimu Meiluo" 艾基姆·梅罗, "Jin Fengyi" 金奉一, "Si Bide Madisi" 斯·彼得·马蒂斯; "Daermonuo" 达尔莫诺; "Ma Yisikenjieluofu" 马·伊斯肯杰罗夫; "Liu Yongbiao" 柳永杓.
- "Jin Bingsan" 金炳三, of the Korean coal mission, is quoted pinyin too. The key `kim-pyong-sam` is a South Korean, another man.
- Tree forms used as they stand: Djawoto 查禾多 (the reader's "Chahuoduo"); Joseph Murumbi 穆隆比 (the reader's "Mulumbe"), who has a key and is now tagged; Truong Cang 张岗 (the reader's "Zhang Gang"); "Ding Wu" 丁吴 (the reader's Tin Oo); Kyaw Win 叫温; Burhan 包尔汉 (the reader's Bao Erhan); Houari Boumediene 胡阿里·布迈丁, tagged; Choe Yong-gon. The tree's `cal.1964-05-10.china-leadership-4` calls the Korean broadcasting chairman Ryu Yŏng-gu, with no characters. The page here has 柳永杓, whose last character does not read "gu", so the patch keeps quoted pinyin, "Liu Yongbiao", with a Check; the two forms are left for a later pass to settle.
- Corrected readings: "Sumin" 素敏 (not "Susheng"), "Qigege" 漆哥哥 (not "Qige").
- Persons added from the pages: the Indonesian chargé "Sufulei Youshufu" 苏弗雷·尤淑夫 and first secretary "Fadawan" 法达宛; Han Nianlong at the Pakistani reception; Maj. "Ben Shalemu" 本·沙勒姆 at Zbiri's banquet; Li Tianyou, Fu Zhong, Tang Tianji and Pan Zhenwu with Luo Ruiqing and the French attaché; Yu Zhiying 俞志英 with Mao and the New Zealand visitor.
- Tags and `Names:` were added for every person the line names who has a key, each identity checked against the tree (Lei Yang 雷阳, Zhang Tong 张彤, Wang Wei 王伟 of the Youth League, Chen Kang 陈康 of Kunming and Yang Lin 杨琳 are the men the keys hold). `name:sirik-matak` is corrected to `name:sirik-matak-sisowath`.
- The French military attaché, Col. "Yake Jiyema" 雅克·纪叶马: the Check asks whether he is Jacques Guillermaz.

## Pages entered in full

No page the patch cites is entered in full. The items left are listed below, by page, as waiting.

## Defaults taken (for `notes/minor-rulings.md`)

- The minority groups' reception stays on May 8, 1964, Deng's chronology's day, with a Check naming May 9 from Zhu De's chronology and the paper.
- Tan Zhenlin's and Lu Dingyi's receptions of the *Nhân Dân* delegation are two entries, on the word 先后, one after the other.
- "Made public: 1993" stays on Zhou and Son Sann, Oct. 1, 1963, since the paper reported the banquet but not the talk the line records.
- Li Fuchun's reception and the signing of the Korean agreement, May 9, 1964, have no order between them; the page gives none.

## For the merger

- Merge order: this patch first, as the coordinator set. Run 3 is merged.
- Bases (the `edit` ops, from `./bib show` today): 1963-10-01-5 547f1cdf; 1963-10-01-6 b754576e; 1963-10-01-7 4a767297; 1963-10-01-4 25057f0e; 1963-10-01-8 aa9af2f1; 1963-10-01-9 b49e5d16; 1963-10-01-14 588e40ae; 1963-10-01-13 228c756a; 1963-09-30-2 bf3b8c2a; 1963-09-30-5 a0ae33ac; 1963-09-30-6 abc6ff09; 1963-10-02-3 e07ff14f; 1963-10-02-2 76e37c92; 1963-10-02-7 6eb3e667; 1964-10-01 d45f1d6b; 1964-09-30 2638a2a4; 1964-05-08-8 50c8ce85; 1964-05-10-3 bf71393f; 1964-04-18 57aaa417; 1964-07-14-9 6cfbc5fb; 1963-09-09 1a9c09a8; 1963-10-01 906aa600; 1964-09-28-7 f0c0cfd6; 1964-11-15-3 d7d4e1bc (all `china-leadership`). Each `edit` stands before the additive ops on its entry.
- Same-day warnings (83 "one event?" and 72 "a duplicate of?"): `--take keep` for every one. None is a duplicate.
- The 15 "sets only n" warnings are the time-word edits. They are meant.

## Run waiting-other-5: entries of this patch it repeats

Its patch is `inbox/2026-12-10-cuhk-waiting-other-5.yaml`. These were settled here as if it did not exist; its audit is to fold its repeats into these.

- `cal.1963-10-01.china-mao-foreign` (Mao and Ishibashi): its `cal.1963-10-01.china-mao-foreign-2` repeats it.
- `cal.1963-10-01.china-liu` (Liu Shaoqi and Zhu De with Son Sann): its `cal.1963-10-01.china-foreign-5` repeats it.
- `cal.1964-05-09.china-mao-foreign` (Mao and the Burundi delegation, "By May 9"): its `cal.1964-05-09.china-mao-foreign-2` repeats it, and has Peking as the place, which this audit took out.
- Its `cite` ops on the tree's `cal.1963-10-01.china-leadership` (Mao and Williams), `-5`, `-6` and `-7` (Liu with Williams, Ishibashi and Bhashani) repeat the cites in this patch's `edit` ops on the same entries.
- Its ops on `cal.1964-05-08.china-leadership-8` (the minority groups' reception), with its May 8 or 9 variant, repeat this patch's cite, words and Check.
- Dec. 20, 1963: run 5 cites page 3 of that day, this patch page 1. Its entries of Dec. 17 and 18 (Aidit, Subandrio, Sihanouk, Nan Hanchen at Bamako) are not in this patch; nothing is repeated there.

## Persons with no name key (for `sources/people.yaml`)

All are polity prc unless named otherwise. The characters are the paper's.

- The reader's list stands: Zhang Xiruo 张奚若, Chen Xian, Li Dequan 李德全, Zhang Youyu 张友渔, Nan Hanchen, Zhang Zhirang, Zhang Su 张苏, Wu Xinyu 武新宇, Hu Jiwei 胡绩伟, Zhang Zhixiang 张致祥, Liu Daosheng 刘道生, Zhang Xuesi, Pan Zhenwu 潘振武, Chang Qiankun 常乾坤, Liu Zhen, Sun Daguang 孙大光, Zhang Qingji, Mou Zuoyun, Lu Han, Ma Yuehan 马约翰, Chen Qiyou 陈其尤, Ji Fang 季方, Hu Ziang 胡子昂, Mao Yisheng 茅以升, Liu Yufeng 柳雨峰, Zhao Boping 赵伯平, Wang Hongkun 王宏坤.
- Of the reader's list, these have keys and are now tagged: Liu Changsheng, Chen Shaomin, Zhang Kai, Cui Yitian, Nosaka Sanzo, Boumediene (`boumediene-houari`). Mao Dun is in the tree as Shen Yanbing (`shen-yanbing`). Sihanouk is `norodom-sihanouk`.
- Add: Chen Jun 陈浚; Chen Qiyuan 陈其瑗; Yu Zhiying 俞志英; Tang Tianji 唐天际; Liu Yudi 刘玉堤; Du Ganquan 杜干全; Zhang Chengzong 张承宗; Zhao Zukang 赵祖康; Li Meirong 李美蓉; Zhang Tiesheng 张铁生.
- Foreign: Burhan 包尔汉 (prc, Uighur); Han Su-dong 韩秀东 (dprk); Djawoto 查禾多 (id); Maladi (id); Oginga Odinga 奥廷加 (Kenya); Truong Cang 张岗 (kh); Tahar Zbiri 塔哈尔·兹比里 (dz); Miskinyar 米斯凯尼亚 (af); Surya Bahadur Thapa 苏里雅·巴哈杜尔·塔帕 (np); Wirjono Prodjodikoro 维尔约诺·普罗佐迪科罗 (id).

## Works with no card

- None. The patch cites `w.renmin-ribao` and the chronologies already carded in the tree's entries.

## Waiting for a Sonnet reader

Items on the pages this patch cites that no op enters, and pages the reader saw but did not read. Check the tree first with `./bib ledger find`. Each waits for a Sonnet reader, then an Opus audit.

- The reader's own list stands: Oct. 4 to 31, 1963 (fetched, headlines only); the rest of Sept. 29 to Oct. 3, 1964 (Zhou with the Vietnamese, Romanian and Albanian delegations; Peng Zhen's and Bo Yibo's receptions; Oct. 1, 1964, 6; Guo Moruo and the Guatemalans; Zhou Yang and the Albanian writers; Wan Li and the Cuban delegation); the DRV trade unions' communique of Mar. 12, 1964 (not on page 3; try pages 4 and 5); the *PLA Daily* editorial on militia work, Nov. 18, 1964, 1; Nie Rongzhen and the Tirana University delegation, and Chen Pixian's banquet, Mar. 12, 1964, 3; the other issues of run 3's list.
- Oct. 1–3, 1963 (Oct. 1, 1963, 4 and 5; Oct. 2 and 3, 1963, 1 to 3): the receptions and banquets on these pages that no op enters, and the Algerian items of Oct. 1, 4.
- May 8 and 9, 1964 (May 10, 1964, 1): the PLA arts festival reception on the evening of May 8 (the tree's `cal.1964-05-08.china-leadership-6` could cite the paper); the leaders at the shows of May 6 and 7; Zhou's letter to Sihanouk of Apr. 27; the Agriculture Ministry's rice-borer meeting at Wujin, and the editorial.
- May 9, 1964 and before (May 10, 1964, 3): the Lao radio items; the *Dépêche du Cambodge* editorial; the Mao volumes in Norwegian; the art troupe at Venice; the 短评; Matsushima leaves May 9; the Yemeni trade delegation; Li Dequan's banquet; the China–Norway cultural agreement in force Apr. 9; Cao Diqiu's banquet for the Kenyans on May 8 and their visits; the Tokyo print exhibition; Chen Hansheng's and Wu Defeng's banquets; Wang Yutian calls on Kenyatta; the Indonesian health minister.
- May 10, 1964 (May 11, 1964, 1): the Kenyans' flight back on May 10 (the tree's `-8` could cite the paper); the China–Kenya signing (the tree's `-2`); the Kenyan ambassador's dinner (the tree's `-5`); Liu Shaoqi's cable to the Lao king; Zhou and the Korean technical delegation (the tree's `-4`); the DPRK Supreme People's Assembly delegation at Kunming; the PLA arts festival's close, with Zhou and the others.
- May 1964 (May 11, 1964, 3): Giáp's interview; the Jakarta rally; the Vietnamese rallies; Souvanna Phouma's statement of May 8; the Cuba exhibition; the trade union delegation leaves Ulan Bator; the Somali president and Zhang Yue; Massamba-Débat and Huang Hua; the Guinean dance troupe; the Soviet fencers; the Brazilian footballers.
- June 1964 (June 13, 1964, 3): Hồ Chí Minh's interview of May 7; the DPRK Foreign Ministry; the Lao neutralists' protest on Khang Khay; the DRV spokesman; the U.S.–Thai road; the Japanese Communist Party's statement of June 12; the Tanganyika experts; the finance and trade workers' party; the China–Africa Friendship Association's reception for the Kenyans; the Japanese Christian delegation; the women's delegation; the ambassador to Congo (Brazzaville); the Oriental Song and Dance Ensemble to Algeria.
- July 14, 1964 (July 15, 1964, 1): the 303rd warning and the intrusions it answers; Chen Yi's speech at the French reception; the Iraqi reception; the Nanning rally; the Vietnamese delegations; Guo Moruo to Vietnam.
- Sept. 25–27, 1964 (Sept. 28, 1964, 4): Li Xiannian and the Austrians; the Korean youth, women's and *Pyongyang Sinmun* delegations; the Ceylonese parliamentary delegation at Hangzhou; the Cuban naval delegation's arrival and Liu Daosheng's banquet of Sept. 27; Suryadarma at Shanghai and Hangzhou; the Congolese at Luoyang; the other items.
- Sept. 28, 1964 (Sept. 29, 1964, 2): the Fujian front ceasefire; Liu returns Sihanouk's call; Liu and Massamba-Débat; Zhou's cable to Abdirazak; the Deng items; the editorial. Sept. 29, 1964, 5 and 6, and Sept. 30, 1964, 5: the items no op enters.
- Sept. 30, 1964 (Oct. 1, 1964, 3): Liu and Choe Yong-gon; Liu and Zhou return Keita's call; the Japanese Communist Party delegation; the Moroccans; Souphanouvong. Oct. 1, 1964, 8: the Peng Zhen, Chen Yi, Chen Boda and Bo Yibo meetings.
- Oct. 1, 1964 (Oct. 2, 1964, 2): the Mao, Zhou and Algerian items; Ulanhu's reception; the cable to Dacko; the Giri item.
- Oct. 2, 1964 (Oct. 3, 1964, 4): the Albanian, Cuban and Romanian embassy events; Peng Zhen and the Japanese; Chen Yi with the Bali governor and Peter Kenyatta (the tree's `-10` and `-11` could cite the paper); Guo Moruo and Galich; the Ghanaian minister leaves; the Vietnamese women. Oct. 4, 1964, 4 and Oct. 25, 1964, 5: the items no op enters.
- Nov. 16, 1964 (Nov. 17, 1964, 1): the General Political Department's militia conference, at which Mao and the leaders received the delegates (no day given); the editorial; the torpedo-boat article; the note to India. Nov. 18, 1964, 3: the items no op enters.
