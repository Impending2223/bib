# Audit of run waiting-other-5 (Opus, Dec. 10, 2026)

Patch `inbox/2026-12-10-cuhk-waiting-other-5.yaml`, corrected in place. `patch-check`: 0 errors, 46 warnings, all of them "one event?" and "a duplicate of ...?" warnings, settled under "For the merger". The patch now holds 39 new entries, 19 `cite`, 10 `add-words`, 7 `names`, 3 `follows`, 2 `check`, 2 `place`, 1 `edit` and 1 `variant`. Ledger: four claims released (`cal.1963-10-01.china-mao-foreign-2`, `cal.1963-10-01.china-foreign-5`, `cal.1964-05-09.china-mao-foreign-2`, `cal.1964-06-12.laos-2`); five new ids claimed (`cal.1963-12-19.indonesia-2`, `cal.1964-06-14.china-foreign-4`, `cal.1963-12-19.china-economy-2`, `cal.1963-12-12.peace-corps`, `cal.1963-12-14.peace-corps`). The dating file `notes/nyt/dating-2026-12-10-cuhk-waiting-other-5.tsv` is rewritten to match.

## What was read

- Every *Renmin ribao* page the patch cites, read again at cn.govopendata.com: Oct. 2, 1963, 1; Dec. 20, 1963, 3; Jan. 3, 1964, 1 and 3; Jan. 9, 1964, 1; May 10, 1964, 1; June 14, 1964, 1; June 15, 1964, 3; July 4, 1964, 2; July 7, 1964, 1; Nov. 1, 1964, 1, 2 and 3.
- The tree's entries the patch touches (`./bib show`), and the tree's and the ledger's entries of the same days (`./bib ledger find`), for duplicates.
- Run waiting-other-4's corrected patch and its audit note, for the days both runs entered.
- The reader's note, its dating file and its three passed-over rows.

## Folded into run waiting-other-4

Run 4 merges first. Where both runs entered one act, this run's op is taken out. Both runs cite the same pages, so no cite needed carrying over.

