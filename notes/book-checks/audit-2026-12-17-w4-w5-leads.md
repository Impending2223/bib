# Audit of `inbox/2026-12-17-w4-w5-leads.yaml` (W4/W5 leads: Macmillan, Waging Peace, Pfeiffer III, the Public Papers of Jan. 18, 1961)

Claude (Opus), auditor, Dec. 18, 2026. Brief: `rules/briefs/auditor.md`. Reader's book-check files: `macmillan-pointing-the-way-1959.md`, `eisenhower-white-house-years.md`, `pfeiffer-official-history-of-the.md`, `public-papers-1960-61-jan-18-1961.md`; witnesses `inbox/witnesses/2026-12-17-w4-w5-leads.yaml`.

Tokens: about 260,000 (estimate). Ops checked: all 120 of the reader's (110 adds, 10 additive ops). The patch now has 135 ops.

## Pages opened (all on the page images unless said)

- Macmillan, *Pointing the Way* (Drive copy; printed = PDF - 32, held on every page): 285-307, 313-317; the front matter's list of events and list of illustrations in the text layer only. The reader had read 285-305 in the text layer alone; every op on them is now checked on the image.
- Eisenhower, *Waging Peace* (printed = PDF - 70): 532-33.
- Pfeiffer, III (printed = PDF - 12): 251, 252; the notes at 383.
- Public Papers 1960-61 (govinfo PDF, printed + 52): 1040-1063, every page (the reader had only the series' OCR text).
- Federal Register, 26 F.R. 507-511 (Jan. 20, 1961) and 639 (Jan. 24, 1961).
- FRUS 1958-60, VI, doc. 495; III, doc. 94; IX, doc. 258 (the series' local text).

Copies deleted when done.

## Faults, by kind (op, page)

**C7, one act to an entry; sittings (9).**
1. `cal.1960-09-07.africa-8` (288): Sandys's conference with Nkrumah folded into his report. Split: new `cal.1960-09-07.africa-9`, the conference, at Accra; the report follows it.
2. `cal.1960-11-16.africa-4` (293): the Tunku's visit and Macmillan's diary of it, a comment written afterward, in one line. Split: new `cal.1960-11-16.africa-7`, the diary.
3. `cal.1960-11.africa-2` (294): the consultation with the Commonwealth Secretary folded into the call to Diefenbaker. Split: new `cal.1960-11.africa-4`; the letter `-3` now follows both.
4. `cal.1961-03-15.africa-3` (299): the plan and the final talk alone with Verwoerd in one line. Split: new `cal.1961-03-15.africa-6`, the talk; the communiqué `-4` follows the talk.
5. `cal.1960-04-01.european-community-2` (315): the *Washington Post* printing, the *New York Times* printing and the Commons questions in one line. Split: new `-4` (the *Times*) and `-5` (the questions). Gaitskell `-3` now follows the questions ("then asked").
6. `cal.1960-10.africa-5` (292): Macmillan's earlier agreement to canvass the Prime Ministers on Cyprus was carried in Verwoerd's line. Split: new `cal.1960.africa-4`.
7. `cal.1961-03-22.africa-3` (302-03): Hailsham's speech is a speech at the Lords sitting, not an entry after it. Now `part_of` `cal.1961-03-22.africa-2`. A part cannot follow its own sitting, so the `follows` link was dropped.
8. `cal.1961-03-22.africa-5` (303-05): the same for Macmillan's speech, now `part_of` the Commons sitting `cal.1961-03-22.africa-4`.
9. Not mended, left to the merger: `cal.1961-01-18.transition-and-staff-3` (Pub. Papers 1040-50). The 20 parts now repeat nearly every clause of the sitting's own line. C7 wants that line cut down to the rest of the conference with the parts named. The cut must keep its src rows and the Keesing's Check, and the reader handed it on.

**C8, the record's substance (4).**
1. `cal.1961-01-17.economy`, EO 10906 (26 F.R. 508): the line said the order superseded EO 10738 "as to inspection by State and Federal establishments". The order supersedes it only for inspection by State tax officials of estate and gift-tax returns. Corrected. The reader's "last words not read" is dropped, because the words are now read.
2. `cal.1961-01-18.conservation`, EO 10913 (510-11): the line gave sections 1-3 only. Sections 4 (coordination with Interior, the Army and TVA, and joint plans in watersheds over 250,000 acres) and 5 (fish and wildlife) are added.
3. `cal.1961-01-18.conservation-2`, Proclamation 3391 (639): the reader called the monument's extent (Cumberland to the Seneca aqueduct) unread; it is legible, and is now in the line.
4. The `add-words` on `cal.1961-01-18.economy` (Pub. Papers 1052): "borrow long-term above the existing ceiling" misstated the ceiling, which is a 4¼ percent interest ceiling. "A higher highway fuel tax" now gives the figure, 4½ cents. Both corrected.

**C14, fields (3).**
1. `cal.1961-03-15.africa-2` (299, "on the afternoon of the third day"): `time_range` set (afternoon, Europe/London).
2. `cal.1961-03-15.africa-4` (300, the communiqué's "this evening"): `time_range` set (evening).
3. `cal.1960-08.africa-7` (287, "later in the same month"): `when` "Aug., late" changed to "Aug., after the 2nd" (`at: after 1960-08-02`), with `follows` the first message to Menzies.

**C20/C24, the record first; "To check" (1).** `cal.1961-01-18.cuba-4`: the Public Papers (1059-60) were read but stayed behind "To check:" while an `add-words` cited them for the new words only. The `add-words` is replaced by an `edit` (base ce6949b1, kind expand) that puts the Papers first for the whole line and drops the stale "To check:".

**C25, what a source stands for (1).** The `src` op on `cal.1960-03-17.cuba` tied *Waging Peace* 533 to "a paramilitary force trained outside, eight months to form." The page gives the order of Mar. 17 to train exiles "mainly in Guatemala", but not the eight months. The row now names the date alone.

**C30, witnesses (4).**
1. The `variant` on `cal.1960-04-01.cuba-bay-of-pigs` was struck. FRUS VI doc. 495 records a different meeting (the 439th NSC, Washington), so it is no witness of the Miami briefing. Its "reads" was a paraphrase, not the witness's words, and it differed on no part of the line. The two Checks carry the question.
2. Witness row `x.1960-08-02.macmillan-to-verwoerd-aug-2` said Macmillan's message went "through the South African High Commissioner". It was Verwoerd's message that came that way (286). Corrected.
3. The file's comment on people rows named keys that do not exist (romagna-jack, astor-gavin, salisbury-marquess-of ...). Corrected.
4. Witnesses missing for pages cited, now added as rows and edges: Macmillan's diary of Mar. 13, 1960 (313), Sandys's report from Accra (288), and the Hansard texts Macmillan quotes (300, 302, 302-03, 303-05). The Mar. 28 diary's edge is now at 313, 315.

**C12, names (1).** `lord-salisbury` (a new row in `sources/people.yaml`) is the FRUS person `salisbury-robert-a-j-g`. The three entries now carry that tag, with `ok:name-untagged`, because the name table still maps "Lord Salisbury" to the new row. The merger should fold the row (`./bib` names) or add the form.

**C22/C2, pinpoints (2).**
1. `cal.1960.europe-and-the-alliance-3`: the credit to the London Express News and Feature Services was cited to 314. It is in the list of illustrations, not on the plate's page. The note now says so.
2. `cal.1961-03-08.africa-2`: "see above, 175-76" read as a pinpoint to pages nobody read. It now reads as Macmillan's own cross-reference.

**C7, comparison with the tree (1).** `cal.1960-07.africa` (285) was not compared with `cal.1960-07-04.africa-2`, the Commons debate of July 4 that quotes Verwoerd's claim. A note now links the two, and the claim is dated by July 4.

**C31/C9, items passed over without a row or on a ground C9 does not give (9).**
- *Waging Peace* 533 n.19: the row "Feb. 1959, an earlier Latin American trip" misdescribes the item, which is the U.S. proposals to the OAS Committee of Twenty-One. The note's Caracas (1954) and Santiago (1959) declarations had no rows. All of these are outside the span, so the rows are corrected here and nothing is entered.
- Macmillan items now entered:
  - Pressure in other countries to boycott South African goods (285): `cal.1960-07-13.africa-6`.
  - Macmillan's holiday on the grouse moors, a public figure's life off the job, C5 (288): `cal.1960-09-08.britain`. Louw's visit now follows it, and Astor's entertaining of Louw is in that line.
  - Macmillan's "recent discussions" with Commonwealth colleagues (295): `cal.1960-11.africa-5`.
  - The Rhodesian crisis, first and second stages, and the sterling crisis (298): `cal.1961-03-21.africa-rhodesia`, `-2` and `cal.1961-03-21.britain`. The reader's row passed them over as "cited in" the diary's entry, a mention C9 does not allow as a ground.
  - The newspaper agitation against "re-admitting" South Africa (298): `cal.1961-03-24.africa-3`.
  - 306: the row "no event; no date (C9)" gave no ground C9 allows. Macmillan's retrospect is gloss (C15), and an `edit` (base c002da41) adds it to the Key West entry `cal.1961-03-26.laos`.
- Public Papers 1046: Eisenhower's evening with the White House "regulars", about seventy reporters, "the other evening". Entered as `cal.1961-01-18.press-and-broadcasting-6` (By Jan. 18, Check: the day).

**Counts.** C7 9 (8 mended), C8 4, C14 3, C20/C24 1, C25 1, C30 4, C12 1, C22/C2 2, C7 comparison 1, C31/C9 9. Total 35. Tags, places and threads: all 66 Macmillan adds were checked because two faults turned up (the Salisbury key, and eight subject places that were left as warnings). The eight are now tagged `ok:fields-place`: Suez, Salisbury, Washington ×3, Berlin, Paris ×2, each a subject and not the scene.

## Held up

- Pfeiffer 251-52 and 383 (n.9): the day, Apr. 1, 1960, is held. The Checks on both Apr. 1 entries are held: no hour anywhere, and FRUS docs. 94, 258 and 495 print the participants' paragraph only as an editors' bracket.
- Every other Public Papers part and citation was checked against its page.
- The Federal Register texts of EOs 10907-10912 and Proclamation 3390 hold.
- The Macmillan lines not named above hold on the images.

## Entries added by the audit

15 adds, each claimed in the ledger, plus two edits (`cal.1961-01-18.cuba-4`; the gloss on `cal.1961-03-26.laos`).

## Day order

- Mar. 15, 1961: afternoon conclusion, then the plan, then the talk alone, then the evening communiqué, each linked.
- Apr. 1, 1960: *Post*, then *Times*, then questions, then Gaitskell.
- Nov. 16-, 1960: message, then consultation and call, then letter.
- Sept. 7-8, 1960: conference, then report; holiday, then Louw's visit.
- Jan. 18, 1961: the parts are in printed order. The Medal ceremony has no hour.

## Left unread, for the next batch

- Macmillan 307: read here only to judge the lead. It holds dated items that no one has entered:
  - Macmillan in New York for the UN watches the first Kennedy-Nixon debate (Sept. 26, 1960), and later that evening talks of it in Eisenhower's suite in the same hotel.
  - His letter to the Foreign Secretary of Nov. 9, 1960.
  - An earlier talk with Caccia.
  - Kennedy's remark to him "later on", which the reader rightly left a lead, with no year.
- Macmillan 308-312 and 1-284.
- Public Papers items of Jan. 15-17 and 19 on.
- Keesing's 17979-80 (no copy).
- Bradshaw (no source).
- Hansard for Mar. 16 and 22-23, 1961.
- Esterline's memorandum of Apr. 8, 1960.

## For the merger

- The sitting's line (C7, item 9 above).
- The `lord-salisbury` row.
- `cal.1960-03-28.european-community`'s note still says the diary passage "runs on to 314, not read". 314 is the Vicky plate, and the passage ends on 315.
- `cal.1961-01-17.oil` cites the Jan. 18 statement, which is now an entry of its own (`cal.1961-01-18.oil`).

## Disregarded under C1

Nothing.
