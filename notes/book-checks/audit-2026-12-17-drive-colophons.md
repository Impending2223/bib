# Audit: drive-colophons (Dec. 17, 2026)

Auditor: Claude (Opus), Dec. 17, 2026. Patch `inbox/2026-12-17-drive-colophons.yaml`; reader's note `notes/book-checks/drive-colophons.md`. Tokens: about 190,000 (an estimate; the session's own count governs).

## What the reader did, and what was checked

The patch came with no ops. The reader's work was three card changes made with `./bib works set` (Yang Kuisong: year 2010 to 2009 and the note; Liang Xiaosheng: publisher), and eight rows of `notes/drive-inventory.tsv`. Each was checked on the copy's page image.

Pages opened (PDF pages; each copy fetched by the guide's curl line into a directory of the audit's own, then deleted):

- Yang Kuisong (867 pp.): 1-8, 529-534, 536-547 (vol. 2 contents and preface, printed 1-7), 532 again at 400 dpi.
- Lu Hong, *Junbao neibu xiaoxi* (451 pp.): 1-8, 444-451.
- Liang Xiaosheng (409 pp.): 1-8, 402-409.
- Liu Wenzhong, *Fengyu rensheng lu* (484 pp.): 1-8, 478-484.
- *Zhongguo gongchandang xuanchuan gongzuo wenxian xuanbian* (1,156 pp.): 1-6, 1151-1156.
- Kirpichenko (225 pp.) and Kornienko (209 pp.), e-texts with a text layer: 1-6 and 220-225, 1-6 and 204-209, read as text.
- The Khrushchev DjVu: not fetched (no DjVu reader here, as the reader found).

Borne out on the page: Yang vol. 1's copyright page (PDF 4: Jiangxi renmin chubanshe, CIP 2009.9, 2009年9月第1版, 第1次印刷, ISBN 978-7-210-04171-9); vol. 2 with covers, title page and contents but no copyright page; its preface signed June 25, 2009 (PDF 544, printed 7). Lu Hong's colophon (PDF 449: 2006年1月第一版第一次印刷; the English line "Dec, 2005"; ISBN 988-98668-5-4). Liang's colophon (PDF 4: 艺苑出版社, 一九九二年·香港; ISBN 962 257 420 3 on the back cover, PDF 2). Liu's title page (Macau: 澳门崇适文化出版拓展有限公司; ISBN 99937-803-0-8 on the back cover, PDF 2) and afterword (PDF 483, printed 467: 二零零四年五月于上海). The propaganda volume: title page only, no copyright page or colophon; its last text printed in 宣传工作 1993 no. 1. Kirpichenko and Kornienko: no copyright page, publisher or year in the text.

The 67 changed lines of `notes/drive-inventory.tsv` the reader asked about: the reader's eight rows changed only in their note column. The other rows were changed by two other runs working in this checkout: the Drive check of Dec. 17 (`notes/proposals/drive-additions-2026-12-17.md`: notes such as "copyright page read Dec. 17") and the folding of duplicate cards (the card column moved to the kept card, the dropped id kept as an alias in `works/*.yaml`). Nothing of the reader's is in them, and nothing needs undoing before the merge.

## Faults, by kind

**C1, C31: dated acts on pages the reader read, each now entered (8).** The reader's section said that the pages carry only publication data. They do not. Each of these is now an `add` op, from the reader's own pages:

1. Liu, printed 465: Deng Tuo's essay "Zhuanzhi 'jianwangzheng'", July 1962. `cal.1962-07.china-propaganda-3`.
2. Kornienko, ch. 1 (PDF 5): his father's death, 1963. `cal.1963.soviet-union-4`.
3. Liu, printed 4: Sept. 28, 1966, Liu Wenhui hands his brother the letters refuting the Sixteen Points. `cal.1966-09-28.india-and-china-cultural-revolution`.
4. Liu, printed 4: Oct. 1, 1966, the letters posted at Hangzhou. `cal.1966-10-01.india-and-china-cultural-revolution`.
5. Liu, printed 3-4: Nov. 1966, Liu Wenzhong's exchange-of-experience journey (Peking, Jiangyou, Nanjing). `cal.1966-11.china-red-guards`.
6. Liu, printed 1-4: Nov. 26, 1966, the two brothers arrested; the night's questioning. `cal.1966-11-26.india-and-china-cultural-revolution`.
7. Liu, printed 463-66: Mar. 1967, Liu Wenhui shot; the denunciation in blood, the testament, the last poem. `cal.1967-03.india-and-china-cultural-revolution`.
8. Yang, vol. II, preface 4 (PDF 541): 1969, after Zhenbao, Mao approves a line of resuming contact with the United States (Wu Xujun's and Wang Hairong's recollections). `cal.1969.china-mao-foreign`.

