# Audit of run waiting-other-10 (Opus, Dec. 10, 2026)

Patch `inbox/2026-12-10-cuhk-waiting-other-10.yaml`, corrected in place. `patch-check`: 0 errors, 144 warnings. The warnings are "one event?", "a duplicate of ...?" and polity-tag notices; they are settled under "For the merger". The patch now holds 95 new entries: the reader's 89 (the reader's note says 93; the patch held 89) and six made by splits. It also holds 7 `cite`, 3 `add-words`, 3 `names`, 2 `follows` and 1 `place-key`. The five Jianzhen parts stay in `notes/leftovers/cuhk-waiting-other-10-held.yaml`, corrected there.

## What was read

- Every *Renmin ribao* page the run cites, read again at cn.govopendata.com: Oct. 4, 1963, pp. 1–3; Oct. 6, 1963, pp. 1–6.
- The tree's entries the patch touches (`./bib show`): the reception (`cal.1963-10-05.china-leadership`), Peng Zhen's ribbon-cutting (`-5`), Chen Yi's flight to Hangzhou (`-6`), Zhou Jianren's banquet (`-7`), the Honduran coup (`cal.1963-10-03.latin-america`), the White House statement of Oct. 2 (`cal.1963-10-02.vietnam-force-levels-2`).
- The tree's and the ledger's entries of Sept. 28 to Oct. 6, 1963 (`./bib ledger find`), and the patches of runs waiting-other-5 to -9 for the same days.
- The reader's note, its dating file and the held ops.
- Rulings 114 as amended Dec. 10, 156 and 172.

## Runs 5 to 9: bases and ids

- No op in the patch takes a `base`. There is no `edit` op.
- No added id is one runs 5 to 9 add.
- The patch's ops on tree entries are additive (`cite`, `add-words`, `names`, `follows`). Run 6 adds ops to `cal.1963-10-03.china-leadership-2` and `cal.1963-10-03.china-leadership`; this patch writes nothing on them. Run 8 adds an `add-words` and a `check` to `cal.1963-10-05.china-leadership-5`; this patch adds a `cite`, a `follows`, an `add-words` (a sentence at the end) and a `names` there. Both are additive, so the merge order does not matter; the two added sentences will stand in merge order.
- Ids of runs 6 and 8 are named only as plain text in notes, not as links or in `part_of` or `follows`.
- The held ops name run 8's sitting `cal.1963-10-04.china-foreign-5` and stay held.

## Sittings under ruling 114 as amended

- The opening of the Japanese Industrial Exhibition had no sitting. The reader made the seven speeches parts of nothing and set them after Peng Zhen's ribbon-cutting (`cal.1963-10-05.china-leadership-5`). The page has the ribbon cut after the ceremony ended (仪式结束后). New sitting `cal.1963-10-05.china-economy-9`: the ceremony on the square of the Peking Exhibition Hall, over 4,000 present, the Chinese and Japanese leaders, the flowers and the 50 messages. The seven speeches (`cal.1963-10-05.china-economy-2` to `-8`) are now its parts. Zhou's message and Ishibashi's opening words take no `follows`: the page does not give the place of the message. Ishibashi, Suzuki, Nan, Shukuya, Chu and Saionji keep the printed order. The tree's ribbon-cutting takes a `follows` on the sitting, a cite of p. 1 and a sentence on who toured with Peng.
- Ishibashi's reception: the three parts are right. Zhou's line now has his widening of Ishibashi's remark, which the page gives.
- The Korean youth rally, the women's banquet and the Indonesian attaché's reception: parts right. The women delegates' eight speeches are reported together, with no words of any one; they stay in the line.
- The sports delegation's founding meeting: Chen Yi's speech is its part. Right.
- Xinhua's meeting for the three agencies: the four speeches are reported together; they stay in the line.
- The Warabiza performance: one speech, "Hengshan Mao"'s, before it. It stays in the line, now with its words (thirteen years in a village of Akita, the songs collected, the fighting friendship).
- Zhou Jianren's banquet at Hangzhou: the two speeches are reported together; the reader's `add-words` on the tree's line is right.
- The Jianzhen meeting (held): Chu's opening, Zhao's, "Jingang Xiuyi"'s and "Andeng Gengsheng"'s speeches and the gifts are parts of run 8's sitting. Right.

## Other splits (R17: one act an entry)

