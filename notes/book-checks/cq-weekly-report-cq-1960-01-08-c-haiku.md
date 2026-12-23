# Book check: *Congressional Quarterly Weekly Report*, Jan. 8, 1960 (vol. 18, no. 2), PDF pp. 23-33, Haiku reader (c)

Card: `w.cq-weekly-report`. Patch: `inbox/2026-12-23-cq-1960-01-08-c-haiku.yaml` (`by:` cq-1960-01-08-c). Reader: Haiku, Dec. 23, 2026. The other runs on this issue in this tree are `cq-1960-01-08-a-haiku` (its own patch, not edited) and `cq-1960-01-08-b-haiku` (whose entry `cal.1960-01-04.elections-1960-iowa-martin` this patch adds a cite to, as a deferred op). The second reader's tree is `/tmp/claude-0/s/759747277291/scratchpad/readers/cq-1960-01-08-sonnet` and is not touched.

## The copy and its offset

- The owner's scan, Drive id `1YfWwA-_32On0VeeSsO2kVhvMHnqNfxwQ`, 33 PDF pages, no text layer. The OCR (tesseract, uncorrected) is shared at `/tmp/claude-0/s/759747277291/scratchpad/cq/ocr/1960-01-08/`; the copy and the text were not changed. Page images rendered at 96 dpi into `/tmp/claude-0/s/759747277291/scratchpad/img/cq-1960-01-08-c-haiku/`.
- Offset: printed page = PDF page plus 36 (PDF 23 is printed 59; PDF 24, 25, 26, 27, 28, 29, 30, 31 are printed 60 to 67, each checked on its page image, and the printed folio on the image agrees). PDF 32 is the issue's digest page, "The Week in Congress", with no printed folio on the page. PDF 33 is a black scan page with no text.

## Pages read

- PDF 23-33, all. Read on the image: PDF 23 (Political Notes, p. 2), 24 (the ADA program and the Pressure Points), 25 (the Senate table), 28 (the State of the Union, opening and the Soviet and underdeveloped-nations passages), 30 (steel, farm, inflation, budget, debt, civil rights opening), 33 (blank, black scan). The quotations of the entries from PDF 29 and 31 are checked in the OCR text, which agrees with the image where it was read; PDF 26 and 27 are the House part of the affiliation table, read in the OCR text and not quoted.
- CQ's own note at the head of the message (PDF 28, printed 64): the text is "the complete, official version" of the message sent to Congress Jan. 7; "In reading the message, the President excised several sections and interpolated several remarks. (See p. 41)". The entries give the text as printed, and the delivered remarks are the sitting's entry's (`cal.1960-01-07.program`).
- Pages left: none.

## Cites held up (C29)

