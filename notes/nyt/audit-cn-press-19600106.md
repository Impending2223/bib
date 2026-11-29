# Audit of the reader's patch for *Renmin ribao* and *Cankao xiaoxi* of Jan. 6, 1960

Auditor: Claude (Opus), Nov. 29, 2026. Patch audited: `inbox/2026-11-29-cn-press-19600106.yaml`, with its dating rows `notes/nyt/dating-2026-11-29-cn-press-19600106.tsv` and the reader's note `notes/nyt/read-cn-press-19600106.md`. The second patch, `inbox/2026-11-29-cn-press-19600106-early.yaml`, was not touched.

## What I read

I fetched all eight pages of *Renmin ribao* and all four pages of *Cankao xiaoxi* from cn.govopendata.com with curl and read every item whole, in Chinese, from the page text. This includes the Lê Đức Thọ article, the Zeng Xisheng article, the Lazarev article with its map key, the Cui Ronghan article and the Shandong pig-raising package, which the reader read only in part. The downloads are deleted.

## The span

The reader ruled every event dated before Jan. 6, 1960 out of the span. That was right under R1 and R18 when the reader worked. The owner has since ruled (Nov. 29, 2026: "An exception for this batch. Include events from January 1, 1960 on"), and the reader is entering those events in the second patch. So I added none of them here. The list at the foot of this file gives every Jan. 1–5 event I found in the two papers, for the audit of the second patch.

## Items the reader missed

These events are dated on or after Jan. 6, or to a month in the span. The reader passed them over or did not see them. I added each as a new entry.

- `cal.1960-01-08.south-asia-7`: India's Ambassador, Menon, says he will leave Moscow on Friday, Jan. 8, for New Delhi to prepare Voroshilov's state visit (*Cankao xiaoxi*, p. 2).
- `cal.1960-08.japan`: Foreign Minister Fujiyama is to visit the Soviet Union in August for the Japanese trade fair (*Cankao xiaoxi*, p. 3). The reader called it "a plan with no day". A month is a date (R15).
- `cal.1960-02.south-asia`: Pakistan's Finance Minister, Shoaib, is to visit the United States in February (*Cankao xiaoxi*, p. 3). The reader called it "before the span". Its dateline is, but the visit is not.
- `cal.1960-03.europe-and-the-alliance-britain`: Anthony Brooke is to be back in London in March (*Cankao xiaoxi*, p. 1).
- `cal.1960-01.china-propaganda`: 210 Liaoning teachers are to finish the higher normal correspondence courses this winter vacation, and over 5,000 the lower ones (*Renmin ribao*, p. 4). It is tagged `ok:fields-at`, because "this winter vacation" does not place the event in the month.
- `cal.1960-01.vietnam-hanoi-4`: the second and third volumes of *Thirty Years of the Party's Struggle* are to come out in the first quarter (*Renmin ribao*, p. 5).
- `cal.1960-01-06.china-economy-15`: Tianjin No. 1 Steel Plant has five home-made derricks "now" (*Renmin ribao*, p. 2). The reader passed this over because the first derrick was made in early December. The five derricks in use are a present fact, dated by the report (R15a).
- `cal.1960-01-06.china-agriculture-18`: the Tibetan tractor driver Danzeng Cuomao. Her tractor was "recently" named a red-flag tractor (*Renmin ribao*, p. 4). The reader passed the piece over as a literary sketch dated before the span. It is reportage, and that one fact has no earlier date.

## Mends to the reader's entries

