# FRUS reading list 1966-06-3 (Sonnet reader), Dec. 23, 2026

Copy: the full text with footnotes, `readers/texts/1966-06-3.txt` (from `sources/frus-text/`); no page offset; cited by volume, document and footnote. Read whole: all 28 documents of `notes/frus-reading/1966-06-3.tsv` (XII 260, 60; XXIV 537, 538; XXVII 72; XXVIII 237; XXXIV 150, 151, 190, 48, 49; XVIII 298, 299, 300; IX 121; IV 155, 157; XV 153, 154; XXV 350, 351, 352; XXIX pt. 2, 70; XXIX pt. 1, 86; XXX 157, 158, 159; X 131).

Also read, outside the list, for units the documents recall: Public Papers, 1965, II, item 558 (Johnson, Oct. 7, 1965); 1966, I, item 274 (June 16, 1966); 1966, II, item 516 (Oct. 13, 1966), from `sources/ppp-text/`.

Patch: `inbox/2026-12-23-frus-1966-06-3-sonnet.yaml`. Witnesses: `inbox/witnesses/2026-12-23-frus-1966-06-3-sonnet.yaml`. FRUS documents have no card; no notes-coverage run.

## Cites held up (C29)

None of the 28 documents was cited before. Entries they were added to:

| entry | outcome |
|---|---|
| cal.1966-06-10.vietnam-air-war | the memoranda (XII 260, XXVII 72, XXIV 538) support SEATO and Rhodesia, not the oil strikes or the maritime strike; cited on those words only; their substance told in four parts |
| cal.1966-06-11.vietnam-air-war | IV 157 has the quoted words, in Morell's memorandum dated June 15, not June 11 (Gibbons); date kept, Check added |
| cal.1966-06-09.china-leadership-6 | XXX 158 gives the words of Chen Yi to Hopson without their date; joined with a Check |
| cal.1966-06-06.europe-and-the-alliance | the air squadrons' withdrawal added from XII 60 |

## Passed over (grounds C10)

The list was made document by document, footnotes and source notes included.

| doc | date | unit | ground |
|---|---|---|---|
| XII 260 n.2 | 1954 | the Manila treaty establishing SEATO | C10, outside the span |
| XXXIV 190 | 1958-59 | the companies' cuts in posted prices | C10, outside the span |
| XII 260, XXIV 538, XXVII 72 | June 20 | the memoranda approved in Rusk's office | C10, covering: the record's own approval |
| XXXIV 48, 49, 150; XVIII 298; XXV 350; XXIX pt. 1, 86; XXX 158 | various | drafting, clearance, approval of dispatch and repeats of telegrams and memoranda (named in the cites) | C10, covering |
| XXIX pt. 1, 86 n.1 | (June 21) | Koren sends the memorandum to Hughes, Denney and Evans | C10, covering |

Items the source does not date at all are under Leads. Units the documents only recall and the calendar already tells are recalled in a clause or not at all: the February 1966 NASA-State advance team (cal.1966-02-14.space), Rusk and Johnson with Eban, Feb. 9, 1966, Chen Yi's talk with the British chargé, May 31, 1965, Zhou's four points of Apr. 10, the OPEC founding of Sept. 1960, NIE 11-8-65 and 11-14-65, Chiang Ching-kuo's proposal of Sept. 22, 1965, William Bundy at Taipei in March 1966.

## Already told by another reader of this run

XVIII, doc. 298, recounts the Mar. 31 visit to Israeli installations; the frus-1966-05-1 Sonnet patch enters it (cal.1966-03-31.middle-east-dimona, from doc. 289, Mar. 31-Apr. 4). No second entry. After both merge, cal.1966-06-02.middle-east-dimona should take `follows:` it.

## Leads

### Sources not reached or records not found
- ELDO, without a date in XXXIV, doc. 48: the American permission for Britain to share Blue Streak technology; the licence of UDMH fuel; North American Aviation licensed for hydrogen-oxygen help; separation devices and ground facilities; the rumor Huigens reported (cal.1966-06-10.space-3). Look in the FRUS XXXIV space documents and NASA's histories.
- XVIII, doc. 298: the sites of the Mar. 31-Apr. 1 Dimona visit (cal.1966-03-31.middle-east-dimona-2).
- XV, doc. 153: McNamara's meeting with von Hassel (day); the Sonnet reader did not search McNamara's May 1966 talks.
- XV, doc. 153: Rusk with Erhard, June 9: the place (cal.1966-06-09.west-germany-5).
- XXX, doc. 159: Admiral Sharp's "recent temporary deployments" of F-100s and F-4s to Taiwan; the loss of an APD under tow; Congress's authorization of the destroyer loan.
- XXV, doc. 350: the $100 million commodity loan "announced by VP in Febr."; check Humphrey's announcement against cal.1966-02-10.south-asia-2 and after.

### Names to settle
- "Gardener" (IV, doc. 155, perhaps Gardiner); "Chadhury" (XXV, doc. 351, tagged chadhury-j-n; the spelling Chaudhuri to be checked); "Paliser" (XII, doc. 260, not named in any entry); "Major General Johnson" and "Ambassador Chow" (XXX, doc. 159); which General Harris (XXIX, pt. 2, doc. 70).

## Checked from the page, Dec. 23, 2026

Documents: all 28, each printed whole with `tools/daybook/frus_beside.py` beside the ops of both patches. Entries compared: 96 new entries and the add-words on entries already in. Entries corrected: 53. Entries added: 13 (parts split out of long or appended lines: britain-3, vietnam-3, africa-rhodesia-3, zambia-2, france-3, france-4, israel-3, vietnam-pacification-5, vietnam-air-war of June 1 (-2, -3, -4), china-foreign-2; and Morell's memorandum of June 15). Most add-words on the new entries were folded into their lines. The Haiku patch's four new entries were moved into this patch and their claims with them, so that each patch passes `patch-check` alone. cal.1966-06-13.france and cal.1966-06-16.west-germany, taken in the tree by another merge, are now france-4 and west-germany-4.

The graver faults:
- cal.1964.oil had the 1964 OPEC bargain backwards (the discount is what the companies were granted for expensing royalties).
- Words of Morell's June 15 memorandum stood on the June 11 entry.
- cal.1966-06-14.west-germany-3 read as if Rusk had denied an offset link; the page says only that he had not confirmed one.
- cal.1966-06-14.japan-3 said there was no military reason for F-105s near Tokyo and that they should move before 1970; the page says Tokyo is not clearly the best base and the Embassy asks for a study.
- cal.1966-06-10.africa-rhodesia-3 (then the one Rhodesia line) and cal.1966-06-10.vietnam-2 compressed Wilson's and Rusk's arguments past the page.
- cal.1966-06-10.foreign-aid had Interior wanting the report sent by the end of June; that date is when Rusk may receive it.
- cal.1966-06-15.space put Humphrey's question at the meeting; the paper was written to answer it.
