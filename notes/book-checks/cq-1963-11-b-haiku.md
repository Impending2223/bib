# *Congressional Quarterly Weekly Report*: the issue of Nov. 8, 1963 (printed pp. 1891–1931)

Card `w.cq-weekly-report`. Run cq-1963-11-b (Haiku reader), Dec. 22, 2026. Patch `inbox/2026-12-22-cq-1963-11-b-haiku.yaml`; witnesses `inbox/witnesses/2026-12-22-cq-1963-11-b-haiku.yaml` and its edges file.

## Copy and offset

The owner's Drive scan `1_RAE-6VWweWv31rI5Ah87moFucVLvXX6`, 41 PDF pages, OCR text with no text layer. Printed page = PDF page plus 1890, checked on the images of PDF 3 (1893), 7 (1897), 13 (1903). The OCR drops and garbles figures (the Florida vote reads 5,255 in the OCR, 225,255 on the image): figures were taken from the page image where the OCR was doubtful.

## Read

Pp. 1891–1906 read (PDF 1–16). Pp. 1899 and 1904–1906 read in this pass; their figures checked on the page image for PDF 9 and PDF 14 (the Kentucky, Mississippi, Massachusetts and New Jersey tables); the rest of 1905–06 from the OCR, to check on the image in the next pass. Pp. 1907–1931 (PDF 17–41) are not read: stopped at the page boundary when the context filled; left for the next run.

