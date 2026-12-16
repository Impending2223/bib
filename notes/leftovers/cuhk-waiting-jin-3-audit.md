# Audit of run waiting-jin-3

The run read Chen Yun's *Wengao* (1980), *Wenji* III and Jin's *Chen Yun zhuan* III against the tree, and added the register rows. This audit (Opus, Dec. 9–10, 2026) read again every page the run cites, corrected the patch in place, rewrote the held ops and the witness file, and made the ledger changes below. Rulings touched: 114 as amended Dec. 10 (a speech at a meeting is a part of it), 172 (register rows). R0 was read first.

## What I read again

The copies and offsets the reader gives are right: wengao +9; *Wenji* III +12; Jin III −1001; Bo, 1991–93 text, −566.

- Wengao 177–216, page by page: the coal talk (177–83), the Shaanxi talk (184–88), the Feb. 26 speech (189–206), the Mar. 7 speech (207–16). Also 173, to test the reader's claim on MacFarquhar's page.
- *Wenji* III 339–51, 367–71, 375–80.
- Jin III 1238–39, 1245–46, 1257–59, 1267–68, 1270, 1272, 1278–80, 1285, 1292, 1297, 1304, 1333, and the notes on them.
- Bo, the Drive copy, II, 1121. It is the 1991–93 text, and its 1121 is on the Later Ten Points of 1964, not Mao at Beidaihe in 1962. The Drive holds no copy of the 1997 revision, so Jin's cite (1333 n.4) cannot be checked. The to-check stands.
- I did not read wengao 158–72 or Jin's pages beyond those above. Run waiting-jin-4 reads them.

## The patch after the audit

`./bib patch-check inbox/2026-12-10-cuhk-waiting-jin-3.yaml`: 0 errors, 8 warnings. No op takes a base. No op names an entry jin-2 adds (`cal.1961.china-industry-coal`) or edits (`cal.1961-05-16.china-leadership-12`, `cal.1961-05-30.china-leadership`, `cal.1961-05-31.china-leadership`, `cal.1961-08-08.china-leadership-9`). Every `edit` is in the held file.

The warnings, all of entries that are distinct, so the merger keeps each (`./bib resolve ID --take keep`):

- `cal.1961-10-14.china-industry-coal` and `-2`: the interjections and the closing talk of one forum. Two speeches, two subentries.
- `cal.1961.china-industry-coal-2`, `-3` and `-4`, with jin-2's `cal.1961.china-industry-coal`: Zhou takes up coal; the Ministry reports; Zhou proposes the forum; Chen sits at the Xiyi conference. Four acts by three actors.

Ledger: released `cal.1961-06-15.china-sixty-articles`, `cal.1961-09-01.china-sixty-articles` and `cal.1961-08-23.china-industry-coal`. Claimed `cal.1961.china-industry-coal-2`, `-3`, `-4`, `cal.1961-09.china-leadership-10` and `cal.1961-09-01.china-industry`.

## Changes, entry by entry

**June 15, the letter to Li Fuchun on going to Qingpu.** Dropped as an entry. Jin cites the same record, "Chen Yun's letter to Li Fuchun, June 15, 1961", at 1239 n.1 for the clothing group and at 1268 n.2 for the going to Qingpu. The tree has the clothing letter as `cal.1961-06-15.china-leadership-15`, which jin-2 does not touch. One letter is one act, so the Qingpu words go into that entry by `add-words`, with a names op (Xue Muqiao, Zhou Taihe, Gu Fusheng, Lu Quan) and a Check: whether one letter or two. *Wenji* III, where the nianpu says the letter is printed, settles it; its pages before 339 are waiting. The letter says he takes the 7:30 train next morning; his leaving Peking on June 16 is an act of its own, not entered (below).

**Apr. 10, to Wang Daohan.** Kept as its own entry. A subentry must have its parent's date, and the forum entry is dated Apr. 4, so it cannot be `part_of` it. The page (Jin 1304 and n.2) settles both of the reader's Checks: the ministry is the First Ministry of Machine Building, and the capacity is the country's own, asked of the ministry. Both Checks struck. The line now follows the page: it was said on the materials to import; "since his own return to work after illness some speak without bite"; "if anyone says you have gone right" (你们右了), not "calls you a Rightist". The forum entry already holds these words as its clause {4}; a held edit takes them out.

**Aug. 23, the coal study at Lushan.** Split. The reader's entry ran 25 days and held four acts: Zhou takes up coal and asks the Ministry of Coal for a report; the Ministry reports to the Center; Zhou, the report in, proposes that Chen hold a forum; Chen, ill, leaves the conference halfway for Shanghai (Jin 1285). Now four entries, year-dated where the book gives no day:

