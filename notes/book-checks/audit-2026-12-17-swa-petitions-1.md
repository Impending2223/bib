# Audit: 2026-12-17-swa-petitions-1 (A/AC.73/3, pp. 64-111 and 118-166, with 176-177 and 184)

Auditor, Dec. 18, 2026 (Opus). Reader's book check: `notes/book-checks/un-ac-73-3-petitions-1.md`. Patch mended in place: `inbox/2026-12-17-swa-petitions-1.yaml`.

## The copy

documents.un.org by symbol (A/AC.73/3, 249 PDF pages), fetched into the scratchpad and deleted after. Offset PDF = printed + 1, confirmed on the images of 54, 84, 92, 100, 118-122. The typewriter face prints 3 with a flat top and no left upright (as in the running head "A/AC.73/3"); its 5 has the upright. The text layer reads that 3 as 5 throughout. This is the source of most of the date faults below: compare "54" and "June 23" on p. 120, and "15 minutes" on p. 121, which is a true 5.

Pages opened as images: 54, 65, 84, 86, 88, 89, 92, 100, 101, 118, 119, 120 (also at 300, 500 and 600 dpi), 121, 122, 129, 131, 133, 134, 176, 177 (also at 500 dpi). Text layer only: 2-3 (contents), 66-67, 87, 90, 130.

Tokens: about 150,000 (estimated; no counter is available to the auditor).

## Ops checked

31 ops of the reader's patch: 1 place-key, 17 add, 6 follows, 5 add-words, 1 check, 1 edit. Also the 2 people rows and the 7 witness rows. Tags, places and threads were checked on every add, not one in five, because two faults turned up early (C14 place, C25).

## Faults, by kind

**C14, the date (7).**
- The six Potgieter entries of "June 25" (`cal.1960-06-25.africa-2` to `-7`). The image of p. 120 reads "On June 23"; "25" is the text layer's reading. Re-dated June 23 under new ids `cal.1960-06-23.africa` to `-6`: claimed in the ledger, with the June 25 claims dropped. The follows ops were rewritten to the new ids.
- The "dark conspiracy" entry (`cal.1960-06-28.africa-13`). "By June 28" is not on 133-134: the paper's issue is not given; it is after Sunday June 26 by its own words, and enclosed with petition 48 of July 7. Re-dated "June, after the 26th" (`cal.1960-06.africa-6`), the tree's form for that paper's other items (`cal.1960-06.africa-4`, `-5`). The claim on the `-13` id was dropped.

**C14, the place (1).** `cal.1960-01-11.africa-6`: `place: nyc` and "in New York" were inferred. No page gives where the letter of Jan. 11 was written. Both struck; tagged `ok:fields-place`.

**C25, a cite that does not support (2).**
- `cal.1960-01-11.africa-6`: "which Kaukuetu telegraphed him". The telegram of Dec. 14 (100) says "NAMES CASUALTIES SENT LETTER", and the list is signed by Kaukuetu. Corrected: the list came by letter.
- The add-words on `cal.1960-06-24.africa-2` made the 16 men aboard "of the Special Service Battalion and the air force". Page 134 gives the 16 aboard and, separately, the SSB and air-force men unaware of their mission. Reworded to keep the two apart.

**C8, the record's substance (1).** `cal.1960-01-11.africa-6`: the list also names four injured Ovambos (101), missing from the line and the count. Added.

**C22, the pinpoint (1).** `cal.1960-06-28.africa-9`: the hospital matter is all on 89 and n.31, not 88-89.

**C7/C17, one act to an entry (2).**
- `cal.1960-06-22.africa-2` carried the letter's own request (b), protection from revenge while the case is on. That request belongs to the letter, `cal.1960-06-22.africa`. Moved there by add-words, with the commission "asked for since 1946" (86). The new entry keeps only the arming by decree.
- The add-words on `cal.1960-06-26.africa-5` (Sunday 2:15 p.m.) put the airport's "24 hours service" instructions on the Sunday entry. Page 133 ties them to the weekend after Friday's landing, not to Sunday afternoon. Struck there and entered as its own entry, `cal.1960-06-24.africa-3` (June 24-26, with the armed SSB men moving around the airport "during the week-end"). It follows `cal.1960-06-24.africa-2` by the paper's order.

**C6, "Check: the day" missing on an entry dated by its report (5).** `cal.1960-06-28.africa-9`, `-10`, `-11`, `-12` and `cal.1960-03-03.africa-8`. Added.

**C18, a Check already there (1).** The `check` op on `cal.1960-07-25.africa-3` repeats the Check the entry already carries (whether it is the letter of 87 n.30). Struck.

**C16, a correction left half made (1).** The edit corrected "Langue" to "Kangue" in `cal.1960-07-07.africa-2` but left "Langue's deportation" in `cal.1960-07-23.africa-2`. Edit added (kind correct, base ec30456e; the note names 54).

**C29, cites held up that the page does not support (3).**
- `cal.1960-07-28.africa-3`: "on June 25" and "Remanded to Aug. 5". The images read June 23 (120) and "August 3" (122). Edit (base da572f6d).
- `cal.1960-08-02.africa-2`: "Nov. 28, 1957". The image of 119 reads "28 November 1959", and Nujoma at 65 says "November 1959". Edit (base 9df8c2f5).
- `cal.1960-06.africa-3`: its Check cited the paper at "119" with "June 25" and "Aug. 5". Corrected to 120-122, June 23, Aug. 3 (edit, base 88b0b7df). The entry stays at June by Nujoma's account. The day is Goeiman's word alone (C16), and the June 23 entries follow it.

