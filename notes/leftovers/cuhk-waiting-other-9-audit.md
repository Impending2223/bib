# Audit of run waiting-other-9 (Opus, Dec. 10, 2026)

Patch `inbox/2026-12-10-cuhk-waiting-other-9.yaml`, corrected in place. `patch-check`: 0 errors, 66 warnings. The warnings are "a duplicate of ...?", "one event?" and the polity-tag notices; they are settled under "For the merger". The patch now holds 41 new entries (one of them a subentry, `part_of` the Mexico City luncheon), 1 `cite`, 1 `add-words`, 1 `names` and 1 `check`. It has no `edit` and takes no base.

## What was read

- Every *Renmin ribao* page the run cites or passes over, read again at cn.govopendata.com: Sept. 10, 1963, 4, 5 and 6; Sept. 11, 1963, 4 (its one cite); Sept. 11, 1963, 2, the Yang Caichun item only (a passed-over row); July 4, 1964, 2.
- The reader's note, its dating file, and its rows in `notes/nyt/passed-over-rmrb-1963-09.tsv`.
- The tree's and the ledger's entries of Aug. 29 to Sept. 10, 1963, and of July 3–4, 1964 (`./bib find`, `./bib ledger find`), and the tree entries the run points to (`./bib show`).
- The patches of runs waiting-other-4 to -8, for the same days. Run 4 is merged. Run 5 was being merged while this audit ran (its patch is now in `inbox/merged/`, not yet committed). Runs 6, 7 and 8 are in `inbox/`. Runs 10, 11 and 12, also in `inbox/`, were checked too.
- Rulings 114 as amended Dec. 10, 156 and 172.

## The citation form (ruling 156)

- Every cite had a parenthetical with the dateline and the day, "(Xinhua, Peking, Aug. 29)". R26a forbids that; the datelines are in the dating file. They are cut.
- Each new entry's note now gives the item's title in ruling 156's form, the pinyin, the characters in 〈〉 and the English, before the card: "Yi pi waiguo keren likai woguo" 〈一批外国客人离开我国〉 ("A number of foreign guests leave China"), [[w.renmin-ribao]], [Sept. 10, 1963, 4](...). A true author comes first (Han Shuying, Bai Ye, Wang Chengdong, Tan Feng, and "*Hongqi* Commentator").
- The card `[[w.renmin-ribao]]` stands for "*Renmin ribao* 人民日报". A `cite` or `add-words` op on a tree entry must begin with a card (`tools/bib/addops.py`, `cite`), so the one `cite` op keeps the plain card form with no title. The queued pass for ruling 156 (queue item 33a) can render it.

## The one cite of Sept. 11, 1963, 4