- `cal.1963-10-01.china-mao-foreign-2` (Mao receives Ishibashi) is run 4's `cal.1963-10-01.china-mao-foreign`. Add dropped, claim released.
- `cal.1963-10-01.china-foreign-5` (Liu and Zhu receive Son Sann) is run 4's `cal.1963-10-01.china-liu`. Add dropped, claim released.
- `cal.1964-05-09.china-mao-foreign-2` (Mao receives the Burundi delegation) is run 4's `cal.1964-05-09.china-mao-foreign`. Add dropped, claim released. Peking is not carried over: run 4's audit found Mao at Shanghai.
- The cites and add-words on `cal.1963-10-01.china-leadership`, `-5`, `-6` and `-7` are dropped. Run 4 has the same cites and the same words, with names ops.
- On `cal.1964-05-08.china-leadership-8` the cite, the add-words and the Check are dropped; run 4 has all three. The `variant` (the paper's date, May 9) is kept, because run 4 has none.

## Folded into the tree, or dropped as already there

- `cal.1964-06-12.laos-2` (Souphanouvong cables Chen Yi his condolences) is the tree's `cal.1964-06-12.china-leadership-5`. The add is dropped and its claim released. The tree entry now takes the paper's cite, the cable's substance as add-words (T-28s bombed the quarters June 11; the United States must bear the consequences and pay for the losses; the friendship will not be harmed), and a `place` op, Khang Khay, from the cable's "于康开" (June 14, 1964, 1). The reader's `follows` from this entry to the funeral had no basis and went with it.
- `cal.1964-01-08.china-leadership-7`: the cite, the add-words on the eight conferences and the Check were already in the tree (run 3). Dropped.
- `cal.1964-10-29.china`: the cite of Nov. 1, 1964, 1 was already there. Dropped.
- `cal.1964-01-02.china-leadership-2`: both cites dropped. That entry is the Cuban reception at Tirana. The Jan. 3 pages report Pino Santos's reception at Peking, which run 3 entered.
- The reader's Check on `cal.1963-12-13.peace-corps` is dropped. It reported other acts (the Senate's vote of Dec. 12, Shriver's figures), which are now entries of their own (below).

## Cites narrowed (R32)

- `cal.1964-01-01.china-leadership`: Jan. 3, 1964, 1 supports only the reception of the embassy's staff; it is now `on:` that sentence. A cite of Jan. 3, 1964, 3 is added `on:` the wreath and the museum (4 p.m., with Shehu).
- `cal.1964-01-02.china-leadership`: the paper supports that the talks opened Jan. 2 and who took part, not what was said. The cite is `on:` the first sentence, with "(the talks open Jan. 2; those taking part)", and add-words give the two sides' members, with a names op for those with keys.
- `cal.1964-01-07.china-leadership` and `cal.1964-01-08.china-leadership`: the paper says only that the talks went on (the afternoon of the 7th; the morning of the 8th). Each cite is `on:` the first sentence, with that parenthetical.
- `cal.1964-04-27.china-leadership`: `on:` the first sentence. The chronology's note on the nine Chinese is not in the paper.
- `cal.1964-06-14.china-leadership-3`: the page does not name Zhou at the rally. The bare cite is replaced by add-words (about 10,000 attend; Peng Zhen and Kawawa speak, their speeches printed) and a names op for Peng Zhen.
- `cal.1964-10-30.china-leadership-7`: the cite of Nov. 1, 1964, 2 is `on:` the airport sentence, "(the statement's text)".

## Errors of fact corrected

- Subandrio (`cal.1963-12-17.indonesia`): the paper says Deputy Prime Minister (副总理), not First Deputy. The line now says he spoke in support of the conference. The forward link to Dec. 19 is taken out of the note.
- Aidit (`cal.1963-12-18.indonesia`): Sukarno and Nehru are in the line; their name tags and Nehru's name are added.
- Sihanouk (`cal.1963-12-18.cambodia`): 龙金尼 is Nong Kimny, Cambodia's ambassador at Washington, a tree key; he is named and tagged. "Ambassador Yost" is now "Yuesite" 约斯特, with a Check whether he is Charles W. Yost. The place Phnom Penh is removed: the speech was in "Gongbu" 唝吥 Province, which has no gazetteer key. Harriman is Under Secretary and Acheson the former Secretary, as the paper says.
- The Khang Khay bombing (`cal.1964-06-11.laos-2`): the 10 a.m. and the six aircraft come from Chen Yi's letter of June 13, not the government's statement. The zone is now Asia/Vientiane (10 a.m. is 03:00Z), with a Check on whose clock.
- Souphanouvong's cables of June 11 (`cal.1964-06-11.laos-3`): the item is Peking, from the Voice of Laos; it has no Khang Khay dateline. The place and "Khang Khay." at the head of the line are removed; `ok:fields-place`.
- The funeral (`cal.1964-06-12.laos`): zone Asia/Vientiane for the afternoon. "General Xinjiapo" is now General Singkapo 辛加坡, the tree's form. The colonel is "Dun" 敦, in quotes; the guess that he was Kong Le's deputy is removed.
- Kawawa's visits (`cal.1964-06-13.china-foreign`): the paper says Dong Biwu and Tan Zhenlin went "分别", severally; "one group, the other" is gone. Dong is Vice-Chairman.
- Grippa (`cal.1964-06-13.china-foreign-2`): "Henri Glineur" and "Madeleine" were Latin forms the paper does not give; now "Hengli Gelina" 亨利·格利纳 (a Politburo member, who also came to the airport) and "Madelin" 玛德琳.
- The Summer Palace (`cal.1964-06-14.china-foreign`): the noon lunch at the Tingli Pavilion is split into `cal.1964-06-14.china-foreign-4`, with the midday band (R25b). No `follows`: the page gives the boat trip no hour, so the order is left as a Check.
- The boundary commission (`cal.1964-06-14.china-foreign-2`, `-3`): the ambassador is Tsebegmid, the tree's form; the Mongolian chief delegate is "Bata" 巴塔. Lu Qing is a PRC name and needs no Check on its form.
- The Albanians of Jan. 2 (`cal.1964-01-02.china-foreign`, `-2`, `-3`): "Cyril Pistoli", "Skurovti", "Petro Laraja" and "Buri" were guesses; now "Qilier Pisituoli", "Huaxier Sikuluofudi", "Peiteluo Lalaya" and "Mihaer Buli".
- The Korean rescue (`cal.1963-12-27.korea` to `-31`): Hwaryong is now Helong, a PRC county in Pinyin. The PRC pupils are in plain Pinyin: Han Shunzi, Nan Shuijin, Jin Songzhu, Shi Zhenzi (not "Zhengzi"). The Korean rescuers stay in quotes. On Dec. 28 the call was at the Lishu brigade, Han's village, not at her home. On Dec. 30 the place Helong is removed: the call was at Musan, in Korea.
- Nan Hanchen at Bamako (`cal.1963-12-18.china-foreign`): the zone is now Africa/Bamako. "Lamine Sou" and "Mamadou Diara" are now "Laming Suowu" and "Mamadu Diyala".
- The SNAM contract (`cal.1963-12-19.china-economy`): Li Qiang's reception "before the signing" is split into `cal.1963-12-19.china-economy-2`, with `follows` on the signing. "Leonardi" is now "Laiaonadi". Those present at the signing are added: Sun Jingwen, Xiao Fangzhou, Zhu Jianbai, Cui Ping, Ren Xiangwen, "Jiaoweiaailai" and "Tuosuoni".
- Chen Yu at Algiers (`cal.1964-10-29.china-foreign`): the zone is now Africa/Algiers. The Algerians are in strict Pinyin ("Safei Budisa", "Shafei Muhanmode Taha'er"). A Check says Chen Yu 陈宇 is not the key `chen-yu`, 陈郁.
- The youth delegation (`cal.1964-10-30.china-foreign-2`): "Abudula Azizi Saoudi" is now "Abudula Aqizi Sawudi".
- Kaunda (`cal.1964-10-27.china-africa-tour`): He Ying is ambassador to the United Republic of Tanganyika and Zanzibar, as the paper says.
- The GDR entries (`cal.1964-10-29.china-foreign-2`, `-3`): "Kurt Bork" was a Latin form the paper does not give; now "Kuerte Boerke", with "Laiman" and "Lie'ao Gelundixi".
- Wenling (`cal.1964-05-02.china-army`): the page says the morning (五月二日早晨), so the entry takes the morning band (Asia/Shanghai) and loses `ok:fields-time`. The commune is Goupeng 钩硼, not "Gouhai". The piece is Guo Shiqi's, Xinhua, Hangzhou, the 3rd. The line now tells the other boats that came up and that the action took two or three hours.
- `cal.1964-01-02.china-leadership-9` (Zhu De and the Japanese jurists): the add-words no longer say "It is the afternoon, at Peking"; the edit sets the band, and a `place` op sets Peking (Xinhua, the 2nd, no other dateline). The reader's Check on the hour is dropped as redundant.

## The reader's Checks on tree entries

- `cal.1963-12-18.economy`: the Check reported what the paper says Johnson said. It is now add-words with the paper as their source (the Seventh Fleet plan, Khrushchev, Latin America, Mann, the civilian staff and the bases), a names op for Khrushchev and Mann, and a shorter Check: these stand on the paper's Chinese account, the Public Papers not read for them, and `cal.1963-12-14.latin-america` dates Mann's appointment Dec. 14.
- `cal.1963-12-13.peace-corps`: the Check is replaced by two entries. `cal.1963-12-12.peace-corps`: the Senate passes the bill, $102 million against $59 million, with "To check:" the Congressional Record. `cal.1963-12-14.peace-corps`: Shriver's figures, "last week" in an undated item printed Dec. 20, so "By Dec. 14" with a Check on the day.

## Other additions on tree entries

- `cal.1964-06-13.china-leadership-3` (Chen Yi's letter): add-words from its text (six fighter-bombers at 10 a.m. on June 11; consultation at once so the conference can meet at Phnom Penh or Geneva).
- `cal.1964-06-13.china-leadership-2`: names op for Dong Biwu, Shen Yanbing and Zeng Yongquan.
- `cal.1964-06-13.china-leadership-5`: names op for Kang Sheng, Liu Ningyi and Zhang Shangming (a tree key). The Indonesians are in quoted Pinyin ("Lixi Tuobiyasi Pawulinusi", "Jiamalisi Tahelawei", "Supatuo Sutayue"); the region is East Nusa Tenggara, not "Lesser Sunda".
- `cal.1964-10-29.china-leadership-16`: names op for Yang Yong, Yan Hongyan, Liu Minghui and Qin Jiwei.

## The three passed-over rows (R26b, R18)

- The Nanliu brigade report (July 7, 1964, 1) and the Yidu River brigade report (July 4, 1964, 2): R26b(g) upheld. Each is one brigade's model deed, and neither is a national first. The campaign they belong to is entered through the editor's note, `cal.1964-07-07.china-propaganda`, under (d).
- The commentary "政治上的远见", by 亦辛 (July 4, 1964, 2, reprinted from *Beijing ribao*): not R26b(g). It is press comment on policy, which R13 and R26b(d) keep, and R18 does not take it out. It is an entry, dated by its report (by July 4). It waits for a Sonnet reader (below).

## The reader's defaults

- A Xinhua dispatch dated the Nth is dated the Nth (R15a): upheld. The paper's day is in the dating file.
- "Xiahu" folded into Ali Sastroamidjojo's entry: not upheld. The paper gives him as a second speaker on another occasion ("也说"); ruling 114's single sitting does not apply. He is now `cal.1963-12-19.indonesia-2`, "By Dec. 19".
- Names given only in characters: quoted Pinyin, then the characters, with a Check, as R59.5 asks. The reader's Latin guesses (Glineur, Madeleine, Pistoli, Laraja, Leonardi, Lamine Sou, Mamadou Diara, Kurt Bork, Cebegmid) are replaced. PRC names are in plain Pinyin. Persons the paper identifies by office and the tree already holds (Nong Kimny, Singkapo, Tsebegmid, the Albanian leaders in the Jan. 2 talks) are written in the tree's forms.

## Day order

- `cal.1963-12-19.china-economy` follows `cal.1963-12-19.china-economy-2`: the page says the reception came "签字前", before the signing.
- The reader's `follows` on `cal.1964-06-14.china-foreign-3` (the banquet after the session) and `cal.1964-10-29.china-foreign-3` (the dinner after the film reception) are kept.

## Defaults taken (for `notes/minor-rulings.md`)

- The noon lunch at the Summer Palace is split from the outing under R25b, though the outing has only "today": the lunch has its own part of the day. If the owner reads ruling 114 as keeping one outing in one entry, fold `cal.1964-06-14.china-foreign-4` back.
- The Albanian talks' members are written in their usual Latin forms (Çarçani, Nushi, Theodhosi, Shtylla, Nase), because the paper gives each one's office and the tree holds several of them. Only those with keys are tagged.

## For the merger

- Merge after run waiting-other-4. The variant on `cal.1964-05-08.china-leadership-8` needs no base and sits beside run 4's edit.
- The one `edit` (`cal.1964-01-02.china-leadership-9`, base 6209cb1d) is fresh from `./bib show`.
- Every "a duplicate of ...?" warning is distinct: `--take keep` for all of them. The pairs were read: `cal.1963-12-20.china-foreign` (the commentator) against `-china-leadership-5` (the NLF rally); Nan Hanchen at Bamako against Deng's Dec. 18 acts; the SNAM contract and its reception against Deng's approval of Dec. 19; Xiahu against Ali Sastroamidjojo; the Albanian health delegation's three calls against the Jan. 2 Center decision and the Moscow cable; the Tunisia announcement against the Tirana entries of Jan. 8; the Khang Khay bombing and Souphanouvong's cables against Unger with Souvanna; Kawawa's visits and Grippa's departure against Chen Yi's letter, the Center's group and Peng Zhen's dinner; the Summer Palace, the lunch and the boundary commission against each other; the Yemen editorial against Chen Yi's cable and CBC talk; Chen Yu, the GDR film reception and the farewell dinner against Peng Zhen's Kenyan guests and Chen Yi at Kunming; the youth delegation against Chen Yi at Karachi; the Algerian article against Zhu De with the Afghan king and Chen Yi at Algiers.

## Persons with no name key (for `sources/people.yaml`)

- PRC: Nan Hanchen 南汉宸; Li Dequan 李德全; Qu Wu 屈武; Zhang Zhirang 张志让; Han Youtong 韩幽桐; Yang Huanan 杨化南; Lu Qing 鲁清; Wang Zhaohua 王照华; Zhang Yin'an 张寅安; He Ying 何英; Zhang Haifeng 张海峰; Tian Ping 田平; Zhao Jianmin 赵健民; Zhao Zengyi 赵增益; Lai Yali 赖亚力; Song Yatian 宋亚田; Cui Qun 崔群; Sun Jingwen 孙敬文; Xiao Fangzhou 萧方洲; Zhu Jianbai 朱剑白; Cui Ping 崔平; Ren Xiangwen 任向文; Lü Yingjun 吕英俊; Huang Jinlong 黄今龙; Jin Ming 金明 of Helong (the register's `jin-ming` may be another man; not tagged); Ding Xilin 丁西林; Li Zhuping 李竹平; Ge Buhai 葛步海; Jia Zhen 贾震; Yu Mengyou 于梦尤; Gao Yunpeng 高云鹏; Chen Yu 陈宇 (not `chen-yu`, 陈郁); Guo Dakai 郭达凯; Ai Wen 艾汶; Wang Yutian 王雨田; Liu Xiwen 刘希文; Wang Ning 王凝; Gao Hong 高虹; Li Mingqiang 李名强; Guo Shiqi 郭世启.
- Others: Saionji Kinkazu 西园寺公一; Anwar Kadir 安瓦尔·卡迪尔; Singkapo 辛加坡; Adil Çarçani; Gogo Nushi; Koço Theodhosi; Behar Shtylla; Nesti Nase; Swai and Babu, Kawawa's ministers.

## Works with no card

None. Every cite is `w.renmin-ribao`.

## Waiting for a Sonnet reader

- July 4, 1964, 2: the commentary "政治上的远见" by 亦辛, reprinted from *Beijing ribao*. An entry under R13 and R26b(d), dated by its report.
- Dec. 20, 1963, 3: Taylor's flight over the eastern sector of the Sino-Indian border (Dec. 18) and his talks at New Delhi as the paper reports them; Yi Hong's article on the NATO council; the State Department's remarks of Dec. 17; the Korean thermal-power study group; the Polish dance troupe; the Norwegian ambassador's recall; the article on the American economy. The Laotian health minister's arrival is in the tree (`cal.1963-12-19.china-foreign`).
- June 14, 1964, 1: the calls of consolation on the Chinese mission at Khang Khay after the bombing; the Defense Ministry's banquet beyond what run 3 entered.
- June 15, 1964, 3: the greetings telegrams to the Asian economic seminar; the British exhibition's close; the departures of the guests; the boundary commission session's opening on Apr. 2.
- Jan. 3, 1964, 1 and 3: the stops of New Year's Eve and the Jan. 1 concert beyond the cites.
- May 10, 1964, 1: the Ministry of Agriculture's anti-borer conference at Wujin and its editorial. Run 4 and the tree hold the PLA arts festival's reception and close; check them before entering anything of the festival.
- Nov. 1, 1964, 3: Nan Hanchen's banquet for the Japanese, and the Pakistani, Congolese and British trade items. The State Council's 148th meeting, the Afghan king, and the Yemen and Uganda calls on Nov. 1, 1964, 1 are in the tree.
- The pages the reader fetched but did not read for entries: May 10 and 11, 1964 (the Maladi banquets); June 13, 1964, 3 (He Long and the Korean athletes); Oct. 2–3, 1963 beyond Oct. 2, 1; Sept. 29–Oct. 3, 1964; Apr. 19, 1964; July 15, 1964; Nov. 15–18, 1964; Dec. 21, 1964; Mar. 12–13, 1964; Sept. 10–11 and 29–30, 1963; Dec. 17–19, 1963 (Luo Ronghuan's death notices, which run 4 entered in part); the CPPCC's May Day meeting of 1964.
- May 9, 1964, 2–4 and May 8, 1964, 5: the site returned them empty. They wait for another copy.
