# The thirteenth reading session: where it stands

The Sino-Soviet split, batch A2 of the Drive reading plan. The works and their order: `notes/reading-orders-2026-12-30.md`, "The thirteenth session". Branch `claude/readings-13-from-2026-12-30`.

- **Dec. 30, 2026, afternoon:** set up. No reader started, nothing read. The Drive answers here, and the copies of works 1 to 3 are fetched. The first reader starts after 5 p.m. Pacific.
- **Merging is open** (the queue session's word, Dec. 30, evening; `main` at 254994baa, with Lüthi, is in this branch). One merger at a time.
- **Rules:** `origin/main` at d53a9350f merged on Dec. 30 (C25 and the briefs on naming the part each older source supports; L2 on citing *Cankao xiaoxi* and FBIS; Zubok; the new C10, C16, C27, C31, the reader's brief, S14 and S17). In `tools/readrun/assign.py` leave `hist` off: its line on glosses is older than C16 [89cb], and an assignment has only the brief's fields (S12).
- **Work 1, Li and Xia: done.** All six chapters and the epilogue read and merged; the sources its notes name are in the registry. The ties of note to sentence that `join_notes.py` chose (1,139 rows on 721 entries) were not compared with the book's notes and were taken out again on Dec. 30: each entry's ties wait for a reader. Two pairs left standing: `cal.1964-02.china-foreign` beside `cal.1964-02.china-leadership-3` (1 or 2 billion yuan), `cal.1964-09.china-foreign` beside `cal.1964-09-11.china-leadership-3` (perhaps one meeting).
- **STOP until the queue session writes, about Jan. 5, 2027, 4 p.m. Pacific** (its message of Dec. 31; the owner has given the week's budget to four other readings): start no reader, chapter or book. This goes before the 5:12 p.m. resume. Li and Xia is on `main`. On the word: merge `origin/main` first, and read the rules and guides that changed (`notes/guide/a-run.md`; `./bib assign` now writes the assignments, S12), then Yang.
- **Paused before it began, Jan. 1, 2027 (the queue session, on the owner's word): the note ties of Li and Xia.** Placing, dating and `follows:` come first. No agent was started and nothing is tied. The plan for when it is wanted: 721 entries (1,139 notes the script had chosen; they are in the tree at c8ec7dfd1, the rows `via w.danhui-1959-1973`), laid out on sheets by page of the book: the page's text with its note marks, the notes' words, then the page's entries by lettered sentence; a Sonnet agent says which sentence each note bears, or none, or not settled. `tools/claims/tie_book.py` lays out only sources tied to nothing, so this needs a layout of its own. The two pairs named above are still unsettled too.
- **The `follows:` pass, June to August 1960** (the queue session, on the owner's word, Jan. 1, 2027): June and July are merged (`notes/sequence/2027/1960-06.md`, `1960-07.md`). August is not begun: no sheet of it is read or applied. Begin it on the week's new budget; the steps are in `notes/sequence/2027/README.md`.
- **Next, on the word:** work 2, Yang, in three spans: 400-434, 435-458 with the foreword, 459-511.
- **Yang's cites:** the 38 second-hand cites stay on the 1999 card until the reader has found the passage in the 2008 text. 

## The first three works

None of the three has a book-check file or a by-work edge file yet.

**1. Li and Xia, *Mao and the Sino-Soviet Split*.** A digital text, 343 pages. PDF page = printed + 17. The span begins in chapter 1, with 1959 and 1960 mixed on its first pages. Chapters: 1, 1-44; 2, 45-92; 3, 93-130; 4, 131-190; 5, 191-232; 6, 233-272 (to 1973; the span ends Jan. 19, 1970, with November 1970); the epilogue, 273-288. Notes stand at each chapter's end. No calendar entry cites it. Its card is in fields now. Planned spans, by chapter: 1-44, 45-92, 93-130, 131-190, 191-232, 233-288.

**2. Yang Kuisong, *Mao Zedong yu Mosike de enen yuanyuan*.** A scan of 542 pages; the OCR text beside it on the Drive is 1IC8Q8yyfhi9Ps-t4CL6bc6BQpqSALUBt, a page under each "PDF p. N" line. PDF page = printed + 22, checked on 16 pages from printed 2 to 508.
- *The edition.* The Drive copy is the fourth edition (October 2008, its second printing; first edition May 1999), revised, with fuller notes. The card is the 1999 edition. A revised edition takes a card of its own (`notes/guide/works.md`), joined by `edition_of:`; made: `w.kuisong-mao-zedong-yu-mosikede-2008`.
- *The cites waiting.* 38 entries of 1968 and 1969 name the book, at pages 491-504 of the 1999 edition, all taken from MacFarquhar and Schoenhals's notes. Those page numbers do not fit this copy: the border war of 1969 is at printed 435-458 here. The reader finds each passage by its words. 1999 is also the year in many of those entries' "Made public:"; the 2008 copy does not prove what the 1999 edition printed.
- *Pages for the span.* Chapter 17 from printed 400 (the chapter opens at 399), chapters 18 and 19 to 458, chapter 20 (459-482, few dates), and the appendix on Indochina, 483-511 (1960 from about 494). The foreword to the revised edition (1-5 of its own numbering) names 1962.

**3. Zagoria, *The Sino-Soviet Conflict*.** A scan of 496 pages with an OCR text. PDF page = printed + 12. The span is mainly chapters 8 to 17 (225-402), the notes to them (403-454) and the two appendices (455-462); earlier pages that name 1960 or later: 3, 7, 10, 13, 17, 22, 25, 31, 33, 35, 39, 40, 42, 49, 75, 77, 78, 82, 86, 103, 109, 139, 140, 149, 158, 159, 163, 186, 212, 217, 221, 223. Six entries of 1961 hold it behind "To check", all from MacFarquhar: `cal.1961-01-14.china-leadership` (367-69), `cal.1961-08-10.china-leadership` and `cal.1961-09-01.china-leadership-2` (372, 449 n.13), `cal.1961-08.china-leadership-2` and `cal.1961-09.china-leadership` (372-73), `cal.1961-10-15.china-leadership` (371).

## What already stands

Friedman (about 1,180 cites) and Wu Lengxi's *Shinian lunzhan* (about 690) are in closely. Lüthi is only cited in passing on this branch until the third session's merge reaches the queue branch.
