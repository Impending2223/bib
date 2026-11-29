# The printed-order sweep by script (Nov. 29, 2026)

For the owner. Queue item 22b, on ruling 93 ("Do everything by script that can be done by script. Then do the rest by hand."). A script read every day of the calendar and wrote the links that a chronology's pages settle alone. The pairs it could not settle are listed for readers. Nothing is merged.

## What was made

- The script: `tools/sequence/printed_order.py`. Its STYLE says each rule. Its tests: `tests/unit/test_printed_order.py`. Run it again with `python3 -I tools/sequence/printed_order.py --stats`; it reads the tree as it stands and writes the two files below afresh.
- The patch: `inbox/2026-11-29-sequence-printed-script.yaml`. 1,461 `follows` ops, 1,615 links. `./bib patch-check`: 0 errors, 0 warnings.
- The hand list: `notes/sequence/printed-hand-2026-11-29.tsv`. 6,561 pairs, one a row: the entry, the entry it might follow, the day, the work and both pages, the reason, and whether the pair came from the sweep or from the held links.
- The held patch, `inbox/held/2026-11-25-rerule-printed-c-sweep.yaml`, is left as it was.

## How a link is made

- Two entries of one day cite the same chronology, diary or collection sorted by time, each with a page. The one on the later page follows the one on the earlier. A link names only the entry directly before it on the pages.
- The note gets the sentence the held patch uses, with both pages: "The order: after [[id]], the printed order alone ([[w.chen-yi-nianpu]], 919, 920)." Where two works give the same order, both are named. A diary's link says "the diary's order alone", the words of ruling 55.
- No link where the two entries' times show the other order, where another work cited by both prints them the other way, or where a link in the tree already settles the pair or goes against it. Those pairs go to the hand list.

## The works given the presumption

Chosen by the card's title in the catalogue, from every card that two or more entries of one day cite with a page.

- Chronologies (nianpu and dashiji): `w.zhou-enlai-nianpu-1949`, `w.zhou-enlai-nianpu-1949-2020`, `w.chen-yi-nianpu`, `w.peng-zhen-nianpu-1902`, `w.zhu-de-nianpu-xinbian`, `w.deng-xiaoping-nianpu-1904`, `w.chen-yun-nianpu-xiuding`, `w.shaoqi-liu-shaoqi-nianpu-chronology`, `w.peng-dehuai-nianpu`, `w.liu-jixian-ye-jianying-nianpu`, `w.zhou-enlai-waijiao-huodong`, `w.zhonghua-renmin-gongheguo-waijiao-2001`, `w.zhonghua-renmin-gongheguo-waijiao`; and *Freedom of Communications*, Part 1 (`w.communications-freedom-of-communications-part`), Kennedy's speeches day by day.
- Collections of texts printed by their dates: `w.jianguo-yilai-mao-zedong` (the *Wengao*), `w.jianguo-yilai-zhongyao-wenxian`, `w.van-kien-dang-toan`, `w.akten-zur-auswartigen-politik`, `w.khrushchev-1964-stenogrammy`, `w.brezhnev-rabochie-i-dnevnikovye`, `w.taking-charge`.
- Diaries: `w.yang-shangkun-riji`, `w.johnson-white-house-diary`, `w.schlesinger-journals`, `w.macmillan-diaries`.
- Not given it: narrative books, histories and memoirs (ruling 56, reading 5); the MACV command histories; the *CQ Weekly Report*; the Gallup volumes, whose releases of one day went out together; the Senate conference minutes and the convention Proceedings, which are records of a sitting under their own default; the 1960 convention program, an agenda (ruling 56, reading 2); Malin's notes (ruling 55, fifth default); the Mao nianpu and the *Ilchi*, cited by date and not by page.

## The counts

1,615 links. 1,372 rest on a printed order alone, 238 on Yang Shangkun's diary alone, and 5 on both. 25 of them are held links. Ten name two works.

Links by work (a link that names two works is counted under each): Yang Shangkun's diary 243; the *Wengao* 233; the Zhou nianpu, 2020 edition (vol. III) 232; the Zhou nianpu, 1997 (vol. II) 194; Peng Zhen 186; Chen Yi 176; Deng 96; the chronology of Zhou's foreign activities 61; the PRC diplomacy chronology, vol. III 60, and vol. II 52; Zhu De 49; Chen Yun 12; Liu Shaoqi 11; Peng Dehuai 8; Ye Jianying 7; *Freedom of Communications* 5. No links from the six other collections or the three Western diaries: each of their cites lacked the day's date or was a note (below, question 2).

