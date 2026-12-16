# Audit of run waiting-other-12 (Opus, Dec. 10, 2026)

Patch `inbox/2026-12-10-cuhk-waiting-other-12.yaml`, corrected in place. `patch-check`: 0 errors, 141 warnings. The warnings are "one event?" and "a duplicate of ...?" notices; they are settled under "For the merger". The patch now holds 81 new entries: the reader's 71 and ten made by splits (eleven ids were claimed; one split, the Warabiza performance, uses the reader's own id). It also holds 1 `place-key` (Bathurst), 2 `edit`, 7 `cite`, 5 `add-words`, 4 `names`, 2 `check` and 1 `follows`. The held file `inbox/held/2026-12-10-cuhk-waiting-other-12-held.yaml` is rewritten: 4 ops, all on entries of runs 8 and 10 or pointing at them.

## What was read

- Every *Renmin ribao* page the run cites, read again whole at cn.govopendata.com: Oct. 7, 1963, pp. 1–4.
- The tree's entries the patch touches (`./bib show`): Zhou at the Japanese exhibition (`cal.1963-10-06.china-leadership`), the Warabiza reception (`-2`), the telegram to the GDR (`-3`), Chen Yi's cable to Bolz (`-4`), the Algerians' flight to Shanghai (`-5`), Ke Qingshi's banquet (`-6`) and the Algiers exhibition (`cal.1963-09.china-2`).
- The tree's and the ledger's entries of Aug. 31, Sept. 1, 27, 28 and 30, and Oct. 2 to 8, 1963, and the patches of runs waiting-other-6 to -11 for the same days.
- The reader's note, its dating file and the held ops.
- Rulings 77 as amended Dec. 10, 114 as amended Dec. 10, 156 and 172; the ruling-77 sweep note (`notes/leftovers/ruling-77-names.md`).

## Runs 5 to 11: bases and ids

- Run waiting-other-5 is already merged (commit 05da6187); the brief has it queued. Runs 6 to 11 are still in `inbox/`.
- The patch's two `edit` ops take bases on tree entries only: `cal.1963-10-06.china-leadership-2` (37c2a03c) and `-5` (5e80da2d). No run 6 to 11 writes on either.
- No added id is one runs 6 to 11 add. No op names an entry those runs add, as a link, a `part_of` or a `follows`; such links are in the held file.
- Run 9 adds a `cite` (with `on:`), an `add-words` and a `names` on `cal.1963-09.china-2`; this patch adds a plain `cite` there. Both are additive; the order of merging does not matter.

## The citation form (ruling 156)