**C31: "Passed over" with no rows (1).** The section gave no row for the dated items outside the span on the pages read; the rows are below.

**C13, C23: characters not as the copy prints them (2).** `w.yige-hongweibing-de-zibai`: the author was 梁小声, the file name's form; cover, title page and colophon print 梁曉聲, and the title 一個紅衛兵的自白. Set: `author=Liang Xiaosheng 梁曉聲`, `script=一個紅衛兵的自白`. `w.junbao-neibu-xiaoxi`: the copy prints 盧弘 and 軍報內部消息——“文革”親歷實錄; the card had the simplified forms. Set to the printed forms. Also added: the script of `w.yang-kuisong-zhonghua-renmin-gongheguo-jianguo-shi` (中华人民共和国建国史研究, title page, PDF 3).

**C2: a claim the page does not bear (1).** Junbao's inventory row: "the preface is of Feb. 2004". Wang Nianyi's preface (PDF 5-6) is signed without a date; Feb. 2004 is the date it gives for Xu Jingxian's book. The author's foreword (PDF 7-8) cites *Yanhuang chunqiu*, 2005 no. 6. Row corrected.

**C32: a lead answerable from the tree (1).** The reader's lead (any entry citing Yang as 2010): one entry, `cal.1969-03.china-leadership-14`, prints "Made public: 2010". Vol. 2's own printing date is not on the copy, so it is not settled beyond doubt (C16): a `check` op, not an edit. `sources/provenance.yaml` still gave the card 2010; that value is set to 2009 to match the card.

Counts: C1/C31 acts the reader did not enter, now entered, 8; C31 the section 1; C13/C23 characters 2; C2 1; C32 1. Total 13.

## Dupes and the day's order

`./bib dupes` on the patch: no pair it ranks high records the same act. Patch-check flags `cal.1966-11.china-red-guards`, `cal.1967-03.india-and-china-cultural-revolution` and `cal.1969.china-mao-foreign` for the merge. Each pair was read: Red Guards in Tibet, Shanghai's pigeons, the Shanghai headquarters (1966-11); Zhou's proposed meeting on the army (1967-03); the marshals' forum, the Ninth Congress, Mao's riddle to Li Zhisui, Mao's view of the main threat (Li Zhisui's account, `cal.1969.china-border-war`), all 1969. All are distinct: at the merge, `--take keep`.

The days touched (1966-09-28, 1966-10-01, 1966-11-26) hold no other entry of these threads. The new entries carry their source's times (night; early morning; about 10 p.m., `time_approx`) and point to one another by "See". The Oct. 1 entry carries Shanghai and Hangzhou. The journey of November is placed before Nov. 26 (`at`).

## Names

`liu-wenzhong`, `liu-wenzheng` and `shen-xingding` were added to `sources/people.yaml`. The Shanghai Liu Wenhui 刘文辉 is not tagged: the register files a man by name and characters, and `liu-wenhui` is already the Minister of Forestry, with the same characters, so a second row fails `check` [register]. The four entries naming him carry `ok:name-untagged`, and the question goes to the owner.

## Passed over (C31): each row outside the span

Every dated item on the pages read, other than the eight entered. Made by reading each page above in full.

