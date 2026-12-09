# Audit of run v5-1962d (Qian Xiangli, *Lishi de bianju*, the items the audit of pp. 1–150 left for a Sonnet reader)

Opus audit, Dec. 9, 2026. Patch: `inbox/2026-12-09-cuhk-v5-1962d.yaml`. After the audit, `./bib patch-check` gives 0 errors and 41 warnings. The warnings are the year and month notices ("one event?", "a duplicate of") and one place notice, now silenced.

R0 governs this note. Only the reader's brief and the owner's words limit what is an entry. Disregarded under R0: the reader's use of the earlier audit's list as a limit on what to enter, and the reader's grounds "a lead" for items the book dates by its report and "the author's judgment" for Ke Qingshi's remark. Neither is a ground R18 gives; the items wait for a Sonnet reader.

## What I checked

I read again, as page images with their footnotes, printed pp. 1, 6–7, 9–11, 13–16, 28, 30–41, 43–47, 58, 62, 65, 74–76, 87, 90, 92–94 and 97–98 (PDF page = printed page + 10). I checked every op against its page. I read each entry the patch touches. I checked each new entry against the tree's entries of the same day, month or year and against the open patch of v4-1960e. Rulings touched: 77, 121; the reader's brief, R0, R15a, R17, R19b, R25a, R25c, R50, R59.

## Changes, with the page