- Each new entry's note now opens with the item's title in ruling 156's form, from the headlines in the dating file: the pinyin, the characters in 〈〉 and the English, then `[[w.renmin-ribao]]` and the page. A quotation inside a headline takes 「」 (the Njoto and Gambia headlines).
- A true author comes first: Cheng Liangping 程良平 (the Algiers feature, "Dizhonghai pan de youyi qiaoliang"), Ishibashi Tanzan 石桥湛山 and Li Xifan 李希凡.
- The `cite` and `add-words` ops on tree entries keep the card and page alone, as the tool requires (the -9 audit's practice). Their content parentheticals ("(the visit; those with Zhou)", "(the reception and the performance)" and four more) are taken out (R26a).

## Sittings under ruling 114 as amended

- The Defense Ministry's banquet: one speech reported (Yang Chengwu's), so one entry. Right as the reader had it.
- The Pakistan reception, Ke Qingshi's two banquets (the Algerians, Lukman), the Japanese youth rally, the small-business party, Huang Huoqing's banquet, the Shenyang rally, the Algerian press party and the Nepal exhibition's opening: the parts are right.
- The opening of the Chinese exhibition at Algiers, Aug. 31 (from Cheng Liangping's feature): the reader had Ben Bella's inscription and Xiao Fangzhou's speech in the sitting's line. They are now its parts, with Ben Bella's speech, which the feature also gives: `cal.1963-08-31.china-foreign-2` (Ben Bella's speech), `-3` (his inscription in the guest book), `-4` (Xiao Fangzhou's speech). No `follows` among them: the feature gives no order.
- The Hirano banquet: Guo Moruo and "Pingye Yitailang" speak with no words reported; the two speeches stay in the line (the -10 audit's default). The reader's Check on it is taken out.

## Other splits (R17: one act an entry)

- The Warabiza troupe: the tree's `cal.1963-10-06.china-leadership-2` had Zhou receive the troupe and watch its performance. The paper prints two dispatches. An `edit` (kind: correct, base 37c2a03c) leaves the reception in the tree's line, with a sentence naming the paper's two items. The reader's `cal.1963-10-06.china-zhou-foreign` (Zhou dancing on the stage) is now Zhou watching the performance, the dance in it, and carries the tree's work for it ([[w.zhou-enlai-waijiao-huodong]], 373). It follows the reception by a `follows` op, the printed order alone. The reader's `-2` (on the stage after the performance) stays.
- The table-tennis match: Zhou on the floor after the match, shaking hands, is now `cal.1963-10-06.china-zhou-foreign-4`, following the match (`-3`).
- Ke Qingshi's banquet for the Algerians: the arts evening after it (宴会结束后) was in the reader's `add-words` on the tree's `-6`. It is now `cal.1963-10-06.china-foreign-31`, following the banquet.
- The Shenyang rally: the Lüda Song and Dance Troupe's performance after it (会后) is now `cal.1963-10-06.china-foreign-32`, following the rally.
- Chen Xilian's banquet: the song and dance party after it (宴会后) is now `cal.1963-10-06.china-army-2`, following the banquet (`-5`).
- The Algiers exhibition: its opening to the public on Sept. 1 is now `cal.1963-09-01.china-foreign-2`. Ouzegane's words in the guest book, written before he left for China, were in the closing's line (Sept. 28); they are now `cal.1963-09-28.china-foreign-5`, "By Sept. 28", with a Check on the day.
- The Gambia (in the held file before): Jawara at the midnight celebration at Bathurst and Jawara's radio address that day are two acts. They are now `cal.1963-10-04.africa-2` (time 00:00, zone Africa/Banjul; place `bathurst`, added by the patch's `place-key`) and `-3` (no place given), `-3` following `-2`.

## Errors corrected

- The surgery report (`cal.1963-10-07.china-economy`): the item is 据新华社讯, with no place; "Peking 北京." is taken out. Added from the page: the hand-surgery figures (1,023 cases, 2.5 percent infection), the replanted hand (Chen Zhongwei, Qian Yunqing, the Shanghai No. 6 People's Hospital) and the aortic aneurysm figures (71 operations, 46 successful). The note's "Thread: ..." sentence is taken out; the thread proposal is under "Defaults taken".
- The Defense Ministry's banquet: "People's Armed Police" is 公安部队, the Public Security Forces. Added: Liang Biye, Zhang Lingbin, Liu Jinxuan, Cheng Jun and Sheng Zhihua, present. Lei Feng is tagged.
- Zhou at the Japanese exhibition (tree): the paper names two vice presidents (副总裁), "Lingmu Yixiong" 铃木一雄 and "Chuanlai Yiguan" 川濑一贯, and the mission head "Sugu Rongyi" 宿谷荣一. The reader wrote "Suzuki Kazuo", "deputy president", and "Shukuya Eiichi", against ruling 77 as amended. Corrected; the Check keeps the hour (the paper, afternoon; Yang Shangkun's diary, evening).
- The Warabiza performance: "Soma Bon Odori" was a reading guessed from 相马盂兰盆舞; now "the Bon festival dance 《相马盂兰盆舞》". The paper prints the troupe head once as 原太朗.
- Tan Zhenlin's reception: "Ayete Ximijiwu" is "Ayete Ximijiu", the form of the tree and run 10. The sentence on the picture caption is taken out.
- The Pakistan reception: the ambassador is Raza 罗查, the tree's form (key `raza-nawabzada-agha-mohammad`). The eleven others present (Cai Tingkai to Zhou Peiyuan) are added.
- The Algerians at Shanghai: the plane landed at 9:30 a.m. An `edit` (base 5e80da2d) sets `time` on the tree's `-5` and unsets its morning range. Ouzegane was tagged by the `names` ops on `-5` and `-6` but not named in their words; he now is. Xiong Yingtang is tagged.
- `cal.1963-10-06.china-foreign-11` and `-12`: "See cal.1963-10-06.china-leadership-6" in plain text is now a link. Ke Qingshi, named in `-12` and in `cal.1963-10-05.china-foreign-27`, is tagged.
- The Lukman banquet (`cal.1963-10-05.china-foreign-37`): the Check naming run 10's exhibition tour is taken out; the order goes to the held file as a `follows`.
- The Hirano banquet: Japanese names in ruling 77's form ("Pingye Yitailang", "Xiyuansi Gongyi"); added those present: "Tianzhong Zhengchun" 畑中政春, "Zuoteng Chongxiong" 佐藤重雄, "Kai'er" 凯尔 (Sudan), Rewi Alley, and twelve Chinese.
- The small-business party: "Lingmu Yixiong" 铃木一雄, chairman (理事长) of the Japan–China Trade Promotion Association.
- Shenyang: "Albania–Chinese" is "Albania–China". In Huang Huoqing's banquet the speaker is now named as the Albanian delegation's head (the polity-tag warning).
- The Algerian press party: "Meigelawuyi Mu'hanmo'de" is "Meigelawuyi Muhanmode" (穆罕默德). Added those present: Xu Pingyu, Luo Jun, Fan Jin, Zhang Tiesheng, Zhang Jie, Le Songsheng.
- The Algerian military delegation: its head is Chadli Bendjedid (key `chadli-bendjedid`, with these characters), not "Bendjiedide Shadeli". Li Guohua is tagged.
- Castro's speech: "withheld its produce" is wrong. The page: the rural bourgeoisie sold its produce to its friends among the city bourgeoisie, sabotaged production, kept cows from breeding, left cane unweeded and drew workers off the farms. The Check on the law's day is taken out (run 10 has the law, Oct. 4).
- The agricultural workers' union (`cal.1963-10-05.cuba-2`): the report gives no day of its own (也...表示支持); now "By Oct. 5", with a Check, and no `follows`.
- *Hoy*: "Communist" is not on the page; taken out.
- The Algiers exhibition: the Aug. 31 note pointed forward to `cal.1963-09.china-2`; taken out. Sept. 27 and 28 point back to the opening. Li Yongting is tagged. The closing's cites now say which words each source supports.
- Burma: the arresting body is the Union Revolutionary Government (联邦革命政府), not the Revolutionary Council. "U Ba Swe 吴波" was a guess; now "Wu Bo" 吴波, with a Check. `cal.1963-10-04.burma` had the zone Asia/Shanghai; now Asia/Yangon, the evening 12:30Z–15:30Z.
- Hoxha's reception: "Mufudiwu" 穆夫蒂乌 is Manush Myftiu (key `manush-myftiu`), first deputy chairman of the Council of Ministers. "Kabo Aliya" 卡博·阿利雅 stays as printed, with a Check on whether it is one man or two. Luo Shigao is tagged.
- Uganda: the counselor Li Jun 李钧 is tagged.
- Nepal: the afternoon range used UTC+5:45; Kathmandu was UTC+5:30 in 1963, so 06:30Z–12:30Z. `-34` had the zone Asia/Shanghai; `-35` and `-36` had no time. All four now carry the Kathmandu afternoon. Purna Bahadur has a row; he is written plain and tagged. Added those at the opening: "Bisita", "Dunbahanfei", "Takuer" and Marshal "Kaisa'er Shamuxie'er".
- The table-tennis match: the line now has 江楚南's loss to Wang Xuekun 王雪坤 as well as his win; "The first match is not in this paper." is taken out (run 6 has the first match).
- Hangzhou: Wang Qi 王起 has a row; tagged, and the Check is taken out.
- Checks on names now read "Check: the Latin form of "X" 字." throughout.
- The dating file is updated: rows for the new ids, and a stale row for an id the patch did not hold.

## Names

- Rows added to `sources/people.yaml` (ruling 172): `liang-biye`, `zhang-lingbin`, `liu-jinxuan`, `cheng-jun`, `sheng-zhihua`, `hou-debang`, `liu-qingyang`, `li-guohua`, `li-yongting`, `li-jun`, `luo-jun`, `zhang-tiesheng`, `zhang-jie`, `le-songsheng`, `ou-tangliang`, `wang-mingyuan`, `wang-xiaoyun`, `xiao-xiangqian`, `guo-lun`, `zhao-shisheng`, `he-yingqian`, `wang-xuekun`, `xiong-yingtang`. No key is held by a FRUS person or another row.
- Tagged with existing keys: `raza-nawabzada-agha-mohammad`, `chadli-bendjedid`, `manush-myftiu`, `purna-bahadur`, `wang-qi`, `lei-feng`, `chen-zhongwei`, `qian-yunqing`, `rewi-alley` and the Chinese present at the Pakistan, Hirano and press parties.
- Left untagged, with `ok:name-untagged`: foreigners known only from characters, in quoted pinyin with a Check (ruling 77, R59.5). Among them "Yuantailang" 原太郎, "Chuanlai Yiguan" 川濑一贯 (a `kawase-ikkan` row exists, with no characters and no authority for the reading), "Kaluo Maijila" 卡洛·麦基拉 (the tree's Oct. 29 note cites [[w.zhonghua-renmin-gongheguo-waijiao-2001]], 305, for "Mäkelä (麦基拉)" as the delegation's head; the Check names it).

## Defaults taken (for `notes/minor-rulings.md`; the owner may overrule)

- An arts evening, a show or a party held after a banquet or a rally is its own entry, following it. The reader's default kept it in the banquet's line; this follows R17 and the -10 audit. Where it applies: `cal.1963-10-06.china-foreign-31`, `-32`, `cal.1963-10-06.china-army-2`.
- Zhou on the floor or the stage after a match or a show, shaking hands, is its own entry. Where it applies: `cal.1963-10-06.china-zhou-foreign-2`, `-4`.
- Joining a dance during a performance stays in the line of watching it. Where it applies: `cal.1963-10-06.china-zhou-foreign`.
- Speeches reported with no words stay in the sitting's line (the -10 audit's default). Where it applies: `cal.1963-10-06.china-foreign-20`.
- A guest-book inscription made at a sitting is a part of the sitting. Where it applies: `cal.1963-08-31.china-foreign-3`.
- Bathurst's zone: `zoneinfo` gives Africa/Banjul as UTC+0 in 1963 (the zone now follows Africa/Abidjan). Older tz data had the Gambia at UTC−1 until 1964. The midnight time is written in UTC+0. Where it applies: `cal.1963-10-04.africa-2`.
- Proposed, not done: a thread "China: health" for the surgery report (the reader's proposal); the entry stays under `china-economy`.

## For the merger

- Merge after runs waiting-other-6 to -11, in any order with them; nothing in this patch depends on their order.
- Every "a duplicate of ...?" flag is a distinct act: `./bib resolve ID --take keep` on each (67 flags). The tree's entries flagged are Yang Shangkun's of Aug. 31, Chen Yi's cables and receptions of Sept. 1, 27, 28 and 30, and the china-leadership entries of Oct. 5 and 6, none of which is an act this patch adds. The flags among the patch's own entries are parts of one sitting, or acts of one day in one thread. No `combine`.
- "One event?" notices: read against the page; each pair is two acts.

## After the merges

The held file holds four ops. The merger runs them after runs 8 and 10 are merged:

- `cite` on run 8's `cal.1963-10-04.africa` (the Gambia's self-government), with `on:` its first sentence: merge it.
- `add-words` on the same entry, the British government's refusal to set a date for independence, as Xinhua reports it on the 5th: merge it.
- `follows` on `cal.1963-10-04.africa-2` (Jawara at the midnight celebration), after run 8's `cal.1963-10-04.africa`: merge it.
- `follows` on `cal.1963-10-05.china-foreign-37` (Ke Qingshi's banquet for Lukman), after run 10's `cal.1963-10-05.china-foreign-12` (the exhibition tour), on Lukman's words at the banquet: merge it.
- Not in the held file: after run 10 merges, add "See [[cal.1963-10-04.cuba]]." to the note of `cal.1963-10-05.cuba` (the small farmers back that law), by an `edit` on the merged entry.

## Works with no card

None.

## Waiting for a Sonnet reader

- *Renmin ribao*, Oct. 8, 1963, whole. The reader fetched it and only skimmed it; nothing is entered from it.
- *Renmin ribao*, Oct. 7, 1963, p. 1, the surgery report: the reports on the replanted hand at the international surgical congress at Rome and at the eighth national surgical congress, and the replantation itself (dates not given on the page).
- *Renmin ribao*, Oct. 7, 1963, p. 3, Cheng Liangping's feature and the closing dispatch: the words of Bellaouni (former Minister of Information), Kiouane (former head of the Algerian mission in Peking), the Foreign Ministry official and the other visitors quoted, each undated.
- *Renmin ribao*, Oct. 7, 1963, p. 3, the Njoto item: Thanat Khoman's "volcano" remark, "recently".
- *Renmin ribao*'s own first reports of the Algiers opening (Aug. 31) and the closing (Sept. 28), in the issues of about Sept. 1–2 and Sept. 29–30, 1963.
- The reader's list, unchanged: Oct. 9 to 31, 1963; May and June 1964; July 14–15, 1964; Sept. 25 to Oct. 4, 1964; Nov. 16–18, 1964; the DRV trade unions' communique of Mar. 12, 1964; the *PLA Daily* editorial of Nov. 18, 1964; *Renmin ribao*, Mar. 12, 1964, p. 3; the waiting-other-5 list that run 11 holds.
