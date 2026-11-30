# Audit of the patch frus-1960-07d (FRUS documents of July 22–31, 1960)

Patch: `inbox/2026-11-29-frus-1960-07d.yaml`. Brief: `notes/briefs/frus-1960-07d-audit.md`. After the audit, `./bib patch-check` gives 0 errors and 256 warnings. All the warnings are "one event?" or possible-duplicate notices (see below). Nothing was merged, built, committed or pushed, and nothing in `lists/` or `sources/` was edited.

## What was read

I read all 53 documents on `notes/frus-reading/1960-07d.tsv` in `sources/frus-text/` (1960-07), with their source notes and footnotes. I also read these documents the notes point to: FRUS 1958–60, XIII, docs. 157 and 158; and the July and August texts that name Rambouillet (VII, pt. 1, doc. 119; VII, pt. 2, docs. 192, 195 and 197; IX, doc. 204). For every add, I checked the calendar's entries of its day, in the tree, in the ledger and in the patch frus-1960-07c. I did not read any document that a note only names and the series does not hold. Those stay behind "To check:".

## The ops, in numbers

- The reader's patch had 163 ops: 152 adds, 6 primary, 4 add-words and 1 edit. Every one was checked against its page.
- 43 ops were right as written. Their only change is a full stop, put back before "To check:", "See" and "Names:" (about 120 notes ran these sentences together).
- 119 ops were corrected, by the kinds of fault listed below.
- One add was moved to another date. The Rambouillet meeting was dated July 20–30. It is now `cal.1960-07-29.europe-and-the-alliance-france`, July 29–30. The editorial note (VII, pt. 1, doc. 120) prints "July 20–30", but docs. 119 n.4 and VII, pt. 2, doc. 192 n.4 both give July 29–30. The old id's claim was dropped from the ledger.
- No op was struck.
- New: 68 adds, each claimed in the ledger first. Also 1 edit (`part_of` on 07c's Iran item), 10 primary ops, 4 check ops and 3 follows ops on entries already in the tree or in this patch, and 6 place-key ops (dhahran, idlewild, cojimar, coban, quemoy, montebello).

## What was corrected, by kind

- Names and tags. Many persons named in `c` who have name entries were left untagged: Heath, Hawkins, McGehee, Schwinn, Peres, Barco, Canup, McIlvaine, Ferguson, Dadzie, Quaison-Sackey, Barnes, Dearborn, Yamada, Kosaka, Takasaki, Ishii, Matthews, Green, Wigglesworth, Heathcoat-Amory, Gore-Booth, Majali, Kocher, Talhouni, Abdul Rahman, Hickerson, Sebald, Waugh, B. K. Nehru, Stewart, Kalijarvi, Alejos, Lange, Willis, Reinhardt, Reid, Sherer, Zhukov, Vinogradov, Menshikov, Türkeş, Williams, Anderson, Boggs and others. Tags for persons not in the line were taken out (for example Meyer, Merchant, Mikoyan and Kohler where the line does not name them). "Diem" is now "Diệm", and in Names "Ngô Đình Diệm".
- Facts against the page:
  - Reinhardt's letter is from Cairo, not Tel Aviv; he was Ambassador to the UAR.
  - Telegram 279 is McIlvaine's report of his talk with Hammarskjöld, not a telegram from Hammarskjöld.
  - Burke's warning at the 453d meeting was of Communist "strong-arm squads", not Soviet agents.
  - Cordier told USUN that he had told Patterson, New York's official host, that no city hospitality was needed.
  - The Dillon–Waugh call is in n.4 of XV, doc. 263, not n.5.
  - The Gumma election is placed at Maebashi, the prefecture's seat, not Tokyo.
  - Dearborn's telegram is placed at Ciudad Trujillo (key santo-domingo).
  - The attempted takeover at Cobán is placed there.
  - The Montebello conversation is placed at Montebello.
  - Places the record does not give were taken out: the Aug. 3 approval, the Group of Four report, López Mateos's proposal, and the Belgian pullback.
- One act, one entry (R17, R25b). Entries that held several acts were split:
  - the Saudi telegrams of July 15–18 and of July 20;
  - Cordier and Wieschhoff, July 23;
  - Dadzie's call (July 23) and Quaison-Sackey at the airport (July 24);
  - the Soviet party in Léopoldville and the Soviet push for direct communications;
  - Harada with MacArthur and Harada with Ikeda;
  - Amoedo with Olivares, Amoedo with Castro, and Bonsal's report of it;
  - Warren on the retirement plan, Warren on the trials, and his telegram of July 25;
  - Rahman's call and the six acts about it that telegram 94 reports;
  - B. K. Nehru at the Export-Import Bank and State's telegram 245;
  - Herter's letter of July 1 and Gates's reply;
  - Willauer's letters of March 8 and 22;
  - Willauer's departure from San José on April 21, his talks in Washington, and his return on May 3 (the reader had one entry for April 21–May 3);
  - Lange's protest to the Ambassador and his statement in the Storting;
  - McGarr's consultations at State and Anderson's letter about them;
  - the Sofia Legation's opening and the Bulgarian approaches.
- Substance left out of `c` was added from the page (R33b):
  - the 453d meeting, in its Congo, readiness and OAS items;
  - Eaton on France and on enlarging the Ten-Nation Committee;
  - Smith's conclusions on nuclear weapons;
  - Chen Cheng on the retirement of ineffectives;
  - the unconfirmed report of UAR troops moving into Sinai;
  - Lodge's call to Herter after seeing Lumumba.
- The 1964–68 CIA briefing was the only source for the NSC's Congo item. FRUS 1958–60, XIV, doc. 148 (Boggs's memorandum of discussion) is now cited first on it.
- Times. Every `time` was checked against its zone's offset for 1960 (zoneinfo); all were right. The July 28 lunch now has a midday range, not `ok:fields-time`. The New Rochelle lunch is now "workday midday", not afternoon. The new entries for Warren's telegram 157, Drumright's telegram 54 and State's telegram 245 carry the telegrams' hours.
- The Rambouillet entry is now dated July 29–30, from FRUS 1958–60, VII, pt. 1, doc. 119 n.4 and VII, pt. 2, doc. 192 n.4. Doc. 192 n.4 also cites Polto 239 from Paris, Aug. 5. That telegram is now behind "To check:".

