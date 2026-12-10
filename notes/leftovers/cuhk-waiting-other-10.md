# Run waiting-other-10 (Sonnet reader): *Renmin ribao*, the leftovers of the Oct. 4, 1963 issue and the issue of Oct. 6, 1963

R0 governs this note. Nothing was set aside on a ground of scope, kind of event or importance, and nothing in the brief or the message was disregarded. Patch `inbox/2026-12-10-cuhk-waiting-other-10.yaml` (patch-check result under "For the merger"). Dating file `notes/nyt/dating-2026-12-10-cuhk-waiting-other-10.tsv`. Copy for every page: cn.govopendata.com, cited with date and page. Nothing merged, built or committed.

Of runs waiting-other-4 to -9, only run 4 had merged when this patch was written (`git log --oneline -40` shows "Merge 2026-12-10-cuhk-waiting-other-4" and no other). So the patch takes no `edit` base and writes no op on an entry that runs 5 to 8 add or edit. Its ops on tree entries are `cite`, `add-words` and `names` on four tree entries of Oct. 3 and 5, 1963 that no patch of runs 5 to 8 touches. Four new entries are parts of sittings that runs 6 and 8 add, and name them in `part_of` and `follows` (the Jianzhen meeting, `cal.1963-10-04.china-foreign-5`); they depend on run 8 merging first.

## Read

- *Renmin ribao*, Oct. 4, 1963, the items the waiting-other-6 audit left: p. 1 (the sports delegation's founding meeting; the Algerian delegation's members), p. 2 (Hong Kong and Macao; the Korea–China Friendship Association delegation), p. 3 (the *Izvestia* article). Read from the page text, with the waiting-other-6 patch for each item.
- *Renmin ribao*, Oct. 6, 1963, pp. 1 to 6: the whole issue, every article, caption and the poems and pictures of p. 6, read from the page text. It reports Oct. 5 (and Oct. 4, and Sept. 28 to Oct. 3 in the foreign dispatches). Six pages.
- The tree's entries of Sept. 28 to Oct. 6, 1963 (`./bib find` by date range, name and thread), the ledger for those days, and the patches of runs 5 to 8, for each item before it was written.

## What the patch holds

- 93 new entries in the patch (five more are held, below); `cite`, `add-words` and `names` ops on four tree entries; a `place-key` op for Yokohama; 18 rows added to `sources/people.yaml` (ruling 172).
- Oct. 4 issue: the sports delegation's founding meeting, with Chen Yi's speech its part; the *Izvestia* article of Sept. 30; Hong Kong's celebrations from late September; Macao's other celebrations; the Korea–China Friendship Association delegation's earlier activities.
- Oct. 5 in Peking: the opening of the Japanese Industrial Exhibition, a part each for Zhou's written message and the speeches of Ishibashi, Suzuki, Nan Hanchen, Shukuya, Chu Tunan and Saionji, all parts of the tree's opening entry (`cal.1963-10-05.china-leadership-5`); Ishibashi's reception, a part each for Ishibashi, Zhou and Nan, parts of the tree's `cal.1963-10-05.china-leadership`; the Algerian delegation's send-off, arrival at Hangzhou, silk factory visit and boating on West Lake; the Algerian military delegation's visit to the Great Wall and departure by train; the Korean youth rally with the two speeches; Hirano Yoshitaro's arrival; the women's banquet and Shi Liang's speech; Zhang Zhixiang's dinner; Xinhua's meeting; Guo Moruo and the Buraku delegation; the Indonesian Buddhists' arrival; the Warabiza troupe's first performance and the reception after it; Lin Feng and the minority groups; the Indonesian attaché's reception with its two speeches; Lin Biao's cable; the Shenyang farewell and the Shanghai arrival and tour of the Lukman delegation; Ke Bonian's appointment; the water-works report.
- Oct. 4 and earlier: the six medical delegations' banquet at Shanghai; Zeng Sheng's banquet for Wirjono; the Bucharest events of Oct. 2 to 4 for the Chinese ensemble; seven departures of visitors, Oct. 2 to 5; the Jianzhen meeting's speeches (Chu, Zhao, "Jingang Xiuyi", "Andeng Gengsheng") and the gifts, parts of run 8's sitting; the 264th warning and the intrusion of Oct. 3.
- The paper's own voice: the editorial of Oct. 6 on the exhibition; the reporters' account of it; the five literary items of p. 6.
- Foreign dispatches on p. 5, each its own entry: Xuân Thủy's letter to the Geneva co-chairmen (Sept. 28); the AAPSO statement (Oct. 3); the NLF agency's September claims; Guevara's speech (Sept. 29); the raid on the sawmill (Oct. 1) and the Cuban bodies' statements (Oct. 3); the Cuban law of Oct. 4; Home's talk after seeing Kennedy (Oct. 4) and his television address (Oct. 2); the three-power communique of Oct. 3; the U.S. reply on Taiwan's signature (Sept. 19); the *Washington Post* article of Sept. 28 on Soviet aid to India; the PKI's proposals (Sept. 28); Ayub Khan's broadcast (Oct. 1); the Yokohama rally (Oct. 3); the Okinawa report (Oct. 3); the Belgian Communists in Albania; Burma's budget; Nigeria's republic; the Congo's parliament; the Greek caretaker cabinet; West Bengal's rice. The Honduran coup is already in the tree (`cal.1963-10-03.latin-america`): the patch cites p. 5 there.

