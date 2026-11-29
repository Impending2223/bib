# Audit of hand pass h15: the Waijiao dashiji, vol. II, 1960–64 (Nov. 29, 2026)

Patch audited: `inbox/2026-11-29-sequence-h15.yaml` (reader's note `notes/sequence/hand/h15.md`, list `notes/sequence/hand/h15.tsv`). Auditor: Claude (Opus). `./bib patch-check`: 0 errors, 0 warnings. Nothing merged, built or committed. R0 governs; nothing in the brief was disregarded.

## How it was read

- The copy was fetched from the Drive by the id in `notes/book-checks/zhonghua-renmin-gongheguo-waijiao-2001.md` (465 PDF pages). The reader's offset holds: the PDF page is the printed page plus 9 on every page read. Every page was read as an image; no OCR was used for any finding. The copy and the images are deleted.
- Read on the page: the pages of all 56 links and of the pairs left: pp. 148–149, 151–153, 156, 158, 160, 164–166, 182–183, 186, 201, 209–211, 216–217, 223–224, 227–228, 233–237, 247–248, 250–254, 256–258, 261–267, 274–277, 279–281, 285–287, 289–290, 292, 297–300, 308–310, 314, 317–318, 331–332, 334, 338–339, 341–342, 347, 351, 357–358, 363–364, 367, 378–379. Where an item runs over to the next page, the page on which it opens was read.
- Each day's entries were read in the tree with their times and links (`tools/times/day_order.py`), so that each link names the entry printed directly before it and no link runs against an hour.

## The links: 56 written, 53 kept, 3 struck, 1 added

Kept (53). For each, the page prints the earlier entry's item directly before the later one's (or names the two acts in that order in one item), under single headings of the entry's own day, and nothing in the entries' times or their other volumes goes against it. The basis wording and pages match the page in each. Points checked on particular days:

- Apr. 16, 1962: Chen Yi's morning reception, then Zhou's speech at the People's Congress. The tree's `cal.1962-04-16.china-leadership` puts Zhou at the closing session in the afternoon, so the hour agrees. The two entries may be one speech (a question for a later pass, not this one).
- Jan. 13, 1962; Nov. 23, 1962; Apr. 25, 1963: an untimed note or letter printed after an evening item. An evening hour on the earlier item does not show the untimed one came first. Kept as the weakest presumption.
- Nov. 5, 1962: the communique and the signing are named in that order inside the item headed Oct. 26 to Nov. 6. The item's place is not the day's, but the order within it counts (ruling 97), and nothing else bears on the pair. Kept.
- Apr. 16, 1964: the telegram to Khrushchev, then Mao's 8 p.m. reception at Changsha. The telegram's entry cites Wu Lengxi for its sending in the small hours of the 16th, so the clock agrees with the print.
- Jan. 27, 1964: Mao's talk with the Japanese (an evening talk by its line), then the Sino-French recognition. Nothing on the page or in the entries gives the announcement an hour. Kept as the weakest presumption.
- July 9, 1962; Aug. 1, 1961; Jan. 13, 1963; Apr. 24, 1963; May 29, 1964; June 30, 1964; Sept. 16, 1964: acts abroad printed among the day's acts at Peking (ruling 98). None of the entries has an hour that goes against the print.

Struck (3), each an item under a heading of two or more dates. The reader's brief says such a heading shows no order, and ruling 95 (4) holds that it is not the day's heading. The reader flagged these three as the open question.

- Dec. 19, 1962, `cal.1962-12-19.china` after `-leadership-3`: the Albanian delegation's visit is headed Dec. 19, 1962 to Jan. 18, 1963 (p. 261).
- Dec. 31, 1962, `cal.1962-12-31.china-leadership-2` after `china`: Bandaranaike's visit is headed Dec. 31 to Jan. 9 (p. 263).
- Sept. 29, 1964, `cal.1964-09-29.china-leadership-6` after `china`: Keita's visit is headed Sept. 29 to Oct. 4 and Nov. 1 to 7 (p. 363). The item names Mao's reception and the talks, not the airport welcome, and another range item (the Moroccan delegation) is printed between the communique and it.

What the page shows about such items, for the owner. The volume does not place them by one rule. Most stand after the single-day items of their first day (Sept. 25 and 28, 1960; July 6, 1962; Oct. 28, 1962; Sept. 16, 1963). One stands before them (Sept. 19, 1964). One stands between two of them (Dec. 31, 1962: the spokesman's statement, the Bandaranaike item, then the Swiss consulate's closing, p. 263–264). So the place of such an item among its first day's items is not shown to be a time sort, and the default stands. If the owner rules that such an item's place counts, the three links go back as the reader wrote them.

Removed from the tree and added (June 9, 1964). The tree had the Laos statement (`cal.1964-06-09.china-2`) after `-leadership-2`, on pp. 341–342. But `-leadership-2` is placed on p. 341 only by the item headed June 1 to 11, and the line's evening act, Zhou's speech at Sallal's banquet, is printed on p. 342 after the statement and after the 2:30 p.m. reception of Paye. The page goes against that link, and the patch now removes it (a `follows` remove op, with the page as the reason). That link was the only reason the reader left `-leadership-3` (Paye, 2:30 p.m.) unlinked to the statement printed directly before it. With it gone, the page shows the order and the hour does not go against an untimed statement, so the patch now links `-leadership-3` after `china-2` on the printed order alone (p. 342).

## The pairs left without a link

Each reason was checked on the page. Apart from June 9, 1964 (above), none shows an order the reader missed. These hold:

- Retold inside another day's or a range item, so with no place of their own on the day: July 2, 1960 (in June 30's item); Sept. 2, 1960 (in Sept. 28's item, p. 166); Dec. 13, 1961 (the signing, in the item headed Dec. 7 to Jan. 3; the clock also goes against); July 16 and 22, 1962 (the notes, in the item headed July 8 to 22); Nov. 5, 1962 (the note against the communique and signing); Nov. 9, 1962 (the memorandum and banquet, in the Takasaki item; the memorandum's hour, 11:50 p.m., is after the banquet's evening, so the order within the item cannot stand either); Jan. 8, 1963; Mar. 10, 1963; July 20, 1963 (the item headed July 12 and 20, printed after Mao's July 20 item); Dec. 12 and 21, 1963; May 19, 1964.
- Another volume or an hour goes against the print: July 1, 1962 (the Chen Yi nianpu has Rwanda first); Nov. 4, 1962; Nov. 28, 1962; Apr. 30, 1964 (Chen Yi's morning reception printed after Zhou's 3:30 p.m. one, so its place that day is not a time sort); Oct. 16, 1964 (the 1 p.m. meeting before the 3 p.m. test).

