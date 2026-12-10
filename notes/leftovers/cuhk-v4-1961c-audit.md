# Audit of v4-1961c (Lin Yunhui, *Wutuobang yundong*, vol. 4)

The Opus audit of `inbox/2026-12-09-cuhk-v4-1961c.yaml`, the Sonnet reader's run on the rows the audit of the two 1961 runs left (the book-check section "v4-1961c", Groups 1–14). Every op was checked against the pages again: 644–45, 653–54, 672, 680, 686, 697–98, 701–03, 706–07, 712, 714–15, 718, 720, 722–25, 742, 747, 752–55, 758, 764–66, 775–76, 778 and 781–82 (PDF page = printed page + 15; the offset held on every page). The patch now passes `./bib patch-check` with 0 errors and 72 warnings (the warnings are listed below for the merger).

Rulings and rules applied: R0 and R59 of the reader's brief; ruling 77 (a transliteration read from characters is quoted, in roman, before the characters); ruling 158 (the "early winter" default, which this patch does not use). R17 (one act an entry), R19b (others' judgments to a gloss), R25a and R25c (fields, the day's order), R27 (Made public), R35a (body page and note), the loose-date rule of `entries.md` (early, mid- and late: before the 1st, 11th and 21st).

## The Deng Tuo farewell: settled

Lin, 775–76, writes of the Tenth Plenum of 1962, then that Deng Tuo and others laid down their pens, then that in mid-October Deng Tuo took leave of his readers in 〈告別讀者〉. The year is 1962: the paragraph runs on from the 1962 plenum, and the column was still running in 1962. The tree's `cal.1961-10.china-propaganda` cites only Lin 776, so it is the same farewell entered on the wrong year (most likely the volume's span, 1958–1961, taken for the date).