## Events entered that the reader missed (task 3)

- Jidda telegram 56 and Dhahran telegram 52, both on the coup plot; their texts are not declassified.
- From USUN telegram 210: the telegram itself, at 1 a.m. July 25.
- From the CIA briefing of July 25: Nkrumah's declaration; the report of Lumumba's planned visit to the USSR; and the advance mission's word on Lumumba to the African group.
- In Japan: Kosaka's study of the Calcutta agreement; Takasaki's renewed invitation to Mikoyan; Ikeda against the vice ministers' trip to Moscow.
- Vienna telegram 158; Herter's talk with Eisenhower on the offer of good offices; Herter's note to Green.
- From the Latin American documents:
  - Eliot's flight to Newfoundland, and Ramsey's invitation to the July 24 meeting;
  - Lemus's memorandum of June 8, and the USOM Director's talk with López Ayala;
  - for Guatemala: Rubottom's memorandum of July 5, the ICA loans of February and June, the IMF standby, Ydígoras's message to Mallory, Alejos's remark, the Export-Import Bank's request for data, and the strikes of January and June;
  - Stewart's roundups of July 15 and 22, and Echandi's support for the Peruvian initiative;
  - Willauer's March 8 letter and his plan, agreed with Echandi after March 28.
- From INR 8311: Herter's speech of April 4, the Western foreign ministers of April 12–14, Dillon's speech of April 20, Nixon's speech of April 23, Khrushchev at Baku on April 25, Menshikov's soundings, Hongqi of March 30, Khrushchev at the Czechoslovak Embassy on May 9, and the press and protest meetings of May 13.
- Also: the Vientiane despatch of July 27, the Internal Security Committee's study (late June), and Brown's appointment on July 5; Drumright's telegram 54; Oslo despatch 19; and the two Bulgarian items.

## INR 8311 against the tree

The report dates many events. Each one was looked up in the tree. Where the tree has the event, the report is now cited on it by a primary op: May 1–3, May 5–7, May 9–11, May 11, May 14, May 15–17, Khrushchev in France, de Gaulle's state visit, and "Long Live Leninism". Two check ops note where the report gives another date. For "Long Live Leninism" it gives Red Flag of April 19; the tree gives April 16. For de Gaulle's tour of the United States and Canada it gives April 22–29; the tree's entry runs April 22–26. Where the tree lacks the event, it is entered (the list above).