- The cite form: the patch's notes wrote *Renmin Ribao* and *Cankao Xiaoxi*. The tree writes *Renmin ribao* (1,161 times) and *Cankao xiaoxi*, and so did the patch's own lines. I made the notes match. The patch for Jan. 7 has the same capitals.
- `cal.1960-01-06.china-agriculture` was split (R17). The Shandong Provincial Committee's survey and its call to copy the four units stay in it. The paper's short comment "Big Pig-Raising Means Big Increases" is now its own entry of Jan. 6, `cal.1960-01-06.china-agriculture-14`, placed at Peking.
- `cal.1960-01-06.china-agriculture-2` was split into four entries (R17). The entry keeps Shaanxi's training, with figures from the page that the reader left out: 800 tractors, 40,000 horsepower, 30,000 technicians needed. The new `-15` is Zhao Ji's commentary "Self-Reliance", an entry of Jan. 6. The new `-16` is Xujiazhuang commune, placed at Hengshui. The reader's "since July" was wrong: the page gives July to Dec. 5. The new `-17` is the Xili farm middle schools.
- `cal.1960-01-06.africa-7`, the Tanganyika postal strike: the report gives no day of its own. It is a standing condition, so it goes on the paper's day: "Jan. 6", opening "As *Renmin ribao* reports it:" (`notes/guide/entries.md`, "Standing conditions"). I also tagged it `polity:tz` and added `also: labor-disputes`.
- The county 屯长县 (`cal.1960-01-06.china-economy`): this is not a misprint. The page names two communes. The 屯留 commune lies in Tunliu county and the 鲍店 commune in Zhangzi county. So the county looks like the two joined. The tree's county table has no row for Tunliu in 1964 ("not traced back to 1964"), which fits a merger, but no file in the tree names 屯长. The Check now says this, and leaves the reading of 长 open (*zhǎng* if the name comes from Zhangzi). The romanization "Tunchang" is kept until that is settled.
- The county 西礼县 (`-17`): this also looks like a joined county, Xihe 西和 and Li 礼县. The schools at Taoping 洮坪 and Nanyu 南峪 are in Li county. No file in the tree names it. The Check says so.
- Seven cites taken out. The reader put them in as `primary` ops, because `cite` refused a newspaper link. A `primary` op is for the record of the act itself, and a newspaper is not that. More to the point, none of the seven bears out its line (R32):
  - `cal.1960-01-18.china-leadership-2` (Zhou receives Rau): the item is the delegation leaving Berlin on Jan. 5. It bears only on Rau's title, which sits inside a sentence it does not support. The departure is a Jan. 5 event for the second patch.
  - `cal.1960-01-08.china-2` (the paper's comment on Laos): the item is Hanoi's statement of Jan. 5. It cannot bear out what the paper wrote on Jan. 8.
  - `cal.1960-01-14.china-leadership` (Mao's minute): the Syrian resignations of Dec. 31 and Jan. 3 do not bear out Mao's minute.
  - `cal.1960-01-06.middle-east-2` (the Army Day parade): the item is the committee's call of Jan. 4, not the parade.
  - `cal.1960-01-06.indonesia`: Lemena's statement of Jan. 4 is a separate act from Indonesia's insistence of Jan. 6.
  - `cal.1960-01-06.soviet-union-7`: Menon's remark of Jan. 4 says nothing of the border dispute named by `on:`. The new entry for Jan. 8 now cites the same item.
  - `cal.1960-01-06.europe-and-the-alliance-federal-republic-2`: the item says nothing of the arrests named by `on:`.
- Kept: the `check` on `cal.1960-01-06.indonesia-2` (Lemena: no extension), against the entry's deferment in West Kalimantan. Kept: the `variant` on the Cologne synagogue. This paper gives the evening of Dec. 24, and the entry gives Christmas morning.
- The dating rows: I removed the rows for the five cites taken out, moved Menon's row to the new Jan. 8 entry, gave the strike's row its standing-condition reading, and added a row for each new entry.

## The reader's other choices, ruled

- Editorials, signed articles and editors' notes as entries of the paper's day (R13): held. These are Zeng Xisheng, Cui Ronghan, Bai Tao, Lê Đức Thọ, the Lazarev abridgment, the kitchen editorial and the hauling note. Bai Tao's article tells of Jan. 1. It stays an entry of Jan. 6, because the article is the act.
- The duplicate flags: patch-check flags every entry of a thread and day. I read each flagged pair against the tree and the ledger. All are distinct events. None duplicates `cal.1960-01-06.china-leadership-4` (Shanghai), `-7` (Chen Yun on pingtan), the Cà Mau entry `cal.1960-01-06.vietnam-hanoi`, the Jan. 6 Africa entries in the tree, or the claims of the Jan. 7, 8, 10, 11 and 12 patches.
- The two "one-dragon" entries (`-10`, `-11`): each rests on one sentence of Zhong Xintai's essay. Each is still a dated event the page reports (R5, R15a), so both stay. Each says it comes from an essayist, with "Check: the day".
- `cal.1960-01-06.china-economy-8`, the Tianjin conveyor belts: the same belts are in the Tianjin dispatch dated Jan. 5. So by R15a this event belongs on Jan. 5 at the latest. Under the owner's new ruling it is in the span either way. I left it as it is, and the audit of the second patch should look at its date.
- English renderings of the titles: I checked each against the Chinese. They are close and plain. I added the commentary 短评 and the editors' note 编者按 where they were missing.
- The day's order (R25c): the short comment and Zhao Ji's commentary print the reports they discuss. They come out in the same paper at the same time, so I set no `follows:` between them.
- Places: I left a place unset where the item has no dateline and no seat, and tagged those entries `ok:fields-place` where the line names a place that is not where the act was done (Fujiyama, Shoaib, the Shandong and Shaanxi reports, Xili, Danzeng Cuomao; Yushu is not in the gazetteer).

## Passed over, checked

All these were passed over rightly (R18): the verses, the stories, the poem, the ballad, the cartoon, the photographs, the science note, and the Soviet book figures. Also the national ice-sports meet. Its opening on Jan. 9, the skating from Jan. 10 and the close on Jan. 17 are in the span, but they are sport with no trace in politics. Also the medical items and the film critics' choices in *Cankao xiaoxi*.

## Leads

- The North Korean art show is to go to Shanghai "soon" (即将). No source gives a date.
- The PRC government will "soon" announce that returned overseas Chinese keep their property, by Liao Chengzhi. No source gives a date.
- Voroshilov's coming state visit to India. The page gives no date.
- The arrivals of Rau's delegation in Mongolia, North Korea and North Vietnam (the reader's lead).

## Is the patch fit to merge

Yes. `./bib patch-check` shows 0 errors. The 48 warnings are the per-day duplicate flags, all distinct events, plus the polity tag notices.

## Events of Jan. 1–5, 1960 in the two papers (for the audit of the second patch)

*Renmin ribao*, Jan. 6, 1960:

- p. 1: the Central Committee's telegram to the Vietnam Workers' Party for its 30th anniversary, Jan. 5.
- p. 1: Zhenning county's canteens: tool reform; staff now 4,907 (Guiyang, Jan. 5; figures to Dec. 10, 1959, and "now").
- p. 1: the truck-transport competition results (Xinhua, Jan. 5).
- p. 1: Rau's GDR government delegation leaves Berlin for Asia on the morning of Jan. 5. The Chinese, Korean and Vietnamese ambassadors and the Mongolian chargé gave it a farewell party on the evening of Jan. 4.
- p. 1: work begins on the Jianxi hydropower station "recently" (Fuzhou, Jan. 5), with speeches by Zhang Hanying, Xu Ya and the Soviet expert 罗西包夫 (the name to be checked).
- p. 1: the first Xin'an River generator installed "recently"; the second being installed (Hangzhou, Jan. 5).
- p. 2: Tianjin factories' hauling mechanized, and the Aluminum Ware Plant's three conveyor belts (Tianjin, Jan. 5).
- p. 2: Baotou No. 1 blast furnace record, Jan. 1–3, and the record of Jan. 3 (Baotou, Jan. 4).
- p. 2: Heilongjiang mines' output, Jan. 1–2 (Harbin, Jan. 4).
- p. 2: Ma'anshan output, Jan. 1–2 (Hefei, Jan. 4).
- p. 2: Dalian Chemical Plant output, Jan. 1–2 (Lüda, Jan. 4).
- p. 4: Liaoning's correspondence teacher training (Shenyang, Jan. 5).
- p. 4: Qinghai's literacy and spare-time teachers (Xining, Jan. 5).
- p. 4: Changge county's teacher training (Zhengzhou, Jan. 5).
- p. 4: the national ice-sports meet opens at Jilin with two hockey games, afternoon of Jan. 5 (sport).
- p. 4: the Mongolian fine-arts exhibition closes at Peking, Jan. 2.
- p. 4: the North Korean fine-arts exhibition closes at Peking, Jan. 2.
- p. 5: the Hanoi rally of over 8,000 at the People's Theatre, evening of Jan. 5. Hồ Chí Minh speaks and recites a poem, Trường Chinh reports, Hoàng Quốc Việt reads the fraternal parties' telegrams, the Front and the Democratic and Socialist parties give speeches and banners.
- p. 5: the emulation drive for the anniversary, and Hanoi's celebrations, exhibitions, the play "The Party Member", the film "The Road of History", and Hồ's *Le procès de la colonisation française* published "recently". Also the "1·6" special issues of the Hanoi papers and of *Học tập* (Hanoi, Jan. 5).
- p. 5: nearly 10,000 new party members; volume 1 of *Thirty Years of the Party's Struggle* published on Jan. 5, 300,000 copies; *Nhân Dân*'s article of Jan. 5 on it.
- p. 5: the Chinese photo exhibition opens at Antwerp, Jan. 2, for nine days; Huysmans says Belgium should recognize China.
- p. 5: the Chinese trade-union delegation leaves Venezuela, Jan. 2, with a letter to the Venezuelan people.
- p. 6: the AAPSO secretariat's statement on the Central African Federation, and its telegrams to Ahidjo and Moumié, Jan. 4.
- p. 6: Tass's report of Jan. 4 on Sobolev's letter of Dec. 30.
- p. 6: Madagascar names a Malagasy, 维克多·勒马尼特腊 (the name to be checked), acting head of national security "recently" (Jan. 4).
- p. 6: Nyerere on NBC television, Jan. 3.
- p. 6: the Zanzibar Nationalist Party's secretary-general, Abdul Rahman Mohammed, speaks to Xinhua in Peking, Jan. 5, during his visit to China.
- p. 6: the DRV Foreign Ministry spokesman on Laos, Jan. 5.
- p. 6: the Laotian army's general secretariat over the ministries, announced by Phoumi Nosavan on Jan. 4 and broadcast by Vientiane radio on Jan. 5.
- p. 6: Kishi's press conference at Atami, Jan. 2.
- p. 6: the India–Pakistan border talks open at Lahore, the afternoon of Jan. 4.

*Cankao xiaoxi*, Jan. 6, 1960:

- p. 1: the Jackson subcommittee's study of Chinese Communist policy machinery, released Jan. 2–3. CNA's dispatch of Jan. 2 says "today", AP's of Jan. 3 says "Sunday". Also Jackson's statement.
- p. 1: Reuters on Peking's New Year's eve, Jan. 1.
- p. 1: the British steel contract of £2.5 million; the two businessmen back in London, Jan. 1 (*Guardian*, Jan. 2).
- p. 1: the Ceylon–China rice-rubber agreement extended for a year (Colombo, Jan. 2).
- p. 1: Liao Chengzhi at a New Year reception in Peking on duty-free property for returned overseas Chinese (AFP, Hong Kong, Jan. 3).
- p. 1: Nehru on BBC television on the 1960s, the evening of Jan. 4.
- p. 1: Anthony Brooke's statement at Hong Kong on visiting Peking; he arrives from Canton on the morning of Jan. 4 and flies to Manila that afternoon.
- p. 1: Lemena on the alien-traders decree, Jan. 4 (Indonesian radio).
- p. 1: the Bangka council chairman's warning "last week", reported Jan. 2–3.
- p. 2: Nasser accepts the Syrian Economy Minister Kallas's resignation, the evening of Jan. 3.
- p. 2: Nehru to Congress workers at Bombay, Jan. 3.
- p. 2: Iraq refuses the Baath legal standing (Baghdad radio, Jan. 4).
- p. 2: Menon at the Burmese Embassy's reception in Moscow, the evening of Jan. 4.
- p. 2: the Kandahar riots put down (Karachi, Jan. 4; the riots "two weeks" before).
- p. 2: Iran's white paper on Iraq, Sunday, Jan. 3.
- p. 2: Nasution on the rebels, Jan. 2, and Kawilarang's ceasefire appeal "not long ago".
- p. 2: CNA's announcement of Diệm's visit, Jan. 4; the *China Post* on an Asian summit, Jan. 4.
- p. 2: the *Sunday Times*, Jan. 3, Richard Hughes on aid terms.
- p. 3: AFP on Fujiyama's planned visit, Jan. 2.
- p. 3: an Indian Airlines Dakota crashes near the Tibet border, the morning of Jan. 3.
- p. 3: Shoaib's planned visit, reported Jan. 2.
- p. 3: the U.S. census estimate for 8 a.m., Friday, Jan. 1.
- p. 3: the new franc in French markets from Jan. 4.
- p. 3: the British Far East Land Forces commander arrives in India for ten days. The dateline is misprinted "8日", so the day needs checking.
- p. 3: Dillon's interview in *U.S. News & World Report*, Monday, Jan. 4.
- p. 3: the Iraqi Army Day parade committee's statement, the evening of Jan. 4.
- p. 3: Mansfield's statement, Jan. 3.
- p. 3: Brucker at Rangoon, Jan. 3, and at Bangkok, Jan. 4.
- p. 3: AFP on Moscow's New Year, Jan. 1.
- p. 3: Ahidjo's press conference at Garoua, Jan. 4.
- p. 3: the dpa report of Jan. 2: the Bonn government spokesman on the anti-Semitic incidents.
- p. 3: the *Sunday Pictorial*, Jan. 3, on Nazi youth camps; anti-Semitic acts spreading, reported Jan. 3.
- p. 4: Hoover on obscene books, Friday, Jan. 1.
- p. 4: the *New York Times*, Los Angeles, Jan. 2, on the Soviet lead in peaceful explosions.
- p. 4: the Soviet "glasses" for the blind (Moscow radio, by Reuters, Jan. 3).

## Audit of the second patch: the events of Jan. 1–5

Auditor: Claude (Opus), Nov. 29, 2026. Patch audited: `inbox/2026-11-29-cn-press-19600106-early.yaml` (70 new entries, 4 place keys), with the reader's rulings in `notes/nyt/read-cn-press-19600106.md` under "## Jan. 1–5, by the owner's ruling of Nov. 29" and its rows in the dating file. I fetched all twelve pages again and read each item against its entry. The downloads are deleted.

### Events the reader missed

I set the patch against the list of Jan. 1–5 events above. Nine new entries came out of it.

- `cal.1960-01-05.china-economy-6`: Zhenning county's canteens; staff "now" down from 8,127 to 4,907 (*Renmin ribao*, p. 1). The reader passed this over as dated Dec. 10, but the staff figure is the present one.
- `cal.1960-01-05.china-economy-7`: Tunchang county's canteens as they stand "now" (p. 1). The editorial of Jan. 6 points back to it.
- `cal.1960-01-04.china-foreign-4`: the ambassadors' farewell party for Rau's delegation, the evening of Jan. 4 (p. 1). The reader had put it inside the entry for the departure. It is an act of its own, on another day (R17).
- `cal.1960-01-04.china-foreign-5` and `-6`: Brooke arrives at Hong Kong in the morning and leaves for Manila in the afternoon (*Cankao xiaoxi*, p. 1). Each act has its own hour, so each is its own entry (R25b). His statement is the entry between them, with `follows:` links in that order.
- `cal.1960-01-03.soviet-union-3`: the Soviet "glasses" for the blind (*Cankao xiaoxi*, p. 4). R18 passes over sport and art only, not science, so this is an entry.
- `cal.1960-01-02.indonesia-4`: Kawilarang's call for a cease-fire "not long ago". It is a separate act from Nasution's refusal of it.
- `cal.1960-01-05.vietnam-hanoi-13` and `-14`: split out of `-5` (R17), so that each act stands alone. `-5` keeps the emulation drive and the leaders' visits. `-13` holds Hanoi's celebrations, the play and the film. `-14` holds Hồ Chí Minh's book and the papers' special issues.

### Duplicates with other patches (R49)

Three entries duplicated events other readers had claimed earlier. The Jan. 7 patches merged while I worked.

- The Brucker entry (`cal.1960-01-04.defense-2`) duplicated `cal.1960-01-04.defense`, now in the tree. I took it out. Its item is now a cite on the tree's entry, by `primary` and `add-words` (the airport remarks).
- The DRV Foreign Ministry spokesman on Laos (`cal.1960-01-05.vietnam-hanoi-8`) duplicated `cal.1960-01-05.laos`, which the Jan. 8 early patch claimed first. I took it out. Its item goes onto that pending entry by `primary`, `add-words` (Phoui's government forced out, the incursions of Dec. 6, 27 and 29) and a `check` on the two place names. Two things wait until that patch merges: the place (Hanoi) on that entry, and a "See [[cal.1960-01-05.laos]]" on `cal.1960-01-08.china-2`. A link to an entry not yet in the tree fails the check.
- The Lahore talks entry (`cal.1960-01-04.south-asia-2`) was claimed first. But the Jan. 7 early patch's entry `cal.1960-01-04.south-asia-12` merged with the same event while I worked. I took ours out. Its item now adds words to the tree's entry (the afternoon opening, Pakistan's delegation head). An `edit` sets the afternoon time. The tree entry also carries an unsettled duplicate flag from its own merge.
- I released the three claims in the ledger.

### Mends to the reader's entries

- The cite form: *Renmin Ribao* and *Cankao Xiaoxi* became *Renmin ribao* and *Cankao xiaoxi* throughout.
- Datelines taken out of parentheticals (R26a): "(Baotou, Jan. 4)" and the three like it, "(the *Guardian*, Jan. 2)" (now in the line: "the *Guardian* reports"), and "(the AFP item from Rangoon)". Hull's "Names: none (Hull has no name entry)" came out too. His name is now a Check.
- Forward links taken out: Rau (to Jan. 18), Kishi (to Jan. 19), Lemena, Menon and the Iraqi parade committee (to Jan. 6). A note points back, not forward. The links now run the other way, by `edit`s on the later entries (below).
- Menon (`cal.1960-01-04.soviet-union-2`) was tagged as V. K. Krishna Menon. In January 1960 Krishna Menon was India's Defence Minister, not its ambassador in Moscow. That fact is my own knowledge, not this paper's (R4). The tag and the name are out, with "Check: the Ambassador's full name". I added Voroshilov's tag, since "Names:" had him untagged, and Gromyko's tag on Fujiyama's entry.
- Hours set from the page's words (R25), each with its words in the note:
  - Hanoi's rally entries are now in Hanoi's own zone, UTC+7 (the gazetteer's Asia/Bangkok), 12:00–15:00Z. The reader had used Asia/Ho_Chi_Minh, which is Saigon's clock, UTC+8 in 1960.
  - Rau leaves Berlin in the morning.
  - The Lahore talks open in the afternoon.
  - Nehru speaks on the BBC in the evening.
  - The Indian aircraft crashes in the morning.
- Places corrected: the crash, Kandahar and Nasution had the dateline's city (Calcutta, Karachi) or a guess (Bandung, for the place printed 打音栋). The item places each act somewhere else, so the place is now unset and tagged `ok:fields-place`.
- The rally entry: I fixed the order of the acts in its line. The page has Hồ Chí Minh's speech, then the flowers, then Trường Chinh's report, then the telegrams, then the Front's and the two parties' speeches. Also, Hồ "attends" (出席); the page does not say he presides.
- "Augsburg" became the town as printed, 阿勒斯堡, with a Check.
- 鸿广 and 锦普 are now Hồng Quảng (the tree's form) and Cẩm Phả, with a Check. "Appears in Vietnamese" came out of the line on Hồ Chí Minh's book: the page does not say so.
- One correction to my first audit: `primary` and `add-words` with `text:` are the ops the tool provides for newspaper cites (tools/bib/addops.py, item 10). The reader's choice of `primary` was right. The seven cites I took out still went out because they did not bear out their lines (R32).

### The reader's doubts, ruled

- The Hull dispatch printed "the 8th": a paper of Jan. 6 cannot carry a dispatch of Jan. 8, so the day is a misprint. "By Jan. 6" by the paper (R15a) is right, with its Check.
- The Hanoi rally as three entries: held. Each is an act the page names: the rally, Hồ Chí Minh's speech, Trường Chinh's report with the telegrams. The page shows the order ("接着", "献花之后"). So the speech follows the rally and the report follows the speech, and the reader's Check on the order is settled.
- Plans entered on the day they were announced: held. An announcement and the act it announces are two entries (R17). The announcement goes on its own day (Fujiyama, Shoaib, Menon's remark, Diệm's visit). The planned act goes on its own date (the entries for Aug., Feb., Jan. 8 and Jan. 15 from the first patch). Each later entry now points back to its announcement.
- The Tianjin conveyor belts (`cal.1960-01-06.china-economy-8`): moved to "By Jan. 5" by an `edit`. The Tianjin dispatch of Jan. 5 on the same page reports the same three belts. The edit settles "Check: the day." and points back to `cal.1960-01-05.china-economy-4`.

### The "See" links

`edit`s add "See [[id]]" to the later entries, each pointing back to its earlier entry on the same matter:

- the kitchen editorial (to the Tunchang entry);
- the hauling note (to the Tianjin dispatch);
- Bai Tao (to Jan. 1);
- Lê Đức Thọ (to the rally);
- the two Indonesia entries of Jan. 6 (to Lemena);
- the Khrushchev invitation (to Menon's remark);
- Bonn's plans (to the spokesman of Jan. 2);
- the Army Day parade (to the committee's call);
- Mao's minute on Nasser (to Kallas);
- Zhou receiving Rau (to the departure);
- the security treaty signing of Jan. 19 (to Kishi at Atami);
- the seven planned acts of the first patch (to their announcements).

patch-check warns that these edits set only `n`. No additive op adds a "See".

### Fit to merge

Yes. `./bib patch-check` shows 0 errors and 128 warnings. The warnings are the per-day duplicate flags, the polity notices and the "sets only n" notes on the "See" edits. I read every flagged pair against the tree, which now holds the Jan. 7 patches. All are distinct events except the three cleared above.

### The new threads (the owner, Nov. 29, 2026: "New threads for Thailand and Malaya. North Korea is part of the Korea thread.")

- Thailand: the patch adds no Thai entry of its own. Brucker's visit to Bangkok is the tree's `cal.1960-01-04.defense`, and an `also` op adds `thailand` to it; `defense` stays its chief thread.
- Malaya: the two papers of Jan. 6 have no Malayan item.
- North Korea: the DPRK art exhibition (`cal.1960-01-02.china-propaganda-2`) already lists `korea` in `also`. Rau's departure (`cal.1960-01-05.china-foreign-2`, a tour that takes in the DPRK) and the ambassadors' farewell party (`cal.1960-01-04.china-foreign-4`, the Korean ambassador among the hosts) now list `korea` in `also`. China's foreign relations stay the chief thread of all three.
