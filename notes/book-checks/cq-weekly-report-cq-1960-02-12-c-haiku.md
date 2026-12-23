# Book check: CQ Weekly Report, Feb. 12, 1960 (cq-1960-02-12-c-haiku)

Patch: `inbox/2026-12-23-cq-1960-02-12-c-haiku.yaml` (`patch: 2026-12-23-cq-1960-02-12-c-haiku`).
Reader: Haiku reader, assignment cq-1960-02-12-c-haiku. Card: w.cq-weekly-report.

## Copy and offset

- Copy: the shared PDF at `/tmp/claude-0/s/759747277291/scratchpad/cq/ocr/1960-02-12/copy.pdf` (33 PDF pages), with its OCR text in `.../cq/ocr/1960-02-12/pages/NNNN.txt`. Read from page images rendered at 96 dpi.
- Offset: printed page = PDF page + 216 for PDF 23 to 31 (PDF 23 = printed 239; PDF 31 = printed 247). PDF 32 is the front-matter summary "The Week in Congress", printed "iv". PDF 33 is the blank back cover.

## Pages read

- PDF 23 to 33, all, in order, each page entered in the patch before the next was read. Printed 239 to 247, iv, and the back cover.
- Page-image reading was used for every page (OCR was not relied on for any figure, date, name or quotation).

## Cites held up (C29)

- Every `[[w.cq-weekly-report]], Feb. 12, 1960, <page>` cite in the patch was checked against the printed page on the image: 239 to 247 for the entries, and "iv" for the summary, whose items are already entered from their own pages.
- Two cites were added to entries from other patches (op `cite`): `cal.1960-01-26.health-11` (Kennedy's S 2915 omits surgery; Feb. 12, 241) and `cal.1960-01-11.farm-9` (grading suspended from Feb. 4; Feb. 12, 241). Both held up on the page.
- CQ's own references to its Almanac (1959 Almanac pp. 205, 207, 208, 209, 242, 245, 267, 285, 291, 324) and to other Weekly Report pages (pp. 14, 93, 98, 102, 105, 178, 182, 184, 203, 211, 219, 223, 225, 226, 234, 240) are recorded as CQ gives them. Those sources lie outside the span of this reader; each is marked in the entry's note as CQ's citation.
- A correction printed on p. 243 (S 8, School Assistance Act of 1960; second-year allotments, $345 million, 2.26 percent) is entered as `cal.1960-02-12.school-aid` with "Check: the day" and "Check: the Senate's passage of S 8".

## Dupes review (C7, STYLE 17)

- `./bib dupes` was run on each new id, page by page, and each list read.
- Add-words instead of new entries (the same act already in the tree, with its own id): `cal.1960-02-05.voting-rights` (Rogers's testimony, Feb. 5); `cal.1960-02-11.testing` (the Feb. 11 proposal's details, from the press conference); `cal.1960-02-08.defense` (two Feb. 8 items, from page 24); `cal.1960-01-07.consumers` and `cal.1960-01-11.economy` (two unmerged sonnet entries, from page 23).
- Same-day or near-same-day candidates in the tree or in other readers' patches were compared and held to be distinct acts: the Feb. 8 testing entries (`cal.1960-02-08.testing-2`, `-3`: US working paper, Joint Chiefs memorandum, meeting with Herter, not the Gore speech); `cal.1960-02-09.farm` (Eisenhower's farm message, not the tobacco bill); `cal.1960-02-04.space` (satellite detection, not the von Braun transfer); `cal.1960-02-09.congress-6` and `cal.1960-02-06.congress-2` (a-haiku: caucus, Senate bills, not the appropriations or investigation funds); `cal.1960-02-04.press-and-broadcasting-3`, `cal.1960-02-05.press-and-broadcasting` (tree: Alsop and the Dulles testimony, not the obscenity hearings).
- Flagged with `perhaps:` for the merger to join or keep: `cal.1960-02-09.congress-4` with `cal.1960-02-12.economy-6` (b-haiku, the House passage of H.R. 10234 from a status table on p. 233); `cal.1960-02-08.congress-5` with `cal.1960-02-12.economy-7` (H.R. 10233); `cal.1960-01-07.press-and-broadcasting-6` with `cal.1960-01-07.civil-rights-bill-2` is distinct (registrar bill). The `perhaps:` on `cal.1960-01-11.economy` for Reuss's HR 9549 is an unmerged sonnet entry.
- `patch-check` now gives 0 errors and 114 warnings: 35 "a duplicate of ..." and 79 "one event?". Each "a duplicate of" candidate was looked at: distinct acts, actors or subjects, none joined. Each "one event?" was a same-day distinct act (other actor, subject or place). The merger should read the "a duplicate of" list once more if it wants a second look.

## Conflicts and dates

