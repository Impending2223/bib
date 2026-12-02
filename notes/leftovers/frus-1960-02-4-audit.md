# Audit of FRUS, Feb. 16–18, 1960, list 4 (patch 2026-12-02-frus-1960-02-4)

The audited patch is `inbox/2026-12-02-frus-1960-02-4.yaml`, rewritten in place. `./bib patch-check` shows 0 errors and 118 warnings, every one of them a duplicate flag or a "one event?" note between distinct entries of one day (below). Nothing is merged, built or committed.

## What was read

All 28 documents of `notes/frus-reading/1960-02-4.tsv`, whole, with their source notes and footnotes, from `sources/frus-text/1960-02.json.xz`; FRUS 1958–60, V, docs. 128 and 129 from the March file; VI, docs. 454 and 456, for the meetings they share with docs. 241 and 242; and the *Department of State Bulletin* of Mar. 7, 1960, on archive.org (Herter's Press Club address and the questions and answers, 354–61; Dillon's statement of Feb. 18, 380–88). Each line was checked word by word against its document, and every day the patch touches was read with the tree's entries, the ledger and the other open patches (lists 5 and 6, the wenjian patch, waiting-items-1).

## Counts

- The reader's patch: 78 ops (73 adds; primary ops on cal.1960-02.defense, cal.1960-02-17.cuba and cal.1960-02-12.defense-3; a check and a follows on cal.1960-02-17.cuba).
- Held as written: 13 adds. Held with only the note trimmed: 6 (the Joint Committee's trade parts).
- Corrected or rewritten: 54 adds, among them every line over about 100 words, now cut to roughly 100 (ruling 114).
- Struck: 3 ops. The primary on cal.1960-02-12.defense-3, whose line no longer holds the approval; the primary on cal.1960-02-17.cuba, since doc. 241 says only that 5412 matters were taken up and bears out nothing in that line; the check on the same entry's hour, which FRUS settles from the President's Appointment Book (VI, doc. 454 n.1). The follows on it now names the meeting's third item, which it comes after.
- Added: 24 entries, 5 edits on tree entries (four set `part_of`, one a `kind: correct`), 1 add-words, 1 names op, 1 follows op. The patch now holds 97 adds and 10 other ops.

## The points from the other audits

- (1) The primary on cal.1960-02-12.defense-3 is struck.
- (2) cal.1960-02-17.defense-6 duplicated the tree's cal.1960-02.defense. That entry is now dated Feb. 17 by an edit (`kind: correct`, settling "Check: the day"; Poole's Check kept), takes doc. 241 first and Gray's warning on 75 against 90 percent by add-words, and is a part of the Gray–Eisenhower meeting. defense-6 is now that meeting's parent (3:17–3:55 p.m. from the Appointment Book; both memoranda say 3 p.m.), with four parts: the Record of Actions (cal.1960-02.defense), retired officers and Taylor (defense-7), the arrangements for the two NSC meetings of Feb. 18 (new, cal.1960-02-17.transition-and-staff-nsc), and the 5412 matters (the tree's cal.1960-02-17.cuba, by an edit setting `part_of`).
- (3) Herter and Alphand, Feb. 16: a new parent, cal.1960-02-16.europe-and-the-alliance-france, with the tree's cal.1960-02-16.africa-algeria-morocco (by edit) and this patch's cal.1960-02-16.berlin-and-vienna-2 as its parts. No order is set between them: doc. 79's "on another matter" does not show which came first.
- (4) The legislative leaders, Feb. 16: a new parent, cal.1960-02-16.congress-2, 8:30–11:15 a.m., with the tree's foreign-aid-2 (IDA, by edit), this patch's foreign-aid-3 (mutual security, after the IDA by doc. 253) and trade (the GATT exchange, which falls inside the mutual security talk).
- (5) Durbrow's telegram and the special NSC meeting of Feb. 18: this patch keeps cal.1960-02-18.vietnam and cal.1960-02-18.testing. List 5 still adds cal.1960-02-18.vietnam-2 and cal.1960-02-18.testing-5 for the same two events; its audit is to fold them into these. Neither id is claimed in the ledger now, so `./bib new-id` offers them as free: I used vietnam-3 and testing-6 to -9 to keep clear of them.

## The main corrections

- Lines cut to about 100 words, the color and the asides out: Thompson and Kroll, Herter and Alphand, Kohler on the West Indies, the Joint Committee's first day, the Iran estimate, Harman's arms request and the Commission, McKillop at Tunis, the Kerala report, the SEATO Representatives, the Laos telegram, the special NSC meeting, CBW at the 435th, Kistiakowsky's memorandum, the Press Club address, the Herter–Eisenhower call, Ramsey, Cook, Neal and Ortiz de Zevallos, Meir, Hammarskjöld's meeting, NSC 6002/1 and the 437th meeting.
- Facts set right against the page: the Feb. 15 line credited Alphand with Herter's reasoning; the overflight and trucking notes were made at Ottawa, not Washington, and their footnotes are nn.15 and 16, not 16 and 17; Hammarskjöld's Feb. 17 entry carried the next day's meeting, and Reinhardt is not "of the U.S. Mission" in the record; the Gyani line is the UAR's notice, its comment the next day's; Nasser's request and the SEATO meeting are dated by their reports ("By Feb. 17"), and the SEATO entry loses the telegram's hour, which is not the meeting's; NSC 6002/1 is Secret, not Top Secret, and its entry is now Eisenhower's approval of Mar. 21 (Lay's transmittal memorandum); Mar. 17 drops a sentence the record does not give to Herter; Durbrow's telegram loses Thuận's plea, now an entry of its own; CINCPAC's message of Jan. 28 takes its hour from the date-time group (22:00Z) and Pearl Harbor; the Bourguiba speech of Jan. 25 is placed at Tunis, with a Check against the tree's entry of that day.
- "Made public:" struck from acts public at the time: Bourguiba's speeches of Jan. 25 and Feb. 5, the Lead and Zinc report of Feb. 19, Prado's return and broadcast, the Western plan of Mar. 16 and the UAR's letter to the Council.
- Notes: a FRUS document already entered in the tree is now a "See" link, not "To check" (Israel's note of Feb. 9, Lansdale's memorandum of Feb. 12, the State paper of Feb. 4, the JCS memorandum of Feb. 12, Herter's call to Gates); the communiqué is cited by its card, [[w.current-documents-1960]]; Names and `name:` tags matched to each line (Hamilton, Wahl, Riley, Miller, Berding, Irwin added; Ulbricht, Yariv and others dropped where the line no longer names them); a full stop after each parenthetical.
- Parents: the 435th NSC meeting now has four parts, the tree's cal.1960-02-18.cuba (Dulles on Cuba) joining by edit, after item 2; the Press Club address has six, two new (the other disarmament answers; Brazil's "wall of silence" and the Argentine submarine).