- `cal.1961.china-industry-coal-2`, Zhou at Lushan, `at: before 1961-09`.
- `-3`, the Ministry's report, `follows` the last.
- `-4`, Zhou's proposal, `at: before 1961-10`. It cannot take `follows`, which links only entries on one day; its note points back to the report.
- `cal.1961-09.china-leadership-10`, Chen's leaving, `at: after 1961-09-01`: he spoke at Lushan on Sept. 1 (*Wenji* 367–71).

Each carries "Check: the day".

**Sept. 1, Chen's speech (subentry).** It holds against *Wenji* 367–71, Mao's two interjections at 369 and 371. Its thread is now `china-industry` (the speech is on the industrial directive), also coal and steel, so its id is now `cal.1961-09-01.china-industry`. I took out the clause "which cites the nianpu and Jin" from its note: the subentry stands on its own page.

**Oct. 14–Nov. 3, the coal interjections (subentry).** It holds against *Wenji* 375–80. The small-wares clause is now as the page has it: small wares solve little; a million watches at 100 yuan bring back only 100 million. The management passage of 379 is added: "river water not to trespass on well water" 河水不犯井水. The parent has that saying the wrong way round, and meat for the record's pork (378); the held edit corrects both.

**The coal closing talk (subentry).** It holds against wengao 177–83 (《在煤炭工作座谈会上的谈话》, dated October 1961). *Wenji* 380 opens the same words "at the forum's end"; they run on to 381, which is unread. Changes:

- "housing" is now "some miners' families to live at the mines", as the page has it.
- The opening words, that the coal departments' work is good, are added.
- The note now gives "Printed for internal circulation: [[w.chen-yun-tongzhi-wengao]] (1980)" and "Made public: 2005".
- The Check now states the conflict: the wengao says October; *Wenji* says the forum's end, which Jin puts on Nov. 3.

**Feb. 26, Chen's speech (subentry).** It holds against wengao 189–206: some 80 billion jin under 1957 (190); 100 million mu lost net (191); 6–7 billion yuan of notes printed (195); six ways out (199–206), the fight on speculation being the fourth of four ways under the third. The reader's Check (the notes and the grain against the parent) is struck: the page and the parent's nianpu agree. The note now gives the internal printing and "Made public: 1986" as the parent has it.

**Cites on tree entries.**

- July 12: *Wenji* 339 bears out the whole line, so the `on` is gone.
- July 18: *Wenji* 340–44. Luo Yunlai 罗运来, Party secretary of the Suzhou prefecture, is addressed in the talk (341, 343, 344 n.2). He is added to the line with a names op.
- July 25: *Wenji* 345–47.
- July 26: the cite on the Center sentence now says what 350 has: he recounts what he told the people at Qingpu. A second cite covers the ten questions and the four complaints. Its parenthetical, and a new Check, give the fourth complaint as *Wenji* 351 prints it: the members keen on their own plots, less so on the collective's. The line has "the collective's work is badly organized".
- Feb. 8: the wengao 184–88 cite now covers the three sentences the talk bears out (the victory and the blame, 188; "only three parts" and silence, 184; 90 percent to inquiry, 186).
- Mar. 7 (Chen): a second cite on {4}. Its parenthetical says what wengao 209–11 has and lacks: the Ministry of Metallurgy's target, the minister unnamed; the fish; nothing of half the state's pork purchases.
- Mar. 7 (Zhou): the cite on the couplet clause stands (209, 211).
- July 9, 1962: the Jin 1333 cite is now two cites. One is on the first sentence, "not the names or the days": Jin names neither Liu Jianxun nor Tan Qilong. The other is on the decision drafted under Chen Boda, "not Tian".

**Checks.**

- Apr. 22, the place: struck. Jin 1304 puts the song at Nanjing and dates the remarks Apr. 22 (n.1, a record of his talk on pingtan), but places the remarks nowhere. There is no disagreement with the entry's Peking.
- June 27, Lu Kaiti: struck. The tree has no "Kaixi". Jin-2's words spell the name right but lose two apostrophes (below).
- July 26, the Center at Nanjing: struck, and held as a correction. Both *Wenji* 350 and Jin 1270 put the words at Qingpu.
- Mar. 7, the pork: reworded to what the page says. Wengao 209–10 has half a jin of fish a month for each of the 60-odd million in the big and middle cities. He asks whether half a jin of meat (肉, not 猪肉) could be added by the end of next year, on Yao Yilin's 12 million pigs. Wengao 173 of this copy is the third Xiaozheng report, so MacFarquhar's 173 is not this copy's page.
- The coal parent: reworded to the record's pork, the copy's pages, and the internal printing.

**Names ops.** Those on words only jin-2 puts in a line now wait in the held file: Gu Xunfang on Apr. 4; Xu Jiatun on Apr. 16; Yu Ruomu on July 7, 1962. The rest stand: Wang Daohan on Apr. 4 and on Dec. 14 and 24, 1960; Xu Chi; Qin Zhongda; Lin Haiyun. New: Luo Yunlai; the four on June 15.

