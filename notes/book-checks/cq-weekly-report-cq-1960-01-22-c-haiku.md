# CQ Weekly Report, Jan. 22, 1960 (reader cq-1960-01-22-c, patch 2026-12-23-cq-1960-01-22-c-haiku.yaml)

## Copy and offset

- Source: the CQ Weekly Report issue of Jan. 22, 1960 (Vol. 18, Issue 4), the copy read from the Drive copy per `notes/guide/reading-a-copy.md`, saved as page images and OCR in the scratchpad.
- Offset: printed page = PDF page + 98 (PDF p. 36 is printed p. 134).
- Span taken: PDF pp. 28-41 (printed pp. 126-139).

## Pages read

- PDF pp. 28-41 (printed pp. 126-139): all read. The OCR was poor on several pages (28-30, 32-33, 36, 38-41), so each was checked against the page image; the figures in the patch that rest on the text alone were checked on the image (pp. 35-37, 38, 39, 40, 32-33).
- PDF p. 41 is a blank back cover.
- p. 38 (printed 136): the Senate roll-call chart. Cited on the two votes: cal.1960-01-19.congress (50-39) and cal.1960-01-20.congress-3 (53-37, with the $2,500 threshold, `on:` the sentence).
- p. 39 (printed iii, "What's Ahead"): each item looked up; new items entered, items already told cited.
- p. 40 (printed iv, "The Week In Congress"): a digest; items told elsewhere or on pages outside the span are not re-entered (see Passed over).

## Cites held up (C29)

- Not done: the cites the calendar already makes to this issue (`./bib works show w.cq-weekly-report`) were not checked against the page. Open for the next run.
- Cites added in this patch are listed under their `cite:` ops with the printed page.

## Passed over (C31)

- Printed p. 132, "Committee Changes": the Senate paragraph is cited on cal.1960-01-18.republican-party-congress-2; the House paragraph is in cal.1960-01-18.republican-party-congress-3.
- Printed pp. 130-131, the list of retired officers employed by the 100 largest contractors: told in cal.1960-01-18.defense-8, by a cite whose item carries the list (the subcommittee's Jan. 18 report; 1959 salaries; the highest; the firms with the most officers). The list's rows are not each entered.
- Printed p. 133, the defense and space hearings of Jan. 11-22: entered, except the Senate Armed Services Jan. 19 inquiry, which cal.1960-01-19.defense already tells (cited).
- Printed p. 133, "Defense Dollars" (the budget's defense requests and the service chiefs' complaints): told by cal.1960-01-19.defense and cal.1960-01-20.defense (Brucker and Lemnitzer), which are entries in the calendar; the digest adds no new unit.
- Printed p. 134, the Japanese treaty signing (Jan. 19): cited on cal.1960-01-19.japan-and-korea.
- Printed p. 134, the Khrushchev troop cut (Jan. 14): cited on cal.1960-01-14.soviet-union.
- Printed p. 135, the Senate clean-elections debate (Jan. 18-21): entered as cal.1960-01-20.congress-3 and cal.1960-01-21.congress-3; cited on cal.1960-01-19.congress.
- Printed p. 135, HR 9385 (House passage, Jan. 18): entered as cal.1960-01-18.immigration-3.
- Printed p. 135-136, "What's Ahead" (p. iii) and "Other Events": entered new items; the items already told are cited (see the patch's `cite:` ops).
- Printed p. 117-118 (the Miller GOP campaign head, Jan. 21; the Function of Presidency speeches): the digest on p. 40 points to these stories. They are on pages outside this run's span (printed 126-139): not entered, outside the span.
- Dulles's Jan. 18 closed briefing: the Roundup's account is cited on cal.1960-01-18.soviet-union-3; the Roundup adds "not revealed" and the Fulbright quotation, which the existing entry carries.

## Leads (C32)

- The Senate Foreign Relations Committee's Jan. 18 Dulles estimate: the report is not printed in the Roundup. A lead to the Senate's closed-session record, if one is public.
- The House Armed Services inquiry (Jan. 21): the day's testimony beyond Gates and Twining is not in the Roundup.
- The retired-officers list's totals and firm counts are approximate: the OCR of printed pp. 130-131 is unreliable, and the counts are a rough count from the page image. A check against the subcommittee report is a lead.
- "Check:" items in the patch's notes (the days of several hearings, S 2814 and S 2535, HR 9601's introduction, the ADA statement's date, the Hebert bill's number) are open against the Congressional Record.
- Atomic power (Holifield, Jan. 19) has no thread; the item sits under united-nations for now. The owner to say whether a thread should be made.
- Schedule items ("What's Ahead") are dated as released by the sources and are subject to change; the patch's notes say so.

## Witnesses

- No new witness rows in this patch. `inbox/witnesses/` not written.

## People

- sources/people.yaml: this reader added three rows, each referenced by the patch: robert-b-mckay (Robert B. McKay), john-a-lafore-jr (John A. Lafore Jr.), c-norman-brunsdale (C. Norman Brunsdale). Other rows the reader first appended were removed after patch-check found them duplicating existing keys; the names are tagged with the existing keys instead (storey-robert-g, johnson-george-m, shipley-george-e, draper-william-h-jr, curtin-willard-s, collier-harold-r).
- The other agents' rows in that file's diff are theirs, not this patch.
- Richard M. Simpson (cal.1960-01-11.congress-15) is left untagged: the register key for him did not validate as a person row in this patch.