## Entries added (24)

cal.1960-01-25.latin-america-2 (NSC 6002); cal.1960-02-04.foreign-aid-2 (NSC Action 2185); cal.1960-02-16.congress-2 and cal.1960-02-16.europe-and-the-alliance-france (parents); cal.1960-02-16.middle-east-5 (Israel's boycott of the MAC meeting, doc. 124's subject); cal.1960-02-16.africa-3 (USOM Tunis acts, by Feb. 16); cal.1960-02-17.transition-and-staff-nsc (the meetings of Feb. 18); cal.1960-02-17.foreign-aid (Herter and Gates's first periodic report); cal.1960-02-17.cuba-7 (Smith asks Ramsey for a plan); cal.1960-02-18.foreign-aid-2 (Dillon before House Foreign Affairs, from doc. 254 n.2 and the Bulletin); cal.1960-02-18.latin-america-2 (the Joint Chiefs on NSC 6002); cal.1960-02-18.latin-america (Press Club part); cal.1960-02-18.testing-6 (Herter and Ormsby-Gore); testing-7 and -8 (Herter's refusal and the Science Advisory Committee's instruction, by Feb. 18); testing-9 (Press Club part); cal.1960-02-18.middle-east-4 (the UAR's letter to the Council) and -5 (Dixon's call after the meeting); cal.1960-02-18.vietnam-3 (Thuận's plea, by Feb. 18); cal.1960-02-18.latin-america-peru-2 (Ortiz de Zevallos and his father that morning) and -3 (his man brushed off by IPC, a few weeks before); cal.1960-02-24.latin-america-panama-2 (Dillon tells Herter, split from Knight and Merchant); cal.1960-03-11.latin-america-peru-2 (despatch 546); cal.1960-03-16.testing (the Western plan at Geneva).