## Dates taken from reports (R15a)

- The sports delegation's founding meeting: "By Oct. 3", from the dispatch of the 3rd that the delegation "has been formed". Hong Kong's celebrations and Macao's other celebrations: "By Oct. 1". The Korea–China Friendship Association delegation's earlier activities: "By Oct. 3". The water-works report: "By Oct. 5". Ke Bonian's appointment: "By Oct. 5". The NLF agency's report: "By Oct. 4". The Okinawa report: "By Oct. 3".
- The Jianzhen meeting is "this afternoon" in a dispatch of the 4th, so Oct. 4. The Wang Yuxian banquet is "the 4th, evening". The Guangzhou banquet is "last night" in a dispatch of the 5th, so Oct. 4. The Bucharest items are dated by their own days (Oct. 2, 3, 4).
- The U.S. reply to the Soviet note: delivered Sept. 19 by the spokesman's account, announced Oct. 3. Home's talk is "yesterday" in a dispatch of the 5th, so Oct. 4; his television address is "the 2nd".
- The poem "Long Live China!" is dated by the paper "on the eve of National Day"; the entry is dated by its printing, Oct. 6, as run 8 dated its literary items.

## Disagreements and checks

- The tree's Ishibashi reception (`cal.1963-10-05.china-leadership`) says "Peking Hotel"; the paper says 北京饭店 as well (the same hotel). The paper has Ishibashi speak first and Zhou answer what he "has just said"; the parts' `follows` run Ishibashi, then Zhou, and Nan after Ishibashi. Zhou's speech and Nan's have no order between them in the paper.
- The Wirjono party: run 8 has them leave Peking by air on Oct. 4 (its p. 5 item). This paper has them reach Guangzhou on Oct. 4 and leave by train on Oct. 5. The patch enters the Guangzhou banquet and the departure of Oct. 5; the flight is run 8's entry.
- The Honduran coup is dated Oct. 3 in the tree and the paper alike.
- Not entered, for want of the paper giving more than a mention: the eight women delegates' speeches (the paper gives their wishes only, so they stay in the banquet's line); Zhou Jianren's and Ouzegane's speeches at Hangzhou are in the tree's banquet line by `add-words`, for the same reason.

## Held until runs 5 to 8 merge