- Lin Feng's reception and the NPC Standing Committee office's party after it (接见以后) were one line. The party is now `cal.1963-10-05.china-united-front-3`, after the reception.
- Wang Yuxian's banquet and Jin Zhonghua's meeting with the six delegations before it (宴会前) were one line. The meeting is now `cal.1963-10-04.china-foreign-21`; the banquet follows it.
- The U.S. note of Sept. 19 and the State Department spokesman's statement were one line. The note keeps the Sept. 19 entry (Chiang Kai-shek's signature valid), with "Made public" for the spokesman. The spokesman's statement is now `cal.1963-10-03.testing-2` ("By Oct. 3"): the note went Sept. 19; Mongolia's and the GDR's signatures not accepted. The page gives that last point as the spokesman's, not the note's.
- Greece: three acts in one line. Now three entries: the dissolution announced, Sept. 26 (`cal.1963-09-26.europe-and-the-alliance`); Pipinelis's resignation accepted, Sept. 28 (`cal.1963-09-28.europe-and-the-alliance-2`); Mavromichalis takes office, Sept. 28 (the reader's id), after it (在这以前).
- The Algerian delegation's day: the reader's send-off line had Chen Yi "see off" the delegation; he went with it (陪同). The line is now the send-off by Burhan and the others with 1,000 people, and the Young Pioneers' flowers. The Hangzhou line is now the welcome by Zhou Jianren, Wang Qi and 500 people; the page gives no flowers there. The tree's Chen Yi journey (`cal.1963-10-05.china-leadership-6`) stays a third act. The tree's banquet (`-7`) now follows the boating at dusk (傍晚, then 今天晚上).

## Errors corrected

