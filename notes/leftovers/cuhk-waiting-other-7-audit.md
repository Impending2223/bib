# Audit of run waiting-other-7 (Opus, Dec. 10, 2026)

Patch `inbox/2026-12-10-cuhk-waiting-other-7.yaml`, corrected in place. `patch-check`: 0 errors, 150 warnings. The warnings are "one event?", "a duplicate of ...?" and polity-tag notices; they are settled under "For the merger". The patch now holds 92 new entries (24 of them subentries, `part_of` a sitting), 8 `add-words`, 6 `names`, 6 `cite`, 2 `check`, 2 `place`, 1 `place-key` and 1 `edit`.

## What was read

- Every *Renmin ribao* page the patch cites, read again at cn.govopendata.com: Sept. 10, 1963, 1, 2 and 3; Dec. 20, 1963, 3; Jan. 3, 1964, 1; May 10, 1964, 1; June 14, 1964, 1; June 15, 1964, 3; July 4, 1964, 2; Nov. 1, 1964, 3.
- The tree's entries the patch touches (`./bib show`), and the tree's and the ledger's entries of the same days (`./bib ledger find`), for duplicates.
- Runs waiting-other-4, -5 and -6, for the same days. Run 4 is now merged (`Merge 2026-12-10-cuhk-waiting-other-4`); runs 5 and 6 are not.
- The reader's note, its dating file, and the passed-over rows for July 1964.
- Ruling 114 as amended on Dec. 10 (speeches at a meeting are subentries of the sitting) and R8a's new sentence.

## Duplicates folded into the tree

