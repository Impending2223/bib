# Run waiting-other-8 (Sonnet reader): *Renmin ribao*, the issue of Oct. 5, 1963, from the pages left by the waiting-other-4 audit

R0 governs this note. Nothing was set aside on a ground of scope, kind of event or importance, and nothing in the brief or the message was disregarded. Patch `inbox/2026-12-10-cuhk-waiting-other-8.yaml` (patch-check result under "For the merger"). Dating file `notes/nyt/dating-2026-12-10-cuhk-waiting-other-8.tsv`. Copy for every page: cn.govopendata.com, cited with date and page. Nothing merged, built or committed.

The merges of runs 4, 5 and 6 were not in `git log --oneline -40` when this patch was written ("Merge 2026-12-10-cuhk-waiting-other-N" for N = 4, 5, 6). So the patch takes no `edit` base and writes no op on an entry those runs add or edit. Its ops on tree entries are `cite`, `add-words`, `names` and `check`, all on tree entries of Oct. 4 and 5, 1963 that no patch of runs 4 to 7 touches.

## Read

- *Renmin ribao*, Oct. 5, 1963, pp. 1 to 6: the whole issue, every article, caption and the titles of the page-4 and page-6 items, read from the page text. The issue has six pages. It reports Oct. 4 (and Sept. 28 to Oct. 3 in the foreign dispatches and digests).
- The tree's entries of Sept. 28 to Oct. 6, 1963 (`./bib find` by date range and by name), the ledger for those days, and the patches of runs 4 to 7, for each item before it was written. No item of Oct. 4 or 5, 1963 is in the patches of runs 4 to 7.

## What the patch holds