## Other variants recorded

- `cal.1960-07-12.canada`: the tree places the joint-defense meeting at Ottawa; FRUS 1958–60, II, doc. 143 n.2 places it at Montebello, Quebec. Recorded as a primary op on the place and a Check.
- `cal.1960-07-01.soviet-union`: FRUS 1958–60, VII, pt. 2, doc. 301 n.8 dates the RB-47's shooting down July 11; the tree has July 1. Recorded as a Check.

## The day's order (R25c)

New links:
- the July 23 Congo sequence: Wieschhoff after Cordier, and the call to Ferguson after both;
- the July 24 lunch;
- Harada with Ikeda after his morning call on MacArthur;
- Olivares before Castro;
- Warren on the trials after his presentation;
- Rahman: the U.S. assurance after his acceptance of the invitation;
- telegram 245 after Nehru's talks;
- Anderson's letter after McGarr's consultations;
- Ramsey's invitation before the July 24 meeting;
- Eliot's flight after the task force's paper;
- State's July 26 telegram after Dhahran 52;
- the 453d meeting's items in their agenda order (1, 2, 3).

The two July 27 Hawk entries now have a link. Herter's approval of Merchant's memorandum against the Hawks (`cal.1960-07-27.middle-east`) follows the meeting (`cal.1960-07-27.middle-east-3`). The basis is the record of the meeting, doc. 161: Herter opens for selling the Hawks and the meeting concludes against. Pairs left unlinked, with the pages read: on July 25, Lumumba at the UN lunch and the 453d meeting (docs. 147 and 148: Herter's "after being entertained by the UN at lunch today" gives no order); on July 28, the Herter–Green call and the "By July 28" talk with Eisenhower and note to Green (doc. 568: those two may be of earlier days); on May 13, Lange's protest and his Storting statement (doc. 301: the protest may be of an earlier day).

## Ops on entries that patch frus-1960-07c added

While this audit ran, frus-1960-07c was merged (commit a4c6a4d), so its entries are now in the tree. The ops on them are `primary` and `add-words` on `cal.1960-07-25.transition-and-staff-nsc`, and `primary` on `cal.1960-07-21.vietnam`. Both carry NSC 6012 (XVI, doc. 65), which was checked against its page. patch-check now tests these ops against the tree, and they pass. 07c's `cal.1960-07-25.middle-east` (Dulles on Iran at the 453d meeting) is an item of this patch's parent meeting. An `edit` (base e1bf62fe, read after 07c's merge) now sets its `part_of: cal.1960-07-25.transition-and-staff-nsc-2`. The parent's note cites XII, doc. 295 for the Iran item. No other event is entered in both patches. The 07c entries of these days (the Tehran telegram of July 27, the Philippine air talks of July 25, Korea of July 22 and 29) are distinct events.

## Duplicate flags for the merge

Every possible-duplicate notice patch-check prints for this patch pairs entries of one thread and day that record different acts. Each of these was read against the tree, the ledger and 07c. The merge should settle all of them with `--take keep`. One pair deserves a word. `cal.1960-07-25.transition-and-staff-nsc-2` (the 453d meeting) and 07c's `cal.1960-07-25.transition-and-staff-nsc` (the approval of the July 21 actions) are distinct acts: keep both. None of the flags is a true duplicate.

## What waits, and on what

- The records the notes name and the series does not hold: the Central Files telegrams and despatches, the OAP and ARA files, the Bulletin texts, and *Current Documents*. They stand behind "To check:".
- INR 8311 speaks of Lippmann and other columnists in the winter of 1959–60. That season runs across the span's opening, Jan. 6, 1960, and the house form for its date and its intercalary day is not settled. It is not entered; the question goes to the merger.
- Three acts are not entered because the pages give them no date and no report date of their own: de Gaulle's later talks with the Benelux and Italian ministers, after July 30; the approval noted on Stewart's memorandum of July 26; and Leddy's marginal note on Achilles's memorandum.
- Sparkman's visit to Tokyo, due July 29, is not entered: doc. 194 gives only the plan.

## Disregarded under R0

Nothing in the audit brief narrowed what is an entry. The reader's own note said that most of INR 8311's dated events "were not searched against the tree"; they now are.
