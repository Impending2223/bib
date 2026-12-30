# The twelfth reading session (Cuba and Latin America): where it stands

The works and their order: `notes/reading-orders-2026-12-30.md`. The session's tools: `tools/readrun/README.md`. Kept current at each pause; it says only what a later start of this session needs.

## State, Dec. 30, 2026, before 5 p.m. Pacific

Set up; nothing read yet. The Drive answers, by the connector and by download. The weekday pause (6:50 a.m. Pacific) and resume (5:10 p.m.) are set as scheduled tasks. `origin/main` of 3 p.m. is merged in (Taubman, Beschloss, Zubok; the new C16 and C27). First: merge `origin/main` if it has moved, then work 1.

One work is read at a time, cut into spans, one Sonnet reader a span, in one tree they share; the next work's readers start when the last one's patches are merged, where the two books tell the same days.

**Hold on merging** (the queue session, Dec. 30, on a plan it says the owner approved): readers start at 5:10 p.m., but nothing they read is merged until the queue session says the new patch check is on `main`. It refuses an entry whose older sources are tied to no sentence. At that word, merge `origin/main`, run the new `./bib patch-check` on each waiting patch, then merge. Each reader's assignment says meanwhile (`extra` in `tools/readrun/assign.py`): in an entry of several sentences, name the sentence for every source, the older ones included. Schoultz waits for the merging of LeoGrande. If the hold outlasts the reading of LeoGrande, start Schoultz in LeoGrande's own tree, so that its readers see those entries; the owner's order stands.

## The first three copies

None of the three has a book-check file. No entry cites any of them as read: each stands only behind "To check:". The page of each is printed page plus the offset.

| Work | Offset | The span's pages | Copy |
|---|---|---|---|
| LeoGrande and Kornbluh | 17 | 28-125, notes 419 on | digital text, 541 PDF pages |
| Schoultz | 11 | 106-259, notes 569 on | digital text, 756 PDF pages |
| Rabe, *Most Dangerous Area* | 16 | 1-199, notes 201 on | a scan with OCR, 280 PDF pages: figures, dates and names from the page image |

Pages outside those that name a year of 1960 to 1970 (found by a search of the text, for the last reader of each book):

- LeoGrande and Kornbluh: 1, 6, 126, 127, 130, 131, 134, 136, 150, 160, 162, 163, 164, 177, 178, 179, 181, 185, 188, 197, 202, 206, 207, 209, 210, 215, 225, 227, 264, 266, 272, 274, 276, 285, 299, 302, 306, 315, 344, 361, 362, 367, 369, 370, 372, 373, 396, 397, 402, 404, 405, 406, 409, 410, 411.
- Schoultz: 2, 5, 10, 52, 63, 69, 83, 98, 261, 262, 263, 265, 266, 267, 271, 279, 280, 282, 291, 292, 293, 298, 299, 304, 306, 315, 324, 328, 329, 330, 336, 340, 341, 342, 343, 344, 348, 351, 353, 355, 359, 363, 367, 373, 374, 381, 389, 399, 400, 401, 406, 409, 429, 431, 433, 438, 444, 451, 456, 460, 467, 470, 474, 478, 488, 489, 520, 525, 551, 555, 557, 559, 562, 563.

Spans: LeoGrande a, 28-78; b, 79-125 and the pages listed. Schoultz a, 106-169; b, 170-212; c, 213-259 and the pages listed. Rabe a, 1-78; b, 79-147; c, 148-199.

## The entries that wait on them ("To check:")

- LeoGrande and Kornbluh, 6: January, July 1960; January 1961; September 1963; February 1964; September 1965.
- Schoultz, 7: January, March (two), July, August 1960; January 1963; September 1965.
- Rabe, 11: September 1960; March, May, November 1961; January, March, July 1962; March, September, October 1963; March 1964.

`grep -n "w.leogrande-back-channel-to-cuba" lists/cal/*.yaml`, and so for the others, finds them.

## Pfeiffer (work 4)

The calendar cites volume III alone, about 1,000 times, nearly all from January 1960 to January 1961. Its book-check covers only pp. 251-52. No cite to volumes I, II, IV or V was found, so those are to be read. The files, in the order of the list's ids: I in three (air operations, March 1960 to April 1961), II in two (foreign policy), III, IV (the Taylor committee), V (the CIA's internal investigation). In volume III the printed page is the PDF page less 12.
