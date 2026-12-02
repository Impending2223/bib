# Audit of FRUS, Mar. 8–12, 1960, list 2 (patch inbox/2026-12-02-frus-1960-03-2.yaml)

Opus audit, Dec. 2, 2026. I read all 28 documents of `notes/frus-reading/1960-03-2.tsv` again, whole, with their notes, from `sources/frus-text/1960-03.json.xz`, and with them FRUS 1958–60, III, microfiche supp., doc. 535 (Khrushchev's letter), VI, doc. 474 (the NSC on Cuba), XII, doc. 79 (the State–JCS meeting on CENTO) and I, docs. 111, 112 and 115 (the commando plan). I checked every line against its document, the tree's entries of each day, the ledger, and the open patches: March list 1 (2026-12-02-frus-1960-03-1.yaml) and February list 6, which was merged while I worked. List 3 had claimed ledger ids but written no patch. The patch now passes `./bib patch-check` with 0 errors and 57 warnings, all of them the merge's flags on distinct acts of one day and thread.

## Counts

- Ops read in: 51 (50 adds, 1 edit).
- Held, with corrections to wording, names, tags, times or notes: 43 adds and the edit.
- Struck: 6 adds. Three were duplicates of the Feb. 28 meeting, one was a duplicate of a tree entry, one a duplicate of an entry list 3 has claimed, and one was folded into another entry.
- Renamed: 1. The NSC parent cal.1960-03-10.defense is now cal.1960-03-10.transition-and-staff-nsc, filed under the NSC thread the way the tree files its NSC meetings.
- Added: 22 new entries, 1 edit of a tree entry, 1 `follows` removal, 1 `add-words`, 1 `check`.
- The patch now holds 65 adds and 70 ops.

## Struck

- cal.1960-03-08.testing, cal.1960-03-08.latin-america-panama and cal.1960-03-08.testing-2 (doc. 538). Herter and Goodpaster were with Eisenhower on the South American trip. The tree shows them together at Bariloche on Feb. 28 and at Santiago on Feb. 29. FRUS III, doc. 245 prints the same memorandum dated Feb. 28. The flags that Potter "had decided to fly ... on March first" were still to come. So the meeting was on Feb. 28, which settles the reader's Check. February list 6, now merged, has entered that meeting as cal.1960-02-28.testing and cal.1960-02-28.latin-america-panama, and both already cite doc. 538. Nothing of the reader's three entries is missing from them, so no op was needed. The tree's meeting is one entry with two matters, not a parent with parts. I left it as list 6's audit merged it; the session may want to split it under the parent-with-parts ruling.
- cal.1960-02-15.japan-and-korea-rhee (Cho dies). The tree already has this event as cal.1960-02-17.japan-and-korea-rhee-2, "By Feb. 17", with "Check: the day and the place". I turned the add into an `edit` (`kind: correct`) of that entry. It now reads Feb. 15, at Walter Reed, Washington, on doc. 288 n.1, and settles the Check. The edit also removes the link from cal.1960-02-17.japan-and-korea-rhee, since a link across two days is none.
- cal.1960-03-09.vietnam-3 (Diệm's order for the Commando Force, "By Mar. 9"). Doc. 115 dates the directive Feb. 24, and list 3 has claimed that event as cal.1960-02-24.vietnam-4, "Diem commando directive distributed". I kept list 3's entry, since it has the date of the record. The force's make-up from doc. 113 (10,000 men in seventy-five companies of 131, MAP-eligible for only about 6,000 spaces) moved into Williams's line, cal.1960-03-10.vietnam. The 4,500 volunteers stay in the Mar. 9 conversation. For the merger: once list 3 lands, cal.1960-03-10.vietnam might point back to cal.1960-02-24.vietnam-4.
- cal.1960-03-09.europe-and-the-alliance-federal-republic (telegram 1716). Dowling's telegram of Mar. 11 says 1716 "reflected" the conversation of Mar. 8, so 1716 and the Mar. 11 telegram report one conversation. I folded it into cal.1960-03-08.berlin-and-vienna-2. That entry keeps "Check: the day", since doc. 86 n.1 puts the conversation on Mar. 9.

## Main corrections

- Hold to about 100 words (ruling 114): 18 lines ran to 110–125 words. All are now under about 110, and most are near 100. The longest is Williams's telegram, which has many figures.
- Vietnamese names (CLAUDE.md, entries guide): Diệm, Thuận (the tree's form), Col. Khánh and Tây Ninh now have their diacritics. Diệm, Thuận and Khánh are now tagged. The reader had said they have no name entries, but they do.
- Names and tags: the reader listed 16 names as having no name entry. 11 of them have one, and are now tagged: Huertematte, Lychowski, Beale (W. T. M. Beale Jr.), Adair (Charles W. Adair Jr.), Johnson (Richard E.), Harr, Naim, Herzog (Yaacov), Manor, Douglas and Tuomioja. Persons not in `c` came out of the "Names:" lines. Ben Gurion is written as the tree writes him. Daud is tagged by the key the tree's Mar. 6 entry uses (daud-mohammed).
- The Saigon times: the reader's morning range was an hour off, at UTC+7. Saigon was then at UTC+8, so the range is now 22:00–04:00Z. Durbrow's telegram itself is timed 11 p.m. Saigon (15:00Z).
- cal.1960-03-03.soviet-union: the place moscow came out, since Khrushchev was abroad and the letter gives no place. The line is cut to its first sentence. March list 1 read the letter itself (doc. 535) and adds `primary` and `add-words` to this entry. Those words give the letter's substance and name Herter and Adenauer, so the "Names:" line and tags include them now. These are the only ops of another patch on an entry this patch adds. This patch must merge before list 1's ops on it can apply.
- cal.1960-03-10.testing: the reader's "To check: Goodpaster's memorandum" was doc. 540 itself. Doc. 246 n.1 quotes doc. 540 and points to the supplement. The To check is replaced by "Check: the memorandum's author". The "Made public" year is now 1996, from doc. 246. The NATO item now follows the item on Eisenhower's views on armaments, on the memorandum's "Finally".
- The NSC of Mar. 10: in the Libya part, the base's reach into the Middle East was Douglas's point, not Eisenhower's. The parent now says that Southeast Asia was taken up after Eisenhower and Dillon left (doc. 338). The link from Laos to Libya rests on that. Its links now name the volume.
- The State–JCS meeting of Mar. 11 had several matters, so it is now a parent (cal.1960-03-11.defense, 11:30 a.m., the Pentagon) with two parts: Cuba (doc. 476) and CENTO (doc. 79, new).
- Lines that pointed forward lost those pointers. Steeves's memorandum pointed to Mar. 15. Rubottom's brief pointed to Mar. 10.
- cal.1960-03-08.vietnam: the list of arguments was Durbrow's, not Williams's, so the line now says only what the record gives. Its Check of the day came out, since Durbrow gives "March 8th".
- cal.1960-03-08.south-asia: the "last talk" is the tree's cal.1960-03-06.south-asia. Daud's plea for aid goes into that entry by `add-words`, and the Mar. 8 line is now Byroade's telegram, pointing back.
- The tree's cal.1960-03-10.cuba: the `edit` sets `part_of` to the renamed parent. The note's "To check: Rubottom to Herter, Mar. 9, 1960, FRUS 1958–60, VI, 829" is replaced by a pointer to cal.1960-03-09.cuba-2, which enters that memorandum (base 0264d768).
- The tree's cal.1960-03-02.cuba (JCSM-72-60, Mar. 2): a `check` op records that Cresap dates the Chiefs' plan Mar. 1.
- Every note now has its full stop before "Made public:".

## Added (22)

- From doc. 539: cal.1960-03-08.soviet-union-2. After Menshikov leaves, Goodpaster tells Davis to have the Department hold the letter closely.
- From doc. 540: cal.1960-03-09.testing. The Soviets at Geneva tie their IAEA safeguards duty to a test suspension ("yesterday").
- From doc. 394: cal.1960-02-19.united-nations. Herter and Magnuson by telephone.
- From doc. 96 n.1: cal.1960-03-02.trade. The Polish Embassy presses the Department for MFN. Its record is not printed.
- From doc. 114: cal.1960-03-09.vietnam-4 (Thuận urges more coastal patrol craft, "a few days before") and cal.1960-03-10.vietnam-3 (Durbrow's telegram, 11 p.m., and its own comments).
- From doc. 78: cal.1960-03-05.middle-east-2 (London reports the Foreign Office's view, "last week") and cal.1960-03-10.middle-east-8 (the British Counselor to Jones).
- From docs. 476 and 79: cal.1960-03-11.defense (the parent), cal.1960-03-11.middle-east-2 (CENTO), cal.1960-02-29.cuba (the Embassy's report of Feb. 29), cal.1960-03-11.cuba-3 (the Alsop column of the day) and cal.1960-03-11.latin-america (Burke with Ecuador's Defense Minister, "early this week").
- From doc. 475: cal.1960-03-08.cuba-2 (Gerard Smith's memorandum, n.7), cal.1960-03-10.cuba-4 (Mau to Lamberty, n.7), and cal.1960-03-10.cuba-3 (the urgent review of the SNIE, "By Mar. 10").
- From doc. 57: cal.1960-02-10.laos (the OCB's special report on NSC 5809). Its text is in the microfiche supplement, not read.
- From doc. 332: cal.1960-03-08.laos-3 (the King accepts Nehru's invitation, "By Mar. 8").
- From doc. 288: cal.1960-01-19.japan-and-korea-rhee (the Army surgeons' finding, telegram 523), cal.1960-03-06.japan-and-korea-rhee (students kept at school on "last Sunday", Check: the day and the city) and cal.1960-03-08.japan-and-korea-rhee (the police posters against Chang Myon).
- The NSC parent under its new id, cal.1960-03-10.transition-and-staff-nsc. It replaces cal.1960-03-10.defense and is counted with the renaming above.

## Duplicate flags at the merge

All 25 "a duplicate of ...?" flags are distinct acts. Each takes `./bib resolve ID --take keep`: the parts of one meeting, separate papers of one day, and cal.1960-03.testing (the Bear Mountain conference, a different event). None is a true duplicate.

## What was read, and what waits

- Not read, behind "To check:": telegrams 523, 551, 575 and 695 (Seoul); telegram 1716 (Bonn); the Polish memorandum of Mar. 2; the Feb. 19 Herter–Magnuson memorandum; Dillon's memorandum of Mar. 4; the OCB report of Feb. 10; London's report on CENTO; the Embassy at Havana's report of Feb. 29; the Alsop column of Mar. 11.
- Left to the readers of Mar. 13–17: the dated acts that docs. 338 and 57 give only in notes for Mar. 15. These are NSC 6004/1 approved and circulated, Lay's memorandum to Gates and Herter, and Eisenhower's approval of NSC Action No. 2193. Doc. 339, NSC 6004/1 of Mar. 15, is in their run.
- Leads, since the record gives no date: the ROKCIC plan to sway the military vote; the Assembly re-elections of the past half year; General White's suggestion of instructors from Okinawa (list 3 has White's audience of Feb. 23); Green of Canada's caution on Norstad's plan; the last Adenauer–de Gaulle meeting on a limited inspection area.
- R0: nothing in the brief narrowed what is an entry, so nothing was disregarded.