Pairs to the hand list by work: Yang Shangkun's diary 1,397; Chen Yi 1,211; Zhou's foreign activities 553; Zhou nianpu, 1997, 535; Zhou nianpu, 2020, 488; Peng Zhen 468; Mrs. Johnson's diary 425; Zhu De 292; Deng 267; the PRC diplomacy chronology, vol. II 151 and vol. III 133; the *Wengao* 145; *Văn kiện Đảng* 78; *Jianguo yilai zhongyao wenxian* 70; *Freedom of Communications* 64; Liu Shaoqi 56; Chen Yun 43; Ye Jianying 41; *Taking Charge* 38; Schlesinger 36; Peng Dehuai 31; Macmillan 17; Brezhnev 9; AAPD 8; the Khrushchev volume 5.

Pairs to the hand list by reason:

- Both on one page: 5,390.
- The text's date not given (a diary or a collection of texts, where the cite does not date its text to the entry's day): 724.
- An audit read the page and wrote no link (the ten months group c swept by hand): 96.
- A note to another text (an editor's note in a collection, which stands with the text it annotates): 94.
- The volume out of order that day: 59. Of these, 27 are on the *Freedom of Communications* days of ruling 56, reading 3; 5 are on days the audits named for a Chinese chronology; 27 are on days where the entries' own times or parts of the day go against the pages.
- Pages far apart (more than four pages; thirty for *Freedom of Communications*): 46.
- A time bears on the pair: 45.
- A note of the re-ruling leaves a pair of that day unlinked: 29.
- A paper (a statement, letter, telegram or message) in *Freedom of Communications*, which prints them among the day's releases: 23.
- Pages overlap: 18.
- A note bears on the pair (a Check about the order, or a note that names the other entry): 11.
- Two volumes disagree: 9.
- An existing link bears on the pair: 6.
- Other: an appendix printed out of order 3; two volumes of one work 3; a span or another date's heading 3 (held links); a cite that says it is out of order 1; a subentry 1.

Counted and not listed, because nothing is left to read: pairs the tree's links already settle (2,722 checks); pairs whose recorded times already place them the same way (8,866 checks); open pairs that the new links now order (98). A check is one pair for one work. Entries of a span (742) and cites under another date's heading (921) took no part, as the audit of group c ruled.

## The 171 held links

- 25 go into the script's patch: their two pages differ and nothing stops them. The sweep found 24 of them on its own.
- 142 go to the hand list: both entries are on one page, so the page alone cannot order them. The auditor read the page; a second reader has to.
- 3 go to the hand list: one of the two entries is a span of days ("May 21–June 3").
- 1 needs nothing: the entries' recorded times already place the pair.

## The months by count

**Links written, by month.**

| Year | Jan. | Feb. | Mar. | Apr. | May | June | July | Aug. | Sept. | Oct. | Nov. | Dec. | Year's total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1960 | 11 | 14 | 22 | 37 | 30 | 11 | 6 | 11 | 32 | 43 | 37 | 22 | 276 |
| 1961 | 23 | 11 | 21 | 19 | 13 | 9 | 8 | 7 | 12 | 27 | 12 | 9 | 171 |
| 1962 | 19 | 6 | 11 | 27 | 13 |  | 3 | 14 | 21 |  | 2 | 13 | 129 |
| 1963 | 5 | 13 | 23 | 3 | 4 | 3 | 1 | 24 | 4 | 16 | 8 | 31 | 135 |
| 1964 | 31 | 23 | 8 | 13 | 8 | 22 | 12 | 10 | 16 | 44 | 33 | 24 | 244 |
| 1965 | 25 | 13 | 51 | 25 | 25 | 8 | 20 | 15 | 24 | 12 | 12 | 8 | 238 |
| 1966 | 5 | 8 | 5 | 15 | 8 | 10 | 19 | 11 | 18 | 19 | 14 | 10 | 142 |
| 1967 | 49 | 34 | 8 | 8 | 20 | 17 | 8 | 10 | 14 | 2 | 8 | 1 | 179 |
| 1968 | 4 | 10 | 5 | 6 | 7 | 2 | 6 | 9 | 9 | 3 | 3 | 1 | 65 |
| 1969 |  |  | 6 | 3 | 3 | 2 | 1 | 4 | 7 | 9 | 1 |  | 36 |
| All | | | | | | | | | | | | | 1615 |

**Pairs to the hand list, by month.**

| Year | Jan. | Feb. | Mar. | Apr. | May | June | July | Aug. | Sept. | Oct. | Nov. | Dec. | Year's total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1960 | 21 | 52 | 85 | 77 | 112 | 59 | 58 | 79 | 66 | 117 | 102 | 58 | 886 |
| 1961 | 81 | 46 | 73 | 76 | 91 | 49 | 39 | 46 | 63 | 110 | 29 | 28 | 731 |
| 1962 | 49 | 28 | 47 | 70 | 43 | 58 | 78 | 54 | 44 | 91 | 73 | 66 | 701 |
| 1963 | 65 | 53 | 82 | 58 | 76 | 63 | 64 | 41 | 68 | 64 | 62 | 113 | 809 |
| 1964 | 122 | 50 | 58 | 89 | 57 | 92 | 52 | 102 | 87 | 162 | 118 | 76 | 1065 |
| 1965 | 56 | 75 | 194 | 171 | 83 | 52 | 85 | 91 | 122 | 62 | 80 | 28 | 1099 |
| 1966 | 33 | 40 | 26 | 39 | 19 | 44 | 69 | 44 | 34 | 53 | 31 | 43 | 475 |
| 1967 | 87 | 46 | 23 | 11 | 38 | 39 | 15 | 36 | 26 | 29 | 18 | 38 | 406 |
| 1968 | 19 | 9 | 86 | 24 | 9 | 18 | 14 | 25 | 21 | 15 | 12 | 10 | 262 |
| 1969 | 18 | 3 | 12 | 10 | 10 | 9 | 9 | 5 | 12 | 26 | 5 | 5 | 124 |
| 1970 | 3 |  |  |  |  |  |  |  |  |  |  |  | 3 |
| All | | | | | | | | | | | | | 6561 |

## Questions the rules did not settle, and the default taken

1. A diary's link. Ruling 56 names "a diary"; ruling 55's third default gives a diary its own words. Default: the note says "the diary's order alone", not "the printed order alone". If the owner wants one wording, a search for the diary's card finds the links.
2. A diary or a collection of documents prints a text under the text's own date, not the event's. A memorandum of the 12th can record a talk of the 10th, and a diary can tell "the next day" what was heard. Default: such a cite counts only where its note dates the text to the entry's day. So Mrs. Johnson's, Schlesinger's and Macmillan's diaries, *Taking Charge*, AAPD, *Văn kiện Đảng*, the *Jianguo yilai zhongyao wenxian*, the Khrushchev volume and Brezhnev's notes gave no links; their pairs are in the hand list. The *Wengao* and Yang Shangkun's diary, whose cites carry their dates, gave 233 and 243. If the owner would rather trust the page here too, the script's `DATED` list is the switch.
3. *Taking Charge* and the other volumes of documents were counted as collections sorted by time. The Public Papers and FRUS are cited as links, not cards, and were not swept. Default: left for another pass. If the owner wants them, the item numbers are the editors' sort by date, and the same script can read them.
4. A day where the entries' own times or parts of the day (from the words "morning", "evening", "下午", "4 p.m.") go against the pages. Ruling 56, reading 3: the volume has no presumption that day. Default: the whole day goes to the hand list for that volume, not only the pair. The parts of the day are read from the words by script, so some of these days may turn out sound.
5. A day an earlier audit read and left unlinked. The audit of group c read every page of its ten months; any pair it did not link was its reading, and the script wrote none there beyond the held links. For the other groups, a day their notes name in a line that leaves a pair unlinked went to the hand list whole, whatever pair the line meant. Default: an audit's reading stands until a reader takes it up.
6. Pages far apart. One day's items in a nianpu rarely run more than a page or two; a cite five pages on is likely a note or a retelling. Default: more than four pages apart goes to the hand list (thirty for *Freedom of Communications*, whose days are longer). From p. 962 that volume prints out of order, and every pair there goes to the hand list.
7. Two entries on one page and a third on the next. Default: the third follows both.
8. Audit c's other defaults the script cannot see: an act abroad printed on the day (a cable sent to Chen Yi), a death notice printed after the subject's acts, an entry of two acts to be split first (R25b). In the ten months those were read, nothing new is written. In the other months the script may have linked such a pair. Default: left to the weakest presumption, labelled, as ruling 56 allows; a reader of the hand list or an audit of the patch can strike them by the words "the printed order alone".
9. Whether the script's own links need a reader. Ruling 93 puts readers on the pairs the script cannot settle. Default: the links go to the merge without a reader. Every one is found by its basis words.
10. Merge order. The sequence pass (item 22a) is still reading 56 months. A reader there who writes the same link with another basis would add a second "The order:" sentence to the note. Default: merge this patch before the next months of 22a are handed in, so those readers see the links in the tree.

## For the readers of the hand list

Each row names the pair, the day, the work and both pages, and why the script left it. For a pair on one page, the order of the two ids means nothing. The rows from the held patch are marked `held`; the audit of group c read those pages and linked them, and they need a second reading.
