# Audit of Li Zhisui, reader wait-c (Dec. 18, 2026; Opus)

The patch `inbox/2026-12-17-li-zhisui-wait-c.yaml` has no ops and keeps none. Only its `by:` line changes. `./bib patch-check`: 0 errors, 0 warnings. `./bib dupes`: no calendar entry added. The reader's book-check section is "Reader wait-c" in `notes/book-checks/zhisui-private-life-of-chairman.md`. This audit adds its own section at the end of that file. Nothing in the assignment was disregarded under C1.

## Pages opened

None. No copy was fetched. The reader read no page, so no op could be checked against a page, and an audit makes no first reading (brief, step 3).

Tokens: about 90,000.

## What was checked

- The assignment: the rows of the book-check file's "Waiting for a Sonnet reader" whose pages fall in pp. 301-423. The file has no section of that name. The reader searched only the waiting lists inside the book-check file (lines 178, 456, 474, 515, 543, 578). This audit also searched the waiting lists in the audit notes for Part III of the book (`notes/leftovers/li-zhisui-1-audit.md`, `-1b-`, `-1c-`, `-1d-`, `-1e-`, `-1f-audit.md`) and followed each item to the run that took it:
  - 1 audit (34 items, pp. 332-353): taken by reader 1c, which reports all 34 entered, cited or held as Checks.
  - 1b audit (pp. 354-429, with its four loosely dated items): taken by reader 1d. The p. 359 guard went into the 1d audit's list and was entered by reader 1f (`cal.1961.china-mao-9`, `-28`, `-29`).
  - 1c audit (nine items, English 340-354, Chinese 320-339): taken by reader 1e.
  - 1d audit (English 354, 359, 361-63, 401, 408; Chinese 344): taken by readers 1e (Su Zonghua, 354) and 1f.
  - 1e audit (English 343 and 347): taken by reader 1f.
  - 1f audit (English 401, 409-10): taken by reader 2d. The 2d audit's list (401, 410-11, Chinese 397) was taken by 2e. The 2e audit lists nothing.
  The reader's account of lines 474 and 515 holds. One small point: the photograph's public notice is not in `cal.1963-07.china-mao` and its sisters. The 2e audit struck 2e's `cal.1962-10.china-four-cleanups` and put the notice into `cal.1962-09.china-leadership-2` by `add-words`.
- Cites already made (C29): the tree's cites of this card on pp. 301-423 inside "cited by" parentheses. A search of `lists/cal/` (and the pending patches in `inbox/` and `inbox/held/`, which have none) finds nine still behind "To check:" on eight entries, with one more that has no page. **Not taken:** no list in this file or in the audit notes names them, and no reader has read them:
  - `cal.1960.china-leadership-84` (Mao takes to his bed, summer 1960): 339 (cited by Dikötter, *Mao's Great Famine*, 107 n.19). Probably the same event as `cal.1960.china-mao-10` (part 1c, 339-40, "1960, summer").
  - `cal.1961.china-leadership-66` (Mao: the good party members are dead; "zombies"): 380 (cited by Dikötter, 123 n.25). Probably the same remark as `cal.1961-08.china-leadership-15` (Lushan, Aug. 1961, citing 380).
  - `cal.1961-05-08.china-leadership` and `cal.1961-05-11.china-leadership` (Li Jingquan's letters on the mess halls): 319 (cited by MacFarquhar, *Origins* III, 66 n.150f).
  - `cal.1962.china-leadership-36` (Tian Jiaying holds back the document with Mao's comment on Chen Yun): 392 (cited by MacFarquhar, *Origins* III, 439 n.56). Close to `cal.1962.china-leadership-74` (Tian has Lin Ke hold back Chen Yun's report, citing 392): the reader of 392 decides whether they are one act.
  - `cal.1963.china-leadership-25` (the concubine play before the leaders; Mao walks out): 402-403 (cited by Dikötter, *The Cultural Revolution*, 40 n.39). Probably the same performance as `cal.1963.china-leadership-33` (*Li Huiniang* at Huairen Hall, citing 402-03).
  - `cal.1963-12-26.china-leadership-6` (Mao's seventieth birthday): 356 (cited by MacFarquhar, *Origins* III, 423 n.128b). The Check on the place draws on a picture in Li's book.
  - `cal.1964-12.china-leadership-3` (Deng suggests Mao need not attend the work conference): 416 (cited by MacFarquhar, *Origins* III, 419 n.105a).
  - `cal.1964-12-26.china-leadership-2` (Mao's seventy-first birthday banquet): Li's book with no page (cited by MacFarquhar, *Origins* III, 423 n.130a). The page is found from the note, then read.
- The reader's C31 list is empty because no page was read. There is no row to test against C9 or C10, and the audit enters nothing from it.
- Day's order (C14): the patch sets nothing on any day.

## Faults, by kind

- **C29 [f2ce], 1 (nine cites on eight entries, and one with no page):** the finding that every item for pp. 301-423 has been taken does not hold. The cites listed above still wait behind "To check:" (C24, C26). The reader looked only at the waiting lists in the book-check file, not at the audit notes or at the tree's cites of the book. Not an op: to settle them, someone has to read the pages, and an audit makes no first reading. Listed below for the next batch.
- **C24 [28c5], 1:** the reader rests the empty patch on C24 ("Under C24 I opened no page"). C24's stop is for a source whose first pages were read and show nothing within the span. The reader opened no page. The real ground is that the assignment named rows that do not exist (as the wait-a, wait-b and wait-d audits found). Not an op.
- **C2 [57fb], 1:** the report gives p. 332 (Jan. 1960) as the first in-span text, from reader 1's section and the part 1 audit ("pp. 300-331 tell of 1959"). The tree contradicts that for at least one page: MacFarquhar cites p. 319 for Li Jingquan's mess-hall letters of May 1961. Whether pp. 301-331 hold other acts dated within the span cannot be settled without reading them. Not an op.

Counts: ops checked 0; faults 3 (C29 1, C24 1, C2 1); ops corrected 0, struck 0, added 0; entries added from the reader's C31 list 0.

## Pages left unread, for the next batch

The copy: Drive `1VRSvBL2jKk5Ts5p5Rh9RUJ3-NDsiLuYM`. The PDF page is the printed page plus 36 up to the plates (about p. 368) and plus 52 after them. Check the page head before citing.

- English 319, 339, 356, 380, 392, 402-03 and 416: one reader reads each cite above and moves it out of "To check:" with its pinpoint, or gives the claim a Check (C24, C29). Before entering anything, the reader runs `./bib dupes` and settles the likely duplicate pairs named above (`combine` or `resolve --take keep`, by patch): -84 with `cal.1960.china-mao-10`, -66 with `cal.1961-08.china-leadership-15`, -25 with `cal.1963.china-leadership-33`, and -36 with `cal.1962.china-leadership-74`.
- The page for the Dec. 26, 1964 birthday banquet (`cal.1964-12-26.china-leadership-2`): found from MacFarquhar, *Origins* III, 423 n.130a, then read.
- English 301-331: reader 1 read them and its audit judged them all 1959. P. 319 is cited for May 1961, so the reader of 319 also checks the 1959 chapters for later-dated passages, with a search of the text layer for "1960" to "1976" and "later". The Chinese pages for this text, those before Chinese 320 (where readers 1c and 1e began), have never been read.

## For the merger

Nothing to merge: the patch has no ops.