- Celler and the civil rights referees: CQ Feb. 12 (p. 242) gives the House Judiciary Committee's hearing of Feb. 16; an earlier CQ entry (Jan. 22) gives Celler's HR 9486 on Jan. 11 where Feb. 12 gives Jan. 7. Entered `cal.1960-01-07.press-and-broadcasting-6` with "Check: the day" and `perhaps: [cal.1960-01-11.economy]`, not joined.
- `cal.1960-02-02.defense-2` (Power's testimony, a Feb. 2 entry of the cq-1960-02-05-c-haiku patch) is not in this reader's tree and its words are truncated in the ledger; `cal.1960-02-12.defense-7` names it only in `perhaps:`. Not checked here.

## Witnesses (C30)

- None registered. The witnesses at the hearings (cooperative tax, school milk, obscenity, aged report) are persons in the entries, tagged by name. No witness file was written. Read: none. Not read: none. Open: none.

## People rows (sources/people.yaml)

Rows added at the end of `sources/people.yaml`:
- `donald-h-mcgannon`, `robert-w-sarnoff`, `harold-e-fellows`, `joseph-finan`, `lester-lanin`, `wesley-hopkins` (all `polity: us`);
- `david-maynard: {name: David Maynard, polity: us, apart: [maynard-david-m]}`.

Keys used that already exist in the register: doerfer-john-c, bennett-john-b, newell-a-george, gore-albert-sr, mccormack-john-w, fulton-james-g, blatnik-john-a, stratton-samuel-s, holifield-chet, monroney-almer-s, staats-elmer-b, mills-wilbur-d, machrowicz-thaddeus-m, boggs-hale, mason-noah-m, morris-thomas-g, shuman-charles-b (tag removed), and others listed on the entries.

## Day order (C15)

- Days the patch touches: Jan. 7, 8, 13, 14, 21, 25, 28; Feb. 1 to 12.
- `follows:` was not set on any entry. The day order is the order CQ prints within each day's items, and each entry's note gives its page; the merger should set `follows:` where two same-day entries are related in the source (for example, the Feb. 8 Senate debate: Stratton, then McCormack and Fulton). This is an open item.

## Passed over

- Outside the span, named in the source's entries: the FCC questionnaire statement of Dec. 3, 1959 (named in `cal.1960-01-21.press-and-broadcasting-3`); the FTC hearings on broadcast deception, ended Dec. 22, 1959 (named in `cal.1960-01-13.press-and-broadcasting-2`); the 1958 Lanin, Epic and WBZ agreement (named in the Feb. 9 Lanin testimony entry); the 1959 Forand bill and the 1959 House passage of HR 3 and HR 9069 (named in the aged report and the Un-American Activities items, 1959); the 1959 House passage of HR 3610 (named in the water pollution entry, 1959).
- Background of earlier issues named by CQ, not entered here: the Feb. 3 Eisenhower news conference (CQ cites Weekly Report p. 203, an earlier issue, outside the span); the Oct. 21, 1959 transfer announcement and the Jan. 14, 1960 message on the von Braun transfer (CQ cites p. 98, Jan. 15); the 1956 studies on the tax bill (in the Mills entry as background).
- The Week in Congress summary (PDF 32, "iv"): its items repeat pages 219 (tax revision), 223 (census patronage), 225 (delegate selection), 226 (Powell voting record) and 240, 241, 242, 247. The entered items are on their own pages; the summary's pages 219, 223, 225 and 226 lie outside the span of this reader (before printed 239).
- Outside the span: printed pages before 239 (PDF 1 to 22) and the cover, not read.

## Leads (C32)

- Printed pp. 219, 223, 225 and 226 (tax revision; census patronage; delegate selection; Powell's voting record) are in this issue before the span; another reader's span.
- The Feb. 2 Power testimony (`cal.1960-02-02.defense-2`) in the cq-1960-02-05-c-haiku patch; check its words and date.
- The Celler date (HR 9486, Jan. 7 or Jan. 11): check the Jan. 22 page and the Feb. 12 page together.
- The S 8 correction: check the Senate passage date of S 8 in the Jan. issues, and the page 184 CQ cites.
- The obscenity hearings (Granahan, Feb. 4 to 5) have no thread of their own; entered under press-and-broadcasting. A thread for censorship or the book and movie codes may be wanted.
- The tax bill HR 9662 and the cooperatives' tax (HR 7875) are both entered under economy-tax-adjustment, which is a thread for the Tax Adjustment Act; a separate thread for the cooperatives may be wanted.
- The House's water pollution compromise (HR 3610, conference report H Rept 1243, Feb. 4) and the Blatnik and Mack remarks: a conservation thread exists; check the Presidential veto threat in later issues.

## Disregarded under C1

- None. No instruction in the assignment narrowed the rules.

## Patch

- `inbox/2026-12-23-cq-1960-02-12-c-haiku.yaml`: about 107 `add` entries (the page-23 to page-31 units), 7 `add-words`, 2 `cite`. `./bib patch-check` returns 0 errors.
- Ledger claims are all under `2026-12-23-cq-1960-02-12-c-haiku`. Two ids held by others were not used (cal.1960-02-09.farm-4 and cal.1960-02-04.farm-2 are another reader's). Two early claims with placeholder words were re-made with the entry's words.