**`day_order.py`.** It ran on 1961, April to October, and on 1962, February to July. It reads the tree only, so the patch's new entries are not on its sheets. What it showed on the days the patch touches:

- July 12: the letter is already in the morning band, so the reader's time edit is not needed.
- July 11: in the evening band; the held edit gives the hour.
- July 26 (Nanjing): unplaced; the held morning range places it.
- Feb. 26, 1962: Li Xiannian's speech at the same meeting is an entry of its own, `cal.1962-02-26.china-leadership-4`. It is made a subentry by the held ops (item 11 below).

No other order on these days bears on the patch.

## After the jin-2 merge

The held file, `inbox/held/2026-12-10-cuhk-waiting-jin-3-held.yaml`, is rewritten as numbered ops with the words to replace. When "Merge 2026-12-10-cuhk-waiting-jin-2" is in git log and this patch is merged, the merger does this with each:

1. `cal.1961-04-04.china-leadership-11`: an edit (`kind: reword`) that takes out clause {4}, the words to Wang Daohan, with its claim-map rows. The words now stand in `cal.1961-04-10.china-industry-chemicals`.
2. `cal.1961-09-01.china-leadership`: an edit (`reword`) that takes out "Chen Yun's small meetings ... agreed." and jin-2's add-words of Chen's speech and Mao's "well said". Jin-2's to-check of *Wenji* 367 goes, since the subentry cites it as read.
3. `cal.1962-02-26.china-leadership-3`: an edit (`reword`) that moves units {3}, {5} and {6} and jin-2's add-words to the subentry. Words the subentry lacks go into it by add-words with their cites.
4. `cal.1961-10.china-leadership-2`: an edit (`kind: correct`) that:
   - takes the grain-and-pork sentence and the powers sentence out of {4}, the subentry holding both with pork and the saying the right way round;
   - may move {1}–{3} to the closing subentry;
   - replaces the false "Made public: [[w.chen-yun-tongzhi-wengao]], 148–49" with "Printed for internal circulation: [[w.chen-yun-tongzhi-wengao]], 177–83 (1980)" and "Made public: abroad, Lardy (1983); in China, *Wenji* III (2005)".
   It `settles` the parent's internal-circulation Check and this patch's pork Check.
5. `cal.1961-07-26.china-leadership-12`: an edit (`correct`): "He tells them what he said at Qingpu: the commune's secretary, the county, the province and city, and the Center all share the blame; 'I am in the Center ...'". It `settles` jin-2's Check, "whether at both". It also sets the morning time range (*Wenji* 348: "today in the morning; I leave in the evening").
6. `cal.1962-03-07.china-leadership-3`: an edit (`correct`) that:
   - replaces "half the state's pork purchases for the cities" with the half jin of fish and, by the end of next year, the half jin of meat on Yao Yilin's figure;
   - takes out jin-2's sentence that repeats the fish and meat;
   - puts the wengao at 207–16 in place of 173;
   - adds Yao Yilin's name and tag.
   The speech's own text (wengao) and Jin, from the open text, agree; MacFarquhar's reading stands alone. It `settles` this patch's pork Check.
7. `cal.1961-07-25.china-leadership-10`: an edit of the note. "Made public: 1983 ([[w.chen-yun-tongzhi-guanyu]], ...)": *Wenji* 345 prints the talk from that 1983 book, so 2005 is not the first printing. It drops the to-check of *Wenji* III.
8. `cal.1961-07-11.china-leadership-3`: an edit that sets the time, 8:30 p.m. at Hangzhou (12:30Z), with a cite of *Wenji* 339 `on: time`.
9. `cal.1961-06-27.china-leadership-7`: an edit (`reword`) that fixes jin-2's add-words, "By Lu Kaitis" and "the Centers", to "Lu Kaiti's" and "the Center's". Better: the session fixes those two words in jin-2's patch before its merge and drops this edit. The names op for Lu Kaiti goes in either way.
10. Three names ops (Gu Xunfang, Xu Jiatun, Yu Ruomu), additive, applied as they stand.
11. `cal.1962-02-26.china-leadership-4`, Li Xiannian's speech at the same sitting: an edit that sets `part_of` the sitting (ruling 114 as amended). Then a `follows` op puts Chen's subentry after it (wengao 196: "what Comrade Xiannian said just now"). A subentry follows only a sibling, so the patch could not carry it. Li Fuchun's speech, which the parent names, has no entry; a reader adds it.
12. The cite of wengao 158–72 on `cal.1961-08-08.china-leadership-9`: not applied until run waiting-jin-4 and its audit have read those pages.