- `cal.1960.china-famine-13` (38): reworded to follow the page. Hubei stops the Sichuan grain at Wuhan; Wuhan has one day's grain; its officials take the grain to meet the emergency; the General Office rebukes them. The reader had Wuhan holding the grain back and lost Hubei.
- `cal.1960-12-04.china-leadership-6` (40): the `add-words` and the `names` op (Hu Kaiming) dropped. The 26,400 machines were already added to this entry by the audit of pp. 1–150. The driver's illness is an act of its own, not a part of the Dec. 4 gathering (R17). It waits for a Sonnet reader (below).
- `cal.1960.china-famine-11` (34–36): the bare `cite` dropped, because the page prints 65.44 million hectares and the entry has 65.46, so the page does not bear out the line as it stands. The second total ("65.44 million in all, the worst year ...") dropped from the `add-words`, so the line does not carry two totals. The Check on 65.44 against 65.46 kept.
- `cal.1961.china-famine-4` (34–36): the `cite` narrowed to the total, `on: 61.75 million hectares`. In the `add-words`, "21 percent wholly lost" corrected to "21 percent with the harvest down by 30 percent or more"; the page's word is 成災, the standard for a harvest cut by 30 percent or more.
- `cal.1961.china-famine-6` (28): tagged `ok:fields-place`. The four districts are what lost grain, not the place where the typhoons were.
- `cal.1960-05.china-famine` (37): "See [[cal.1960-05-28.china-leadership-8]]" dropped. A calendar note points back, not forward.
- `cal.1961.china-famine-7` (41): the forward "See" changed to point back to `cal.1960-12.china-leadership-3`, the Standing Committee's decision to buy grain abroad. A Check added: the tree's `cal.1962.china-leadership-59` gives 5.96 million tonnes imported in 1961, against the page's one million.
- `cal.1960-10.china-famine` (38–39): a pointer back added to `cal.1960-09-20.china-famine`, the five-province conference whose summary this is. The two are distinct: the conference in September, the Center forwarding its summary in October.
- `cal.1960.china-famine-18` (46): the note now says the figure is quoted through Xu Ming (n.53 says 轉引自).
- `cal.1962-01.china-seven-thousand-3` (47): "Huang Yan has no name entry" taken out of the Check. A missing key is the session's business, not the reader's.
- `cal.1964-10-16.testing` (9–10): the pinpoint narrowed from 9–11 to 9–10, and "the five nuclear powers" taken out of the parenthetical, which p. 9–10 does not bear for this entry.
- `cal.1964-10-16.china-leadership-5` (10–11): the cite's parenthetical corrected. Zhou tells the cast before the news is made public; the reader's "beforehand" read as if before the test.
- `cal.1961-09-24.china-leadership` (13–14 and nn.9–10): the cite's parenthetical now names the parts it bears (Marx at seventy-three; Liu the successor; after Liu, not his affair). The reader's gloss on MacFarquhar's suggestion was a dated act, not later commentary (R19b), so it became an entry (next item). The gloss now holds Qian's own comment, n.9: Mao did no better than Stalin on the succession. The reader's Check, that it is not clear Mao himself said the Party did better than Stalin, kept: the page gives it as Qian's account of what Mao meant.
- New entry `cal.1961.china-foreign` (14 and n.10): MacFarquhar, editor of the *China Quarterly*, at a briefing for Montgomery's visit, proposes that he ask about Mao's successor and the successor's successor. Dated 1961, `at: before 1961-09`. Claimed in the ledger. Its gloss holds Qian's comment that MacFarquhar spoke for the Western elite. It reached the reader's pass as a gloss, so this is a correction of the reader's reading, not a first reading.
- `cal.1962-01-08.china-leadership-7` → `cal.1962-01-10.china-leadership` (74–76 and nn.34–39): the Commentary gloss moved. The gloss is on Mao's view of the draft report, which he read on Jan. 9–10; the Jan. 8 entry is the sending of parts one and two to the groups. Its wording corrected to the pages: Mao proposed that county secretaries discuss the draft (the reader had "sent"); Hu Sheng's account is Qian's preferred one; the twelve, four and sixteen points and the lack of "the hardest time is past" in the first draft are Zhang Suhua's words (n.38), not Qian's; the Deng Xiaoping words cited to his *Selected Works*, II, 296 (n.39).
- `cal.1967-02-03.china-leadership` (92–93): the cite given `on:` the clause it bears, Mao's words to Balluku on the Seven Thousand.
- `cal.1962-01-19.china-leadership` (93–94 and nn.57–58): the `add-words` rewritten as what Zhou Enlai said (the responsibility ours, not the Chairman's; the Party of one mind, the Center heeding Mao). The reader's "three points" are Qian's summary, kept in the item's parenthetical. The pinpoint corrected to n.57; n.58 is Chen Boda's speech. A new `cite` for p. 94 and n.58 on Chen Boda's clause.
- `cal.1961-12-20.china-leadership` (90 and n.53): the cite given `on:` the clause it bears (the four highs, the big drives, the supply system, the mess halls, wrong). Its Check kept.
- `cal.1962-01.china-seven-thousand-5` (98): "1958 and 1960" made "the summer and autumn of 1958 and the spring and summer of 1960", as the page has it.

Held as the reader wrote them, after reading the pages: the other new entries; the Zhou four phrases (65 n.21) on `cal.1961-12-20.china-leadership-11` with its Check; Mao with Li Xuefeng (74 n.36) on `cal.1964-08-20.china-leadership-3` with its Check; the Jan. 30 Commentary (92–93); the May 7, 1961 cite (94); the p. 62 cites; the Estimates glosses (39, 43–45, 58); the Rostow gloss (9). The decentralism entry (97–98) is the groups' discussion of one agenda item, one meeting, so one entry (R17). Wang Renzhong and Ke Qingshi are named on p. 98.

## Same-day, same-month and same-year warnings

None is a duplicate. The merger takes `--take keep` on every flagged new entry:

- `cal.1962.china-famine` (Hong Kong crossings, the year's totals): distinct from the 1962 china-leadership entries and from the May exodus, `cal.1962-05.china`.
- `cal.1961-09.china-foreign` and `-2`: distinct from `cal.1961-09.china-leadership` (Deng on the CPSU programme) and `-6` (Leimena's cable), and from each other (two places, two questions).
- `cal.1961.china-foreign`: distinct from `cal.1961.china-leadership-3` (MiG-21), `-4` (journalists) and `-69` (Sukarno's kidney).
- `cal.1964-03-19.china-leadership-9`: distinct from `-6` (Deng watches a film) and `-8` (Zhu De at Guiyang).
- `cal.1960-05.china-famine`, `cal.1960-10.china-famine`: distinct from the month's china-leadership entries (Xinyang, Chen Yun's tours).
- `cal.1960.china-famine-12` to `-19`, `cal.1961.china-famine-5` to `-7`: distinct from the year's entries. Zhangjiakou (`-12`) is not Hu Kaiming's call to Liu Zihou (`cal.1960.china-leadership-31`). Anhui, Henan and Xinyang (`-17` to `-19`) are figures, not the control commission's reports on Xinyang. The grain imports (`cal.1961.china-famine-7`) are not the Soviet loan (`cal.1961.china-leadership-7`); the amount differs from `cal.1962.china-leadership-59` (a Check on the new entry).
- `cal.1962-01.china-seven-thousand-3` (Huang Yan) and `-5` (the groups on decentralism): distinct from the month's entries. `-5` is close to the bulletins Yang Shangkun and Peng Zhen read on Jan. 15 (`cal.1962-01-15.china-leadership-3`, `-4`, `-6`); those record the hearing, this the delegates' discussion. A later reader may add "See [[cal.1962-01.china-seven-thousand-5]]" to those three; I did not, as it would edit entries outside the patch's ops.

## The day's order (R25c)

The day-dated new entries are Feb. 6, 1960, Aug. 17, 1962, and Mar. 19, 1964. None answers or follows another entry of its day. No `follows` link is needed. The other new entries are month- or year-dated.

## What the merger must do

- Merge after `inbox/2026-12-09-cuhk-v4-1960e.yaml`: the ops on `cal.1960.china-famine-11` and `cal.1961.china-famine-4` wait in `inbox/deferred.yaml` until those entries land.
- `./bib resolve ID --take keep` on each flagged new entry above.
- The ledger's words for `cal.1961.china-famine-5`, `-6` and `-7` do not match the entries (the ledger has imports, Shandong, Jiangsu; the patch has Lubei, Jiangsu, imports). The ids are right. The merge prunes the claims; nothing to edit by hand.

## Passed over, tested against R18

- Yang Zhenning's visit of 1971 (11): outside the span (R1). Correct.
- The plan of June 1959 (11): before the span (R1). Correct.
- The Civil Affairs remarks of Sept. 2005 (47): outside the span (R1). Correct.
- The *Renmin ribao* items of Aug.–Oct. 1958 (98): before the span (R1). Correct.
- Peng Zhen's life to 1945 (87): before the span (R1). The reader's ground ("the author's judgment") was wrong, the result right.
- Mao's words of 1970 on Chen Boda at Lushan (94): outside the span (R1); not listed by the reader.
- The U.S. strike options and U-2 flights, and Khrushchev's remark to Harriman (10–11): the reader called them a lead, which is not a ground, since each is dated by its report (R15a, R50), and they wait for a Sonnet reader.
- Ke Qingshi's remark at the conference that the draft report's faults were overdone, "the more you read, the less heart" (75 from Zhang Suhua, 87 naming Ke): the reader gave "the author's judgment" (R19) as the ground, which is no ground, and it waits for a Sonnet reader. R19b does not govern it: the remark is an act at the conference, of January 1962, which Qian then comments on. R18 does not take it out. It waits for a Sonnet reader.

## What waits for a Sonnet reader (events on pages the reader read)

- p. 1: the surge of mid-1962 into Hong Kong, a week's crossings near the year before's total, and the Hong Kong police's efforts to stop it (add to or cite on `cal.1962-05.china`).
- pp. 2–3: U.S. intelligence's view of the refugees, reported to the President; the Kennedy administration's first official use of the name "People's Republic of China" (about 1962).
- p. 3: the clash of Oct. 20, 1962, the withdrawal of 20 km and the ceasefire (cites owed on the tree's entries).
- p. 7: the Bulgarian, Hungarian, Italian and Czechoslovak congresses of autumn 1962 and the Chinese observers' replies (cites owed on `cal.1962-11-05.soviet-union`, `cal.1962-11-20.soviet-union`, `cal.1962-12-04.soviet-union`, `cal.1962-12.soviet-union`).
- p. 8: the work conference of Sept. 1962 on "revisionism at home" (cite owed); the Kennedy administration's judgment, about the summer of 1963, that the split could not be undone (an entry); Bohlen's comparison of the split to Bolsheviks and Mensheviks (an entry dated by its report, or a cite on `cal.1962-01-02.china` if it is the same meeting).
- pp. 10–11: the U-2 flights and the four options against the Chinese nuclear plants; Khrushchev's remark to Harriman; Mao's remark on scaring people and the special committee (each an entry dated by its report, unless the tree has it).
- p. 38 n.31: the directive of Aug. 10, 1960 (cite owed on `cal.1960-08-10.china-leadership-4`).
- p. 40 nn.35–36: Hu Kaiming's driver, taken ill after two steamed buns of substitute food (an entry, dated by its report, winter 1960–61).
- p. 41: the five-man group on substitute foods under Zhou Enlai (not found in the tree); grain imports later reaching France, the United States and Argentina (an entry dated by its report).
- p. 65: Mao's remark that the Hundred Flowers, the communes and the Leap must fight the whole world. The page dates it in no way, so it is a lead (R50), and likely from 1958, before Jan. 1, 1960 (R1).
- p. 75, 87: Ke Qingshi's remark (above).
- p. 90 n.52: Mao, told that most rural mess halls had broken up, calls it "a great good thing" (Bo Yibo, II, 929), dated by its report, after the June 1961 draft.
- p. 92: Mao's words to Deng Xiaoping and the Secretariat before the conference, that he was satisfied with the situation; Wu Lengxi's account of Liu Shaoqi's dissatisfaction with the first draft (each an entry dated by its report, January 1962, unless the tree has it).
- p. 93: Yang Shangkun's diary for Jan. 19, 1962: the drafting committee, 3 to 7:30 p.m., Li Xiannian, Chen Yun, Zhou, Deng and Chen Boda speaking, the second draft to be taken up together from the next day (add-words and a time on `cal.1962-01-19.china-leadership`, from the diary itself).

## Persons with no name key (rows for the session to make)

Huang Yan 黃岩 (Anhui's governor); Yang Jian 楊建 (the 2004 paper); Zhang Yunsheng 張雲生; Li Guisheng 李桂生; Roderick MacFarquhar (the new entry; no `name:` key). Xiong Xianghui and Hu Kaiming have keys.

## Works the pages cite with no card

Xiong Xianghui, *Wo de qingbao yu waijiao shengya* (1999); Yang Jian's paper of 2004; Yao Jin, *Yao Yilin baixitan* (1998); Yang Jinsheng, *Yanhuang chunqiu* 2002, no. 7; *Zhongguo zhongda ziran zaihai yu shehui tuji* (2004); Chen Donglin, *Dangdai Zhongguo shi yanjiu* 2004, no. 1; the Shandong, Jiangsu and Anhui volumes of the series on the 1960s adjustment; Lin Furui and Chen Daiguang, *Henan renkou dili* (1983); *Zhongguo tongji nianjian* 1985; *Nongye jitihua zhongyao wenjian huibian* (1981); Wang Zhen, *Wenhui dushu zhoubao*, Nov. 18, 2005; Xu Ming, *Ershiyi shiji*, Aug. 1998; Lin Yunhui, *Xuexi shibao*, Aug. 21, 2006; Deng Xiaoping, *Deng Xiaoping wenxuan*, II (1994) (the tree has a card only for the 1989 edition of 1938–65). Bo Yibo's *Huigu* has cards.

## R59

Each new entry was searched for by day, name and place in the tree and in the v4-1960e patch. Loose dates carry `at:` where the page gives a position. The reader's errors found here: a gloss holding a dated act (MacFarquhar); a forward "See" twice; an `add-words` repeating an earlier audit's words; a cite standing for a whole line the page does not bear (two disaster entries); passed-over grounds that are not R18's.
