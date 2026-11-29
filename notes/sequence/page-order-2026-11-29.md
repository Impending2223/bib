# The order on the page, by script (Nov. 29, 2026)

For the owner. Queue item 22b, the second script, on ruling 93 ("Do everything by script that can be done by script. Then do the rest by hand."). The first script (`notes/sequence/printed-script-2026-11-29.md`) linked two entries of a day where a chronology prints them on different pages, and sent 6,561 pairs to a hand list. Most of those pairs (5,390) were two entries on one page. This script read those pages in the owner's copies and settled the pairs the text could settle. Nothing is merged.

## What was made

- The script: `tools/sequence/page_order.py`. Its STYLE says each rule. Its tests: `tests/unit/test_page_order.py`.
- Two small changes to the first script, `tools/sequence/printed_order.py`, so that the second can use its sweep: its `day()` takes two optional hooks (the page's order, and a cite dated by its page), and a link on one page says "its order on the page". Without the hooks it does what it did; its tests pass unchanged.
- The patch: `inbox/2026-11-29-sequence-page-order.yaml`. 1,872 `follows` ops, 1,917 links. `./bib patch-check`: 0 errors, 0 warnings.
- The shorter hand list: `notes/sequence/printed-hand-2-2026-11-29.tsv`. 3,878 pairs, in the first list's columns, each with its reason.
- `python3 -m pytest -q -m "not slow"`: 1,492 passed.

## How the pages were read

- Each copy was fetched from the Drive by the id in its work's book-check file, into a scratch directory, and deleted at the end. No id or file name is written in any card, entry or note.
- The Chinese chronologies and Yang Shangkun's diary are scans. Each cited page was rendered at 200 dpi and read by OCR (tesseract, simplified Chinese). The text layer of the Zhou Enlai nianpu, vol. II, garbles its digits, so that volume was read by OCR too.
- Mrs. Johnson's diary, Schlesinger's journals, *Taking Charge* and Macmillan's diaries have text layers, and those were used.
- The printed page was checked on the copy's own page number, read from the top or foot of the page. Where the number was not where the offset put it, the script moved to the right page. Of 3,093 pages read, 15 could not be placed and were not used.
- The running head and the notes at the foot of the page were dropped before matching, so that a name in a note does not count as the item's place.

## How a link is made

- The script finds the day on the page by its dated heading ("1月6日", "Thursday, January 23"). Where the page has no heading, it looks back up to three pages for the last one. A heading of two dates ("9月29日至10月4日") is not the day's, and closes it.
- It then finds each entry's item in that day's text, by words the entry and the item share: the Chinese characters the line and the cite give; the characters the series writes elsewhere beside a romanized name or place ("Ke Qingshi 柯庆施"); romanized Chinese names matched by their sounds; countries; dates and hours named in the line; and, in English, the line's names and its quoted words. A word counts only where it stands in one item of the day. A word two entries share counts for neither, but a word from a cite's parenthetical gives way to the same word in another entry's line.
- In a chronology, an item is a paragraph that opens with a date or with the mark that begins a second item of the day. In a diary, each sentence is also an item.
- Where every place one entry is found comes before every place the other is found, the later follows the earlier. Two entries in one item of a chronology get no link.
- Then the first script's own tests run again over every day, with the page's order added: the entries' times or parts of the day against the order (the pair, and for that work the whole day, go to the hand list); another volume printing the pair the other way; a link already in the tree; the ten months the audit of group c swept; the days a note of the re-ruling leaves unlinked; a note on the order; a subentry.
- The note's words: "The order: after [[id]], the printed order alone ([[w.chen-yi-nianpu]], 901, its order on the page)." For a diary, "the diary's order alone (...)", the first script's words. Where a cite took part because its page shows the day's heading over it, the basis adds "under the day's heading".

## Links written, by work

| Work | Links | By the order on one page | By the pages, the cite dated by its heading |
|---|---|---|---|
| Yang Shangkun's diary | 426 | 426 | |
| Chen Yi nianpu | 353 | 353 | |
| Zhou Enlai nianpu, 1997, vol. II | 188 | 188 | |
| Peng Zhen nianpu, vol. IV | 154 | 154 | |
| Zhou Enlai nianpu, 2020, vol. III | 150 | 150 | |
| Mrs. Johnson's *White House Diary* | 147 | 68 | 79 |
| Zhu De nianpu, vol. III | 135 | 135 | |
| Zhou Enlai's foreign activities (*waijiao huodong dashiji*) | 131 | 131 | |
| Deng Xiaoping nianpu, vol. III | 101 | 101 | |
| PRC diplomacy chronology, vol. II | 48 | 48 | |
| PRC diplomacy chronology, vol. III | 48 | 48 | |
| Chen Yun nianpu, vol. III | 16 | 16 | |
| Ye Jianying nianpu, vol. II | 13 | 13 | |
| Liu Shaoqi nianpu, vol. II | 11 | 11 | |
| Peng Dehuai nianpu | 8 | 8 | |
| *Taking Charge* | 6 | | 6 |
| Schlesinger's journals | 4 | 3 | 1 |

A link that rests on two works is counted under each (22 links). 573 links say "the diary's order alone", 1,344 "the printed order alone". 67 of the links are held links of group c's audit that the page's text orders the same way.

## Pairs left, by reason

The first list had 6,561 pairs. 2,738 are gone: settled by a link, or ordered by the links around them. 3,823 remain. 55 pairs are new to the list, explained below the list. Together that makes 3,878.

- One page, an item not found (a word of the entry not in the text, or in more than one item, or too few words to be sure): 2,017.
- The text's date not given, still: 424. These are 157 in Mrs. Johnson's diary, where the day's heading was not on the page or the three before it, or the item was not found under it. Another 29 are in Schlesinger, 28 in *Taking Charge*, 4 in Yang Shangkun and 3 in Macmillan. The other 203 are in volumes not read: 78 *Văn kiện Đảng*, 70 *Jianguo yilai zhongyao wenxian*, 33 the *Wengao*, 9 Brezhnev, 8 AAPD and 5 the Khrushchev volume.
- One page, the day's heading not found (the OCR did not read it, or the page carries no date and the pages before did not show one): 258.
- One page, one item (both entries in one item of a chronology): 220.
- One page, the order unclear (the two entries' words fall among each other): 208.
- An audit read the page and wrote no link (group c's ten months): 202.
- Out of order that day (an audit's note, or the entries' times or parts of the day against the order): 95.
- A note to another text (the *Wengao*): 94.
- A time bears on it: 82.
- A note of the re-ruling leaves a pair of the day unlinked: 79.
- One page, no text: 59. These are cites of three pages or more, and pages whose place in the copy could not be shown: Chen Yi 29, PRC diplomacy III 17, Yang Shangkun 12, Deng 1.
- Pages far apart: 37.
- Volumes disagree: 32. A second work, by its pages or its text, prints the pair the other way.
- A paper printed among the day's releases (*Freedom of Communications*): 23.
- A note bears on it: 15.
- An existing link bears on it: 12.
- One page, the copy not read (*Freedom of Communications* 6, the *Wengao* 4): 10.
- Other: an appendix printed out of order 3; two volumes 3; a span or another date's heading 3; a cite that says it is out of order 1; a subentry 1.

The 55 new pairs: where the text put a third entry between two, the pair the reader needs is a different pair. 41 of them are pairs whose order on the page goes against their recorded times. Mostly these are diary sentences that tell an evening act before an afternoon one. They are on the list so that a reader sees them; no link was written.

## Volumes with no usable text layer, and volumes not read

- No text layer, read by OCR: every Chinese chronology above, and Yang Shangkun's diary. The Zhou Enlai nianpu, vol. II, has a text layer, but its digits are garbled, so it was read by OCR.
- Not read by this script: *Văn kiện Đảng toàn tập* (its text layer is in an old Vietnamese font encoding), the *Wengao* and the *Jianguo yilai zhongyao wenxian* (collections whose texts are dated in Chinese numerals under their titles), AAPD 1962, the Khrushchev 1964 volume, Brezhnev's working notes, and *Freedom of Communications*. Together they account for 378 pairs on the list. A later pass could read them the same way.
- Pages that could not be placed in the copy (no page number read, and no neighboring page to confirm the offset): 9 in the PRC diplomacy chronology, vol. III; 5 in Chen Yi; 1 in Deng.

## Questions the rules did not settle, and the default taken

1. A diary's link. The basis says "the diary's order alone", as the first script's links do (ruling 55), and not "the printed order alone", so that all of a diary's links are found by one phrase.
2. Two entries in one item. In a chronology, no link: an item is one of the editors' items, and two acts inside it are not two items' order. In a diary, the order of the sentences counts, as ruling 55 allows.
3. A day carried over. Where the cited page has no heading, the script reads back up to three pages, and takes the last heading there as the day's. For "the text's date not given" the assignment named the heading on the page; the script also takes a heading on the pages just before, with no other heading between, as the same evidence. Those links say "under the day's heading" and are found by those words.
4. A heading of two dates (a visit "from Sept. 29 to Oct. 4") is not among the day's items, as the audit of group c ruled for cites.
5. Held links. A held link (the owner, Nov. 25: "Hold the 171 links until they have a second reader") that the page's text orders the same way goes in, as the first script let in held links whose two pages differ. 67 do. If the owner wants a human second reader for these, they are the links in this patch whose pair is in `inbox/held/2026-11-25-rerule-printed-c-sweep.yaml`.
6. Words from a cite's parenthetical. A parenthetical sometimes speaks of another entry's act ("the Politburo meeting, its own entry"). Its words give way to the same words in another entry's line.
7. The first script's links that are now not direct. Where the text puts an entry between two that the first script linked by pages, that link stays. It is still true, only not the nearest.
8. OCR slips in headings ("1月56日", "2月1S日", "4月1日" between the 10th and the 12th) are mended from the days before and after. A date that opens a sentence in the middle of a line ends the day, in case it is a heading the OCR ran on.
9. How sure the links are. I checked about thirty-five links against the OCR text, across the works, and each had found the right items. The test of times sent 41 pairs to the list where a diary's sentences run against the clock, as it should. The patch has no reader yet; every link is found by "its order on the page" or "under the day's heading".

## To run it again

The copies are fetched by their Drive ids into a scratch directory, then:

- `python3 -I tools/sequence/page_order.py pages` lists the pages each volume needs.
- `python3 -I tools/sequence/page_order.py ocr KEY PDF --texts DIR` reads them; the volume keys are in the script's `VOLUMES`.
- `python3 -I tools/sequence/page_order.py sweep --texts DIR --stats` writes the patch and the hand list. It also writes the pages before a cited page that it wants (`DIR/want.txt`). Run `ocr` again for those, then `sweep` again.