Dropped from the held file:

- the reader's `set_gloss` on July 7, 1962. No such op exists, and jin-2's add-words and cites already give Zhou Taihe's and Yu Ruomu's accounts.
- the reader's note-only op on May 16.

## The witness file

`inbox/witnesses/cuhk-waiting-jin-3.yaml` loads; I ran it through `tools/bib/witnesses.py`'s loader. Every row passes the registry's field rules, and every amended id exists. The edges are still comments: the reader wrote no by-work file. I changed:

- Dropped the new row for the June 15 letter to Li Fuchun on Qingpu. It is the registered `x.1961-06-15.chen-yun-letter-li-fuchun-clothing-group`, which now takes an amend naming Jin's two notes. The comment edges now point at it, for 1239 n.1 and 1268 n.2.
- The Apr. 10 row: its `what` names the record Jin cites (his speech at the forum, with the words to Wang).
- The Apr. 22 row: its `what` names the record Jin cites (his talk on pingtan) and no longer puts the remarks at Nanjing.

## The register and the name tags

The twelve rows in `sources/people.yaml` (ruling 172) are each borne out by the page the reader read:

- Jin: Wang Daohan 汪道涵 (1259, 1304); Xu Jiatun 许家屯 (1259); Gu Xunfang 顾训方 (1257); Xu Chi 徐驰 (1292–93); Yu Ruomu 于若木 (1333); Lu Kaiti 陆恺悌 (1268 n.3, 1270); Qin Zhongda 秦仲达 (1258 n.3); Lin Haiyun 林海云 (1258); Yang Naizhi 杨乃智 (1246); Gu Fusheng 顾复生 and Lu Quan 陆铨 (1268).
- *Wenji*: Luo Yunlai 罗运来 (*Wenji* 341, 343, 344 n.2: born 1922, then Party secretary of the Suzhou prefecture).

Every name tag in the patch has a key.

## Persons named with no name key

None in the patch's lines. On the pages read, not entered: Xu Daben 徐达本 (*Wenji* 369); Wu Fulin, the peasant of the advance party (Jin 1268).

## Works with no card

- Song Jiwen's account (*Jingji ribao*, Apr. 8, 1996; Jin 1279 n.1), as the jin-2 audit found.
- The recollections Jin cites for Lu Kaiti (2000), Zhou Taihe (1991) and Yu Ruomu (2000): the jin-2 audit's list holds them.

The 1983 pingtan book has its card (`w.chen-yun-tongzhi-guanyu`). The 1997 Bo has its card but no copy on the Drive.

## Leads the reader left, and acts on the pages read that are not entered

These are acts on pages the reader read. The run passed over them or did not reach them. Each waits for a Sonnet reader:

- Chen leaves Peking for Qingpu by the 7:30 a.m. train, June 16 (Jin 1268 n.2).
- The advance party to Xiaozheng: Xue Muqiao, Gu Fusheng, Lu Quan and the peasant Wu Fulin (Jin 1268). Jin-2 cites it on `cal.1961-06-19.china-sixty-articles`; check that entry against the page.
- Chen's arrival at Xiaozheng after the train to Shihudang 石湖荡 station and the boat (Jin 1268 n.3, Lu Kaiti): the hour, for `cal.1961-06-27.china-leadership-7`.
- During the Hangzhou forum Chen telephones Lin Haiyun of Foreign Trade about imported materials (Jin 1258, the record of Apr. 10).
- His medical check at Shanghai in April, after the Hangzhou forum (Jin 1285).
- The Hebei talk at Tianjin, July 27 (Jin 1280 n.1; witness row filed).
- His talks with Zhang Linzhi, Xu Daben and Zhong Ziyun on coal output, before Sept. 1 (*Wenji* 369).
- At the Feb. 26 meeting Li Xiannian spoke before Chen (wengao 196, "what Comrade Xiannian said just now"), which bears out Qian's order in the parent's note.

## Waiting for a Sonnet reader

Run waiting-jin-4 is reading these now:

- *Wenji* III, 271–338 (among them, it seems, the June 15 letter, which settles the one-letter Check), 352–66, 372–74, and 381 on (381 ends the coal closing talk).
- The glosses for Jin 1272 n.1, 1280 n.2, 1258 n.3 (Qin Zhongda) and 1246 (Yang Naizhi).
- The Henan items of Jin 1267.
- The wengao 158–72 cites on the Aug. 8 entry.
- Bo Yibo's 1997 revision (II, 1085 and 1121), not on the Drive.

## For the session

- Fix jin-2's two lost apostrophes before its merge (its add-words on `cal.1961-06-27.china-leadership-7`: "Lu Kaitis", "the Centers").
- Then merge this patch, then build the held ops into a patch as the section above says.
- The full `./bib check` was not run here; the merger runs it.
