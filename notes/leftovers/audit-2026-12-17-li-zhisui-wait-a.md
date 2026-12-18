# Audit of Li Zhisui, reader wait-a (Dec. 17, 2026; Opus)

The patch `inbox/2026-12-17-li-zhisui-wait-a.yaml` has no ops and keeps none: only its `by:` line changes. `./bib patch-check`: 0 errors, 0 warnings. `./bib dupes`: no calendar entry added. The reader's book-check section is "Reader wait-a" in `notes/book-checks/zhisui-private-life-of-chairman.md`; this audit adds its own section at the end of that file. Nothing in the assignment was disregarded under C1.

## Pages opened

None. No copy was fetched. The reader read no page, so no op could be checked against a page, and an audit makes no first reading (brief, step 3).

Tokens: about 70,000.

## What was checked

- The assignment: the rows of the book-check file's "Waiting for a Sonnet reader" whose English pages fall in 3-150. The file has no section of that name. Besides the lists inside the book-check file, this audit searched the waiting lists of the audit notes for Part I of the book (`notes/leftovers/li-zhisui-3-audit.md`, `li-zhisui-3c-audit.md`, `li-zhisui-3d-audit.md`) and followed each item on pp. 3-150 to the run that took it:
  - 3 audit: p. 4 (1961, Hua Guofeng's remark) is `cal.1961.china-famine` and `-2`; p. 5 (Apr. 1976) is in the 1976-04 list; p. 10 (1976) in the 1976-06 list; p. 12 (1966, Mao Yuanxin's letter) is cited on `cal.1966.china-mao`; p. 15 (1963, the cousin) is `cal.1963.china-mao`; p. 23 (1969) is in the 1969-03 list; pp. 15-17 (Tan Furen, Zhang Bingchang, Li Zhen) were entered by part 3c.
  - 3b audit (book-check file, line 178): pp. 3, 7, 12, 15-17, taken by parts 3c and 3d as the reader says. The p. 12 item on Mao Yuanxin at Shenyang was the part 3c reader's row "outside the span" (1974, by the sketch at 659), held by the 3c audit; not a row of part 3d.
  - 3c audit: English 12 (Wang Dongxing's post) and English 7 (the study by the pool) were taken by reader 3d. **Not taken:** the item the 3c audit put under its leads, "English 15: Li's family moves out of Zhongnanhai; the page gives it no year. It waits for a Sonnet reader". Reader 3d's section does not name it. The tree has the move as `cal.1964.china-mao-2` (1964, from 415-16 and Chinese 401-02); it does not cite p. 15.
  - 3d audit: its one item is Chinese 523, outside this range.
- Cites already made (C29): the tree and the inbox cite this card at English pp. 3-17, 23-24 and 92 within 3-150. **Not taken:** `cal.1966-09-13.china-leadership` has "To check: [[w.zhisui-private-life-of-chairman]], 92 (cited by [[w.macfarquhar-maos-last-revolution]], 108 n.29b)", for Mao's letter of Sept. 13, 1966. Nobody has read p. 92.
- The reader's C31 list is empty, since no page was read; there is no row to test against C9 or C10, and the audit enters nothing from it.
- Day's order (C14): the patch sets nothing on any day.

## Faults, by kind

- **C29 [f2ce], 1:** the report says the range "holds no unentered item". The cite of p. 92 on `cal.1966-09-13.china-leadership` still waits behind "To check:" (C24, C26). The reader looked at the waiting lists in the book-check file and not at the tree's cites of the book. Not an op: settling it needs the page read, and an audit makes no first reading. Listed below.
- **C31 [14ea], 2:** (a) "Pp. 3 and 7-17 were already entered by parts 3c and 3d" does not hold for the 3c audit's p. 15 item (Li's family leaves Zhongnanhai), which neither 3d nor any later run took. (b) The Mao Yuanxin row (p. 12, 1974, outside the span) is given to part 3d ("passed over there"); it is the part 3c reader's row, held by the 3c audit. Not ops.
- **C24 [28c5], 1:** the reader rests the empty patch on C24. C24's stop is for a source whose first pages were read and show nothing within the span; the reader opened no page. The ground is that the assignment named rows that do not exist (as the wait-b and wait-d audits found). Not an op.
- **C2 [57fb], 1:** the section and the report state that pp. 31-150 are 1949-57, "before the calendar's span", and that reading them would need the span to cover 1949-57. That rests on the part's title, not on a page read, and the tree contradicts it: p. 92, in Part II, is cited (by MacFarquhar) for Mao's letter of Sept. 13, 1966. Whether pp. 31-150 hold acts dated within the span is unknown until they are read (C1, C5); acts of 1949-59 found there are rows "outside the span" (C31). Not an op.

Counts: ops checked 0; faults 5 (C29 1, C31 2, C24 1, C2 1); ops corrected 0, struck 0, added 0; entries added from the reader's C31 list 0.

## Pages left unread, for the next batch

The copy: Drive `1VRSvBL2jKk5Ts5p5Rh9RUJ3-NDsiLuYM`, PDF page = printed page + 36 in this range (check each page head).

- English 92: read the page and its words on Mao's letter of Sept. 13, 1966, and move the cite on `cal.1966-09-13.china-leadership` out of "To check:" with its pinpoint, or give the claim a Check (C24, C29). Any other act the page dates goes in as well.
- English 15: the 3c audit's item, Li's family leaves Zhongnanhai. Read the page; where it tells the move of `cal.1964.china-mao-2`, cite it there (with a Check where the page dates it otherwise); where it is another act, enter it.
- English 31-150 (Part II), never read by any reader of this book: first a search of the text layer for the span's years and later-dated words ("1960" to "1976", "Cultural Revolution", "later", "years later") (C24's mechanical survey), then the pages it finds read by eye; acts of 1949-59 passed over get rows "outside the span" (C31). The Chinese edition's pages for the same text were not consulted either.

## For the merger

Nothing to merge: the patch has no ops.
