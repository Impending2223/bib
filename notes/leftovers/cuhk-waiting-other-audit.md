# Audit of run waiting-other (Opus, Dec. 10, 2026)

Patch `inbox/2026-12-09-cuhk-waiting-other.yaml`, corrected in place; `patch-check` 0 errors, 27 warnings (all of the kinds listed under "For the merger"). Witnesses `inbox/witnesses/2026-12-09-cuhk-waiting-other.yaml` (`fold.py --dry-run`: 2 new rows, 1 amendment). The reader's account: `notes/book-checks/qian-xiangli-lishi-de-bianju.md`, "Run waiting-other". Nothing merged, built or committed. Done after 5 p.m. Pacific.

## What was read

- The Harmonious History Archive's text of the *Renmin ribao* (`banned-historical-archives10`, fetched again by a blob-less sparse `git clone` into the audit's scratch directory, Sept. 1962 to Dec. 1964): every article this run enters or cites, read whole; the list of the 106 files that name both Luo Ruiqing and He Long, made again by script, with each file's dateline and time words; the Feb. 29, 1964 letter in the issue of May 9, 1964; the issues of Aug. 1, 1963 and Nov. 21–22, 1962. Each cited page was also checked at its address on cn.govopendata.com, which the cites now link.
- The Mao *Wengao*, XVI, 436 (PDF 461, printed + 25 holds), notes 1–3, on the page image.
- *Chen Yun nianpu* (xiuding), III, 77–78 (PDF 82–83, printed + 5 holds), on the page images, with p. 77's note 1.
- Nothing else. No page or record the reader did not read was read to settle anything.
- The reader's clone of the archive is not on disk: no copy was found anywhere on the machine, inside or outside the scratchpad. The audit's own clone and both PDFs are deleted.

## The Check on Deng's remarks (`cal.1963-09.china-leadership`)

- Struck. The reader's Check named Deng's talk with Gorbachev of May 16, 1989 as the probable source, from memory and not read. Nothing the reader read gives that day or that talk. The entry's gloss already says the book gives no day ("twenty-odd years later"), so no Check is needed and none is left.
- The same guess is struck from the witness row `x.undated.deng-xiaoping-wenxuan-iii-291-295` (its `where` now says the book gives no day and the volume was not read) and from the reader's section of the book-check file (two places).

## The dating of the *Renmin ribao* reports (R15a)

- Every report is a Xinhua dispatch dated the day before the issue ("新华社十三日讯" in the issue of Mar. 14, and so on). Every new entry and every cite is dated by the dispatch's day and its own time words ("今天下午", "今晚", "昨晚"). All hold. The arts festival reception of May 8, 1964 rests on "昨晚" in the dispatch of the 9th, and holds.
- The Cambodian comment stays "By July 31": Xinhua's Phnom Penh dispatch of July 31 says the paper printed the article "recently" (最近).
- *al-Gumhuriya* stays "By Nov. 19": the Wengao's n.1 dates the *Cankao ziliao* issue Nov. 19, and gives no day for the Cairo article.
- The reader's account of the archive's file dates is corrected in the book-check file. A file dated the 1st at the end of a month's numbers (for example 1962/9/1403, 1964/12/1499) is the next month's first issue. `…/0.json` is the month's own first issue. No cite rests on such a file.
- R26a: the reader's parentheticals held the datelines and the paper's time words ("Xinhua, the 13th; this afternoon"). They are taken out. Each cite is now the card with its date and page, linked to the page at cn.govopendata.com. The time of day goes in "The words:" sentences. The datelines, time words and headlines are rows of `notes/nyt/dating-2026-12-09-cuhk-waiting-other.tsv`. The headline does not go before the card, because the `cite` op needs the card first.

## Are the army entries each one act (R17, R59.4, ruling 114)?

