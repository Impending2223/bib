# Name tags, sweep 5: the audit

Audited: `inbox/2026-12-03-name-tags-5.yaml`, `notes/leftovers/name-tags-5.md`, the reader's rows in `sources/people.yaml`, and `notes/names/sweep-5.tsv` (309 rows, 286 entries). Every entry of the list was read whole, its line against its record. Ruling 130 was applied as amended: a title that stands for a person names him; where the record does not say who held the office, a "Check: who".

`./bib patch-check inbox/2026-12-03-name-tags-5.yaml`: 0 errors, 42 warnings. All 42 are "sets only n" on edits that move or reword the "Names:" sentence, which a `names` op cannot do. `./bib check`: 0 errors. `sources/name-forms.yaml`: no line needed.

## Counts

- The patch as the reader left it: 112 ops (71 `names`, 41 edits), 81 tags, 104 entries. The reader's note says 75 `names` ops and 86 tags. The ops for Kozyrev, Gutiérrez, Said, Williams and Rodionov were not in the file. Their register rows were not in `sources/people.yaml` either.
- The patch now: 158 ops (109 `names`, 43 edits, 6 checks), 134 tags, 120 entries.
- Tags corrected: 5. Tags added: 52, on 35 entries. Names added to "Names:" without a new tag: 3.
- Register rows: 2 of the reader's 7 corrected; 29 added.
- Edits: 2 added; 7 of the reader's corrected.
- "Check: who" sentences added: 6.

## The five surnames

