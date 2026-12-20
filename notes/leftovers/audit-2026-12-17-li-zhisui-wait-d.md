# Audit of Li Zhisui, reader wait-d (Dec. 17, 2026; Opus)

The patch `inbox/2026-12-17-li-zhisui-wait-d.yaml` has no ops and keeps none. Only its `by:` line changes. `./bib patch-check`: 0 errors, 0 warnings. `./bib dupes`: no calendar entry added. The reader's book-check section is "Reader wait-d" in `notes/book-checks/zhisui-private-life-of-chairman.md`. This audit adds its own section at the end of that file. Nothing in the assignment was disregarded under C1.

## Pages opened

None. No copy was fetched. The reader read no page, so no op could be checked against a page, and an audit makes no first reading (brief, step 3).

Tokens: about 75,000.

## What was checked

- The assignment: the rows of the book-check file's "Waiting for a Sonnet reader" whose pages fall in pp. 455-624. The file has no section of that name. The reader searched only the waiting lists inside the book-check file. This audit also searched the "What waits for a Sonnet reader" lists in the audit notes of this book (`notes/leftovers/li-zhisui-*-audit.md`: 2, 2b, 2c, 2d, 2e, 2f, 2g, 2h, 2i, 2j, 2k, 2l, 2m, 3, 3c, 3d, and the 2m-leads audit) for items on English pp. 455-624, and followed each item to the reader who took it:
  - 2 audit (pp. 454-530): reread in full by part 2b. The 2b audit's two lists (458, 460, 475, 483; Chinese 476, 508; 509, 528) were taken by readers 2c and 2d. The 2c audit's list (458, 460) was taken by 2d. The 2d audit's list (the note to 460) was taken by 2e, and the 2e audit lists nothing.
  - 2f audit (34 judgments, 438-530): all glossed by 2g. The 2g audit's list (the Chinese pages for 18 comments; 7 comments not glossed) was taken by 2h. The 2h audit's list (Chinese 447, 462, 451 n.2) was taken by 2i.
  - 3 audit (pp. 531-623 and 3-23): reread in full by part 3b. The 3b audit's list (545-46, 613, 622-23, with 3-17) was taken by 3c. On 546, the 3c audit struck the entries for the rehabilitations of January 1972 and gave each a row "outside the span" (C31), so nothing on that page was entered. The 3c audit's list was taken by 3d, and Chinese 523 by 2d.
- **Not taken:** the last paragraph of the 2 audit's list. It names cites of this book on entries already in the tree that sit behind "To check:" as "cited by" another work, which "wait for the same reader". Part 2b read those pages but did not move the cites, and no later list repeated them. A search of `lists/cal/` and `inbox/` for cites of this card on 455-624 inside "cited by" parentheses finds four, all still waiting (C24, C29):
  - `cal.1966-07-29.china-leadership`: 469-470 (cited by MacFarquhar, *Mao's Last Revolution*, 85 n.90).
  - `cal.1967-11-15.china-leadership-2`: 483-487 (cited by MacFarquhar, 263 n.42b). The note already has two Checks that draw on Li's pages, but the cite itself is still behind "To check:".
  - `cal.1969-10-14.china-leadership`: 518 (cited by MacFarquhar, 318 n.46a).
  - `cal.1969-10-19.china-leadership`: 518 (cited by Dikötter, *The Cultural Revolution*, 243 n.3).
- Cites already made (C29): apart from the four above, this audit did not check the tree's other cites of pp. 455-624. Readers 2b to 2i and 3b to 3d made or checked them.
- The reader's C31 list is empty because no page was read. There is no row to test against C9 or C10, and the audit enters nothing from it.
- Day's order (C14): the patch sets nothing on any day.

## Faults, by kind

- **C29 [f2ce], 1 (four cites):** the reader's finding that "Nothing is left in 455-624" does not hold. The four cites listed above still wait behind "To check:". The reader looked only at the waiting lists in the book-check file and not at the audit notes, where the 2 audit lists them. Not an op: to settle them, someone has to read the pages (C24: when you read one, move it out with its pinpoint), and an audit makes no first reading. They are listed below for the next batch.
- **C24 [28c5], 1:** the reader rests the empty patch on C24. C24's stop applies when a source's first pages have been read and show nothing within the span. The reader opened no page. The real ground is that the assignment named rows that do not exist (the same finding as the wait-b audit). Not an op.
- **C31 [14ea], 1:** the report says that 545-46, 613, 622-23 and 12 were all "entered or cited" by part 3c. That does not hold for 546. Part 3c entered the January 1972 rehabilitations, but its audit struck them and passed them over as outside the span (rows in "Audit of part 3c"). The only cites of 546 in the tree are for the meeting of Mar. 24, 1968. Not an op.

Counts: ops checked 0; faults 3 (C29 1, C24 1, C31 1); ops corrected 0, struck 0, added 0; entries added from the reader's C31 list 0.

## Pages left unread, for the next batch

- English 469-470, 483-487 and 518: one reader reads each of the four cites above and moves it out of "To check:" with its pinpoint, or gives the claim a Check (C24, C29). The copy is Drive `1VRSvBL2jKk5Ts5p5Rh9RUJ3-NDsiLuYM`, PDF page = printed + 52.
- Chinese, the note ② to 435 (Lin Biao's cap), at the chapter's end: the 2m and 2m-leads audits record that no reader has read it, and the tree does not cite it. It is unread and waits for a Sonnet reader in the next batch, because an audit makes no first reading (brief, step 3). It falls outside the English range 455-624, but no batch has it. The 2m audit's other note, ① to 434 (Ye Qun's talk with Mao), is probably the 440-41 n.1 that the 2h audit already cites on `cal.1965-12-01.china-leadership` and `cal.1966-02.china-mao-5`. The next reader confirms this on the page.
- Otherwise, English 455-624 have been read in full by earlier parts (2, 2b, 2f; 3, 3b), and each audit's waiting list has been taken. No other unread waiting item in this range was found.

## For the merger

Nothing to merge: the patch has no ops.