- `cal.1960-04-26.specials` (Pennsylvania 17th special, April 26): the note's Check on the April 4 date, from CQ Jan. 1, 1960, p. 1, is settled by this issue's p. 59 (the paper's own correction: "incorrectly reported to be April 4 in the Jan. 1 Weekly Report p. 1"). The edit is kind `correct`, listed in `settles:`. The April 26 date itself is supported.
- `cal.1960-04-19.governors-la` (Louisiana, April 19): CQ p. 59 corrects the year its chart gave for the selection of the successor to Gov. Earl K. Long ("April 19, 1960, not in 1959 as stated"); cited on the date.
- `cal.1960-01-07.program` (the State of the Union, Jan. 7): the message in full, CQ pp. 64-67, cited on the line's first words; the parts below carry the message's words.
- `cal.1960-01-04.elections-1960-iowa-martin` (another reader's entry, Martin's retirement, Jan. 4): the cite is a deferred op, on "Martin reported not to seek reelection".
- No other cite to this issue was in the tree before this run.

## Entries added

Page 59 (PDF 23), Powell, the Harlem numbers and the Kansas election:

- `cal.1960-01-03.congress-powell-2` (Jan. 3): Powell's plan to put the numbers operators' names in the Record from Jan. 18.
- `cal.1960-01-05.congress-powell-2` (Jan. 5): the New York police's account of Powell's refusal to give the names. No `follows:` link: the page does not say the refusal answers the Jan. 3 statement.
- `cal.1960-03-07.congress-powell-2` (Mar. 7, a planned trial): his federal tax-evasion trial, postponed from Dec. 31. Check: that the trial opened as announced.
- `cal.1960-01-08.states-and-cities` (By Jan. 8): Mayor Wagner and Governor Rockefeller call for a full report on Jack's redecorating, paid for by Ungar. Check: the day.
- `cal.1960.congress-kansas-contest` (1960, early; `at: before 1960-01`): the House Administration elections subcommittee's hearings in the Kansas 6th contest (Smith, Mahoney). Check: that they were held.
- `cal.1960-01-08.governors-41` (By Jan. 8): CQ's correction of its governors' chart, eight more governors barred from succeeding themselves by state law. Check: the day.
- `cal.1960-01-08.congress-mcculloch` (By Jan. 8): McCulloch as NRCC vice chairman and legal adviser, and the senior Republican on Judiciary and Select Small Business. Check: the day.
- Added by `add-words`, `names` and `tag` to `cal.1960-04-26.specials`: Democrats nominated Dean R. Fisher, a Williamsport attorney (joined, C18: the nomination has no day of its own in the source, so it is joined to the election it names, with "By Jan. 8" as its day in the note). Its note is rewritten by `edit` (see above).

Page 60 (PDF 24), the ADA's program and a Machinist item:

- `cal.1960-01-04.democratic-party-7` (Jan. 4): the ADA's five-point program for the 1960 session; Beer's words; the five points are its parts (C8, the line runs past 100 words):
  - `cal.1960-01-04.democratic-party-2` (budget and inflation);
  - `cal.1960-01-04.democratic-party-3` (education: Murray-Metcalf, S 8, scholarships, the NDEA oath);
  - `cal.1960-01-04.democratic-party-4` (civil rights);
  - `cal.1960-01-04.democratic-party-5` (poverty: minimum wage, FLSA coverage, S 722, aged care, unemployment benefits);
  - `cal.1960-01-04.democratic-party-6` (international affairs: IDA, Development Loan Fund, food surpluses, buy-American).
- `cal.1960-01-07.labor-4` (Jan. 7): *The Machinist*, Jan. 7 issue, urges members to write Congress for four bills. Check: the Jan. 7 issue (not at hand; known here through CQ's p. 60).

Page 61-62 (PDF 25-26), the religious affiliations of the 86th Congress:

- `cal.1960-01-08.congress-religion` (By Jan. 8): the Library of Congress count, as CQ prints it: Protestants 413, Roman Catholics 102, Jewish 12, Sikh 1, not given 4, vacancies 5 (the totals of the Senate and House columns each checked to 100 and 437). Check: the day. See below on the member-by-member list.

Page 63-64 (PDF 27-28): PDF 27 is the House part of the same table (printed 63), no matter beyond it. PDF 28 is the opening of the State of the Union message, Jan. 7 (printed 64); the message's words are told in six parts of the calendar's `cal.1960-01-07.program` (its existing entry, the Jan. 7 "program"):

- `cal.1960-01-07.program-3` (Soviet thaw; the test-ban talks from Jan. 12; disarmament inspection; the Antarctic treaty to the Senate; the mutual-annihilation opening) - thread `testing`.
- `cal.1960-01-07.program-4` (underdeveloped nations; the 1959 payments deficit near $4 billion; South Asia; OEEC; the "vestibule" passage) - thread `foreign-aid`.
- `cal.1960-01-07.program-5` (defense: Atlas, Polaris, military assistance programmed longer range; space) - thread `defense`, also `space`. Printed pp. 65-66.
- `cal.1960-01-07.program-6` (labor and steel, farm, budget and debt) - thread `economy`, also `labor`, `farm`. Printed p. 66.
- `cal.1960-01-07.program-7` (civil rights, education, metropolitan areas, Alaska and Hawaii) - thread `civil-rights-bill`, also `school-aid`, `cities-and-housing`. Printed pp. 66-67.
- `cal.1960-01-07.program-8` (the International Court reservation; the Communists' semantics; the statesmen's remark; relations with Congress) - thread `united-nations`, also `congress`. Printed p. 67.

PDF 29-31 (printed 65-67) are the message's remaining sections, all covered by those six parts; PDF 32 and 33: see below.

## Passed over (C31)

How the list was made: every dated item on pp. 59-67 and on the digest page was read against C10 and the tree (`./bib dupes` and the ledger by day and thread). The grounds given are C10's only.

Outside the span (C10, "Outside the brief"; dated before Jan. 1, 1960):

- p. 59, McCulloch's appointment as acting chairman of the NRCC, Dec. 31, 1959 (Rep. Richard M. Simpson, chairman).
- p. 59, Simpson's brain surgery, Dec. 14, 1959, Bethesda Naval Hospital.
- p. 59, McCulloch's biography: born Nov. 24, 1901, Ohio House 1933-45, minority leader 1936-39, speaker 1939-44, veteran of World War II, first elected to the House in 1947.
- p. 59, the table of Eisenhower Support and Party Unity scores for the 84th and 85th Congresses and 1959, and McCulloch's key votes of 1958-59 (against the Mutual Security Acts, for HR 3, the Landrum-Griffin version, recommittal of the 1958 reciprocal trade bill and the NDEA), and his sponsorship in 1959 of HR 4457 (the civil rights bill).
- p. 59, the 1956 Pennsylvania 17th results (Bush 74,748, Fisher 52,900) and Bush's death, Nov. 5, 1959.
- p. 59, Rep. Edna Simpson's announcement (Dec. 22, 1959) and Rep. William E. Hess's (Dec. 28, 1959) that they would not run again.
- p. 59, Hulan Jack's testimony before the grand jury, Dec. 21-23, 1959, and the support of Powell and others, Dec. 19, 1959.
- p. 59, the Dec. 30, 1959 statement of the House Administration elections subcommittee giving the plan (the hearings themselves are told).
- p. 59, the 1959 Weekly Report cross-references (pp. 1350, 1510, 1511, 1564), and the Weekly Report's Jan. 1 p. 1 (its date error is told as settled, above). Not units: cross-references.
- p. 59, the Powell trial's postponement, Dec. 31, 1959 (the trial of March 7 is told).
- p. 60, Horace B. McCoy's resignation from Commerce, Dec. 31, 1959, and the renaming of the American Tariff League (July 1959).
- p. 60, the American Automobile Association's opposition to a gas-tax rise (Dec. 28, 1959), and Chairman Mills's Dec. 30, 1959 remark on it.
- p. 60, the open letter of 19 national organizations on school aid (Dec. 29, 1959).
- p. 64, the Antarctic treaty's signing "last month" (Dec. 1959) and the Geneva meeting of scientists (Dec. 1959); their words are told in part `program-3`.
- p. 65, the trip "some of which I visited last month" (Dec. 1959) and the 1959 Atlas launches: the President's words of them are told in `program-4` and `program-5`; the events themselves are before the span.

Covering papers (C10, "Covering papers"): the digest page (PDF 32, "The Week in Congress"), each item told at its own page, which another reader in this tree or the other runs of this issue has or will have: the election outlook (p. 45, the Senate 65-35, CQ's study of 34 Senate and 28 gubernatorial races); the Democratic Study Group (p. 39); welfare proposals (p. 43); the second session's convening, Jan. 6, with Brunsdale and Kyl sworn in (p. 41); the death of Simpson, Jan. 7, and the Ways and Means ranking posts going to Mason and Byrnes (pp. 54, 59); the State of the Union (pp. 41, 64: told here); broadcasting (Rogers's report, p. 56). The religious affiliations item (pp. 61-62) is told in `cal.1960-01-08.congress-religion`.

Open, and not passed over on a ground of C10 (see Leads, and the report): the member-by-member list of the 86th Congress's religious affiliations, printed on pp. 61-63 (Senate, then House by State). The table's counts are told; the names and their affiliations are not, pending the owner's ruling on the form.

Items cut short (C11): none on this issue.

## Leads (C32)

- `elections/term-limits.yaml` (the owner's hand-kept file; not edited here): the eight governors that CQ's correction of Jan. 8, 1960, p. 59 says may not succeed themselves by state law (Patterson, Ala.; Vandiver, Ga.; Long, La.; Edmondson, Okla.; Lawrence, Pa.; Hollings, S.C.; Ellington, Tenn.; Almond, Va.). Their provisions are not yet read; the entry `cal.1960-01-08.governors-41` carries them as told, with the Check on the day.
- The member-by-member religious affiliations of the 86th Congress (pp. 61-63): no guide says where a roster's religion goes. For the owner.
- `cal.1960-01-03.congress-powell-2`: whether the Powell names went into the Congressional Record from Jan. 18 (a Check in the entry). Where to look: the Record's daily pages for Jan. 18 onward.
- Powell "had long been on unfriendly terms" with the regular New York City and State Democratic party (p. 59): a condition with no date of its own in the source, so a lead (C32), not told here.
- The CQ cross-references read in no source: the 1959 Almanac, pp. 84-89, 110, 128, 285, 291 (for the McCulloch figures, all before the span).
- The *Machinist*'s Jan. 7 issue (`cal.1960-01-07.labor-4`): the issue itself, not at hand.

## Witnesses

No witness rows added. CQ's notes on these pages are cross-references to its own earlier issues and to the Almanac, which give the facts CQ states without naming a witness to them.

## People rows added (`sources/people.yaml`, C13)

- `j-lindsay-almond`: J. Lindsay Almond (governor, Va.), tagged in `cal.1960-01-08.governors-41`.
- `hulan-jack`: Hulan Jack (Manhattan borough president), `cal.1960-01-08.states-and-cities`.
- `sidney-j-ungar`: Sidney J. Ungar, `cal.1960-01-08.states-and-cities`.
- `dean-r-fisher`: Dean R. Fisher (Democratic nominee, Pennsylvania 17th special), `cal.1960-04-26.specials`.
- `elmo-j-mahoney`: Elmo J. Mahoney (contesting, Kansas 6th), `cal.1960.congress-kansas-contest`.
- `wint-smith`: Wint Smith (R, Kansas 6th), `cal.1960.congress-kansas-contest`.

## Ledger

Every new id of this patch is claimed under `cq-1960-01-08-c-haiku`; the Martin claim was released (`./bib ledger drop`) because the entry is another run's.