Entered in the patch: pp. 1891–1903 (the earlier reader's pass: floor action, the college and foreign aid votes, the bracero bill, the unemployment tax, D.C. liquor, the JCS terms, ACDA, the library bill, Quality Stabilization, the Nov. 5 returns of the Connecticut, Florida, Indiana, New Jersey and Pennsylvania levels); p. 1899 facts (family housing, leasing limits, Russell's four changes, joined to `cal.1963-10-31.defense`); pp. 1904–1906 (Kentucky, Mississippi and the Freedom Vote, Massachusetts, New Jersey bonds, Maine, Ohio, New York local returns, Rockefeller's Nov. 7 announcement, the Pennsylvania referenda, the Philadelphia and 23rd District returns).

## Pass 2 (Haiku reader, Dec. 22, 2026): pp. 1907–1908

Read: pp. 1907–1908 (PDF 17–18), from the OCR, the figures and names to check on the image (see the Check lines in the patch). The made-up ids of the earlier readers are left as they are, by the coordinator's word: the session changes them at the merge.

Entered (patch `inbox/2026-12-22-cq-1963-11-b-haiku.yaml`): the SST program's summer, transportation thread: `cal.1961.transportation-2`, `cal.1962.transportation-2`, `cal.1963-06-04.transportation-2`, `cal.1963-06-20.transportation-2` (Harris; the 1958 Almanac row open), `cal.1963-06-26.transportation-2` (Fulbright), `cal.1963-08-14.transportation-2` (Black and Osborne), `cal.1963-08-16.transportation-3` (FAA's description and the program's terms) and `-2` (the three airframe and three engine makers, by Sept. 16), `cal.1963-10-03.transportation-2` (Bain and Six), `cal.1963-10-10.transportation-2` (House $60 million), `cal.1963-10-21.transportation-2` (Wiesner and the other hearing witnesses), `cal.1963-11-01.transportation-2` (five airlines; Concorde orders), `cal.1963-11-08.transportation-3` (three airframe makers decline; the report's analysis of the program's prospects and of the technical problems). The June 14 message's specifications joined to `cal.1963-06-14.transportation` by `add-words`. A `cite` of the June 5 announcement to `cal.1963-06-05.transportation` was not added: its line's clause does not begin where the words are (the words "a program with industry for the prototype" sit after a colon); the merger may add the cite with the whole line.

Each new id was claimed in the ledger and run through `./bib dupes`; the Aug. 14 and Aug. 16 entries are distinct units of one matter (an appointment; the FAA's invitation) and are not joined.

## Cites held up (C29), pass 2

- `cal.1963-06-14.transportation`: the page gives the message's specifications and the 75 percent share, $750 million cap (p. 1908): joined by `add-words`. The $1 billion figure in the line stands for the six-year development estimate.
- `cal.1963-06-05.transportation`: the page (p. 1908) gives the June 5 announcement as Kennedy's "immediately" proceed with Government-industry cooperation: consistent with the line; no change.

## Cites held up (C29)

- `cal.1963-10-31.jobs-and-wages-farm-workers`: the passage cite holds for the bill's terms; the vote differs. Variant: 173–160 on p. 1893 (the Nov. 1 chart, p. 1890, gives 173–158); R 101–42, SD 55–18, ND 17–100 for the party split. Recorded as variants, not settled: the Nov. 1 chart is the other reading.
- `cal.1963-07-30.defense`: Anderson leaves as Chief of Naval Operations after one two-year term (p. 1901 gives the same). Cite added.
- `cal.1963-11-05.mayors-indianapolis`: the existing line gives the final count, 68,316 to 63,091 (Barton, Drayer). The Nov. 8 issue prints the partial count from 395 of 409 precincts: 65,629 to 60,620, Unger 10,877 (p. 1903). Recorded as a variant, the final figure stands.
- Not yet checked against this issue: `cal.1963-11-05.mayors-san-francisco`, `cal.1963-11-05.states-and-cities` (Breathitt–Nunn), `cal.1963-11-05.mayors-philadelphia`, the Mississippi and Kentucky Nov. 5 entries, and the Oct. 31 defense entry for HR 6500 (p. 1899: 356–1, Curtis the lone dissenter; the Senate by voice vote; family housing and leasing limits). These are for the pass that reads pp. 1899 and 1904–1906.

## Witnesses

The issue has no footnotes. Its references to its own earlier pages (Weekly Report p. 832, 1466 and the like) are not registered: they are the card's own earlier issues. The Almanac references (1961 Almanac pp. 133, 317, 352; 1962 Almanac pp. 391, 427, 583) are rows, open: not held. The Almanacs are not held in the series.

## Passed over

How made: read page by page against the calendar's entries for each day, with `./bib dupes` on each new id. Only units outside the span are passed over here; the in-span background of pp. 1899–1906 that is not yet entered is listed under "Leads", as untold, not as passed over (C31: want of room is not a ground).

page | date | unit | ground
--- | --- | --- | ---
1899 | 1918 | the Dixie Project under study by the Bureau of Reclamation since 1918 | outside the span
1900 | 1954–55 | Eisenhower's temporary Administrative Conference | outside the span
1904 | 1959 | the 1959 general election's margin for Combs (180,093), as background to Breathitt's | outside the span
1904 | 1876 | the last Republican attempt at the Mississippi governorship before 1963 | outside the span
1906 | 1891, 1921, 1924, 1935, 1953 | earlier Pennsylvania convention referenda | outside the span

## Passed over, pass 2

page | date | unit | ground
--- | --- | --- | ---
1908 | 1959 | the FAA first looks into an SST under Administrator Quesada | outside the span

## Leads, pass 2

- Pp. 1909–1931 (PDF 19–41) not read in this pass: stopped at the page boundary when the context filled. The next pass starts at PDF 19 (printed 1909).
- Check against the page image: "Curtiss-Wright" (p. 1907; the OCR reads "Curtis"); the Nov. 1 SST counts (p. 1908).
- Checks left open in the patch: the day of the three airframe makers' declines (By Nov. 8); the date of the 1961 decision (cal.1961.transportation-2); the Senate Appropriations members' indication (no day given, cal.1963-10-10.transportation-2).
- Patch-check warnings for the merge: `cal.1963-08-16.transportation-3` and `-2` are one matter (a warning only: distinct units, kept apart).

## Leads

- Pp. 1907–1931 unread (see "Read"). Next pass starts at PDF 17 (printed 1907).
- Patch-check warnings left open for the merge: persons named without a name tag (Forsythe, Rhodes, O'Dwyer, and the New York local names in `cal.1963-11-05.elections-1963-11`), and place fields on the prior reader's `cal.1963-11-05.elections-1963-8`.
- Partial and final returns differ for Kentucky, Mississippi, Boston, Pennsylvania 23rd and Philadelphia: each variant is in the patch; the final figures stand. The Philadelphia margin (61,633 in CQ; 68,268 from the entry's own figures) is "Check: the canvass".
- Untold in-span background now entered: the Kentucky 1959–62 figures (joined to `cal.1963-11-05.states-and-cities`); the Freedom Vote mock election's statewide day (joined to `cal.1963-11-02.mississippi-ms`).
- The Nov. 8 issue's Almanac references: the Almanacs, to be read when held.

## People rows added

`e-barrett-prettyman` (in sources/people.yaml; Prettyman's key the name's own order). The Nov. 5 candidates: `lew-davis`, `gordon-kipps`, `edward-dworkin`, `samuel-j-tedesco`, `william-visokay`, `raymond-h-paige`, `henry-o-townshend-jr`, `william-f-hickey-jr`, `thomas-c-mayers`, `jack-f-shelley`, `harold-dobbs`. (At patch-check, `harold-dobbs`, `lemuel-c-shepherd` and `f-edward-hebert` were found to be `dobbs-harold`, `shepherd-lemuel-c-jr` and `hebert-felix-e` already, and their rows were dropped.)

(Pass 2, Dec. 22, 2026: `stanley-dej-osborne`, `gordon-m-bain`, `robert-f-six` added to `sources/people.yaml`; `wiesner-jerome-b`, `black-eugene-r`, `harris-oren` and `fulbright-j-william` are existing keys, used as tags.)

## Pass 3 (Dec. 23, 2026): PDF 19–31, printed pp. 1909–1921

Read: pp. 1909–1921 (PDF 19–31), from the OCR of the Nov. 8 issue, the page images checked for the figures and names of pp. 1909, 1910, 1911 and the press conference of 1921 (images rendered at 100 dpi). Stopped at the printed page 1921 (a page boundary; the press conference's civil-rights question is on 1921, its answer on 1922). Pages left: printed 1922–1931 (PDF 32–41).

Entered (patch `inbox/2026-12-22-cq-1963-11-b-haiku.yaml`, by this pass): the SST hearings, one entry per hearing day (cal.1963-07-23, -09-15, -10-16, -10-18, -10-22, -10-23, -10-24, -10-25, -10-29, -10-30 `.transportation`); the Oct. 21 hearing joined by `names`/`add-words` (Tipton, Brown); the report's financial, airline and materials points joined to `cal.1963-11-08.transportation-3` (add-words, three). The Comsat fact sheet (pp. 1911–1916): the dated acts each in `thread: space` (cal.1962-08-17, -08-31; cal.1962.space-5; cal.1962-10.space-2; cal.1963-01-30, -02-01, -02-13, -02-19, -02-28, -03-18, -03-19, -03, -04-02, -04-10; cal.1963.space-3; -07-24, -08-07, -06-18, -06-28; cal.1963-10.space-3); the report's own points in `cal.1963-11-08.space-3` (two add-words); the Apr. 24–25 floor fight joined to `cal.1963-04-25.confirmations` (add-words). Pp. 1917–1919: the Viet Nam coup items (cal.1963-11-02.vietnam-saigon-7, -5, -6; cal.1963-11-05.vietnam-saigon-2, cal.1963-11-05.vietnam-congress-2; cal.1963-11-04.vietnam-congress-2; cal.1963-11-06.vietnam-saigon-2; cal.1963-08-22.vietnam-saigon); the Sept. 2 Kennedy interview is already in `cal.1963-09-02.vietnam` (Cronkite): cited there (cite, not a new entry; the new entry was dropped as a duplicate); the Foreman–Gonzales feud (cal.1963-10-18, -10-24, -10-25, -10-29, -10-31.congress); Connally's death (cal.1963-10-28.congress-7); the Chamberlain correction of H J Res 782 (variant on cal.1963-10-28.congress: 280–11); the Cannon and Wilson corrections of H.R. 8195 (add-words to cal.1963-10-31.jobs-and-wages-farm-workers); the Nov. 5 election items (cal.1963-11-05.mayors-11 Pittsburgh; .mayors-2 Salt Lake City; cal.1963-11-05.elections-1963-10 Virginia; the Philadelphia ward analysis add-words to cal.1963-11-05.mayors-philadelphia); the lobbying registrations of Oct. 19–31 (cal.1963-10-19, -10-22, -10-23, -10-25-2 `.congress`). P. 1921: the Oct. 31 press conference (cal.1963-10-31.europe-and-the-alliance-2, .vietnam-operations, .defense-2; cite and add-words to cal.1963-10-31.goldwater).

Corrections to the earlier pages (CQ, p. 1918): the Baker resignation date (Oct. 7, p. 1762), the Democratic Senatorial committee staff director (Alwyn F. Matthews, p. 1762), Robison (p. 1767), H J Res 694 (Adair, p. 1784), votes on pp. 1795, 1844 and 1873, Reynolds (p. 1804), Sen. Long's state (p. 1811), McCormack as Speaker (p. 1879), and the Rockefeller date (Oct. 27, p. 1883). These are not entered: each changes words of an entry already in, under C17 (a `correct` edit citing the record); the merger to check each against the entry it concerns.

Cites held up (C29), pass 3: `cal.1963-10-31.goldwater` (the Goldwater charge, 1921: cited); `cal.1963-09-02.vietnam` (Kennedy's "out of touch" with the people, 1917: cited, "on" the words "Diệm's government has lost touch with the people"); `cal.1963-10-28.congress` (the H J Res 782 vote, 1918: a variant, 280–11 corrected). `cal.1963-10-31.jobs-and-wages-farm-workers`: the Cannon (Nov. 4) and Wilson (Nov. 6) corrections (1918), joined by add-words.

Witnesses (pass 3): rows added to `inbox/witnesses/2026-12-22-cq-1963-11-b-haiku.yaml`: x.1963-04.justice-comsat-memo (not held); x.1962.cq-almanac-1962-p546-comsat-act (not held); x.1946.cq-almanac-1946-p479-connally-amendment (not held). The Comsat's Almanac and the earlier issues of CQ are not registered.

People (`sources/people.yaml`): rows added for the persons of these pages, keyed in their own order (Lundberg, Patterson, Tillinghast, Gray, Tipton, Allen, Douglas, Berner, Mentzer, Welch, Sundlun, Sarnoff, Geneen, Kappel, Brown, Madame Nhu's form is tagged `tran-le-xuan`); Nguyen Thoc Tho, Richmond, Grier, Burruss, Dodson, Carter, Gunther, McClelland, McGrady, Walker, Brewster, Lee, Edwards, Don. Persons of the Congresses and the Executive were tagged by their roster keys, no row (Kennedy, Monroney, Moss, Boyd, Anderson, Pastore, Magnuson, Harris, Foreman as `foreman-edgar-f`, Gonzales, Zablocki, Rusk, Diem, Halaby as `halaby-najeeb-e`, Smith as `smith-c-r`, Six as `robert-f-six`, Charyk, Rubel, Henry, Kappel as their existing keys). Identifications not verified on the pages: Ed Foreman as Edgar F. Foreman (`foreman-edgar-f`), Harold Brown as `brown-harold`, Madame Nhu as `tran-le-xuan`; Check on each.

Dupes: `./bib dupes` run on every new id, alone, after its claim; sibling days of the hearings and the Comsat acts are distinct units. Real overlap found: the Sept. 2 Kennedy interview (cite, above).

## Passed over, pass 3

Pages 1909–1921 are told in full, with these exceptions:
page | date | unit | ground
--- | --- | --- | ---
1909 | 1959 | the FAA's Quesada look at an SST (also the pass-2 row) | outside the span
1910 | 1954–55 | none new | (not applicable)
1911 | 1959 | the 1959 Comsat background as the Fact Sheet gives it | outside the span
1912 | 1962 (pre-Feb. 28) | the 1962 Act's background paragraph (the Fact Sheet's account of its provisions) | told in cal.1962-08-31.space-2 and the Comsat entries by their days; the provisions are the Act's own text, not a dated act
1917 | 1963 Aug. (the Oct. 1963 Viet Nam trip) | none | (not applicable)
1918 | 1916–1952 | Connally's career (House and Senate service) | outside the span
1918 | 1946 | the Connally Amendment (1946 Almanac p. 479) | outside the span
1919 | 1951–1959 | Philadelphia mayoral results before 1960; Dilworth 1955 and 1959 | outside the span
1919 | 1960 | Kennedy's 331,544 plurality in Philadelphia (1960) and the 1960 Negro wards' figure (39,542, 81.4 percent) | these are the 1960 election's figures: not checked against the 1960 entries in this pass (Lead)

Ground for the list: every unit on pp. 1909–1921 read against the calendar's entries for its day (`./bib find` by day and thread; `./bib dupes` on each new id). The 1963-10 Viet Nam coverage is heavy: the Nov. 1–2 coup items not new here were judged told by the existing `cal.1963-11-01.vietnam-saigon-*` and `cal.1963-11-02.vietnam-*` entries where the sources were the same (not each one checked line by line: Lead).

## Leads, pass 3

- Pp. 1922–1931 (PDF 32–41) not read in this pass: stopped at the page boundary after 1921. The next pass starts at printed 1922 (the press conference's civil-rights answer, then the rest of the issue: the Oct. 31 news conference, and the rest of the "Around the Capitol" and political sections).
- Connally's remark "I'm against the lynching of any man, but I'm also against a lynching of the Constitution" (p. 1918): undated in the page (no day, no year): a lead, to date from a record.
- The corrections on p. 1918 (listed above): each to be applied as an edit to the entry it concerns, by the merger.
- Cope's legislative interest (p. 1920, "drug industry"): the OCR breaks the line; read the image before the entry's line is final (the entry `cal.1963-10-22.congress-2` says so in its note).
- The Kennedy 1960 Philadelphia figures (p. 1919): to check against the 1960 entries.
- The Nov. 5 Philadelphia partial and final figures: the earlier Philadelphia "Check: the canvass" stands.
- The Justice Department memorandum of April 1963 (p. 1912): not held; the Almanac rows, not held.
- Tags on the lobbying registrants (Hogan, Cott, Covington & Burling, Cronin, Cope, Luckey, O'Connor, Morgan, Loeb, Riordan, Means): not made; the entries say Check: their keys. A fault in this pass: the rule C13 wants them tagged; the merger should tag them.

## Pass 4 (Haiku reader, Dec. 23, 2026): PDF 32–41, printed pp. 1922–1931

Read: pp. 1922–1924 (PDF 32–34), the news conference of Oct. 31 (the OCR, and the page image of 1924, which the OCR garbles in parts); pp. 1926 and 1928 (the Senate and House roll-call charts), the vote descriptions and counts read from the page images at 130 dpi; p. 1927 and p. 1929 from the OCR (the Senate chart on 1927 is not yet read on the image for its dates: see Leads); p. 1930 (the "Week in Congress" digest). Pages not read on the image: 1922–1923 (OCR, its figures are words, not counts), 1925 (the Public Laws table), 1927 (the votes' counts from the OCR), 1931 (PDF 41 gives no OCR text; the page is not yet rendered and viewed).

Entered (patch `inbox/2026-12-22-cq-1963-11-b-haiku.yaml`, by this pass): the Oct. 31 news conference, each topic its own entry, as the earlier passes made them: `cal.1963-10-31.civil-rights-bill` (Philadelphia backlash, 1921–22); `.jobs-and-wages` (automation); `.jobs-and-wages-2` (accelerated public works); `.middle-east-yemen`; `.defense-3` (Shoup); `.defense-4` (the atomic carrier); `.latin-america-dominican-republic`; `.trade` (wheat: negotiations, flag-ship condition); `.trade-2` (farm surpluses, Cooley); `.cuba-2` (Russian troops); `.cuba-3` (Castro's claim); `.space` (moon race); `.space-2` (joint moon exploration); `.soviet-union` (air transport, 1923–24); `.congress-2` (conflicts of interest); `.civil-rights-bill-2` (U.S. Steel, Birmingham); `.consumers-2` (quality stabilization bill); `.testing` (detection of underground tests; the thread `testing`); `.congress-dodd` (Otepka); `.health` (the Health Research Center's site). Joined: "how he likes being President" (1922) and Johnson on the ticket (1924) by add-words to `cal.1963-10-31.elections-1964`; the debate challenge (1924) to `cal.1963-10-31.goldwater`; troops in Germany (1924) to `cal.1963-10-31.europe-and-the-alliance-2`; Holland's 80–0 amendment (roll call 163, Nov. 5) to `cal.1963-11-05.foreign-aid-4`. Cites: `cal.1963-10-14.defense` (Korth, 1924: the "no evidence" answer, already told in its line, now cited to the CQ page); `cal.1963-10-31.goldwater` (1924). New roll-call entries: `cal.1963-11-07.foreign-aid-2` (Senate roll calls 169–171, Nov. 7) and `cal.1963-11-07.congress-2` (House roll call 88, Byrnes's recommittal of HR 8969, 172–197, Nov. 7).

The House votes on p. 1928 read on the image: 85 (HR 6143 conference report, 258–92, Nov. 6), 86 (HR 8920, Springer's recommittal, 258–98, Nov. 6), 87 (H Res 564, closed rule, 212–149, Nov. 7), 88 (HR 8969, Byrnes, 172–197, Nov. 7), 89 (HR 8969 passed, 187–179, Nov. 7). The OCR had 85 and 86 out of order; the image settles it. Votes 85–87 and 89 were already told by the patch and the calendar (`cal.1963-11-06.school-aid-5`, `cal.1963-11-06.states-and-cities`, the debt-limit entries of Nov. 7).

Senate roll calls on pp. 1926–1927 (HR 7885): 161 (Javits, Oct. 31, 66–5: added by add-words to `cal.1963-10-31.foreign-aid`); 162 (Morse recommittal, Nov. 1, 29–46, told); 163 (Holland, Nov. 5, 80–0, added); 164–166 (Nov. 5, told); 167 (Humphrey, 86–3: the chart gives "Nov. 7" beside the count, the patch's `cal.1963-11-06.foreign-aid-9` gives Nov. 6: Check on the image); 168 (Nov. 6, 89–0, told); 169–171 (Nov. 7, added); 172 (Gruening, Nov. 7, 65–13, told in `lists/cal` Nov. 7 entry).

Cites held up (C29): `cal.1963-10-14.defense` (Korth, cite added). Not yet checked against this issue: the Nov. 5 Senate figures and the Nov. 6 entries of the other readers.

## Passed over, pass 4

Pages 1922–1931 are told in full except these:
page | date | unit | ground
--- | --- | --- | ---
1930 | 1963 (the week) | the digest's items repeat items of pages already read (Kentucky, Mississippi, Philadelphia, Rockefeller, the Joint Chiefs bill, the Disarmament Agency funds): told on their pages | digest, no new unit
1929 | 1963 | the House votes' members' charts (members' single votes) | members' single votes, per the assignment

## Leads, pass 4

- p. 1925, the Public Laws table (laws signed in October 1963; the chart gives each law's signing day): NOT READ ON THE IMAGE, NOT ENTERED. The OCR is unusable. Next run: render PDF 35 at 200 dpi, read each law signed in Oct. 1963, and check each against its calendar entry (signing day, statute's name); tell any not told.
- p. 1927: the Senate chart's dates and counts for roll calls 167–172 are read from the OCR; check the Nov. 7 and Nov. 6 dates of 167 (Humphrey) on the image.
- p. 1918 (CQ's own corrections to its earlier pages): NOT DONE in this pass. Each to be a variant or Check on the entry that cites the page: the Baker resignation date (Oct. 7, p. 1762), Alwyn F. Matthews (p. 1762), Robison (p. 1767), H J Res 694 (Adair, p. 1784), the votes on pp. 1795, 1844 and 1873, Reynolds (p. 1804), Sen. Long's state (p. 1811), McCormack as Speaker (p. 1879), the Rockefeller date (Oct. 27, p. 1883).
- p. 1919, the Philadelphia figures of 1960 (Kennedy's 331,544 plurality; the 1960 Negro wards' 39,542, 81.4 percent): NOT CHECKED against the 1960 entries.
- p. 1920, Cope's interest (the drug industry; the OCR breaks the line): NOT READ ON THE IMAGE.
- p. 1931: PDF 41 has no OCR text; the page is not yet viewed (it may be the issue's last page, blank).
- Rockefeller's Nov. 7 candidacy and the Joint Chiefs' bill (1930 digest): told on their own pages.
- The Oct. 31 news conference's Pub. Papers page 826 (govinfo page=884) is cited as "To check" on each new entry: the transcript is not read here.
- The Public Papers' page numbers for the news conference pinpoints of each item are not given: the "To check" line names the record.