- New entries: see the count under "For the merger". `cite`, `add-words`, `names` and `check` ops on eight tree entries.
- Oct. 4, Peking: the China–Japan Friendship Association's founding (tree entry cited and given its officers and attendance by `add-words`), the speeches of Chu, Guo, Liao, Ishibashi, Suzuki, Miyazaki, Onishi and Saionji (eight entries, each `part_of` the founding), its telegram to the Japan–China Friendship Association, the receipt of 123 and then 147 telegrams, and the eight telegrams the paper names (the Japan–China Friendship Association, Nosaka, Nakajima, Kawakami, Hiratsuka, the General Council of Trade Unions, Fukuoka's governor, Kitakyushu's mayor). In Japan: the Association's appeal to its branches, Matsumoto's, Nosaka's and Kawakami's articles in *Japan and China*, and the statements of Hara, Nakajima and Okamoto.
- The paper's editorial of Oct. 5 on the Association, Nan Hanchen's article for the Japanese Industrial Exhibition, the Jianzhen meeting (Oct. 4, 1,500 present), Ishibashi's visit to the Great Wall (Oct. 3).
- Audiences: He Long and the Guinean table-tennis team, Guo Moruo and the Japanese Buddhist and cultural delegations, Tan Zhenlin and the Pakistani water engineers; Zhou's gift of the film *Dream of the Red Chamber* to Kim Il Sung at Pyongyang. Cites on the tree's entries for the Algerian talks, the minority groups' audience, Zhou's lunch for the Pakistanis, Peng Zhen's audience at Shenyang, Nan Hanchen's reception, and the opening of the Japanese exhibition on Oct. 5.
- Oct. 1, the National Day rallies: Shenyang, Guangzhou (Chen Yu's speech), Wuhan, Xi'an, Chengdu, Hohhot, Xinjiang's report, Yining, Kashgar, Lhasa, and the provincial capitals together. The Yunnan border: the Lao Cai delegation at Hekou (arrival, rally, matches), Tianpeng's invitation, and four Burmese frontier celebrations. The Taiwanese compatriots' party at Peking (Oct. 2).
- Page 3: Aidit's speech at the PKI headquarters of Sept. 29, and the Chinese Academy of Sciences' honor to him.
- Page 4: eleven National Day messages and a cite on the tree's Bouteflika message; nine embassy receptions in Europe; five overseas Chinese celebrations; the Chinese Central Song and Dance Ensemble in Romania (Bucharest, Iasi).
- Page 5: twenty-one friendship societies' celebrations in Albania, Vietnam, Mongolia, Romania, Japan (two), Burma, Ceylon, Pakistan, Nepal, Australia, Brazil, Chile, Mexico, Uruguay, Peru (two), France, Norway, Belgium and Sweden. The Gambia's self-government (Oct. 4) and the paper's commentary. Algeria: the Tizi Ouzou meeting, Col. Hadj's dismissal (Sept. 29), the nationalization of three Algiers firms (Sept. 30), the Zbiri and Abid appointments and the land decree (Oct. 1), the FLN cadres' resolution (Oct. 2), Ben Bella's use of Article 59, the Assembly's motion and the reported dissolution of the Socialist Forces Front (Oct. 3). The Algerian military delegation's visits (museum Oct. 2, tank school Oct. 3, air unit Oct. 4) and the PLA rally of Oct. 4; Ouzegane's tour of the Palace Museum. The Cuban ambassador's party, the Lukman delegation at Shenyang on Oct. 4 (morning, afternoon, evening), Wirjono's departure, the Albanian friendship delegation, Li Da's dinner for three Soviet chess players, the Nepalese, Italian and Cuban arrivals, the Czechoslovak army's anniversary reception, the Cambodian basketball match of Oct. 5, the Chinese statement of Oct. 3 on the Indian press reports about Indian dead, and the five digest items of departures.
- Page 6: the National Day literary page, eight items, each its own entry (R26b(f), the arts).

## Dates taken from reports (R15a)

- The embassy and society receptions: the day the dispatch gives; London's reception ("By Oct. 2") and the Sept. 30 Helsinki film evening have no hour.
- Messages with no date line (Burma's acting foreign minister; Nguyen Huu Tho): "By Oct. 5" with a Check. The Japanese statements and articles reported from Tokyo: "By Oct. 4" with a Check.
- The Yunnan border celebrations at Wanding, Nongdao and Tianpeng: "By Oct. 3", from the Kunming dispatch of the 3rd. Nongdao's arrival is the paper's "same day" as the Wanding reception; no day is given.
- Aidit's honor: "By Sept. 29", from Hutapoa's remark at the rally.
- The Tizi Ouzou demonstration: "By Sept. 29", from the paper's "end of September" and the dismissal of Sept. 29.
- The Cambodian basketball match: "tonight" in a Xinhua dispatch of the 5th, so Oct. 5.

## Disagreements and checks

- The tree's founding entry (`cal.1963-10-04.china`) says morning; the paper gives "上午" for the congress. They agree. Chen Yi's nianpu has him at the congress; the paper lists him among those present.
- The paper has Zhou and Chen Yi giving the lunch for the Pakistani delegation; the tree's line names Zhou only. The `add-words` and `names` add Chen Yi.
- The paper's characters for Hutapoa's institute, 阿里亚哈姆, are taken as the Aliarcham Academy of Social Science. 约多 is taken as Njoto by his office; a Check says so.
- The paper's account of the Kitakyushu mayor and the Fukuoka governor gives the characters 吉田法晴 and 鹈崎多一 only; the mayor is written Yoshida Hosei, the governor with no Latin name and a Check.

## Names with no name key (for `sources/people.yaml`; the brief bars this run from editing `sources/`)

Chinese, polity prc: Zhang Xiruo 张奚若; Chen Xian 陈先; Zhang Hanying 张含英; Xie Nanguang 谢南光; Chen Wenbin 陈文彬; Xu Mengshan 徐萌山; Nan Hanchen 南汉宸; Zhou Erfu 周而复; Zhang Zhirang 张志让; Wang Weigang 王维纲; Wu Xinyu 武新宇; Shen Zijiu 沈兹九; Burhan 包尔汉; Wu Jiazhu 吴家柱; Lin Haisheng 林海生; Wu Dayou 吴大有; Pan Zhenwu 潘振武; Zhong Renfang 钟人仿; Zhao Jie 赵杰; Cao Liqiu 曹里怀; Zhang Xianyue 张贤约; Liu Daosheng 刘道生; Zhang Nansheng 张南生; Wang Xinggang 王兴纲; Jia Ruoyu 贾若瑜; Li Fanshan 李凡山; Yang Huaizhu 杨怀珠; Pei Zhigeng 裴志耕; Ding Benchun 丁本淳; Lin Bin 林彬; Huang Zhentang 黄振棠; Xu Ming 徐明; Li Wenlan 李文澜; Zhang Yingwu 张映吾; Li Zhanwu 李沾吾; Shen Yingda 沈应达; Cao Daiwen 曹代文; Wang Qimei 王其梅; Xia Furen 夏辅仁; Zhang Canming 张灿明; Hong Rongsheng 洪溶生; Chen Shixiang 陈世骧; Dong Yueqian 董越千; Zhang Bochuan 张勃川; Li Qingquan 李清泉; Yuan Lulin 袁鲁林; Qin Lizhen 秦力真; Li Enqiu 李恩求; Xie Kexi 谢克西; Zhang Shijie 张世杰; Cao Ying 曹瑛; Shi Shaohua 石少华; Chen Linhu 陈琳瑚; Du Zhanchao 杜展潮; Li Yannian 李言年.

Foreign, with no key: Suzuki Kazuo 铃木一雄, Miyazaki Seimin 宫崎世民, Onishi Ryokei 大西良庆, Saionji Kinkazu 西园寺公一, Matsumoto Jiichiro 松本治一郎, Kawakami Jotaro 河上丈太郎, Nakajima Kenzo 中岛健藏, Yoshida Hosei 吉田法晴, Hirano Saburo 平野三郎 (named in the text only by his wife); Tahar Zbiri 塔哈尔·兹比里, Said Abid 赛义德·阿比德, Col. Hadj 哈吉; Corneliu Mănescu, Václav David, Mohammad Yusuf, Kofi Baako, Norodom Phurissara, Edward Heath, Erroll, Caccia, Wilmot Perera, Jahan Ara Shahnawaz, Purna Bahadur, Fitzgerald, Maurício Grabois, Lincoln Oeste, Luis Enrique Délano, Manush Myftiu, Haki Toska, Han Deok-su, Jawara, Hutapoa, Aliarcham.

Names the paper gives only in characters, written as quoted pinyin with a Check (R59.5): "Danba Lamin" 丹巴·拉明; "Kamala Mamadi" 卡马拉·马马迪; "Jingang Xiuyi" 金刚秀一; "Andeng Gengsheng" 安藤更生; "Abasi" 阿巴斯; "Yuan Biao" 原彪; "Gangben Sanlang" 冈本三郎; "Zhagoluofusiji", "Lilianta'er" and "Youduoweiqi", the three Soviet chess players; "Amierlama" 阿弥尔拉玛; "Duogeliaodi" 多格利奥蒂; "Bida Luodeliguisi" 比达·罗德里格斯; "Piluo Kangdi" 皮罗·康迪; "Sushanduo Dituopuluozuo" 苏山多·蒂托普罗佐; "Bodeqimaike" 勃德齐麦克; "Yierhali" 伊尔哈里; "Pabala Zhuolielangjie"; "Cuike Dunzhucairen"; "Fan Jiazun" 范家尊; "Jue Wen", "Bo Jue", "Wu Banmao", "Meng Ding", "Bo Sanding" (Burmese); "Paerdede" 帕尔德德; "Su Min" 苏敏; "Fang Fengsawan" 方·丰萨万; "Xinbo" 信波; "Yesitelang"; "Luobo Amoude"; "Leina Daikesi"; "Sandi"; "Wu Lianzhi" and "Zhuang Yong" (the Hanoi Chinese residents' association); "Anzhai Kuzhi"; "Mu'erguliesi-ku"; "Buikang".

## Works with no card

None. The patch cites `w.renmin-ribao`.

## Defaults taken (for `notes/minor-rulings.md`)

- Each embassy's, each society's and each message's celebration is its own entry (R17), though several share one dispatch.
- Ruling 114 as amended (Dec. 10): the founding of the Association is the sitting, and each of its eight speeches is a part of it (`part_of`), as is each of the two speeches at the PLA rally for the Algerian delegation (Xu Guangda, the Algerian major) and the two at the Hanoi overseas Chinese rally (Zhu Qiwen, Hoang Quoc Viet). Where the paper names speakers but gives no word of what they said (the other rallies, banquets and receptions, Tran Duy Hung at Hanoi, Njoto and Hutapoa at the PKI meeting), the speakers stay in the sitting's line: there is nothing to put in a part. The eight telegrams the paper names are eight entries; the receipt of 147 is one.
- The page-6 literary items are entered as the arts (R26b(f)): one entry for each essay, poem or painting.
- Where the paper names no city for a Xinhua dispatch, no `place` is set (the PLA rally of Oct. 4, Li Da's dinner, the Czechoslovak reception, the Cuban party, the Gambia).

## Not done; where the next reader starts

- The issue of Oct. 5, 1963 is done, whole. **The next reader starts at Oct. 6, 1963, p. 1** (the Jianzhen meeting's full report is promised for that issue; the Japanese exhibition's opening; Zhou at the Ishibashi reception; the Algerian delegation at Hangzhou). Oct. 7 to 31, 1963 follow.
- Held until runs 4 and 6 merge: the photograph of Tan Zhenlin with the Ghanaian agricultural union delegation of Oct. 3 (Oct. 5, 1963, 4) bears on run 6's entry for that audience; a cite of that page waits for the merge. The Oct. 4 paper's entries for Oct. 3 that run 6 adds are not touched here.
- Not reached, still waiting for a Sonnet reader, from the audit's list: the rest of Oct. 1 to 3, 1963 (the cites on run 4's entries); May 1964 (the Oct. 1964 items), Sept. 25 to Oct. 3, 1964 and Nov. 16, 1964 as the audit lists them; the DRV trade unions' communique of Mar. 12, 1964 (try pp. 4 and 5); the *PLA Daily* editorial of Nov. 18, 1964; Nie Rongzhen and the Tirana University delegation and Chen Pixian's banquet, Mar. 12, 1964, 3. This run read none of them.

## R59 check

1. Nothing was passed over on a ground R18 does not give. Every item of the six pages is an entry, a cite on an entry, or (the page-4 photographs) a cite or a mention in an entry's note.
2. Room: the run stopped at the end of an issue; the pages left are named above.
3. Each item was searched for in the tree by name, date range and thread before it was written. The tree held the Algerian talks, the founding of the Association, the minority groups' audience, Zhou's lunch, Peng Zhen's audience, Nan Hanchen's reception, the opening of the exhibition and Bouteflika's message (all cited); it did not hold the rest, among them Algeria's domestic acts (no entry in `africa-algeria-morocco` for Sept. 28 to Oct. 5), the Gambia, Aidit's speech, and the Indian bodies statement.
4. One act an entry: the Lao Cai delegation's arrival, rally and matches are three; the Lukman delegation's morning, afternoon and evening are three; the Algerian assembly's motion, and the reported dissolution, are two; the Ishibashi visit to the Great Wall is one.
5. Foreign names the paper gives in characters only are quoted pinyin with a Check; Latin forms are used where the tree has them or the office-holder is certain from the page.
6. Tags: searched `sources/people.yaml` and the tree's tags for each name; the persons with none are listed above.
7. `Names:` lists the tagged persons of each line; one `Names:` sentence.
8. Duplicates: see "For the merger".
9. Pinpoints: the printed page of the issue.
10. Places: acts of the Center have no seat set; Peking is set only where the page says it; the Gambia and the Algerian statements with no city have none. A `place-key` op adds Melbourne, Tizi Ouzou and Amsterdam.
11. "Made public": none added.
12. The span: all dates are within Jan. 6, 1960 to Jan. 19, 1970.

## For the merger

- `./bib patch-check inbox/2026-12-10-cuhk-waiting-other-8.yaml`: 0 errors, 278 warnings. The warnings are of four kinds: "also holds" and "a duplicate of" (same thread and day as entries of the tree and of the other runs; the entries are distinct events, so resolve each with `--take keep`); polity tags (`polity:prc` and others noted by the check, informational); and eight `name-untagged` warnings for persons with no name key (Zhou Erfu, Saionji Kinkazu, Nan Hanchen, Pan Zhenwu, Zhang Nansheng; see "Names with no name key"); one `fields-place` on a Chinese-place mention in a departure item.
- Counts: 148 `add` entries (12 of them parts, `part_of` a sitting: eight speeches at the Association's founding, two at the PLA rally for the Algerian delegation, two at the Hanoi overseas Chinese rally), 9 `cite`, 7 `add-words`, 4 `names`, 1 `check`, 4 `place-key` (melbourne, tizi-ouzou, amsterdam, hekou).
- No `edit` op and no op on an entry that runs 4, 5 or 6 add: none of their merges had appeared at the last check. Merge after runs 4 to 6. The `ok:` tags used are `ok:fields-place`, `ok:fields-time`, `ok:name-untagged` and `ok:polity-tag`.
- Ledger: every new id is claimed for this patch. Two ids that the tree holds only as aliases (`cal.1963-10-01.china-leadership-3`) are skipped; the Guangzhou rally is `-28`, the Shenyang rally `-27`, the London reception `cal.1963-10-02.china-foreign-50` (dated Oct. 2 by its dispatch).
- Run waiting-other-10 starts at Oct. 6, 1963, p. 1; this run read nothing past Oct. 5.
