# The thirteenth reading session: where it stands

The Sino-Soviet split, batch A2 of the Drive reading plan. The works and their order: `notes/reading-orders-2026-12-30.md`, "The thirteenth session". Branch `claude/readings-13-from-2026-12-30`.

- **Dec. 30, 2026, afternoon:** set up. No reader started, nothing read. The Drive answers here, and the copies of works 1 to 3 are fetched. The first reader starts after 5 p.m. Pacific.
- **HOLD, Dec. 30, 4:22 p.m. Pacific:** merge no branch into this one, `main` and the queue branch included, until the queue session writes again (about an hour). Git's line merges of `sources/witnesses/*.yaml` slid fields between rows; a row-by-row driver is coming. This goes before the merge step in the 5:12 p.m. resume; the readers start on time from the tree as it is. On the word: merge `origin/main` (Lüthi and the patch check will be in it), run `./bib setup` once, then merge new reading.
- **Rules:** `origin/main` at d53a9350f merged on Dec. 30 (C25 and the briefs on naming the part each older source supports; L2 on citing *Cankao xiaoxi* and FBIS; Zubok; the new C10, C16, C27, C31, the reader's brief, S14 and S17). In `tools/readrun/assign.py` leave `hist` off: its line on glosses is older than C16 [89cb], and an assignment has only the brief's fields (S12).
- **Running (Dec. 30, 5:20 p.m. Pacific):** three Sonnet readers on Li and Xia in one tree, made from `origin/main` at e8e36b1c: lixiaa (ix-xiv, 1-44), lixiab (45-92), lixiac (93-130). Then lixiad (131-190) from about 5:45 p.m.; to follow, lixiae (191-232) and lixiaf (233-288).
- **Read, waiting to be merged** (safe copies in `notes/readings-13-waiting/`, deleted when merged): lixiab, 74 new entries, 136 cites, 28 add-words; it goes in after lixiaa, whose entry `cal.1961-01-05.china-moscow-1960` it adds to. lixiaa: 46 new entries, 53 cites, 39 add-words. lixiac: 76 new entries, 50 cites, 23 add-words. Still reading: lixiad, lixiae (from 5:57 p.m.), lixiaf (from 5:58 p.m.).
- **To resume:** nothing.
- **Next:** work 1, Li and Xia. Its merge waits for two things, each of which the queue session will report: Lüthi in the queue branch, and the new patch check on `main` (it refuses a source tied to no sentence, `?` in the claim map). Meanwhile prepare work 2.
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
