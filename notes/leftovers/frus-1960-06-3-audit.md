# FRUS June 10–16, 1960: the audit

Patch `inbox/2026-12-02-frus-1960-06-3.yaml`, audited against the pages of the 26 documents in `notes/frus-reading/1960-06-3.tsv`. `./bib patch-check` ends 0 errors, 202 warnings; every warning is a same-day, same-thread duplicate flag, judged below.

## Counts

- Ops checked: 83 (78 adds, 1 edit, 1 tag, and 3 ops on patch 06-1's `cal.1960-06-02.thailand`).
- Adds changed: 51. Unchanged: 24. Struck: 3. Renamed: 9 (below).
- Adds new: 75, each claimed in the ledger. The patch now holds 150 adds and 12 other ops.
- Other ops added: 7 (4 `primary`, 2 `add-words`, 1 `also`). The 3 ops on `cal.1960-06-02.thailand` were rewritten; the edit on `cal.1960-06-10.africa` keeps base 1894f145, which is still the tree's rev.
- Ledger: the 12 ids the patch no longer holds are released (the 3 struck, and the 9 old names of the renamed).

## What was changed, and why

- Lines cut to about 100 words where a record is rich, and document forms and numbers taken out of the lines into `n` (R8a, ruling 114).
- Thread: the reader put U.S. dealings with Diệm on `vietnam-diplomacy`, the thread of Hanoi and settlement talks. They are now on `vietnam` (U.S.–Diệm business) or `vietnam-saigon` (Saigon's own acts). Renamed: `cal.1960-06-11.vietnam-diplomacy` to `cal.1960-06-11.vietnam`; `-2` to `cal.1960-06-11.vietnam-2`; `cal.1960-05-27.vietnam-diplomacy` to `cal.1960-05-27.vietnam`; `cal.1960-05-19.vietnam-diplomacy` to `cal.1960-05-19.vietnam-4`; `cal.1960-06-10.vietnam-diplomacy-2` to `cal.1960-06-10.vietnam-5`; `cal.1960-05-25.vietnam-diplomacy` to `cal.1960-05-25.vietnam`; `cal.1960-06-08.vietnam-diplomacy` to `cal.1960-06-08.vietnam`; `cal.1960-06-15.vietnam-diplomacy-2` to `cal.1960-06-15.vietnam`; `cal.1960-06-15.vietnam-diplomacy-3` to `cal.1960-06-15.vietnam-2`.
- Struck, and split three ways: `cal.1960-06-10.vietnam-diplomacy` held three separate acts of June 10 (Diệm's talk with Ladejinsky; Ladejinsky's report to Durbrow; the French correspondent's question to Durbrow at a reception). They are now `cal.1960-06-10.vietnam-2`, `-3`, `-4` (R17).
- Struck as duplicates: `cal.1960-06-11.japan` (the same act as the tree's `cal.1960-06-11.transition-and-staff-nsc`, the President's approval of NSC 6008/1; doc. 175 and its matter now go on the tree entry by `add-words`, with `also: [japan]`); `cal.1960-06-06.cuba-3` (Bonsal's letter of June 6, the same as patch 06-2's `cal.1960-06-06.cuba-2`; doc. 530 goes there by `primary`).
- Seaton's letter of May 31 (`cal.1960-05-31.united-nations`) is to Herter, not Dillon, by doc. 433.
- The tidelands decision of May 31 is now `cal.1960-05-31.court`, *United States v. Louisiana*, 363 U.S. 1, with `also: [oil]`; "Made public" is taken off it, and off the Loi Fondamentale (`cal.1960-05-19.congo`): both were public acts.
- FRUS X, pt. 2, doc. 28: the Kohler memo of Feb. 14, 1961 and Rusk's of Mar. 13, 1961 that its notes date are entered (`cal.1961-02-14.antisubversion`, `cal.1961-03-13.antisubversion`).
- `cal.1960-06-20.japan-and-korea-treaty` keeps a Check on the day of MacArthur's planned call on Yoshida: n.4 gives "Friday June 15"; the Friday was June 17.
- `cal.1960-07.europe-and-the-alliance-2` (Bowie hired): the note says summer; `when: July` with "Check: the month".

## Ops on tree entries

- `cal.1960-06-11.transition-and-staff-nsc`: `add-words` (doc. 175: NSC Action 2240, the paragraph struck, the Ryukyus ruling) and `also: [japan]`.
- `cal.1960-06-19.japan-and-korea-far-east`: `add-words` after "Okinawa, June 19: demonstrators for reversion." (doc. 179 n.5, an hour longer at Okinawa).
- `cal.1960-02-11.testing`: `primary` on the first clause (doc. 568, the 4.75 threshold).
- `cal.1960-05-09.vietnam`: `primary` (doc. 174 n.1, the President's question to the NSC).
- `cal.1960-05-31.cuba`: `primary` (doc. 530 ¶2, Mann's call to Rubottom before the meeting in Anderson's office).

## Ops on entries only another open patch adds

- Patch 06-1, `cal.1960-06-02.thailand` (the SEATO Council at Washington): `primary` (doc. 63 of XVI), `add-words` at the end (the restricted session, with `text:` doc. 63), `names` (Nash, Serrano, Menzies, Thanat Khoman, Couve de Murville, Dillon, Qadir). `patch-check` accepts them. For 06-1's audit: that entry now joins the restricted session of the morning of June 2 to the closing session and communiqué, and the merged line will run long; the restricted session may be its own entry under R17.
- Patch 06-2, `cal.1960-06-06.cuba-2` (Bonsal's letter of June 6): `primary` (doc. 530).

## Held out for the merger, refused by `patch-check`

- Two ops on patch 06-1's `cal.1960-05-31.cuba-2`, which the ledger does not hold, so `patch-check` cannot test them. Add them once 06-1 is merged:
- `primary`, text: "FRUS 1958–60, VI, doc. 530 ¶2–3 (Rubottom to Bonsal, June 13: the meeting in Anderson's office on June 3; n.4: apparently May 31; Anderson makes a statement, and the companies agree not to go along with processing Russian crude)", linked to https://history.state.gov/historicaldocuments/frus1958-60v06/d530.
- `check`, text: "Check: Rubottom's letter of June 13 puts the meeting in Anderson's office on June 3; the editor reads it as the meeting of May 31."
- The coordinator adds: 06-1's `cal.1960-05-31.cuba-2` should also cite FRUS 1958–60, VI, doc. 523, and take `follows: cal.1960-05-31.cuba`.
- Two "See" links taken out because they point to entries only patch 06-2 adds: `See [[cal.1960-06-08.china]]` from the note of `cal.1960-06-11.china` (the Council's June 8 action on NSC 6007), and `See [[cal.1960-06-06.cuba-2]]` from the note of `cal.1960-06-13.cuba` (Bonsal's letter that Rubottom answers). The merger should put both back once 06-2 is in.

## Duplicate flags

- Distinct (`./bib resolve ID --take keep`), every flag among this patch's own entries: each `-N` is a separate act of the same day and thread (a talk and its report, a letter and the reply, the acts a document's notes date, "By" entries for acts the record reports undated).
- Distinct, against tree entries: `cal.1960-03.latin-america-4` (Moreira Salles to Upton) against the San José, Patiño and Artibonite entries of March; `cal.1960-05-02.europe-and-the-alliance-2` (Spaak on prices at Istanbul) against the Council session; `cal.1960-05-18.middle-east-2` (Douglas to Dillon on Israel's warning equipment) against Fulbright at Tel Aviv; `cal.1960-05-19.vietnam-4` (Durbrow to Thuần) against the Lansdale entries; `cal.1960-05-27.europe-and-the-alliance-turkey-2` (Menderes on the Korea brigade) against the coup and the Soviet U-2 complaint; `cal.1960-06-02.cambodia-2` (Cambodia's campaign against Thailand) against the Paris talks; `cal.1960-06-03.thailand-2` (Eisenhower and Menzies) against the OCB's Thailand plan; `cal.1960-06-04.europe-and-the-alliance-2` (Spaak's note on missiles) against the Department to Paris; `cal.1960-06-08.europe-and-the-alliance-2` (the Council on a "directorate") against the U.S. call on missiles; `cal.1960-06-10.africa-2` to `-5` (Diallo's ICA talks, his travel, Morrow at Conakry, the rice telegram) against the Dillon–Diallo meeting; the six `cal.1960-06-10.japan-and-korea-treaty` entries against Hagerty at Haneda; `cal.1960-06-12.japan-and-korea-far-east` (Dillon to MacArthur) against the President's departure; `cal.1960-06-15.europe-and-the-alliance-britain-2` and `-3` (Skybolt) against Luns and Lloyd; the eight `cal.1960-06-15.japan-and-korea-treaty` entries against the Zengakuren break-in; `cal.1960-06-15.testing-2` (Lloyd to Herter) and `-3` (Tsarapkin's hint) against Tsarapkin's proposal on devices.
- Distinct, against other open patches: patch 06-2's `cal.1960-06-10.vietnam` (Herter's Civil Guard message) against `cal.1960-06-10.vietnam-5`; patch 06-4's `cal.1960-06-05.cambodia` (the referendum) against `cal.1960-06-05.cambodia-2` (Free Khmer Radio); patch 06-4's `cal.1960-06-19.japan-and-korea-far-east-2` (the Ota meeting) against the tree's June 19 entry; this patch's `cal.1960-06-01.testing` (Herter and Lloyd on the test-ban talks) carries a Check on whether it was the three Foreign Ministers' disarmament talk of that evening, which patch 06-1 enters.
- True duplicates: none left in the patch; the two found are struck above.
- Patch 06-2's `cal.1960-05-18.united-nations` and `cal.1960-06-06.united-nations` already enter the approaches doc. 433 mentions.

## What was read

- All 26 documents, each page, with their notes: XIV 327, 102; XVIII 174, 175, 177, 178, 179, 180; I 173, 174; XIX 335; III microfiche 568, 569; V 290; V microfiche CH-38; VI 530, 531; VII pt. 1 258, 259; VII pt. 2 377; X pt. 2 28, 368; XIII 153; XVI 63; II 432, 433.
- `python3 tools/daybook/leaveouts.py` on the reader's note flagged one line: the OCB's consideration of the Turkey plan on May 25 (doc. 368 n.1). It is entered: `cal.1960-05-25.europe-and-the-alliance-turkey`, dated by doc. 368's note.

## What waits, and on what

- Waits for a Sonnet reader, then an Opus audit: FRUS 1958–60, X, pt. 2, doc. 364 (the OCB's Turkey plan of May 25, which doc. 368 cites); the record of `cal.1960-05-25.europe-and-the-alliance-turkey` rests on doc. 368's note until then.
- Waits for a Sonnet reader: the telegrams and records the documents cite but do not print, named in the entries' "To check": Tokyo 4129, 4114, 4046, 4178, 4230, 4231, 4149, 4324; 2952; Delto 11; Polto 2418, 2440, 2394; Topol 2493; Léopoldville 452, 460, 463; 2224; 3220, 3243, 3318; 971; circular 1002; the Supplement texts of docs. 175 and 180.
- The day order of June 10–16 is not yet set with `follows:`; where one of this patch's entries answers another of the same day, the merger may add it.

## Out by rule

- R1, before Jan. 1, 1960: the committee on Communist propaganda's creation, Aug. 21, 1959 (told in the line of the Kohler entry of 1961, where it is the memo's own matter); the Joint Chiefs' memo of Aug. 21, 1959; Technical Working Group Two (1959); Menzies's visit of December 1959; the Brazil policy of 1959; the Federal Reserve gold loan of 1959; the judgment on Israel's matériel of 1958.
- R18: Lord Hood's covering note to doc. 377, a transmittal and no act of its own.

## Disregarded under R0

- The survey's list of "entries that may record it", taken by the reader as a sign of coverage: each listed entry was checked against the page, and only those named above as the same act were treated so.
- The reader's note marking a document "partly read": every page of every document was read for this audit, and its events entered.