## Order within the days (R25c)

New links: the MAC boycott before Harman's call; the UAR letter before Hammarskjöld's meeting, Dixon's call after it; Thuận's plea before Durbrow's telegram; the Ortiz de Zevallos family talk before Neal's call; Herter–Ormsby-Gore after the Press Club and before Cook; Ramsey's addendum after his memorandum; Herter's refusal, then the Committee's instruction, then Kistiakowsky's memorandum; Dillon's telegram after Knight and Merchant; Dulles on Cuba after item 2 of the 435th. Left open, the pages giving no order: the special NSC meeting and the 435th; Dillon's testimony and the 435th (he was "delayed on Capitol Hill" during item 2); Herter and Alphand's two matters; the Joint Committee's trade items and their day.

## Duplicate flags at the merge

Every flag patch-check prints is between distinct events (parents and their parts, separate acts of one day): settle each with `./bib resolve ID --take keep`. One to watch: cal.1960-01-25.africa-2 (Bourguiba at the AAPC) against the tree's cal.1960-01-25.africa (his Bizerte declaration); they may be one speech, and a Check says so. There are no ops on entries only another open patch adds.

## For the merger

- List 6 adds cal.1960-02-15.foreign-aid, the "Monday meeting" doc. 254 n.3 presumes; once it lands, cal.1960-02-18.foreign-aid can take "See [[cal.1960-02-15.foreign-aid]]" (patch-check refuses the link now).
- List 5's cal.1960-02-18.vietnam-2 and cal.1960-02-18.testing-5 fold into this patch's cal.1960-02-18.vietnam and cal.1960-02-18.testing (`./bib combine`, keeping this patch's).

## Waiting, and on what

- A card for *Documents on Disarmament, 1960*, which doc. 244 n.4 cites (68–71) for the Western plan of Mar. 16: the brief bars edits to `lists/`, so the work is named in a Check instead of a "To check" card.
- The March FRUS run: the 437th NSC meeting of Mar. 17 (items 2 and 3 not read here) should become a parent with cal.1960-03-17.latin-america as a part.
- Not entered, being copies of an entered act's record and not acts of their own (R38): the Department's summaries of the Alphand and Harman calls to Paris and Tel Aviv (telegrams 3435 and 613). Not entered as transmittals or covering notes (R18): Lay's memoranda sending NSC papers, the memoranda to holders of NSC 6002, Jones's letter of Mar. 18 sending the Kerala report to Bunker.
- Leads (no date in the source): Johnson's complaint about overseas spending that Eisenhower recalls on Feb. 16; Tunisia's approach to the EEC (Tunis airgram 260); IPC's position papers that Ortiz de Zevallos sent back; Cuba's latest reply on expropriations (Ramsey). Expected, not yet done on the page: Von Horn's report (U.N. Doc. S/4270), Canada's proclamation of the Telegraphs Act, "likely" Feb. 24.
- Open Checks the record could not settle: Rae's post; "CR 16th" (the meeting of Feb. 16, or the sixteenth); the day the UAR told Gyani; whether the MAC met Feb. 16 or 17; the hours of the NSC meetings and the Press Club address.