- **Mar. 15, 1964: split.** Luo's talk to the youth-work delegates was given "before the reception" (接见前). It is a separate act, so it is now the new entry `cal.1964-03-15.china-army-2`. The reception `cal.1964-03-15.china-army` follows it. Ledger claim added.
- **Apr. 3, 1964: split.** He Long and Luo met Lon Nol "before the banquet" (宴会前). That meeting is now the new entry `cal.1964-04-03.china-army-2`. The banquet `cal.1964-04-03.china-army` follows it. Ledger claim added. "Which leaves" is changed to "after its more than twenty days in China", because the page reports a farewell banquet, not a departure that day.
- **Mar. 13, 1964: three entries held.** The airport arrival (3:35 p.m.), the afternoon meeting and the evening banquet are three acts, ordered by `follows`.
- **One sitting each, held:** the Soviet attaché's reception (Feb. 23, 1963), the Vietnamese attaché's reception (Dec. 23, 1963), the troupe's banquet (June 13, 1964), the Kawawa meeting (June 15, 1964), the election of deputies (Sept. 18, 1964), the Romanian reception (Oct. 24, 1964), the mourners at the hall (Dec. 19, 1963) and the minorities' reception (Oct. 6, 1962). The other acts on the June 13 and Dec. 19 pages were not in the reader's lines; they wait for a reader (below).

## Other changes, each with its page