**C31, a row of "Passed over" on a ground not in C9 or C10 (3).**
- 177, the Hoachanas telephone line and exchange, "year not legible". The page dates it after Kooper's removal (Jan. 29, 1959) and before the letter of May 16, 1960, so it may lie within the span. Entered as `cal.1960-05-16.africa-7`, By May 16, with "Check: the year ... outside the span if of 1959". The reader's "Falkrans" reads Kalkrand on the image (Check kept).
- 87-88 n.30, Kutako's letter of July 25 that a copy of petition 19 went to the Administration ("not separate"). The copy sent is an act of petition 19's own; it went into `cal.1960-06-28.africa-2` by add-words. The open question of which letter it is stays as the Check already on `cal.1960-07-25.africa-3`.
- 176-177, the small house built "in April" ("date not read"). The sentence ties it to the temporary permits of 1952, and the exchange of 195? was installed in it. Re-grounded: outside the span (April, after the permits of 1952), not entered. Its lead stays.

**C5, an item missed with no row (1).** 177: "a european dwelling house is also going to be built on that place" (Hoachanas), with the Government "busy to consolidate his position". A planned act. Entered as `cal.1960-05-16.africa-8`, with "Check: that it took place as announced".

**Counts by kind:** C14 8 (7 dates, 1 place); C6 5; C29 3; C31 3; C7/C17 2; C25 2; C8 1; C22 1; C18 1; C16 1; C5 1. Total 28.

## Also mended

- Petition 21 (`cal.1960-09-09.africa-5`): the line rewritten as the organization's request, without the document's form. The Check now says why the day is open: the memorandum stands last, undated, in a section running Aug. 2, 1959 to July 17, 1960 in date order (contents, 2-3), so it may be of 1959. The signer's name, E.H. Kalundalalie, is clear on the image, so that Check went.
- `sources/people.yaml`: an older, unused row `e-h-kulundalalie` (the text layer's spelling, from the Dec. 10 merge) duplicated the reader's `e-h-kalundalalie`. The orphan was removed; patch-check's register rule wants the key built from the name. `sources/name-table.tsv` still lists the orphan, for the script that rebuilds it.
- The add-words ops keep the reader's `text:` key. patch-check refuses `item:` here, because A/AC.73/3 has no card.

## Held up

Checked against the images and found sound: `cal.1960-06-01.africa-6` (Tapopi; "Nama" on the image, Check kept); `cal.1960-06-28.africa-10` to `-12`; `cal.1960-03-03.africa-8` (129); petition 21's figures (92: 48,588; 366,013; 37,578,865; 21,825,997; £659,781; £144,072; £40,000; £20,000); the Kangue edit (54 "Kangue" clear; 118 "Kan?ue"); petition 44 dated July 23 (118); Groeneveldt 29 (120); "about 15 minutes" (121: a true 5); "Later that morning" (122); the Kooper church entry and its follows (177); the add-words on `cal.1960-08-11.africa-5` (65), `cal.1960-05-16.africa-2` (177) and `cal.1960-06.africa-3` (120). The Passed-over rows on C9 covering papers (66-67, 83 n.28, 85-86 n.29) hold. The outside-the-span rows hold as far as the pages I opened show.

## Dupes

`./bib dupes` on the patch: the high pairs are the patch's own entries of one day (June 23; June 28; May 16), each a different act, and `cal.1960-03-03.africa-8` against `cal.1960-03-03.africa-3`, the letter that appends the report: different acts. No duplicate. Chief Kuala Nashilongo's death (131) is already in the tree (`lists/cal/196003.yaml`, the Muala Nashilongo entry).

## The day's order

- June 23: `cal.1960-06-23.africa` (Goeiman at the office), then `-2` (the telephone), then `cal.1960-06.africa-3` (the assault, a month entry), then `-3`, `-4`, `-5`, `-6`, by the testimony, the basis in each note.
- June 24-26: `cal.1960-06-24.africa-3` after `-2`.
- May 16: `cal.1960-05-16.africa-6` after `cal.1960-01-23.africa-2`. The exchange and the house plan have no order in the record.

## Left unread, for the next batch

Printed pp. 112-117 (X12's), 167-175, 178-183 and 185 to the end, and petitions 58-60, 79 and 80 (pp. 188 on and 235 on), for swa-petitions-2. The Hansard columns, SR.128 and SR.141, and the *Windhoek Advertiser* issues are registered as witnesses, unread.

## Leads (unchanged from the reader's, with one addition)

- The year of the Hoachanas telephone exchange (177): the Committee's original or another copy (now on `cal.1960-05-16.africa-7`).
- The p. 184 Rehoboth Proclamation No. 9: year and issuer.
- The small house at Hoachanas, "in April" (176-177): the year.
- The date of the local Afrikaans paper enclosed with petition 48 (133-134). Three tree entries and this patch's two date it "June, after the 26th" or "June 24-26"; the paper's own issue would settle them.

## Disregarded under C1

Nothing in the assignment narrowed what is an entry. Its list of petitions "not yet entered" was stale (16, 17 and 20 were in the tree), and the reader held them up rather than re-entering them; that stands.