The cite on `cal.1963-09-10.china-leadership-2` (Zhou Enlai's luncheon for Tôn Quang Phiệt) is dropped. Nothing on Sept. 11, 1963, 4 bears on the luncheon. The page has no 孙光阀, no 越中友协 and no 西花厅. Run waiting-other-11 is reading Sept. 11 whole and will cite the right page if there is one.

## The Tôn Quang Phiệt departure

The reader's Check said the paper's date was "inconsistent" with the tree. It is not. The delegation left Peking by train on Sept. 5 to tour the Northeast (the headline is 赴东北参观访问). Run waiting-other-7 has it arriving at Anshan from Shenyang on Sept. 8 and touring the Anshan steel plants (`cal.1963-09-08.china-foreign-9`, `cal.1963-09-09.china-foreign-4`). Zhou received it in Peking on Sept. 10 and Chen Yi on Sept. 11. The Check now asks only for the day the delegation came back to Peking. It gives no link to those later entries, because a note points back.

## The departures of p. 4, one entry each

The list 一批外国客人离开我国 has twelve items. The reader made one entry each, except the five army basketball teams, which were one entry. No two items are one act: each is a different group, and where two left on the same day they left by different means or from different cities.

- The five army basketball teams (Soviet, Romanian, Czechoslovak, Bulgarian, Hungarian) are now five entries, `cal.1963-09-04.china-foreign-3` to `-7`. The page says they left "on Sept. 4, 5 and 7", one after another, and does not say which team left which day. Each is "Sept. 4–7", with a Check on the day.
- The Vietnamese and Albanian army teams of Sept. 8 (another item, 越阿军队篮球代表队) are now two entries, `cal.1963-09-08.china-foreign-16` and `-17`. They left on different trains, one in the morning and one in the evening, for the south and for the Northeast. The page gives the teams, the colonels, the times and the places each in the same order (分别). The pairing follows that order, with a Check.
- Each departure now names its leader and its means, as the page gives them. The leaders the page names only in characters are given in quoted pinyin with a Check (R59, 5): "Li Dan" 李丹, "Jin Rongxi" 金容熙, "Wu Tang" 武堂, "Ruan De" 阮得 and "Cha Jiang" 茶江, "Laxi'en Kanei" 拉西恩·卡内, "Ke'erdi" 柯尔迪, "Dasongdu" 达松都, and the four Ceylonese.
- Places: three items name no place. The two members of the Vietnamese film delegation "leave for home by train"; Allende's wife and daughter leave "China" by air; the two Japanese leave by air "by way of Guangzhou". Their `place` is taken out. The reader had Peking for all three.
- Times: the Indonesians left Guangzhou in the morning of Sept. 2, and the Japanese in the morning of Sept. 1. Each now has its `time_range` and "The words:". The reader had tagged them `ok:fields-time`.

## Errors corrected

- Mexico City (`cal.1963-09-05.china-foreign-3`): the host is the Mexico–China Friendship Association (墨西哥中国友好协会), not a "Cultural Exchange Institute", and the luncheon marks the association's tenth anniversary. It was not "for the Chinese art exhibition". It was held in the afternoon (五日下午) at the Shanghai restaurant, so it now has the afternoon in Mexico City's zone. The page names those present; they are in the line. The speech (`-4`) now says what the executive chairman said. His name is given as "Luyisi Tuoleisi" 路易斯·托雷斯 with a Check, because "Luis Torres" was a reading the page does not give. His "Names:" entry and the guessed key are taken out.
- The art show (`cal.1963-09-03.china-foreign`): the page says 九月三日开幕, so Sept. 3 holds. The line now gives the nearly 200 works and Miss "Puliduo" 普里多, the association member who began it. The page does not name the city, so the line says "In Mexico" and the place stays Mexico City by the dateline, with a Check.
- The Guinean freighter: "Simandou" was a guess. It is now "Ximendu" 西门杜, with a Check. Its 15,000 tons and its voyage from Casablanca are added.
- Algiers (`cal.1963-08-29.china-foreign`, `cal.1963-09-05.china-foreign`): the delegation went at the Algerian government's invitation, for two weeks. Ding Xilin is deputy director of the Commission for Cultural Relations with Foreign Countries, and Wang Kuang is of the standing council of the people's association. The three Algerian officials at the airport are named in quoted pinyin. The reader's two "To check:" sentences named no work; one is cut and the other becomes the Check on the names. The arrival entry named Ding Xilin in "Names:" without naming him in the line; he is now in the line.
- The chess matches (`cal.1963-09-08.china-foreign-13`, `-14`): the dispatch is of the 8th, not the 9th. The results of the first round are added. The Soviet players are given in quoted pinyin. The reception by Huang Zhong and Jin Jianping is now "By Sept. 8", with a Check: the page says only that it came before the matches. Its place, which the page does not give, is taken out. The `follows` link stays; its basis is the page's own words (在友谊比赛以前).
- The AAPSO item (`cal.1963-09-08.china-foreign-15`): it is the Chinese delegation to the executive committee's meeting that arrives, not "the executive committee's delegation". The dates the page gives for the meeting are added. The entry is also listed under `china-afro-asian`.
- The army basketball teams: the colonels go with the two teams on their tours (陪同); they do not "see them off". The teams were going to the south and the Northeast, not home. The first colonel is 邵钟, not 邵忠.
- Allende (`cal.1963-09-07.china-zhou-foreign`): the tag `name:allende-salvador` matches no key. The key is `allende-gossens-salvador`, which the tree's Sept. 6 entry uses (`sources/polities.yaml`). The departure is not Zhou's act, so it is filed again under `china-foreign` with a new id, `cal.1963-09-07.china-foreign-4`. The old id's claim is released.
- Siping: the dispatch is 新华社长春三日电, so the report is "By July 3", not July 4 (R15a). The entry now has a new id, `cal.1964-07-03.china-economy`, and the old claim is released. "From about 20" primary schools is now "from over 20" (二十多所). The 12,000 houses repaired and over 500,000 square meters built are added.
- The milk workshop: 乳牛场 are dairy farms, not "herds".
- The lychees: the item has no dateline, and it names southern Fujian and seven counties and cities. The place is now Fujian, not Zhangzhou. The crop is an estimate (预计), so the Check now asks for the final crop (R50). The Checks "the paper's figures not read against a second source" checked nothing and are cut, on all three July 4 entries.
- The typhoon: "force 12 and over" (十二级以上), not "force 12". It struck at night (七日夜), so it now has the night `time_range`.
- Hebei: "Peking–Guangzhou railway", not "Peking–Canton" (R19a; the tree has both forms, the Pinyin three times to one).
- The Health Ministry notice: a ministry's act has no seat (R59, 10), so the place Peking is taken out. The line now gives what the notice asks. Wang Cunbai 王存柏 and Qiu Caikang 丘财康 are named and tagged.
- The radios: the dispatch gives no place, so the place Peking is taken out. The Songhuajiang 601 and Feile 2JI sets are added beside the Meiduo 28A.
- Xinjiang and Inner Mongolia: each report is about the whole region, so the place is the region, not its capital.
- *Hongqi* (`cal.1963-09-10.china-polemic-2`): the line said only that the article was reprinted. It now gives what the article argues (R8a), as the act of *Hongqi* no. 17, which the paper reprints. Nehru, Tito and Khrushchev, named in the line, are tagged. The issue's day is a Check.
- Han Shuying's article: the title is filled in, and the reader's Check "the title not copied" is gone. The article was printed on Sept. 10, so the entry is "Sept. 10", not "By Sept. 10". The line now gives the argument.
- The two pieces of p. 6: the authors' characters are added, and the line says what each piece is about. Bai Ye, Du Changgen and Wang Chengdong are tagged.
- R15a: every "By" entry now ends with "Check: the day". The reader had left that sentence off all of them.

## Added to tree entries

- `cal.1963-09.china-2` (the Chinese economic exhibition at Algiers): a cite of Sept. 10, 1963, 4, `on:` "A Chinese economic exhibition;". The page says the exhibition was then being held. One new sentence, from the same page: Xiao Fangzhou heads its mission. He is also named and tagged.
- `cal.1963-09.africa-2` (the AAPSO meeting at Nicosia): a Check. The paper calls it the executive committee's meeting, set to open Sept. 10 for three days. The tree, from Friedman, calls it the council's.

## The passed-over rows (`notes/nyt/passed-over-rmrb-1963-09.tsv`)

- Sept. 10, 1963, 4, the four crop reports under one headline (力争秋季多收粮棉): not R26b(g). That clause takes out one workshop's, one worker's or one commune's record. These four are reports of Ningxia's irrigated district, Yibin prefecture, Anhui, and Jiang County, Shanxi. Under ruling 120, a prefecture or a county is a level of government. Yibin reports a severe drought and Anhui waterlogged cotton in Huaibei, which are signs of strain (R26b(e)). Jiang County's party committee acts on the two proposals of the national conference of cotton counties. The row is taken out. The four reports wait for a reader (below).
- Sept. 11, 1963, 2, the Yang Caichun feature: held as R26b(g) for the Baihua station's records and deeds. One act in it is not covered by (g): early in 1963, Lijiang County agreed to keep him at Baihua and to put him over the county's twelve stations. That is a county's decision (ruling 120). It waits for run waiting-other-11, which reads Sept. 11 whole.
- Added: the photograph on Sept. 10, 1963, 4, of one commune's horses at a machine well in Sonid Right Banner, R26b(g).

## Duplicates and the other runs

- Every "a duplicate of ...?" and "one event?" warning names a different act: Chen Yi's cables, Peng Zhen's and Zhu De's receptions, Yang Shangkun's day, the Korean film week, the other departures, the other China-economy and propaganda items of the same day, and "On the question of Stalin" (`cal.1963-09-10.china-polemic`). None records an act of this patch.
- Runs 4 to 8 add nothing on the patch's days that duplicates it. Run 7's Sept. 8–9 entries (the Korean anniversary meetings, and Tôn Quang Phiệt's delegation at Anshan) are other acts.
- No op of this patch takes a base, and none names an entry that runs 4 to 8 add or edit. The tree entries it names (`cal.1963-09.china-2`, `cal.1963-09.africa-2`, `cal.1963-09-03.china-army`, `cal.1963-09-03.china-leadership-2`, `cal.1963-09-06.china-leadership-4`, `cal.1963-08-07.china-leadership-2`) are touched by none of those runs. `cal.1963-09-06.china-leadership-4` is also named by a held op in `inbox/held/` that no merge reads.
- Run waiting-other-11 names this patch's `cal.1963-09-08.china-foreign-15` in a "See" and also points to `cal.1963-09.china-2`. Run waiting-other-12 cites `cal.1963-09.china-2`. Their ops on it are additive and do not conflict with this patch's.

## For the merger

- `--take keep` for every "a duplicate of ...?" warning. No pair is a duplicate to combine.
- Merge this patch before run waiting-other-11, which links to one of its entries. It can merge before or after runs 6, 7 and 8.
- After runs 7 and 9 are both in: run 7's Anshan entries (`cal.1963-09-08.china-foreign-9`, `-11`, `cal.1963-09-09.china-foreign-4`) can point back to `cal.1963-09-05.china-foreign-2`, where the Northeast tour begins.
- `./bib check` did not finish within ten minutes here, so the merger runs it. `patch-check` found every tag's key, including the ten new rows.

## Names

- Rows added at the end of `sources/people.yaml` (ruling 172): Xu Tianli, Zhang Donglu, Jian Mingji, Shao Zhong, Ren Dacheng, Wang Cunbai, Qiu Caikang, Du Changgen, Bai Ye, Wang Chengdong. The reader added Ding Xilin, Wang Kuang, Xiao Fangzhou, Zhu Ziqi, Jin Jianping and Han Shuying. The reader also added Zhou Erfu, Zeng Sheng and Zhang Chong, for Sept. 11; no entry uses them yet.
- Names given only in characters stay in quoted pinyin with a Check and no key: the three Algerian officials; the seven Mexicans, the chairman and Miss "Puliduo"; the three Soviet players; the leaders listed under the departures; "Zhuoma" 卓玛, a character in a story.
- Furuya Sadao 古屋贞雄 and Hatada Shigeo 畑田重夫 keep the reader's Japanese readings, with a Check, and no key (see "Defaults").

## Defaults taken (for `notes/minor-rulings.md`; the owner may overrule)

- The five army basketball teams of Sept. 4–7 are five entries, each "Sept. 4–7", because the paper gives no team its day. To overrule: one entry.
- The Vietnamese and Albanian teams of Sept. 8 are paired with their colonels, times and places by the order of 分别. To overrule: one entry, unpaired.
- Ruling 156's title is put before the card `[[w.renmin-ribao]]`, which stands for the paper's name. The run's `cite` op on a tree entry keeps the card alone, because the tool requires it. To overrule: the form without the card, as the *Cankao xiaoxi* run of Jan. 15, 1960 writes it.
- Japanese names the paper gives in characters keep their usual Japanese readings, with a Check, as the tree does ("Takenaka Tsunesaburo", "Suzuki Kazuo"). They are not written in quoted pinyin. To overrule: quoted pinyin, as for other names given only in characters.
- The Sino-Soviet chess matches and the reception before them stay as entries. A deputy director of a state commission receives the Soviet players, at the height of the polemic. To overrule: pass the match over as sport (R18), and keep the reception.
- The photograph of the Sonid Right Banner horses is passed over under R26b(g), though its caption gives the Tamqin grassland's 35 wells. To overrule: an entry, "By Sept. 10".

## Works with no card

- *Hongqi* 红旗 (the journal): no card. It is needed for "To check: *Hongqi*, 1963, no. 17" on `cal.1963-09-10.china-polemic-2`. `notes/guide/reading-a-copy.md` now names an online copy of *Hongqi*.

## R0

Nothing disregarded. The message that sent this audit lists the pages to read and the work still waiting; it narrows nothing.

## Waiting for a Sonnet reader

On this run's pages, not entered (an audit makes no first reading):

- Sept. 10, 1963, 4, Xinjiang: the two stock routes of over 40 km that the state helped the Tekes and Yining county communes build this year; the bridge in Gongliu County; Altay's 148 km of stock routes built with state funds; and the region's other figures (158 breeding stations in Ili, over 700 veterinarians, 50,000 mu of new pasture in the Pamirs, Altay's farmland tripled and 300,000 square meters of new housing).
- Sept. 10, 1963, 4, Inner Mongolia: over 100 bodies and over 1,000 persons rewarded in 1962 for their use of Mongolian; the Mongolian-language plays and operas staged since last year (*Jin ying*, *Danabala*); the feature films dubbed into Mongolian; the textbooks; the six leagues' papers in both languages; the Mongolian edition of Mao's *Selected Works*, vols. 1–4.
- Sept. 10, 1963, 4, Hebei: Baoding prefecture put 80 percent of its labor to draining, and 2 million mu revived; the Ci County party committee sent 70 percent of its cadres to the teams.
- Sept. 10, 1963, 4, the four crop reports (above): Ningxia's irrigated district; Yibin prefecture's drought and late crops; Anhui's cotton, with Huaibei waterlogged and Dangshan's 30,000 draining; Jiang County's meeting on the two proposals of the national cotton conference.
- Sept. 10, 1963, 4, the radios: the second dispatch of the 8th, on six cheap new models, tube and transistor, on sale at Wuhan, Shanghai, Tianjin, Peking and Jinzhou, with three more to come.
- Sept. 10, 1963, 4, Mexico City: the Chinese economic and trade exhibition being prepared there.
- Sept. 10, 1963, 5, the *Hongqi* article: the press reports it quotes: the *New York Herald Tribune* after the CPSU's open letter; Indian papers on Khrushchev and the United States, and lately on Indo-Soviet relations; the Japanese *Economist* on the treaty.
- Sept. 11, 1963, 2: Lijiang County's decision of early 1963 on Yang Caichun (for run waiting-other-11).

Not reached by the reader. Run waiting-other-11 reads these now; they were not read here:

- Sept. 11, 1963, whole (the reader read it but entered nothing; the next reader enters it from p. 1).
- Sept. 10, 1963, 3: Khemisti; the second Saigon dispatch; the table-tennis association's statement and the Prague congress it refers to.
- Dec. 20, 1963, 3: the dated acts of the Xinhua survey of the American economy; Taylor's flight of Dec. 18 over the eastern sector and his talks at New Delhi.
- From the waiting-other-5 and -7 audits' lists: Sept. 29–30, 1963; Oct. 2–3, 1963, beyond Oct. 2, 1; Dec. 17–19, 1963; Jan. 3, 1964, 3; and in 1964 Mar. 12–13, Apr. 19, the CPPCC's May Day meeting, May 10–11 (the Maladi banquets), June 13, 3, July 15, Sept. 29 to Oct. 3, Nov. 15–18 and Dec. 21; May 8, 5 and May 9, 2–4, when a copy is found.
- The speeches still in sitting lines from run 7 (its "Defaults"), for the queued pass under ruling 114.
