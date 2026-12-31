# The twelfth reading session (Cuba and Latin America): where it stands

The works and their order: `notes/reading-orders-2026-12-30.md`. The session's tools: `tools/readrun/README.md`. Kept current at each pause; it says only what a later start of this session needs.

## State, Dec. 30, 2026, before 5 p.m. Pacific

At 6:10 p.m.: LeoGrande and Kornbluh, read whole for the span by three readers (a, b, c), not merged (`notes/readings-12-waiting/`). Schoultz begun in a tree of its own that holds those three patches as its base: a, 106-141; b, 142-169; then c, 170-212; d, 213-240; e, 241-259 and the listed pages. The Drive answers, by the connector and by download. The weekday pause (6:50 a.m. Pacific) and resume (5:10 p.m.) are set as scheduled tasks. `origin/main` of 3 p.m. is merged in (Taubman, Beschloss, Zubok; the new C16 and C27). First: work 1.

One work is read at a time, cut into spans, one Sonnet reader a span, in one tree they share; the next work's readers start when the last one's patches are merged, where the two books tell the same days.

**No new reader** (the queue session, Dec. 30, 7 p.m., for the weekly budget): start no reader, part or book until it writes again; finish what is in hand, with one check of every line against the page by each Schoultz reader, merge, one full check, push. The two holds on merging below are over. Schoultz left unread: e, 241-259 and the listed pages.

**(Over.) Hold on every merge** (the queue session, Dec. 30, about 4:20 p.m.): no branch is merged into this one, `main` included, and no reading is merged, until the queue session writes again. Git's line merges have mixed fields between rows of `sources/witnesses/*.yaml`; a driver that merges them row by row is on its way to `main`. Readers start at 5:10 p.m. from this branch as it stands, without the merge the resume task names. At the word: merge `origin/main`, run `./bib setup` once, look at the witness rows this branch's own merges of Dec. 30 brought, run the new `./bib patch-check` on each waiting patch (it refuses a new source tied to no sentence: `src: {id, row, on}`, `notes/guide/changing.md`), then merge the reading. LeoGrande's patches are merged before Schoultz's.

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

Spans: LeoGrande a, 28-78; b, 79-125 and the pages listed. Schoultz: above. Rabe a, 1-78; b, 79-147; c, 148-199.

## The entries that wait on them ("To check:")

- LeoGrande and Kornbluh, 6: January, July 1960; January 1961; September 1963; February 1964; September 1965.
- Schoultz, 7: January, March (two), July, August 1960; January 1963; September 1965.
- Rabe, 11: September 1960; March, May, November 1961; January, March, July 1962; March, September, October 1963; March 1964.

`grep -n "w.leogrande-back-channel-to-cuba" lists/cal/*.yaml`, and so for the others, finds them.

## Pfeiffer (work 4)

The calendar cites volume III alone, about 1,000 times, nearly all from January 1960 to January 1961. Its book-check covers only pp. 251-52. No cite to volumes I, II, IV or V was found, so those are to be read. The files, in the order of the list's ids: I in three (air operations, March 1960 to April 1961), II in two (foreign policy), III, IV (the Taylor committee), V (the CIA's internal investigation). In volume III the printed page is the PDF page less 12.