- `cal.1962-10-06.china-mao` (Oct. 7, 1962, 1): the reader's Check said the paper gives no hour and no order. In fact it gives "下午" for both receptions. The Check now asks only for the order, and "The words: 下午" is added. "A photograph" is dropped, because the photograph shows the PLA delegates, not the minorities.
- `cal.1962-11-19.south-asia-3` (Wengao XVI, 436 n.3): the line holds against the page. The second "Check" ("the quoted words are the Chinese translation") stated a fact, not a question. It is folded into the parenthetical.
- `cal.1963-02-23.china-army` (Feb. 24, 1963, 1): the attaché's name is now written as the tree already writes it, "Huaxilie" 华锡烈 (Chen Yi at his reception of February 1961, `lists/cal/196102.yaml`). "(Latin name not given)" moved out of the line into the Check (ruling 77). His toast to the friendship of the two armies is added. The "See" links to Mao's meeting with Chervonenko are dropped, because that meeting is another event.
- `cal.1963-12-23.china-army` (Dec. 24, 1963, 1): the attaché is quoted, "Chen Yujian" 陈玉坚, and his name goes in a Check. The NLF delegation's head, Trần Văn Thanh 陈文成, is named and tagged, because the register holds him with these characters.
- `cal.1964-03-13.china-army` (Mar. 14, 1964, 1): Cai Tingkai 蔡廷锴 added among those who met the delegation (the page names him second), with his tag. The "See" to Mar. 15 is dropped, because a note points back, not forward.
- `cal.1964-03-13.china-army-2`: the prince is Naradipo, as the tree writes him (the entries of July 24, 1960 and July 11, 1965), tagged `name:naradipo`. The reader had given a pinyin reading and a Check, and tagged only his father. The chargé is quoted, "Jin Song" 金宋, and his name goes in a Check.
- `cal.1964-03-13.china-army-3` and `cal.1964-04-03.china-army`: the guests named in the reader's parentheticals (Naradipo, the chargé) are moved into the line (R33a).
- `cal.1964-06-13.china-army` (June 14, 1964, 1): the ambassador is Trần Tử Bình 陈子平, as the tree writes him, and tagged. The reader had pinyin and a Check. Added from the page (R8a, R33b): Luo's attack on the U.S. over the coup in Vientiane, the bombing of the Plain of Jars and the war in the South; his protest at the bombing of China's mission in Laos on June 11, six of its staff killed or wounded; and the troupe head's reply. The thread `laos` is added to `also`.
- `cal.1964-06-15.china-army` (June 16, 1964, 1): the "See" link pointed to an unrelated entry (Yang Shangkun and the Youth League). It now points back to Kawawa's arrival, `cal.1964-06-11.china-leadership-5`. The Minister of State is quoted, "Enxiluo Siwayi" 恩西洛·斯瓦伊, and his name goes in a new Check, which the reader had left out.
- `cal.1964-09-18.china-army` (Sept. 19, 1964, 2): the page says the three were elected by secret ballot, each with every vote, after the list of candidates was passed. The line now says so.
- `cal.1964-10-24.china-army` (Oct. 25, 1964, 1): the attaché is quoted, "Suoliesiku", and the line says that he and Luo spoke.
- `cal.1963-12-19.china-leadership-8` (Dec. 20, 1963, 1): the page says the filing past began at 8:30 a.m. (上午八时三十分). `time` is now set, with "The words:" and "The time is the first callers'". The reader had tagged the entry `ok:fields-time`.
- `cal.1962-10-25.china-leadership` (Oct. 26, 1962, 1): the add-words now give what the two speeches said, as p. 1 sums them up (R8a). Jong backed China on the Indian border and Taiwan. Luo spoke of the paper tiger and of support for Korea's reunification. The reader's "To check" for p. 2 is dropped: written as text it broke R53, and written as the card the `to-check` op drops it, because the card is already cited. It waits for a reader instead.
- `cal.1963-12-22.china-leadership-6` (Dec. 23, 1963, 1): He Long and Luo are among those who assisted in the rite (参加陪祭), not just "among those who attend".
- `cal.1964-10-11.china-leadership-8` (Oct. 12, 1964, 1): an `edit` (base c164189d) sets `place: peking` and the morning (今天上午) as `time_range`. The page gives both, and R25a says to set them. The guard of honor review moves from the parenthetical into the line, with Balluku's tag. The reader's separate `cite` is dropped, because it printed the same item twice.
- `cal.1964-05-08.china-leadership-6` (May 10, 1964, 1): an `edit` (base ad3df6e5) drops "Check: public: whether the reception was reported then", which this page answers. `settles:` names it.
- `cal.1962.china-army`: the cite is now the paper's run, Sept. 1962 to Dec. 1964, not one issue with links forward to later entries.
- `cal.1963-07-31.china-polemic` (Aug. 1, 1963, 1): the reader's added Check stated a settled fact and is dropped. The `edit` (base de2fdfdf) rewrites the two old Checks to say what the page now shows ("recently"; the paper's Latin name). `settles:` names both. The add-words no longer repeat the hope that the line already gives. They now give the article's other points.
- `cal.1964-02-29.china-leadership-2` (May 9, 1964, 1): the letter as printed is the record, so it goes first in the note as `primary` on "talks in Peking Oct. 10–25". An `edit` (base 1ecf7043) drops the "To check" for the reply, which is now read. "Made public: 1996" becomes "the letter, the *Renmin ribao*, May 9, 1964; the session, 1996" (R27). The reader's Check spoke of an audit's question and was mostly process; it is reduced to the variant: Wu and the *Zhuan* give Oct. 10 to 15, and the letter gives Oct. 10 to 25.
- `cal.1961-03-04.china-industry-chemicals` (Chen Yun nianpu xiuding III, 77–78): the two cites hold against the page. A third cite is added, III, 77 n.1: the note sizes the large works at 25,000 to 50,000 tons a year, so the line's figures stand on the Mar. 4 page too. The Check now quotes 没有搞成 and drops "not on the Drive". An `edit` (base 4435297d) changes "Made public" from Lin (2008) to the first edition of the nianpu (2000), III, 68–69, which Lin cites for the talk (R27: the earliest printing, read or not).

## Passed over (R44)

The reader's one row (the speeches of Oct. 25, 1962 in full on p. 2) gives a page not read. That is not a ground R18 gives, so it is listed below as waiting. The reader's claim that "everything else the search found is entered or cited" does not hold. Of the 106 files, about 60 are neither entered nor cited (listed below). Most of their events are in the tree from the nianpu and lack only the paper's cite. Some found no entry. Each waits for a Sonnet reader (the last section).

## For the merger

