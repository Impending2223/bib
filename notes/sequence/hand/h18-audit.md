# Audit of hand pass h18: Jianguo yilai zhongyao wenxian, XIII and XIV

The audit of the reader's patch `inbox/2026-11-29-sequence-h18.yaml` and note `notes/sequence/hand/h18.md`, on the list `notes/sequence/hand/h18.tsv` (70 pairs, 40 days). Brief: `notes/briefs/sequence-hand-audit-h18.md`, with rulings 56, 97 and 98. The patch is corrected in place. `./bib patch-check`: 0 errors, 0 warnings. Nothing is merged, built or committed. In this note "-N" means the entry `cal.<day>.china-leadership-N` of the day named, and "cl" the entry with no number.

## How it was read

- Both volumes were fetched from the Drive by their ids in the inventory, into a directory of my own, and deleted at the end. Printed page = PDF page less 15 in both, as the book-check file says; each image showed its folio.
- The contents of both volumes (ten pages each) were read whole on the page image. They give every document's first page and the date it stands under, with the enclosures marked. Every link and every pair left was checked against them. The first pages of the documents where a link or a pair turned on what the page says were read on the image as well (XIV, 106, 300, 301, 303, 310, 798, 804; XIII, 704).
- Each day's entries were set out with their hours and their links in the tree, the patch applied in memory, and every link checked for a loop or an hour that goes against it, through the whole chain of the day.

## The result

- All 70 pairs were read against the page. None waits for a first reading.
- The reader's 28 links: 27 kept, 1 struck. Their pages and dates are right: in each, both texts stand under the entry's own day in the contents, and the earlier is printed first. The bases are in the brief's form.
- 1 link added, on ruling 97.
- The patch now holds 28 `follows` adds and no removes.

## Link struck

- 1961-11-23, -3 after the month-dated Deng Zihui entry (`cal.1961-11.china-leadership`): -3 is the Secretariat of 9 to 12 in the morning (Yang's diary), whose speech by Deng Xiaoping is printed at XIV, 804. The Deng Zihui entry already follows -5, the Secretariat of 3 p.m., in the tree. The link would put a morning meeting after an afternoon one, so the hours go against the printed order. The reader's note said nothing in the times went against it; the hour comes in through the chain of the day. The other Nov. 23 link (the Deng Zihui entry after -7, XIV, 795, 798) is kept: nothing bears against that pair.

## Link added

- 1961-04-10, -10 after -6: Hu Qiaomu's letter to the Chairman, printed in the Center's forwarding of Apr. 26 (XIV, 300–301), names the investigation group's report on the mess halls (-6) and then the Shaoshan commune's briefing on the Sixty Articles (-10), and the volume prints them in that order (303, 310). Both entries are dated Apr. 10 and neither has an hour. The reader left the pair because the volume prints them by the letter, not by the day. Ruling 97 makes the order within one item the weakest presumption, so the link is written with the basis "its order in the item".

## Pairs left, checked on the page

All the reader's other reasons hold on the page:

- Printed under a later day's comment, so no order of the entry's own day: Feb. 18, 1960 (-6 under Feb. 21, XIII, 29); Mar. 9, 1960 (-14 under Mar. 19, 102); Mar. 22, 1960 (-11 within the directive of Mar. 30, 143–146); Aug. 15, 1960 (-14 under Aug. 19, 538); Nov. 15, 1960 (-17 under Jan. 31, 1961, XIV, 144); Dec. 30, 1960 (-9 under Jan. 7, 1961, XIV, 11); Jan. 7, 1961 (-16 under Jan. 21, 108); Jan. 20, 1961 (-16 under Feb. 1, 151); Mar. 25, 1961 (-8 under Apr. 3, 228); May 13, 1961 (-10 under May 14, 332); May 19, 1961 (-8 under May 25, 350; -9 under June 17, 419); June 17, 1961 (-8 under June 23, 491); Aug. 4, 1961 (-7 under Dec. 6, 817; -8 under Aug. 17, 571); Sept. 29, 1961 (-9 under Oct. 6, 712); Nov. 8, 1961 (-9 under Nov. 26, 806).
- A note, or a passage inside another day's text, not a text of the day: Mar. 25, 1960 (-3, XIII, 128 n.1); Apr. 10, 1960 (cl, 190 n.1, 213 n.1); Dec. 27, 1960 (both cites are inside other days' texts, XIV, 13 and 219); Dec. 30, 1960 (-8, 706 n.1); Mar. 25, 1961 (-6, 216 n.1); Aug. 17, 1961 (-13, 708–709 n.5).
- Another day on the page: Jan. 21, 1961 (the communiqué stands under Jan. 20, XIV, 83); Mar. 25, 1961 (-7, the letter of Mar. 23, 225); June 17, 1961 (-4, the directive of June 15, 378).
- Against the tree's chain: May 31, 1961 (the volume prints Liu Shaoqi, 356, before Chen Yun, 364; in the tree Chen Yun comes before Deng, and Liu after Deng, so the link would make a loop).
- Against another volume: Nov. 15, 1960 (the volume prints -2, 693, before cl, 695; the tree has -2 after cl on the Mao manuscripts volume, XV, 398–405, whose text dates Mao's comment "十五日晨", the morning of the 15th. That word bears on the pair and holds the tree's order; no change).

## For the session

- Nov. 23, 1961: the tree's link of the Deng Zihui entry after -5 rests on the Peng Zhen nianpu's order (IV, 160–161), which prints Peng receiving Mao's comment after the 3 p.m. meeting. That dates Peng's reading, not Mao's writing or the Center's issue. Not in this patch and not changed; it is the reason the struck link could not stand.
- Feb. 7, 1961: `cal.1961-02.china-leadership-3` has `when: Feb. 7` but `date: '1961-02'`. The link to it passes patch-check; the date field may want the day.
- Apr. 10, 1961: the reader's note gives the enclosures as printed under "Hu Qiaomu's letter and Mao's note of Apr. 14–15"; the contents dates the item by the Center's forwarding of Apr. 26 (XIV, 300). It makes no difference to the pair.
- Nothing in the brief narrowed the work, so nothing was disregarded under R0.