One of the reader's statements is wrong, with no change to the patch. The reader says the pair June 9, 1964, `-leadership-2` after `china`, is already linked in the tree. It is not: `-leadership-2` follows `-leadership-6` and `-leadership`. The page names the communique and then, with "also", the signing, both inside the item headed June 1 to 11. The entry's own note gives the Zhu De nianpu (III, 1910) as naming the signing of the treaty and of the communique as one occasion, treaty first. Read that way, another volume goes against the order in the item, and the audit wrote no link. The pair is left, and listed here so a later reader can read the Zhu De page.

## Waiting

- Apr. 25, 1963, `cal.1963-04-25.china-leadership-2` against `cal.1963-04-25.china` (pp. 279, 281): a row of the list that the reader's note does not name, neither among the links nor among the pairs left. Taken as not read. An audit makes no first reading, so it waits for a Sonnet reader, then an Opus audit. No link is written.

## Lines that may be wrong by the page (not changed)

- `cal.1962-11-09.china-leadership`: the dashiji has Chen Yi, not Zhou, speaking at the Cambodian reception. The entry's note already says so.
- `cal.1964-09-29.china-leadership-6` cites pp. 363–364 for Zhou's airport welcome of Keita. The item there gives the visit and the talks but not the welcome.
- Several June 9, 1964 links in the tree rest on the item headed June 1 to 11 (`cal.1964-06-09.china-2` and `-leadership-3` after `china`). By ruling 95 (4) that item gives no place on the day. They are left as they are for a later pass, since this audit only removed the link the page itself contradicts.