The merger should, after merging the patch: `./bib combine cal.1962-10.china-propaganda cal.1961-10.china-propaganda` (KEEP the 1962 entry, DROP the 1961 one; the old id stays as an alias, so links to it still resolve). If the combine writes a conflict on `when`, `date`, `at` or `c`, settle it with `--take ours` (the 1962 entry's). The patch no longer carries the reader's Check on the 1961 entry (it would have been folded into the kept entry).

The 1962 entry was reworded to the act alone: the plenum and the class-struggle reading are Lin's, and went to a Commentary gloss. Its `at:` is now before 1962-10-11 (mid-month); its `place:` (Peking) was dropped, since the book gives none. Characters are the book's (鄧拓, 〈告別讀者〉, 《燕山夜話》).

The tree's `cal.1962-09.china-leadership` (early Sept. 1962, the column closes, MacFarquhar) is a different act from the farewell. Lin puts the stop after the plenum (Sept. 24–27); the cite on that entry now says only that Deng Tuo stops writing the column, and a Check records Lin's later dating.

`cal.1962-10.china-leadership-7` (Deng Tuo's 〈奉告讀者〉 for the fifth collection) is a different piece: keep.

## Changes, by group

Group 1 (644–45, 653–54)
- `cal.1961-04-27.china-agriculture`: pinpoint 644, 644 n.31 (the body carries the report); "Made public: Lin (2008)" added beside the internal printing in *Neibu cankao*. Figures checked.
- `cal.1960-12-17.china-agriculture`: pinpoint 645, 645 n.33; "Printed for internal circulation: *Jianguo yilai Mao Zedong wengao*, vol. 9 (1996)" (R27's own example) and "Made public: Lin (2008)".
- `cal.1961-02-24.china-mao`: pinpoint 653–54; the route added (left Peking by train the evening of Jan. 26, by Tianjin, Jinan, Nanjing, Shanghai, Hangzhou, Nanchang and Changsha); a Check that `cal.1961-02-19.china-leadership` has Chen Boda reporting to Mao at Guangzhou on Feb. 19. Not a duplicate: the tree has no arrival.

Group 2 (672, 680, 686)
- Peng Xiumei's meeting was "the evening before" Liu came (頭天晚上). Liu reached Tianhua on Apr. 12, so the entry was re-dated Apr. 11, evening, and re-claimed as `cal.1961-04-11.china-agriculture` (ledger drop of `cal.1961-04-12.china-agriculture`, new claim); `time_range` with `time_band: evening`, Asia/Shanghai. The words "on the evening after they learn" were wrong and were replaced.
- The reader's `follows` (security head's meeting after Peng's) was removed: 又 on 672 means "also", not "then". The security head's meeting keeps "By Apr. 12".
- Peng's briefing on Liu's arrival moved to the arrival entry, `cal.1961-04-12.china-leadership-3`, as add-words. The Apr. 13 add-words now say what 672 says: the four brigade cadres repeat what Peng said and, asked of difficulties, answer that Secretary Peng has reported them (the reader had "say little"). The Check now says Lin puts the forum on the afternoon of the arrival; the chronology has Apr. 13.
- Peng Xiumei 彭秀梅 is clear on the page; the Check against Peng Meixiu stays.
- Tian Jiaying's February report (`cal.1961-02.china-agriculture-2`) is the tree's `cal.1961-02-05.china-leadership` (his Hehe brigade report): the add was dropped (ledger released). In its place: a cite of Lin 654, 686 on the Feb. 5 entry; add-words (686) that the severe difficulties come chiefly not from revenge by class enemies; a Check that Lin 654 dates the report Feb. 6. "Mao did not wholly take it in" is Lin's judgment and was not carried.
- Zhu De, Mar. 1960 (680, n.88): distinct from the tree's Mar. 9 entry; kept. Mao's "early 1961" remark at a Peking meeting (686): no match in the tree; kept, with its Check (which meeting).

Group 3 (697–98, 701–03)
- `cal.1961-03.china-agriculture` (Deng Zihui at Guangzhou): Lin's sentence that the majority did not accept it and Mao was weighing it moved to a Commentary gloss.
- `cal.1961-12.china-agriculture-4`: *Mao Zedong he tade mishu Tian Jiaying*, 85, now cites the card `w.bian-mao-zedong-he-tade`; Lin does not say which edition. Dong Bian has no name key.
- `cal.1962-02-08.china-agriculture`: right as entered; Lin's "(1946–1976)" for the Mao biography is a misprint, noted in the entry already.
- Sept. 27/29, 1962 (698): Lin has Sept. 29; the plenum ended Sept. 27. The Check stays.
- `cal.1961.china-agriculture` (spring 1961, household contracting): rewritten to the 1962 reports' shares only (701 nn.113–114), adding Longsheng 42.3 percent and the provinces where it was "much the same". Bo Yibo's figures (n.115) moved to an Estimates gloss, with "Longxia" corrected to Linxia 臨夏 (74 percent) and the nation about 20 percent; Bo's book now by its card, II, 1078. This also removes the untagged Bo Yibo from the line. The peasants' "five years without eating their fill" was dropped here: it is the Gansu report of May 1962, already on that entry.
- `cal.1962-05-05.china-agriculture` (Gansu): the second peasant saying added (brains want progress, bellies are reactionary); pinpoint 701, 701 n.112; "Made public: 1992" (the *Jianguo yilai nongye hezuohua shiliao huibian*; its marking not seen; Lin 2008 at the latest).
- Liu Qinglan 劉青蘭 (702): the add-words on `cal.1961-02.china-leadership-8` corrected: the old man *proposed* to the leaders that fields be contracted to members, with unified distribution (the reader had "would have"). The cite now says Lin gives no brigade, commune or "second year", and has the grain and cash "handed over" (上交), not sold. The Check rewritten to say all this, and that Vice-Governor Zhang Zuoyin told it on the train.
- `cal.1961-02.china-agriculture-4` (Ke Qingshi at Guhe): Bo Yibo by card, II, 1079–80, "cited by Lin, 703 n.116" (the note is on 703, not 702).
- Shushan 蜀山 / Nanxinzhuang 南新莊: the Check against Dushan stays. Mar. 6 decision vs Mar. 7: the Check stays.
- `cal.1961-03.china-agriculture-2`: Zeng's telephone call ("it has reached the top") is already part {5} of `cal.1961-03-15.china-leadership`. The add was cut to the Anhui committee's letter alone (703, n.117), and a cite of Lin 703 added on the Mar. 15 line's part {5} (Lin has a telephone call; Yang Jisheng a telegram), with Bo Yibo behind "To check". The Check against `cal.1961-03.china-leadership-15` stays.

Group 4 (706–07, 712, 714–15)
- `cal.1961-12.china-agriculture-5` (90.1 percent): "end of the year" is late, so `at: before 1961-12-21` (the reader had "after 1961-12-20").
- The autumn entry had id `cal.1961-09.china-agriculture` with date '1961', and "autumn" is not on 707. Re-claimed as `cal.1961.china-agriculture-4`, `when: '1961'`, no `at`; added that grain was even sent out of the province.
- `cal.1961.china-agriculture-2` held three acts (R17). Split: the Anhui committee's document stays; Henan's garrison vehicles (`cal.1961.china-agriculture-5`) and the Bengbu railway's extra trains (`cal.1961.china-agriculture-6`) are new year-dated entries, claimed in the ledger.
- `cal.1962-02.china-agriculture-3`: Jin Ming 金明 is a secretary of the Central-South Bureau's Secretariat (書記處書記); fixed, and the Check on the title dropped.
- `cal.1962-08.china-leadership-6`: the add-words now say Chen Yun, Deng Zihui and others are later charged with fanning the "wind of going it alone".
- `cal.1960-07-06.china-agriculture` (Zhu Lizhi): right as entered (card `w.chen-yun-zhuan`, II, 1199; 715, 715 n.5); distinct from the July 3–4 talk.

Group 5 (718, 720)
- `cal.1961-01-02.china-leadership-13` (the airport agreement on 1.5 million tons) is the tree's `cal.1960-12-30.china-leadership-2`; `-14` (the Kunming call on 2.5 million) is `cal.1960-12-31.china-leadership-7`. Both adds and their `follows` were dropped (ledger released). In their place: cites of Lin 718 on both 1960 entries; add-words on Dec. 31 (the ministry's word to Vice-Minister Lei Renmin 雷任民, Zhou knowing nothing of it, Chen Yun's answer); a Check on each that Lin puts them before the Burma visit he dates Jan. 2–9, 1961.
- `cal.1961-01.china-leadership-30` (the import grain group): "Niu Peilin" corrected to Niu Peicong 牛佩琮; Chen Guodong and Niu Peicong tagged (both have keys); the Lei Renmin and Hong Kong sentence removed (it is on the Jan. 8 entry); `at: after the 9th` dropped (no basis on the page).
- `cal.1961-07-30.china-leadership` add-words: 用在刀口上 is "used where most needed", not "at the knife's edge"; 京津滬遼 is Peking, Tianjin, Shanghai and Liaoning. Fixed.
- Mar. 20 (Li Xiannian): the reader's cite parenthetical held words the line does not have; turned into add-words (718).
- Mar. 20/21 (720 n.20): the record of Zhou's speech is dated Mar. 21. The Check stays.

Group 6 (722–24)
- `cal.1961-11-10.china-leadership-5` (Chen Yun): reworded to his own words; *Chen Yun zhuan*, II, 1243, by card behind "To check".
- Mao, Aug. 9, 1962, "our people are good" (723 n.27): the cite and Check became add-words on `cal.1962-08-09.china-leadership`.
- Ninth Plenum add-words on `cal.1961-01-14.china-leadership`: "is still high" (Lin's judgment) dropped; grain and cotton 42 and 50 percent over the year's actual output and 58 and 40 percent over the checked figures; steel at the 1960 level of 19 million tons; raw coal slightly higher; capital construction slightly down.

Group 7 (724–25)
- The ten-man group: Lü Zhengcao, Zhao Erlu, Liu Lanbo and Peng Tao tagged (all have keys); "To check: the day" made a Check; *Zhou Enlai zhuan* by card, 1601.
- The recheck of farm output: *Zhou Enlai zhuan*, 1602, by card. Gu Mu's report: Gu Mu in `w.womende-zhou-zongli`, 13, by card.
- `cal.1961-05-21.china-leadership-9` duplicated the conference entry `cal.1961-05-21.china-leadership`, which holds "steel for 1961 cut from 18 to 11 million tons". Dropped (ledger released). In its place on the conference entry: a cite of 724–25 on the steel part; add-words for Li Fuchun and Mao; Bo Yibo, II, 896–97, behind "To check"; a Check that Lin has 18.4 million tons. The reader's 18.4/18.5 Check misread the page: 18.5 is the 1960 output in Mao's words.
- `cal.1961-05-31.china-leadership-3` (Zhou): the cite parenthetical became add-words (slow the speed within three years; calm not enough; a "major operation" 動大手術), with a Check that n.30 dates the record only May 1961.

Group 8 (742, 747)
- `cal.1961.china-leadership-92`: "The Center" removed; the page has a passive 確定 and names no body.
- `cal.1961-05.china-leadership-4` add-words: Li Zhi in `w.yi-zhou-yang`, 288–89, by card behind "To check"; Zhou Yang, Lin Mohan, Zhang Guangnian, Yuan Shuipai, Xu Liqun and Zhou Enlai added to its Names and tags (all have keys). The ministers' office meetings stay in the same add-words for now; they are acts of their own and are listed below for a reader to enter apart (R17).

Group 9 (752–55)
- The Apr. 27, 1962 cite: "anti-rightist" corrected to "anti-right-deviation" (反右傾). The rest held. The June 15, 1961 directive (753–54) already cites Lin in the tree.

Group 10 (758, 764)
- `cal.1960.china-leadership-124` (Yang Jingren to Tibet): tagged `name:yang-jingren` (the key exists).
- `cal.1961-10.china-leadership-9` (Tao Zhu's list of 2,000): early October is `at: before 1961-10-01`; `place:` dropped (the book gives none).
- Lanzhou: Lin has the United Front Department convene it; the tree, the Northwest Bureau. The Check stays.

Group 11 (765–66)
- Mao's Aug. 9, 1962 remark on the hat of "bourgeois intellectual": the cite and Check became add-words on `cal.1962-08-09.china-leadership`, with Bo Yibo, II, 1006–07, behind "To check", and a Check that Bo does not name the session. Ke Qingshi's refusal to pass on Chen Yi's talk and Mao's silence when Zhou asked him were taken out of the parenthetical: they are other acts, and wait for a reader (below).
- `cal.1962-09-11.china-leadership-7` (Chen Yi, Deng, Mao): Bo Yibo by card. Not in the tree; the Sept. 11 tree entries are other acts.

Group 13 (778)
- The five Zhang Wentian papers and his 1960 posting: `place: peking` dropped (the book gives no place, as their own Checks say). The first paper's line no longer carries Lin's description of the nine as criticism of the Leap's errors. The tree has no year-dated Zhang Wentian entries; the four August notes are other papers of the nine.

Group 14 (781–82): both cites held.

Also: the reader's three cites with an unquoted `on:` key would have been read as YAML `true` and lost their part; the patch is now written by the repository's own writer, which quotes `'on'`. Peng Dehuai's reading (`cal.1960-01.china-leadership-20`) gains a Check: Lin 776 n.104 has mid-December 1959 to the end of February 1960.

## The day's order (R25c)

Only one `follows` was in the patch, and it was removed (above). The days the patch adds to were read: Apr. 11, 1961 (the new evening entry; the tree's other entry that day is Zhu De at Chengdu, another place, no order); Apr. 12 (add-words only); Dec. 30–31, 1960 (cites and add-words only); Sept. 11, 1962 (the book gives no time). No `follows` is wanted on any of them.

## What the merger must do

1. Merge the patch: `./bib merge --auto inbox/2026-12-09-cuhk-v4-1961c.yaml`.
2. Deng Tuo: `./bib combine cal.1962-10.china-propaganda cal.1961-10.china-propaganda`; any conflict, `--take ours`.
3. Every "duplicate?" warning patch-check prints is a distinct event: `./bib resolve ID --take keep` for each of these new entries: `cal.1960.china-leadership-124`, `cal.1960.china-leadership-125`, `cal.1961-01.china-leadership-30`, `cal.1961-01.china-leadership-31`, `cal.1961-02.china-agriculture-3`, `-4`, `-5`, `cal.1961-03-06.china-agriculture-2`, `cal.1961-03.china-agriculture`, `cal.1961-03.china-agriculture-2`, `cal.1961-04-11.china-agriculture`, `cal.1961-04.china-propaganda-2`, `cal.1961-08-12.china-leadership-14`, `cal.1961-10.china-agriculture`, `cal.1961-11.china-leadership-11`, `cal.1961-12.china-agriculture-3`, `-4`, `-5`, `cal.1961.china-agriculture`, `cal.1961.china-agriculture-2`, `-4`, `-5`, `-6`, `cal.1961.china-leadership-90` to `-98`, `cal.1961.china-mao-45`, `cal.1962-09-11.china-leadership-7`, `cal.1962-10.china-propaganda`. Each was read against the entries named in its warning: they share only a date and a thread (another person, place or paper). `cal.1961-10.china-leadership-9` is warned against a ledger claim of another patch (Zhou to Moscow), also distinct.
4. The ledger: released `cal.1961-04-12.china-agriculture`, `cal.1961-09.china-agriculture`, `cal.1961-01-02.china-leadership-13`, `-14`, `cal.1961-02.china-agriculture-2`, `cal.1961-05-21.china-leadership-9`; claimed `cal.1961-04-11.china-agriculture`, `cal.1961.china-agriculture-4`, `-5`, `-6`.

## Waiting for a Sonnet reader (not entered; an audit makes no first reading)

- 644 n.32: Neixiang county, Henan, communes and brigades hold restitution meetings, Nov. 1960 (Li Zhaojun's recollection).
- 714: Chen Yun at Beidaihe, July–Sept. 1960, reads American material on farming (grain up 60 percent, half from seed, half from fertilizer). 714 n.4: the share of investment going to support agriculture rises from 16.7 to 18.4 percent.
- 715 n.6: Chen Yun hears the Chemical Industry Ministry in early March 1961; the tree has Mar. 4 and Mar. 6–8 entries that may take the cite.
- 718: Chen Yun at Tanggu, Feb. 7–11, 1961, inspecting the unloading (the tree has his Feb. 8 Tianjin meeting and Feb. 11 return; it may need only a cite). The Center raises the imports to 3.5 and then 4 million tons (between January and March). Imports of 5 million tons a year to 1965.
- 722: the 1961 plan for cutting staff completed by the end of October 1961.
- 747 n.61: the Propaganda Department's ministers' office meetings on the draft ten articles on literature and art (Xu Liqun, Lin Mohan, Zhou Yang speaking), early 1961, to be entered apart from `cal.1961-05.china-leadership-4`.
- 742: the Middle-School Fifty Articles and Primary Forty, Apr. 1962 (check the tree first).
- 758: the tree has the Panchen's Jan. 23, 1961 meeting with Mao, his tour from Oct. 1961 and the 1960 and 1961 pardons citing 758 already (the reader's note); nothing more there.
- 765: in November 1961 the Propaganda Department's *Xuanchuan dongtai* carries an item that some Central-South intellectuals say the Party has "taken off their hat".
- 765: Ke Qingshi does not pass on Chen Yi's Guangzhou talk in Shanghai (spring 1962); Mao says nothing when Zhou asks him to take a stand (day not given). Bo Yibo's recollection.

## Persons with no name key (listed for the session; the brief has the audit add no person rows)

Lei Renmin 雷任民 (vice-minister of foreign trade); Zhu Lizhi 朱理治; Jin Ming 金明 (a secretary of the Central-South Bureau); Zhang Zuoyin (vice-governor of Anhui; characters to check); Qian Rangneng; Duan Shucheng; Peng Xiumei 彭秀梅 (Party secretary, Tianhua brigade); Li Yanxiao 李言孝; Li Guilan 黎桂蘭; Tong Ruobin 童若斌; Peng Tengkui 彭騰奎; Liu Qinglan 劉青蘭 (peasant, Su county); Dong Bian 董邊 (Tian Jiaying's wife); Lü Ji 呂驥; Cai Ruohong 蔡若虹; Guo Xiaochuan 郭小川; Yi Bing 伊兵; Li Zhi 黎之; Zhang Ziyi (deputy head of the Propaganda Department; characters to check); Chen Yinke 陳寅恪; Jiang Lifu 姜立夫; Sun Yefang 孫冶方. The reader's list named Ye Jizhuang, Chen Guodong, Lü Zhengcao, Zhao Erlu, Liu Lanbo, Peng Tao, Xu Liqun, Yao Zhen, Zhang Guangnian and Yuan Shuipai as without keys: all have keys, and the patch now tags those it names. "Niu Peilin" is Niu Peicong 牛佩琮, who has a key.

## Works the book cites with no card

*Zhu De zhuan* (Jin Chongji, 1993); Qiu Shi, ed., *Gongheguo zhongda juece chutai qianhou* (1998); *Jianguo yilai nongye hezuohua shiliao huibian* (1992); Lu Jiandong, *Chen Yinke de zuihou ershi nian* (Sanlian, 1995); *Dangdai Zhongguo jiaoyu*; *Zhang Wentian wenji*, IV; *Neibu cankao* (a bulletin); Li Zhaojun, *Suiyue yisi lu* (1998). Cards exist and are now used for Bo Yibo, *Ruogan zhongda juece yu shijian de huigu* (`w.yibo-ruogan-zhongda-juece-yu-1991-93`), *Zhou Enlai zhuan 1949–1976*, *Chen Yun zhuan*, *Women de Zhou zongli*, *Yi Zhou Yang* and *Mao Zedong he tade mishu Tian Jiaying*.