- A `cite` of p. 1 on the opening entry `cal.1963-10-05.china-leadership-5` (run 8 edits it): the paper reports attendance of over 4,000, the sponsors' and visitors' lists, the flags, the slogans, and the flowers given. The new part entries cite it.
- A `cite` of p. 2 on run 8's Jianzhen sitting (`cal.1963-10-04.china-foreign-5`): the paper's full report of the meeting, with its 1,500 people, the hall, the banner, and the lists present.
- The Algerian delegation's three members, held for run 6's entry `cal.1963-10-03.china-leadership-2` (the talks), which already says "the delegation's three members": the paper gives 德马格拉特鲁斯·拉比 (foreign ministry), 穆罕默德·萨拉赫·亚希亚雄 and 玛莉卡·乌兹加尼 (the Minister of State's chief of staff). The Latin forms were not given by the paper; a Check on that entry asks for them.
- The Oct. 4 entries of run 6 that this issue's items bear on (the audience of Zhou and others with the sports delegation, `cal.1963-10-03.china-leadership`) take a `follows` to the founding meeting once run 6 merges: the meeting precedes the audience.

## Names with no key, now in `sources/people.yaml`

Nan Hanchen 南汉宸, Zhang Xiruo 张奚若, Shi Liang 史良, Ke Bonian 柯柏年, Wang Sen 王森, Hirano Yoshitaro 平野义太郎, Wirjono Prodjodikoro, Wang Yuxian 王聿先, Jin Zhonghua 金仲华, Suzuki Kazuo 铃木一雄, Shukuya Eiichi 宿谷荣一, Hara Taro 原太郎, Zhang Lianhua 张联华, Li Menghua 李梦华, Zhao Zhenghong 赵正洪, Zhuang Zedong 庄则栋, Pan Zhenwu 潘振武, Saionji Kinkazu 西园寺公一.

Names written untagged, with `ok:name-untagged`: Wu Xinyu, Zhao Boping, Zhu Kaiyin, Shi Linfeng, Han Beiping, Zhao Feng, Ren Yinglun, Wang Qi, Li Guangxiang, Li Xuexian, Li Lin, Lin Qiaozhi, Huang Zhong, Li Qitao, Wang Wei (the Communist Youth League secretary, not tagged: the tree's `wang-wei` was not checked against the characters), Wang Zhaohua, Qian Liren, Sun Yiqing, Zhang Chengzong, Zhao Zukang, Popescu, and the foreign persons the paper gives in characters only.

Names the paper gives only in characters, written as quoted pinyin with a Check (R59.5): "Li Yuanfan" 李元范; "Jingang Xiuyi" 金刚秀一; "Andeng Gengsheng" 安藤更生; "Bida Luodeliguisi" 比达·罗德里格斯; "Ayete Ximijiwu" 阿耶特·西米季乌, "Pei Jijun" 裴基浚 and "Huang Jun" 黄俊; "Zhongxi Yixiong" 中西义雄; "Hengshan Mao" 横山茂; "Sumaduonuo Maiduoluoyue" 苏马多诺·麦多洛约; "Maduosudinuo" 玛多苏迪诺; "Sushanduo Dituopuluozuo" 苏山多·蒂托普罗佐; "Suyuenuo Atemo" 苏约诺·阿特莫; "Zhagoluofusiji" 扎戈罗夫斯基; "Weipulasala" 维普拉萨拉 and "Guneisaikela" 古内塞克拉; "Baerde Xiegu" 巴尔德·谢古, "Dashizhamuci", "Yixizhamuci" and "Bila"; "Moulisi Duoluonie" 莫里斯·多洛涅; "Zhongxi Gong" 中西功; "Guyin" 古因 (an island).

## Works with no card

None. The patch cites `w.renmin-ribao`. The *Washington Post*, *Akahata*, *Hindustan Standard*, *Izvestia*, *Harian Rakjat*, *Scinteia* and *Romania Libera* items are entered from *Renmin ribao*'s account of them, which the lines say; none has a card, and none of the articles was read.

## Defaults taken (for `notes/minor-rulings.md`)

- Ruling 114 as amended (Dec. 10): the exhibition's opening and Ishibashi's reception, the Jianzhen meeting, the Korean youth rally, the women's banquet and the Indonesian attaché's reception are sittings, and each speech of which the paper gives some words is a part (`part_of`). Where the paper names speakers but gives no word of what they said (the eight women delegates; the three news-agency heads; Zhou Jianren and Ouzegane at Hangzhou), the speakers stay in the sitting's line.
- Each of the seven visitors' departures of Oct. 2 to 5 is its own entry, though the paper prints them in one digest.
- Each of the five literary items of p. 6 is its own entry (R26b(f)).
- The foreign dispatches are entered from the paper's account of them, dated by the day the event is given, and said in the line to be the Chinese paper's report.

## Not done; where the next reader starts

- The issue of Oct. 6, 1963 is done, whole. **The next reader starts at Oct. 7, 1963, p. 1.** Oct. 8 to 31, 1963 follow. The Oct. 4, 1963 items the waiting-other-6 audit left are done, apart from the three held ones above.
- Not reached, still waiting for a Sonnet reader, from the audit lists: the rest of Oct. 1 to 3, 1963 (the cites on run 4's entries); May 1964 (the Oct. 1964 items), June 13, 1964, July 14–15, 1964, Sept. 25 to Oct. 4, 1964 and Nov. 16–18, 1964 as the audit lists them; the DRV trade unions' communique of Mar. 12, 1964 (try pp. 4 and 5); the *PLA Daily* editorial of Nov. 18, 1964; Nie Rongzhen and the Tirana University delegation and Chen Pixian's banquet, Mar. 12, 1964, 3. This run read none of them.

## R59 check

1. Nothing was passed over on a ground R18 does not give. Every item of the six pages and of the Oct. 4 leftovers is an entry, a part, a cite, or (the photographs) a mention in an entry's note, or is listed as held.
2. Room: the run stopped at the end of an issue; the pages left are named above.
3. Each item was searched for in the tree by name, date range and thread before it was written. The tree held the exhibition's opening, Zhou at the reception, the Algerian talks and banquet, the Honduran coup and the Oct. 2 White House statement (the last not cited here); it did not hold the rest.
4. One act an entry: the send-off, the arrival, the factory visit and the boating of the Algerian delegation are four; the intrusion and the warning are two; the Oct. 2, 3 and 4 events in Bucharest are four.
5. Foreign names the paper gives in characters only are quoted pinyin with a Check; Latin forms are used where the tree has them or the person is certain from the page.
6. Tags: searched `sources/people.yaml` and the tree's tags for each name; the persons with none are listed above.
7. `Names:` lists the tagged persons of each line; one `Names:` sentence.
8. Duplicates: see "For the merger".
9. Pinpoints: the printed page of the issue.
10. Places: acts of the Center have no seat set; the paper's dateline gives the place where there is one.
11. "Made public": none added.
12. The span: all dates are within Jan. 6, 1960 to Jan. 19, 1970.

## For the merger

`./bib patch-check inbox/2026-12-10-cuhk-waiting-other-10.yaml`: 0 errors. Warnings: same-day, same-thread and "duplicate?" notices on distinct entries of one day (the calendar's usual notice for many Peking items of a thread), and polity-tag notices.

Held entries: the Jianzhen meeting's five part entries (Chu Tunan, Zhao Puchu, "Jingang Xiuyi", "Andeng Gengsheng", the gifts) are `part_of` run 8's sitting `cal.1963-10-04.china-foreign-5`, which is not in the tree until run 8 merges, so patch-check refuses them. They are written as `add` ops in `notes/leftovers/cuhk-waiting-other-10-held.yaml` (patch name 2026-12-10-cuhk-waiting-other-10-held; their ledger claims were released). After run 8 merges: re-claim their ids with `./bib ledger add`, put the ops into a patch, patch-check, merge. Their rows are in the dating file.

Links written as plain ids (not `[[ ]]`) in the patch, for the same reason: `cal.1963-10-01.china-polemic` (run 6), and `cal.1963-10-04.china-foreign-5`, `-6`, `-9`, `-12` (run 8). After those merge they may be turned into links.