- Same-day warnings, each to keep (`./bib resolve ID --take keep`): `cal.1962-10-06.china-mao` (the minorities' reception, separate from the PLA's in -10); `cal.1962-11-19.south-asia-3` (the Cairo paper's article, not Mao's notes); `cal.1963-12-19.china-leadership-8` (the mourners, not Ye's poem); `cal.1963-12-23.china-army` (the attaché's reception, not the political work conference); `cal.1964-03-13.china-army`, `-2`, `-3` (not Liu's or Deng's meetings with Lon Nol, and not one another); `cal.1964-03-15.china-army` and `-2` (the reception and the talk before it); `cal.1964-04-03.china-army` and `-2` (the banquet and the meeting before it; not Ye Jianying's order, `-10`); `cal.1964-06-15.china-army` (Kawawa, not the review). No duplicates to combine.
- The four "sets only n" warnings are expected: two drop a settled Check or To check, with `settles:`, one rewrites "Made public", and one rewrites the Checks of the Cambodian comment.
- The two edges in the comments at the head of the witness file go to `sources/witnesses/by-work/mao-zedong-zhuan.yaml`.

## Persons with no name key

None tagged without a key. Named in lines with only a quoted pinyin reading and a Check for the Latin form (no row added): the Soviet attaché "Huaxilie" 华锡烈, the Vietnamese attaché "Chen Yujian" 陈玉坚, the Cambodian chargé "Jin Song" 金宋, the troupe's head "Fan Hongju" 范洪居, the Tanganyikan minister "Enxiluo Siwayi" 恩西洛·斯瓦伊, and the Romanian attaché "Suoliesiku" 索列斯库. Zeng Yongquan 曾涌泉 (Vice Foreign Minister) is in the Oct. 10, 1964 report and has no key; he is not put in the line.

## Works with no card

*Deng Xiaoping wenxuan*, III (Renmin chubanshe, 1993), cited by the *Mao Zedong zhuan*, V, ch. 71 n.49, as the audit of v5-1963i already said. *Cankao ziliao* and *al-Gumhuriya* are cited as text, as the tree does.

## For the session

- The date in `cal.1962.china-army` ("From this fall") was not tested against the paper before September 1962. The reader searched only from September.
- `cal.1964-10-11.china-leadership-8` spells the name "Baluku" in its line, and the tree's key is Balluku. The line was not changed.

## Waiting for a Sonnet reader (an audit makes no first reading)

On pages the reader read, events not entered, each waiting for a Sonnet reader:
- *Renmin ribao*, Mar. 14, 1964, 1: the delegation leaves Guangzhou the morning of Mar. 13, seen off by Huang Yongsheng and others; Huang's banquet for it on the evening of Mar. 12.
- June 14, 1964, 1: He Long and Luo meet the troupe's head, his deputies and lead performers before the banquet of June 13; the General Political Department's evening of arts for the troupe that night.
- Dec. 18, 1963, 1: the Military Commission's notice of Dec. 17 on mourning Luo Ronghuan (Dec. 17–22).
- Dec. 20, 1963, 1: Hoàng Quốc Việt at the hall about 3 p.m. Dec. 19, with the DRV chargé and attaché; Trần Văn Thanh's delegation that afternoon.
- May 10, 1964, 1: the leaders at the festival's performances of May 6 and 7.
- Oct. 12, 1964, 1: Balluku's arrival at Shanghai, 10:33 a.m. Oct. 11, met by Chen Pixian and others; the afternoon visits.
- Feb. 24, 1963, 3: Moscow's meeting of Feb. 22 for the Soviet Army's anniversary, Malinovsky's report, and his order of Feb. 23.
- Oct. 26, 1962, 2: the speeches of Jong Bong-gu and Luo Ruiqing in full (the reader's passed-over row).

Seen while checking, not on the reader's pages:
- Oct. 7, 1962, 2: the Defense Ministry's banquet for the PLA delegates the evening of Oct. 6, with Luo's toast; Li Weihan, Chen Shutong and Lin Feng receive the heads of six minorities' delegations that evening.

The files of the run's own search (both men named) that were neither entered nor cited. Each is an item to cite in the tree's entry, or to enter where none is found. The tree entry found by a date-and-keyword search is given where there is one:
- 1962: Sept. 15 rally (1962/9/717; cal.1962-09-15.china-leadership-3 or -4); Sept. 30 reception (10/0; cal.1962-09-30.china-leadership-2, -16); Oct. 1 parade (10/52); Oct. 28 rally for Cuba (10/1241; none found); Nov. 4 Zhou and the Korean trade delegation (11/196; cal.1962-11-04.china-leadership-2); Nov. 5 treaty of commerce and navigation signed, and the Korean embassy's banquet (11/230, 231; cal.1962-11-05.china-leadership-3); Dec. 31 Bandaranaike arrives (12/1428 = 1963/1/0; cal.1962-12-31.china-leadership to -3).
- 1963: Jan. 4 Burmese embassy reception (1/135; cal.1963-01-04.china-leadership-3); Jan. 5 Bandaranaike and Subandrio leave (1/176; cal.1963-01-05…); Feb. 8 Korean attaché's reception (2/370; cal.1963-02-08.china-leadership-4); Feb. 12–18 Sihanouk's visit, seven reports (2/563–565, 666, 703, 704, 851; tree entries of each day); Mar. 5 report of the all-army political work conference (3/161; none found); Apr. 30 May Day eve reception and May 1 (4/1378 = 5/0, 5/53); May 6 minorities received (5/271; cal.1963-05-06.china-leadership-7); July 21 Deng and Peng back from Moscow (7/1169; cal.1963-07-21.china-leadership); Sept. 3 Zhou and the army basketball teams, and the Defense Ministry's farewell banquet (9/126, 134; none found); Sept. 9 Korean national day (9/310; none found); Sept. 14 and 28 Liu leaves for and returns from Korea (9/504, 1066; tree); Sept. 30 reception and the leaders' meetings with Indonesian, Algerian and Cuban guests (9/1205 = 10/0, 9/1208 = 10/3); Oct. 1 (10/54); Dec. 3 NPC session and communiqué (12/137, 138; cal.1963-12-03.china-leadership-4); Dec. 22 Võ Nguyên Giáp's reception at Hanoi (12/1036; none found); Dec. 23 the GANEFO team welcomed (12/1025; cal.1963-12-23.china-leadership-8, -10).
- 1964: Jan. 2 Cuban ambassador's reception and speech (1/76, 91; cal.1964-01-02.china-leadership-2); Jan. 1 death and Jan. 5 funeral of Lt. Gen. Zhu Ming (1/86, 226); Jan. 4 Burmese reception (1/165; none found); Feb. 1 the industry and communications conference ends (2/38; none found); Feb. 9 Xie Chen named a model, Baoding (2/340; none found); Mar. 15 Zhou back from fourteen countries (3/674; cal.1964-03-15.china-leadership); Mar. 19 inscriptions for Ouyang Hai (3/860; none found); Apr. 18 death of Lt. Gen. Zhu Huizhao (4/920); Apr. 30 and May 1 (4/1486 = 5/0, 5/54); May 10 festival closes (5/435); May 16–18 Abboud (5/758–760, 884; tree); July 6 youth report (7/327); July 14 Zhou back from Burma, and the rally for the downing of the U.S.-Chiang spy plane (7/651, 652; the second none found); Sept. 30 reception and receptions of guests (9/1606 = 10/0, 9/1613 = 10/7); Oct. 1 and Oct. 2 (10/91, 114; tree); Oct. 31 Chen Yi at Algiers and the British exhibition's press conference (10/1618 = 11/4, 10/1640 = 11/26); Nov. 10 exhibition (11/358); Nov. 14 Zhou and He Long back from Moscow (11/535; tree); Nov. 16 militia work and Nov. 17 Shandong militia contest at Jinan (11/629, 673, 683; the second none found); Dec. 20 NPC presidium (12/939); Dec. 31 New Year gathering (12/1499; cal.1964-12-31…).

Left from the reader's rows: Fang Weizhong's chronology at April 1961, for the reward rates (row 3); rows 2 and 5 found no copy, and the reader says where it looked.