- The Belgian Communists' visit to Albania was on the thread `china-foreign` and had a place of Tirana. It is China's foreign relations only by the paper. Now `cal.1963-09-29.comecon` (the thread for Albania), no place (the visit was across the country), the visit's end on Sept. 29. The old claim `cal.1963-09-29.china-foreign-7` is released.
- The 264th warning (`cal.1963-10-03.china-foreign-40`) had a place of Peking. A ministry's act has no seat unless the record names one (R59.10). Place and "Peking" taken out.
- Zeng Sheng's banquet: "They had flown in from Peking that day" is not on the page. Taken out.
- The reporters' account: "40 prefectural assembly speakers" is the speakers of 40 prefectural and city assemblies. The $110 million is the forecast of Shukuya and the secretary general, "Yachuan Junfu" 押川俊夫, not the reporters'.
- The water works: "over 40 districts can irrigate 10,000 mu" is over 40 irrigation districts of 10,000 mu or more.
- Hong Kong: the celebrations "running past Oct. 4" were set to run past it, by a dispatch of Oct. 1.
- Wang Shusheng is 大将, a general, not a marshal (the send-off; the attaché's reception). Now "Gen.", as the tree has him.
- The review of *The Young Generation*: "She says", "She calls" are now "Zhu says", "Zhu calls". The page does not give the reviewer's sex.
- Guevara: "Check: the Cuban press printed the speech on Sept. 30" is a fact the page gives. Now a plain sentence.
- Home: the page gives the remarks on trade and ideas, on Eastern Europe and on Khrushchev after the account of the television address of Oct. 2, with no day of their own. Each line now has a Check for it.
- The Congo: place Léopoldville, the gazetteer's key and form.
- The cites on tree entries carried parentheses that summed up the content (the reception; the departure; the banquet; the Honduran coup). R26a lets a parenthesis say only which words a source bears. Now plain.
- Missed cite: the White House statement of Oct. 2 is on p. 5. Two cites on the tree's `cal.1963-10-02.vietnam-force-levels-2`, on the statement's release and on the "deeply serious" political situation.

## Names

- Wang Wei 王伟 at the Korean rally is the Youth League secretary the tree's `wang-wei` names (the same characters). The tag the reader dropped is restored.
- Tree forms now used: Chadli Bendjedid 本·杰迪德·沙德利 (the Algerian military delegation's head; the reader's "Bendjiedide Shadeli" and its Check gone); Hirano Yoshitarō; Soesanto Tirtoprodjo 苏山多·蒂托普罗佐 (the Indonesian judge; Check gone); "Ayete Ximijiu"; "Fu Zhagelofusiji" (the chess player; the Check on the other two gone, the tree's Oct. 2 entry names them); "Feinanduo Gongsalaisi Wulisa'er" (the Chilean poet, two entries).
- Japanese persons the paper gives only in characters, and the tree does not have, are now quoted Pinyin with a Check: "Yuan Tailang" 原太郎 (the Warabiza head), "Zhezhi Xiuchen" 柘植秀臣 and "Jingshang Qing" 井上清, "Pingye Sanlang" 平野三郎 and "Chuanlai Yiguan" 川濑一贯 (the exhibition's vice presidents), "Yachuan Junfu" 押川俊夫. In the held ops: "Rongrui" 荣睿, "Tuqi Shanmo" 土岐善麿, "Benxiang Xin" 本乡新.
- Popescu: the paper gives 波佩斯库 and 季·波佩斯库; the tree has another Popescu as "Yang Bopeisiku". Now "Bopeisiku" and "Ji Bopeisiku", with a Check.
- Lin Biao's cable: Bohumír Lomský now has the page's characters, 波胡米尔·洛姆斯基.
- The 18 register rows the reader added: right, but for two. `hara-taro` is taken out (the name is now quoted Pinyin). `hirano-yoshitaro` now has the name as the tree writes it, Hirano Yoshitarō.
- Rows added (ruling 172) and the persons tagged and named: Li Furong, Wang Qi, Huang Oudong, Zhang Su, Wu Xinyu, Zhao Boping, Lin Qiaozhi, Li Qitao, Wang Zhaohua, Qian Liren, Sun Yiqing, Zhang Chengzong, Zhao Zukang, Ren Yinglun, Han Beiping, Zhao Feng, Zhu Kaiyin, Shi Linfeng, Li Guangxiang, Li Xuexian, Li Lin, Wu Feng, Lian Yunshan, Wu Delie, Zhu Shulan, Du Bingheng, Wang He, Yang Min, Chadli Bendjedid, Bohumír Lomský, Stylianos Mavromichalis, Panagiotis Pipinelis, and Chen Yun 陈耘 the playwright (`chen-yun-2`, kept apart from Chen Yun 陈云).
- Persons with keys now tagged: Huang Zhong and Xu Yinsheng (the sports delegation), Han Su-dong (the Korea–China Friendship Association), Chiang Kai-shek (the note of Sept. 19), King Paul (`paul-i`, the Greek entries), Wang Yuxian and Lin Feng (the new entries).
- Names given only in characters stay quoted, without a key, with a Check, as the reader wrote them.

## Defaults taken (for `notes/minor-rulings.md`; the owner may overrule)

- Where a sitting's speeches are reported together, with no words of any one speaker, they stay in the sitting's line (the women delegates; the news-agency heads; Zhou Jianren and Ouzegane). To overrule: a part for each speaker.
- A Japanese person's name given only in characters, not in the tree, is quoted Pinyin with a Check, even where the reading is well known (Inoue Kiyoshi, Hara Tarō). A European name the page spells out for a person it identifies by office is written in its Latin form (Lomský, Pipinelis, Mavromichalis). A fixed name of a famous place keeps its form (Tōshōdaiji). To overrule: the reading in each case.
- The sports delegation's founding meeting takes no `follows` before the tree's audience of Oct. 3 (`cal.1963-10-03.china-leadership`). The meeting's day is not given ("By Oct. 3"), so the page does not show the two on one day.
- The Belgian visit to Albania (Sept. 8–29) is entered at its end, Sept. 29, longer than a week. The page gives no act inside it.

## For the merger

- Merge after runs 6 and 8 or before them; either order works (no base, no shared id).
- `--take keep` for every "a duplicate of ...?" warning (67). Each pair is two acts: the exhibition's sitting, its parts and the ribbon-cutting; the reception's parts; the Algerians' send-off, arrival, factory visit and boating, beside the tree's journey and banquet; the Lukman party's departure, arrival and tour; the rally and its parts; departures of different visitors; the Bucharest events of three days; the intrusion and the warning of Oct. 3, beside those of Oct. 2; the editorial and Chen Yi's cables; the literary items of p. 6; Nigeria's republic beside Haile Selassie's visit; the two Cuban acts; the two Japanese items; the two Indian items; the three-power communique and the spokesman.
- No pair is a duplicate to combine. Runs 5 to 9 hold no entry for the same act on these days (checked against the ledger: run 6's Hong Kong and Macao meetings, run 8's Jianzhen sitting, chess dinner, Bida's arrival and Wirjono's flight are other acts).
- The "one event?" notices (77) are the same pairs and the parts of sittings.

## After the merges

When runs 6 and 8 are in the tree:

1. The five Jianzhen parts. Claim their ids again with `./bib ledger add`: `cal.1963-10-04.china-united-front`, `-2`, `-3`, `-4`, `-5`, thread `china-united-front`, date 1963-10-04 (or the next ids `./bib new-id` gives, rewriting the `follows` chain to match). Copy the five `add` ops from `notes/leftovers/cuhk-waiting-other-10-held.yaml` into a patch. They are corrected: the first part no longer `follows` its own sitting; Zhao's last clause reads as the page has it; the Japanese names are quoted Pinyin with a Check. `patch-check`, then merge.
2. The cites. Add `cite: {id: cal.1963-10-04.china-foreign-5, item: '[[w.renmin-ribao]], [Oct. 6, 1963, 2](https://cn.govopendata.com/renminribao/1963/10/06/2/)'}` (the sitting: 1,500 people, the CPPCC auditorium, the banner, those present). The reader's held cite of p. 1 on `cal.1963-10-05.china-leadership-5` is in this patch already and is not needed again.
3. The Algerian names, on run 6's `add-words` in `cal.1963-10-03.china-leadership-2` (the tree's entry). An `add-words` after the sentence that ends "and the delegation's three members.", words: ' The three are "Demagelatelusi Labi" 德马格拉特鲁斯·拉比 of the Foreign Ministry, "Muhanmode Salahe Yaxiyaxiong" 穆罕默德·萨拉赫·亚希亚雄 of the FLN''s central leadership, and "Malika Wuzijiani" 玛莉卡·乌兹加尼, head of the Minister of State''s office.', item: '[[w.renmin-ribao]], [Oct. 4, 1963, 1](https://cn.govopendata.com/renminribao/1963/10/04/1/)'; and a `check`: 'Check: the three names in Latin letters.'
4. The `follows`: none. The reader's held `follows` of the audience on the founding meeting is dropped (Defaults, above).
5. The plain ids to make links: in `cal.1963-09-30.china-polemic`'s note, `cal.1963-10-01.china-polemic (run waiting-other-6)` becomes `[[cal.1963-10-01.china-polemic]]`; in `cal.1963-10-05.china-foreign-24`'s note, `cal.1963-10-04.china-foreign-6 (run waiting-other-8)` becomes `[[cal.1963-10-04.china-foreign-6]]`; in `cal.1963-10-05.china-foreign-21`'s note, `cal.1963-10-04.china-foreign-9 (run waiting-other-8)` becomes `[[cal.1963-10-04.china-foreign-9]]`. The note of Zeng Sheng's banquet no longer names run 8's `-12`. Each is an `edit` with the base `./bib show` prints, `kind: reword`, or a hand edit of the merged file.
6. Run 8 writes the Indonesian judge as "Sushanduo Dituopuluozuo" (`cal.1963-10-04.china-foreign-12`). The tree has Soesanto Tirtoprodjo. That is for run 8's audit.

## Works with no card

None. The patch cites `w.renmin-ribao` only. The papers it reports from (*Izvestia*, the *Washington Post*, *Akahata*, *Harian Rakjat*, *Hindustan Standard*, *Scinteia*, *Romania Libera*, *U.S. News & World Report*) were not read and have no cards.

## Waiting for a Sonnet reader

On the pages read, items the reader did not enter (an audit makes no first reading):

- Oct. 6, 1963, 2 (the reporters' account): Shukuya's press conference for Chinese and foreign reporters before the opening; Oshikawa's account of pressure on the Japanese government and business from Kennedy, Harriman, the Under Secretary of Commerce Roosevelt and Reischauer since 1962; Shukuya's and Oshikawa's survey visit to China in April 1963 and their return in early May; the Japanese government's grant of 150 million yen.
- Oct. 6, 1963, 5: Home's talks with Kennedy of Oct. 4 (not in the tree); the special NSC meeting of the afternoon of Oct. 2 as the paper gives it (the tree has the 519th NSC: a cite to weigh); the item from the advance issue of *U.S. News & World Report* on the McNamara–Taylor mission; *Pravda*'s editorial of Sept. 18 on the Indian border; the PKI's statement of June 3, 1963 and the National Front's resolution of Sept. 6, 1963, both named in the PKI's proposals; the Honduran coup's aims as Xinhua gives them (words for the tree's line).
- Oct. 6, 1963, 6: the two Peking productions of *The Young Generation* the review names, if the tree has no entry for them.
- Oct. 4, 1963, 1: the Algerian names (After the merges, 3).

From the reader's own list, not reached: the rest of Oct. 1 to 3, 1963 (the cites on run 4's entries); May 1964 (the Oct. 1964 items), June 13, 1964, July 14–15, 1964, Sept. 25 to Oct. 4, 1964 and Nov. 16–18, 1964 as the earlier audit lists them; the DRV trade unions' communique of Mar. 12, 1964 (pp. 4 and 5); the *PLA Daily* editorial of Nov. 18, 1964; Nie Rongzhen and the Tirana University delegation and Chen Pixian's banquet, Mar. 12, 1964, 3. Run waiting-other-12 reads from Oct. 7, 1963.