- Liu, printed 5: Liu Wenzhong born Apr. 24, 1947: outside the span.
- Liu, printed 466: Liu Wenhui labelled a rightist at 21 (about 1957): outside the span.
- Liu, printed 466: Ye Jianying's speech at the central work conference, Dec. 13, 1978 (the cost of the Cultural Revolution): outside the span.
- Liu, printed 462-64: the son's company founded, spring 2003; Liu's own business closed, May 1; his swimming medals, Aug. 2003; all outside the span.
- Liu, printed 467: the afterword, May 2004: outside the span.
- Yang, vol. II, preface 1-3: the Communists' three principles of 1949 and the 1950s: outside the span.
- Yang, vol. II, preface 4: early 1970, the two sides agreed on contacts above the ambassadorial talks ("1970年初"). Read as outside the span, which ends Jan. 19, 1970; the source gives only "early 1970" (a question for the owner below).
- Yang, vol. II, preface 4-7: the Cambodian coup, Mar. 1970; Mao's statement of May 20, 1970; Snow on Tiananmen, Oct. 1, 1970; Mao reads Snow, Dec. 13, and receives him (Dec. 1970); *Life*, Apr. 1971; Nagoya, Mar. 1971; Zhou Enlai's minute, Apr. 4, 1971; Mao's reversal, about Apr. 6, 1971; Kissinger's and Haig's visits; Mao meets Bhutto, Feb. 1, 1972; Nixon received, Feb. 21, 1972. All outside the span. The February 1972 items fall in the primary season's months but are no primary event (a question below).
- Yang, vol. II, preface 7: the preface, June 25, 2009: outside the span.
- Lu Hong, PDF 2 and 5: born 1931, New Fourth Army 1944, Party 1949; Xu Jingxian's book, Feb. 2004; all outside the span. PDF 7-8: the foreword's *Yanhuang chunqiu* article, 2005: outside the span. PDF 444: the text finished summer 2000, Peking: outside the span.
- Liang, PDF 6: the preface, Mar. 10, 1989, Peking: outside the span. PDF 409 (printed 400): the book finished Feb. 15, 1987, at the Peking film studio: outside the span.
- Kirpichenko, PDF 1-6: School no. 101, Sept. 1, 1952 to July 1953; Gridnev's words on Stalin's death and the funeral, 1953; Gridnev's brigade, 1942; Allakhverdov's department, 1943; the first edition, 1993; deputy and first deputy head of the First Chief Directorate, 1974-91. All outside the span. PDF 220-225: Kabul, Dec. 1979; the endnotes' dates of 1955-57, 1983 and 1985; all outside the span.
- Kornienko, PDF 1-6: born Feb. 13, 1925; Kherson, 1929; the repressions from 1934; his analysis of 1950; Geneva, spring 1954; the first edition, 1994; all outside the span. PDF 204-209: the Gulf crisis of 1990-91; the Kuril question, 1941-56; all outside the span.
- The propaganda volume, PDF 3-6: the contents' documents of Feb. 27, 1957 to Aug. 1958: outside the span. PDF 1151-1156: the speech printed in 1993: outside the span.

## Pages for the next batch (not read here)

- Liang Xiaosheng, printed 393-400 (PDF 402-409, read): the Harbin fighting between the Paohong pai 炮轰派 and the Hanlianzong 捍联总, the instruction of the Central Cultural Revolution Group to the Heilongjiang revolutionary committee, the attack on the Harbin No. 1 Machine Works, the joint notice of the provincial military district and revolutionary committee, the public trial. These pages give no year. The year is on the chapter's earlier pages, which no one has read: that chapter's opening, to date these events.
- Lu Hong: the body of the book, for the date of his labelling as a "counter-revolutionary", his expulsion and his return home (the preface, PDF 5, gives no year).
- The Khrushchev DjVu, `w.nikita-sergeevich-khrushchev`: needs ddjvu or djvutxt.

## Leads (C32)

National:
- Liu Zonghan 刘宗汉, Liu Wenzhong's father, labelled a "historical counter-revolutionary" after 1949, 25 years' persecution (Liu, printed 5, 467): no year on these pages. Liu's own prison term of thirteen or fourteen years (printed 467): the release year is not on these pages.
- Deng Tuo's death "in the madness of the Cultural Revolution's start" (Liu, printed 465): no year on the page; the calendar's own entry for it, if any, to be checked.

Foreign:
- Kirpichenko's darkroom in the embassy at Cairo (PDF 220): no year on the page.

## Questions for the owner

1. Two men of one name and the same characters (Liu Wenhui 刘文辉, the minister, and Liu Wenhui, the Shanghai worker shot in 1967): the register cannot hold the second. How should he be tagged?
2. "1970年初" (Yang, II, preface 4): enter as an entry of January 1970 with a Check, or leave as outside the span?
3. Does "the primary seasons of 1972" bring in acts of those months that are not primary events (Nixon in Peking, Feb. 21, 1972)?
4. The reader's question stands: should a card whose copy prints no year keep the year its file name gives?

## The leave-outs check

`python3 tools/daybook/leaveouts.py`: this note, no line. The reader's note: its heading line "## Passed over (C31)" alone (the section now superseded by this one).