- Kozyrev (cal.1967-07-08.soviet-union-leadership). Brezhnev's notebooks, II, 203, give "С.П. Козырев", deputy foreign minister. Tagged kozyrev-semen-p, FRUS's Semen P. Kozyrev, Soviet Deputy Foreign Minister. No register row.
- Rodionov (cal.1968-08-25.soviet-union-leadership). The notebooks, II, 279, give Brezhnev's physician as "Родионова Н.Г.". New row n-g-rodionov, N. G. Rodionov, apart from FRUS's rodionov-georgiyi. He is not n-n-rodionov (sweep 1's row); the initials differ.
- Williams (cal.1965-03-14.china-leadership). The Mao nianpu, Mar. 14, 1965, gives 新西兰共产党中央主席威廉斯: the chairman of the New Zealand party, with no given name. New row chairman-williams, Chairman Williams, polity nz. The same passage bears out the reader's Wilcox (the general secretary, v-g-wilcox) and Hill (the Australian Marxist-Leninist chairman, e-f-hill).
- Gutiérrez (cal.1967-06-27.china-leadership). The nianpu, June 27, 1967, gives only 玻利维亚共产党政治局委员古铁雷斯, a Politburo member of the Bolivian party, with no given name and no title of office. None of FRUS's six Gutiérrez persons fits by role and date. New row gutierrez, the surname alone with his characters and polity bo, apart from all six, as sweep 1 kept Stoica. The entry's Check on his party stands.
- Said (cal.1968-10-01.china-leadership). The nianpu gives 巴基斯坦总统顾问赛义德. Zhou Enlai's diplomatic chronicle, 530, gives the leader of the delegation in full: 赛义德·菲达·哈桑, Syed Fida Hasan, adviser to President Ayub Khan. "Said" is the first part of his name, not his surname. An edit (`kind: correct`, base 9ff8ebef) changes the line to "under Syed Fida Hasan, the President's adviser". It changes "Names:" from Said to Hasan and Ayub Khan, and adds a sentence to the note giving the nianpu's form. New row syed-fida-hasan. Ayub Khan is tagged under ruling 130, as "the President".

## The two first names taken from memory

- McKeon (cal.1965-02-04.state-legislatures). Smith, *On His Own Terms*, 462, gives "William McKeon", Democratic state chairman, with no middle initial. The row and the tag william-h-mckeon became william-mckeon.
- Keogh (cal.1968-11-05.elections-1968-nixon-3). White, *The Making of the President 1968*, 389, gives "Keogh". The book's index has "Keogh, James" at 389. keogh-james is confirmed.

## Other corrections

- Novikov (cal.1966-04-27.soviet-union-leadership). The notebooks give "Новикова И.Т." only. The reader's "Ignaty" came from memory. The row and the tag ignaty-novikov became i-t-novikov, I. T. Novikov, apart from novikov-k-v. cal.1966-04-26.soviet-union-leadership names him in the same form.
- Aleksandrov-Agentov (cal.1965-12-11, cal.1967-06-09 and cal.1968-08-21, each soviet-union-leadership). The notebooks give "Александров А.М." (II, 95, 195, 277). The reader's key aleksandrov-agentov-andrei-a carries FRUS's misprinted initial. It became aleksandrov-agentov-andrei-m in all three.
- Seven of the reader's edits moved "Names:" to the end of the note and dropped the period before it. The period is put back: cal.1965-01-15.king, cal.1965-03-09.china, cal.1965-06-24.china-leadership-8, cal.1966-03-17.congress, cal.1968-02-23.elections-1968, cal.1968-03-18.king, cal.1968-04-06.vietnam.
- cal.1966-06.vietnam-hanoi-3. The reader let "Names: none with entries." stand, but the line names three men: Colonel Quách Sỹ Kha, Trương Chí Công and Hồ Sỹ Thản. They have new rows and tags, and an edit (`kind: correct`, base a9ba05d8) puts their names in "Names:".
- Lâm and Diệu (cal.1965-01-20.vietnam-saigon). FRUS 1964–68, II, doc. 29, gives "the present Foreign Minister, Lam" and "Minister of Health Dieu". The count against Lâm is a tie to "Big" Minh. FRUS documents of October and November 1964 give Pham Dang Lam as a former Foreign Minister and the head of Minh's office. By that role and date, Lâm is tagged pham-dang-lam. Diệu has no given name in any record read. New row health-minister-dieu, Health Minister Diệu. The entry's Check on the two names stands.
- Bunker (cal.1967-06-20.vietnam-elections). The memorandum "Ambassador Bunker's Proposals" answers proposals Bunker made, so the line records his act. Tagged bunker-ellsworth. The reader did not tag him.

## Persons tagged that the reader did not

Named in the line (the name added to "Names:" where the note lacked it):

- cal.1965-02-18.voting-rights: Pete Fisher and Richard Valeriani (new rows). Jackson's "mother and grandfather", whom Kotz names (275–76): Viola Jackson and Cager Lee (new rows).
- cal.1965-04-05.china: Liao Chengzhi, whose office sends the cable. Takasaki already carries a tag for the other office.
- cal.1965-06-10.vietnam-july-decision: Mansfield, whose memorandum Johnson reads.
- cal.1965-07-24.vietnam-hanoi: Tran Quang Huy and Ambassador Hoang Tu (new rows, in the transcript's spelling).
- cal.1965-10-28.china-2: Crawford, ambassador to Romania (crawford-william-a).
- cal.1966-01-07.vietnam-diplomacy: I. Czesak (new row; the initial is from the transcript's title).
- cal.1966-02-22.soviet-union-leadership: Harrison, the ambassador. The notebooks, II, 110, give "Джафри Харрисон", and the editors' note corrects it to Geoffrey (harrison-geoffrey-w).
- cal.1966-03-17.congress: Mrs. Johnson (johnson-lady-bird); "the Charles Engelhards" (two new rows); Maureen Mansfield (new row).
- cal.1966-06-14.vietnam: Sihanouk.
- cal.1966-09-21.vietnam-diplomacy and cal.1966-09-28.vietnam-diplomacy: Niculescu-Mizil (new row, Paul Niculescu-Mizil, from the card of his book). In 09-28, also Apostol (new row: the surname alone; the excerpt gives no more) and Bârlădeanu (birladeanu-alexandru).
- cal.1966.china: Kosygin.
- cal.1967-03-24.china-leadership-5: Zhao Yongfu 趙永夫 and Zhang Xiaochuan 張曉川 (new rows).
- cal.1967-07-18.china-leadership-7: Cai Bingchen 蔡炳臣 (new row).
- cal.1967-10-24.middle-east-six-day-war-aftermath: Gerald Nye, named in Johnson's words (new row).
- cal.1968-01-29.vietnam-khe-sanh-2: "General Johnson", Harold K. Johnson, the Army's chief of staff.
- cal.1968-02-12.vietnam-tet-2: Chapman (chapman-leonard-f-jr).
- cal.1968-04-03.vietnam-paris: Hồ Chí Minh, named in Johnson's words.
- cal.1968-05-15.africa-2: Dr. Thomas Mattingly and Mrs. Paul Nitze (new rows); Rawleigh Warner of Socony-Mobil (warner-rawleigh).
- cal.1968-08-21.soviet-union-leadership: Pelshe (the record gives Пельше А.Я.; pelshe-arvid-y). He was in "Names:" without a tag.
- cal.1968-11-17.economy-franc: Brunet, "Governor Brunet of the Bank of France" in FRUS 1964–68, VIII, doc. 207 (new row governor-brunet, apart from brunet-jean-pierre); Larre (larre-rene).
- cal.1969-01-07.vietnam-paris: Thiệu.
- cal.1969-12-25.soviet-union-leadership: Lednëv (lednev-valery-v).

Named by a title, under ruling 130:

- cal.1965-03-09.china: "Madame", in Thomson's words beside "Gimo": Madame Chiang Kai-shek (new row).
- cal.1965-06-05.vietnam-2: "the British chargé". FRUS 1964–68, II, doc. 335, calls him Hopson. New row charge-hopson, Chargé Hopson, apart from hopson-clint.
- cal.1965-06-21.soviet-union-leadership: "the Empress", whom the notebooks call the Shahbanu of Iran (II, 42–45): Farah (pahlavi-farah-diba).
- cal.1966-03-20.japan-and-korea: "the Foreign Minister". FRUS 1964–68, XXIX, pt. 1, doc. 77, names him: Yi Tong-won.
- cal.1967-06-16.vietnam-pennsylvania: "the American President's name": Johnson.
- cal.1968-10-01.china-leadership: "the President": Ayub Khan (above).

Added to "Names:" with no new tag: Johnson in cal.1965-02-10.vietnam, who was tagged but missing from "Names:"; Xuân Thủy and Hà Văn Lâu in cal.1968-10-16.vietnam-2, whom the reader tagged.

"Check: who", where the record read does not say who held the office:

- cal.1965-03-09.china: the ambassador to Taiwan.
- cal.1965-12-28.vietnam: the North Vietnamese consul general at Rangoon.
- cal.1966-01-07.vietnam-diplomacy: the Polish emissary to Hanoi.
- cal.1966-01-20.vietnam-pause-2: Hanoi's chargé in Moscow.
- cal.1966-09-28.vietnam-diplomacy: the DRV's ambassador at Bucharest.
- cal.1968-05-15.africa: Bourguiba's daughter-in-law.

## Persons named but untagged, and the ground for each

- Authors of later accounts, named as the source of a quotation or a fact: Woods (cal.1965-02-08.vietnam-congress-3, cal.1967-10-24.middle-east-six-day-war-aftermath), Califano in "by Califano" (cal.1965-07-25.vietnam), and Dallek (cal.1966-09-11.vietnam). Each stands for his book, which the note cites by its card. The line records no act of his on the day.
- "the Harmel Report" (cal.1967-12-13.vietnam): the name of a NATO document under discussion. The line records no act of Harmel's.
- "a McNaughton-type" (cal.1965-03-31.vietnam-force-levels-2): a kind of man Bundy wants in Saigon, not McNaughton.
- The six "Names: none" rows the reader listed, other than cal.1966-06.vietnam-hanoi-3 (above): the line names no person.

## Kept and judged right

The reader's other 34 edits; the prefilled ops; the corrections from a namesake to the President; Ilyichev; Gomułka's key gomu-ka-w-adys-aw (`sources/frus-joins.yaml` already joins it to gomulka-wladyslaw); Walsh of cal.1968-05-03 (FRUS doc. 220: Paul V. Walsh, CIA); McGeorge Bundy in docs. 19, 87 and 97; Frank Cousins ("Фрэнк Казенс", the notebooks); the rows c-t-vivian, t-o-harris, le-trong-tan and nguyen-dinh-trong.

## For a later reader

- The Wilson Center Digital Archive could not be reached. digitalarchive.umd.edu answered 403, and digitalarchive.wilsoncenter.org is outside this environment's network. The Romanian transcripts behind cal.1965-07-24, cal.1966-01-07, cal.1966-09-21 and cal.1966-09-28 were read only by their titles and the entries' lines. A reader with that host allowed should give Apostol's and Czesak's full names, the Polish emissary and the DRV's ambassador.
- Two FRUS keys for one man wait to be joined: kozyrev-semen-p and kozyrev-semyon-pavlovich; aleksandrov-agentov-andrei-a (a misprinted initial) and aleksandrov-agentov-andrei-m, with aleksandrov-andrei-m.
- Chazov, Lukomsky and Tkachev of cal.1968-08-25 are bare register keys from before this sweep. The record gives their initials, Е.И., П.Е. and Р.А.
- cal.1969-12-17 has Shelest in "Names:" without a tag. That was there before this sweep and is outside its list.
- The note of cal.1968-10-01.china-leadership cites Zhou's chronicle, the nianpu and the *Mao Zedong zhuan* twice over, from earlier merges.
- The notebooks name more people at these meetings than the lines do: Wormser, de Beaumarchais and Kovalev among them. They are leads for a reader of the notebooks, not tags for these lines.
- The new rows make some entries outside this list show as untagged in `check`: Cager Lee in cal.1965-03-21 and cal.1965-08-20 (voting-rights); Hoang Tu in cal.1965-05-28.vietnam-hanoi-3, cal.1966-06-02.middle-east and cal.1966-06-02.vietnam-diplomacy; I. T. Novikov in cal.1966-04-26.soviet-union-leadership. They are for the next sweep.