- `cal.1963-08-29.china-zhou-foreign` (Zhou cables Sihanouk) is the tree's `cal.1963-08-29.china-leadership-4`. The add is dropped and its claim released. The tree entry takes a cite of Sept. 10, 1963, 1, add-words on what the cable says (states large and small should have their say; the nuclear powers' monopoly will be condemned by history; China would take part in the round table), and a `place` op (Peking: the cable is signed 于北京). One `edit` (base 09aeaaa3, checked again just before writing; no other run touches this entry) changes "Made public: 1993." to Sept. 9, 1963, by Xinhua, since the paper printed the whole text on Sept. 10, 1963. The edit comes first among the ops on that entry. The `vis:only:prc+kh` tag is kept; it speaks of the eleven days before the text was printed.
- `cal.1964-06-13.china-army-4` (the PLA General Political Department's evening of arts) is the tree's `cal.1964-06-13.china-army-3`, which already cites June 14, 1964, 1. The add is dropped and its claim released.
- The Dec. 20, 1963, p. 3 items the reader's note does not mention are in the tree already: Guo Moruo (Dec. 18) and He Long (Dec. 19) at the Korean ballet, and Luo Ruiqing's banquet for Khamsouk Keola (Dec. 19). Zhou's cables from the air on Dec. 31 are run 5's `cal.1963-12-31.china-zhou-foreign`.
- Nov. 1, 1964, p. 3: every item is in the tree, as the reader says, except the film reception at Berlin and Bork's dinner of Oct. 29, which are run 5's (`cal.1964-10-29.china-foreign-2`, `-3`). No op is needed.

## Merge order with runs 4 and 5

The reader's note says runs 4 and 5 "have merged". Run 4 has; run 5 has not. No op of this patch takes a base on, or names, an entry that run 4 or run 5 adds or edits. Run 5 makes additive ops on three tree entries this patch also touches:

- `cal.1963-12-31.china-leadership-4` and `cal.1964-01-01.china-leadership-2`: run 5 adds a bare cite of Jan. 3, 1964, 1. This run's cite with a long parenthetical (R26a: parentheticals say which words a source supports, not what it says) is dropped; its add-words carry the same page, so the two runs no longer differ.
- `cal.1964-06-14.china-leadership-3` (the rally for Kawawa): run 5 adds "Peng Zhen and Kawawa speak; the paper prints both speeches." This run's add-words, which began "Peng gives the history" and so leaned on run 5's words, are taken out. The two speeches are now subentries of that entry (below), which read the same whichever run merges first.

So the patch can merge before or after run 5. I recommend after, in number order.

## Speeches split out (ruling 114 as amended; R8a)

Where the patch put the speeches of one meeting, rally, reception or banquet in one line, each speech is now a subentry, `part_of` the sitting, with its own line, page and name tags, and `follows` for the order the page gives.

- Shanghai rally, Sept. 8, 1963 (`cal.1963-09-08.china-foreign`): Liu Shuzhou (`-5`), then the Korean vice-consul (`-6`).
- Guangzhou rally, Sept. 8 (`-2`): Li Jiaren (`-7`), then "Han Rongri" (`-8`).
- Anshan rally, Sept. 8 (`-4`): Shi Lei (`-10`), then Tôn Quang Phiệt (`-11`).
- The DPRK reception at Peking, Sept. 9 (the tree's `cal.1963-09-09.china-leadership-2`): Chŏng Pong-gyu (`cal.1963-09-09.korea-4`), then Zhou (`cal.1963-09-09.china-zhou-foreign`). The reader's add-words of the two speeches are replaced by add-words of those present only.
- The Bulgarian reception, Sept. 9 (the tree's `cal.1963-09-09.china-leadership-5`): Stoychev's toast (`cal.1963-09-09.china-foreign-5`), then Chen Yi's (`-6`). The tree entry takes a plain cite in place of the reader's content parenthetical, those present as add-words, and Peking as its place.
- The Defense Ministry's noon banquet, June 13, 1964 (the tree's `cal.1964-06-13.china-army`): Luo Ruiqing (`cal.1964-06-13.china-army-5`), then "Fan Hongju" (`-6`). The toasts and those at the table stay as add-words on the sitting.
- The rally for Kawawa, June 14, 1964: Peng Zhen (`cal.1964-06-14.china-foreign-9`), then Kawawa (`-10`).
- New Year's Eve at Tirana, Dec. 31, 1963 (the tree's `cal.1963-12-31.china-leadership-4`): ten speeches at four places, `cal.1963-12-31.china-africa-tour` to `-10` (the combine's director, Hoxha and Zhou at the combine, at 9 p.m.; "Bieketexi", Zhou and Chen Yi at the Officers' House; "Demiteer Shuteliji" and Zhou at the writers' club; Hoxha and Zhou at the dinner). The reader's add-words keep only the scene: who went, the dance, the writers there, the song at the gala. "Hoxha toasts Mao and Zhou" is corrected: he wishes them good health. "The lights flicker at midnight" is cut as color.

## Other splits (R17: one act an entry)

- Rusk at NATO (`cal.1963-12-16.europe-and-the-alliance`): the line held the speech, the State Department's account of it and two papers' reports. The papers' reports are now their own entries, "By Dec. 17": the *New York Times* (`cal.1963-12-17.europe-and-the-alliance-2`) and the *Washington Post* (`-3`); Khrushchev's tag moves to the *Post*'s. The State Department's statement of Dec. 17 now `follows` both.
- The NATO meeting's close (`cal.1963-12-20.europe-and-the-alliance`): the line held the close and Stikker's press conference. Now the close; Stikker's press conference (`-2`, tagged `stikker-dirk-u`, the tree's form, so the Check on his Latin name is dropped); and the communiqué the commentary quotes (`-3`). The commentary entry takes Stikker's tag.
- The three cables of June 14, 1964 to the Asian economic seminar (`cal.1964-06-14.china-foreign-6`) were three acts by three bodies: the trade council (`-6`), the peace committee (`-7`) and the Afro-Asian Solidarity Committee (`-8`).
- The Front statements of Sept. 1963 (`cal.1963-09-06.vietnam-saigon`): five bodies, five entries. The Front's Saigon–Gia Định committee (the original id), the Radical Socialist committee (`-2`), the women's association (`-3`), the peasants' association (`-4`), and the student chairman's letter (`-5`). The reader's line listed the student association among those that issued statements; the page says its chairman wrote a letter.
- Anshan, Sept. 8–9, 1963: the arrival from Shenyang that morning (`cal.1963-09-08.china-foreign-9`), the rally (`-4`, its parent), Zhao Min's dinner (`-12`), and the tour of the steel plants (`cal.1963-09-09.china-foreign-4`, "By Sept. 9": the page gives no day). The page does not say the dinner came "afterward"; the dinner entry has a Check on the order. The Check that "Shi Lei" and "Zhao Min" are the paper's characters is dropped (PRC names in Pinyin need none). Liu Xisan, vice-mayor, was on the platform and is added.
- Birmingham (the tree's `cal.1963-09-04.alabama-schools`): the reader's add-words held four acts. The entry keeps the march of over 1,000 that night. Shuttlesworth's account to the press on Sept. 5 is `cal.1963-09-05.alabama-birmingham`; Wallace's alert of nearly 4,000 troops and police is `cal.1963-09-07.alabama-schools` ("By Sept. 7"). The troopers sent to four cities are in the tree already (`cal.1963-09-02.alabama`, from Whalen; `cal.1963-09-06.alabama-schools`, Huntsville); each takes a cite of the page, the first `on:` its sentence on the troopers.

## Errors corrected

- The Polish troupe (`cal.1963-12-19.china-foreign-3`): "Harnam" was a guess; now "Ha'ernamu" 哈尔纳姆.
- The American economy (`cal.1963-12-19.china-foreign-5`): it is Xinhua's survey of the 19th, not something *Renmin ribao* "carries". The figures were checked against the page and hold.
- The Indonesian (`cal.1964-06-12.china-foreign`): the page says the chairman of the "Indonesia Party" 印度尼西亚党, not "an Indonesian party".
- The Guangxi festival (`cal.1964-07-03.china-opera`): 桂剧 is the Gui opera, not "Guilin opera".
- Xiaohe (`cal.1964-07-04.china-propaganda-2`): the page says the Inner Mongolia region held it; the place is set and the Check now asks only the day.
- Places set where the line names a gazetteer place: Hubei (ramie), Guizhou (tobacco), San José (the Nicaragua report). The rice-borer forum (`cal.1964-05-09.china-agriculture`) was held in Wujin County itself (在这个县); a `place-key` op adds Wujin to the gazetteer and the entry takes it.
- Souphanouvong's cable (`cal.1963-09-09.laos-2`): he holds the United States and Phoumi Nosavan fully responsible and Souvanna partly so; the line said "both".
- The spokesman (`cal.1963-09-10.laos`): "By Sept. 10"; the dispatch of the 10th gives no day.
- The exhibition (`cal.1963-09-09.china-propaganda`): "over 250" pictures, as the page says.
- Shanghai: "Kim Su-jong" was a guess; now "Jin Shouzhong" 金寿钟. Guangzhou: "Han Yong-il" is now "Han Rongri" 韩荣日. The DPRK chargé is Chŏng Pong-gyu 郑凤珪, the tree's form (the reader wrote "Jeong Bong-gyu"). The Korea–China Friendship Association's head keeps the tree's "Han Su-dong" 韩秀东 (the tree also has "Han Xiudong" once, at Sept. 5; a later pass may make them one).
- Nicaragua (`cal.1963-09-06.latin-america`): "the Jonet area" was a guess; now "Huoneitepei" 霍内特佩, and the paper is "Shibao" 《时报》. The line now gives the fighting as the paper reports it, on the paper's day, Sept. 6.
- Algeria (`cal.1963-09-06.africa-algeria-morocco`): "vacant since" is not on the page, and Khemisti's shooting and death are acts of their own (waiting, below); the sentence is cut. Boumaza is tagged and named.
- London (`cal.1963-09-07.europe-and-the-alliance-britain`): the marchers, not the Committee of 100, set up the model.
- The Cronkite interview (the tree's `cal.1963-09-02.vietnam`): the reader's cite had a parenthetical of content. It is now two cites `on:` the parts the page bears out (the changes in policy and personnel; withdrawal a great mistake), and add-words, without English quotation marks the page lacks, for what the page adds: the government has lost touch with the people, the Buddhist repression unwise, 47 Americans killed, and the reply to de Gaulle's remarks of Aug. 29. De Gaulle and Diệm are tagged.
- Jan. 1, 1964 (the tree's `cal.1964-01-01.china-leadership-2`): the Check "The paper dates the evening Jan. 1 ..." is cut; it checked nothing. Kong Yuan, Huang Zhen, Tong Xiaopeng, Qiao Guanhua and the ambassador Luo Shigao, on the page, are added. The Albanians are now tagged.

## Names

Every person in a line with a key is tagged and named. Ruling 172: rows added at the end of `sources/people.yaml` for Li Dequan, Cheng Mingsheng, Liu Xingjia, Xie Li, Ge Buhai, Wang Yilun, Li Jiaren, Meng Futang, Zhang Qingtai, Shi Lei, Zhao Min, Liu Xisan, Li Yimang, Zhang Zhixiang, Xu Pingyu, Sun Xiaocun, Wang Kunlun, Zhang Chiming, Zhao Qimin, Xu Shenji, Zhang Nansheng, Li Zhimin, Nie Zhen, Burhan Shahidi, Chŏng Pong-gyu, Han Su-dong, Adil Çarçani, Gogo Nushi and Stoychev. Names given only in characters stay in quotes with a Check and without a key ("Jin Shouzhong", "Han Rongri", "Bieketexi", "Demiteer Shuteliji", "Fan Hongju" and the others).

## The passed-over rows (`notes/nyt/passed-over-rmrb-1964-07.tsv`)

The reader logged seven items of July 4, 1964, p. 2 in one row, "no named act or person". That is not a ground (R18), and R26b asks for one line an item. Each item was tested against R26b and R18:

- Held as R26b(g), one line each: the Shamai commune on the Mongolian border; the Heilongjiang institute's plough; the Qingdao dyeing machine; the photograph of the Baoding rubber works; the photograph of a brigade at Gaiping (not logged before).
- Held as R18: the swimming records of July 1. Sport, with no trace in politics or policy.
- Not passed over (waiting, below): the lychee crop of southern Fujian (seven counties' figure; counties are levels of government, ruling 120); the new milk-powder workshop (the item gives Peking's dairy figures, a large city's, R26b(c)); and Siping (a long article, not a caption, with the city's figures for factories, housing and schools; ruling 120).
- The row for the commentary 政治上的远见 is taken out: it is an entry, `cal.1964-07-04.china-propaganda`.

## Defaults taken (for `notes/minor-rulings.md`; the owner may overrule)

- The school demonstrations at Chicago, Boston, Malverne and Englewood (`cal.1963-09-07.desegregation-schools`) stay one entry. The page gives no day or detail for any one city. To overrule: four entries.
- The rallies with one speech (Harbin, Wuhan, Shenyang, Sept. 8–9, 1963), the Pyongyang banquet (Kim Il Sung) and the review (Kim Chang-bong), and the Jan. 1 concert (the deputy minister) keep the one speech in the sitting's line. The coordinator's instruction names lines with several speeches. To overrule: each speech a subentry, in the queued pass.

## For the merger

- Merge after run 5 (either order works; see above). Run 4 is merged.
- `--take keep` for every "a duplicate of ...?" warning: each pair is two acts (separate cables, separate rallies in separate cities, departures of different delegations, speeches that are parts of one sitting, the NATO close and its press conference and communiqué, the two papers' reports and the Department's answer, the Front's five statements).
- No pair is a duplicate to combine.
- The polity tag `hn` on the Nicaragua entry is right (the line names Honduras).

## Works with no card

None. Every cite is `w.renmin-ribao`.

## May 8 and 9, 1964

The site serves only pp. 1, 5 and 6 of May 9 (pp. 2–4 return 404) and lacks p. 5 of May 8. Other places they may be read: the People's Daily's own archive (rmrb.com.cn, the paid graphic database); library microfilm (Library of Congress, Harvard-Yenching, the Hoover Institution); CNKI or Duxiu; other mirrors of the archive; the owner's Drive (search it first); and *Survey of China Mainland Press* for those days, for translations.

## Waiting for a Sonnet reader

On this run's pages, not entered (an audit makes no first reading):

- July 4, 1964, 2: the lychee crop of southern Fujian (140,000 dan expected from seven counties); the milk-powder workshop and Peking's dairy figures; the Siping article and its figures.
- Sept. 10, 1963, 3: Khemisti, Algeria's Foreign Minister, shot in April and dead in early May (the tree has only Chen Yi's condolence cable); the second Saigon dispatch (the Buddhists' leaflets of Aug. 30, over 5,000 held by the end of August, rice prices, cinemas shut, the curfew); the Chinese table-tennis association's statement of Aug. 27, 1963, and the International Table Tennis Federation's congress at Prague, Apr. 29, 1963, that the Vietnamese statement refers to (neither is in the tree).
- Dec. 20, 1963, 3: the dated acts the Xinhua survey reports: Rockefeller's recent attack on the Democrats' unkept promises; Reston's remark; Dillon's estimate of the payments deficit; Kennedy's remark in September on the tax cut; Byrd's view that a cut must follow a cut in spending.
- The speeches still in sitting lines (see "Defaults") and the speech words still in the tree line of `cal.1964-06-13.china-army` (Luo's and Fan's, now also in their subentries): for the queued pass under ruling 114.

From the -5 audit's waiting list, not reached by this run. Run waiting-other-9 is reading the list from Sept. 10, 1963, p. 4 on:

- Sept. 10, 1963, pp. 4–6; Sept. 11; Sept. 29–30; Oct. 2–3, beyond Oct. 2, p. 1; Dec. 17–19, 1963; Taylor's overflight of Dec. 18, 1963; Jan. 3, 1964, 3.
- 1964: Mar. 12–13; Apr. 19; the CPPCC's May Day meeting; May 10 and 11 (the Maladi banquets); June 13, 3; July 15; Sept. 29 to Oct. 3; Nov. 15–18; Dec. 21; and the May 8, p. 5 and May 9, pp. 2–4 pages, when a copy is found.
