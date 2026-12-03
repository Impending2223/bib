# FRUS, June 16–22, 1960: the audit of patch frus-1960-06-4

Patch: `inbox/2026-12-02-frus-1960-06-4.yaml`. Audited Dec. 2, 2026, against the 26 documents as printed in `sources/frus-text/1960-06.json.xz`, every page read whole, notes included. `./bib patch-check`: 0 errors, 296 warnings. Every id the patch adds is claimed in the ledger, and every claim it holds is used.

## Counts

- The reader's ops checked: 49 (42 adds, 6 `primary`, 1 `check`).
- Struck: 2 adds, their claims released. `cal.1960-06-22.defense` (item 1 of the 448th NSC meeting): struck as settled with the list 5 audit, which enters it as a part of its parent from doc. 255. `cal.1960-09-05.africa-algeria-morocco` (de Gaulle on Algeria, Sept. 5): already in the tree as part of de Gaulle's news conference, `cal.1960-09-05.europe-and-the-alliance-france`; it is now an `add-words` op there (with an `also` op for the Algeria thread and a `to-check` op for *Current Documents, 1960*, 516).
- Changed: all 40 adds kept, and the `primary` op on June 14 (its text shortened). The 5 other `primary` ops and the `check` op on the Algeria entries stand as written.
- Added: 158 new entries, and 6 ops on entries the patch does not add (listed below).

## What changed in the reader's entries

- Lines brought to about 100 words where they ran longer (R8a, ruling 114): June 9, June 17, June 20 and June 22 (testing); June 17 and June 20 (France); June 18 (Britain); June 20, both (Strauss); June 18 and June 21 (Cambodia); June 19 (Okinawa); June 21 (Lansdale, Hashimoto, Beltrán); June 20 (Saccio); June 22 (refugees).
- Acts the reader had put inside another entry's line now have entries of their own (R17, R25b): Eisenhower's approval of the message to Macmillan (June 18); Kishi's letter of June 17, Yamada's delivery of it and MacArthur's call to Parsons (three entries from doc. 186); the Department's telegram 4145 to Beirut (June 10); Tep Phan's talk of June 17; the Regency Council's resignation and the constitutional amendment; the West Indies plan of June 22, apart from the Board's meeting of June 15; the EURATOM briefing paper and the handing over of the McKinney study, apart from the hearing of June 22; the Embassy's two recommendations on Haiti, apart from Saccio's memorandum.
- Dates and hours: June 9 (testing) takes the hour set in Tab A, 10:15 a.m., with "Check: the hour", and loses the Check on the reading list. June 18 (Tokyo) and June 20 (Beirut) take `time_range` for "this morning" in place of `ok:fields-time`. June 15 (OCB) loses its "Check: the day"; the Board's minutes give June 15. June 17 (testing) loses a "Check: the day" the record does not call for. June 20 (Cambodia) asks whether Sihanouk took office that day.
- "Made public" taken off acts that were public at the time: the EURATOM agreement of June 11, the referendum of June 5, Sihanouk's accession, the Algerian statement of Aug. 22.
- Names and tags: Thuận and Diệm with their diacritics and keys; Kōno and Ōno; Gerard Smith (`smith-gerard-c`); tags added for Hood, Wiggin, Spiers, Kural, Creel, McClintock, Booth, John Eisenhower, Fulbright, Bonhomme, Sulzberger, Foster, Ōno, Nixon, Johnson, Stevenson, Kennan, Nitze, Castro, Poole; `price-byron` and `judd-walter-h` dropped (the Price bill is Melvin Price's, who has no key; Judd is named only in a bill's name); Names lines made to match each line.
- Other corrections: the refugee cable went to eleven posts, not nine; the June 16 Algeria cable named Dillon as sender; "seven pages" dropped from the withheld FitzGerald memorandum; the withheld passages of docs. 137, 184, 260 and 378 (VII) are now said in the line (ruling 124); the June 22 testing entry is now Caccia's sending of Lloyd's message; Okinawa's line has the hour; a trailing space removed from the NIE's note.
- Links that pointed forward taken out: June 11 (EURATOM) to June 22; June 10 (Lebanon) to June 20; May 28 (Thuận) to June 17 and 21; May 24 (Haiti) to June 20; June 20 (Cambodia, the circular note) to June 24.

## Ops on entries the patch does not add

- `add-words`, `also`, `to-check` on `cal.1960-09-05.europe-and-the-alliance-france` (tree): de Gaulle's answer on Algeria, from doc. 310 n.4.
- `primary` and `check` on `cal.1960-05-25.middle-east-2` (tree): doc. 154 puts Jones's talk with Kural at Istanbul, the tree at Athens.
- `primary` on `cal.1960-05-25.middle-east-3` (tree): Kural's sounding of Zorlu, from doc. 154.
- `primary` on `cal.1960-07-12.japan`, which only patch 3 (`2026-12-02-frus-1960-06-3.yaml`) adds: doc. 187 nn.3–4 (H.R. 1157, P.L. 86–629, 74 Stat. 461).
- `check` on `cal.1960-06-09.africa-2`, which only patch 5 (`2026-12-02-frus-1960-06-5.yaml`) adds: doc. 183 n.4 calls the Paris talks of June 9 the semiannual bilateral U.K.–French talks on Africa, where patch 5 says "tripartite".

## For the merger: links kept out of the patch, and near entries in other open patches

Links kept out (the entries exist only in other open patches; add a "See" once they land):

- `cal.1960-06-18.cambodia-2` (Sihanouk's public attacks, by June 18) should point back to patch 1's `cal.1960-05-28.cambodia` (his answer to Trimble).
- `cal.1960-06-17.europe-and-the-alliance-france` should point back to patch 3's Spaak entries of June 13 (`cal.1960-06-13.europe-and-the-alliance-5` and `-7`) and to patch 3's `cal.1960-06-08.europe-and-the-alliance-2` if that is the Council meeting of June 8.
- `cal.1960-06-18.europe-and-the-alliance-britain` should point back to patch 3's `cal.1960-06-15.europe-and-the-alliance-britain-2` (Macmillan's letter of June 15).
- `cal.1960-06-22.testing` should be followed by patch 5's Caccia entries of June 23 (`cal.1960-06-23.testing-2` to `-4`), which may point back to it.
- `cal.1960-06-17.testing` and `cal.1960-05.testing-5` (Herter to Lloyd on parity) bear on patch 3's `cal.1960-06-15.testing-2` (Lloyd's letter to Herter).
- `cal.1960-06-27.testing-15` (Eaton gives the revised plan to the remaining members) sits with patch 5's `cal.1960-06-27.testing-4` and `-5` (Eaton's calls to Herter); the calls may point back to it.
- `cal.1960-06-20.europe-and-the-alliance-federal-republic-2` (Merchant on the working group soon to meet in Bonn) bears on patch 5's `cal.1960-07-04.berlin-and-vienna-3`.
- `cal.1960-06-22.middle-east` and `cal.1960-06-22.middle-east-2` (the Senate's doubts on UNRWA) bear on patch 2's `cal.1960-06-10.middle-east`, `-2` (Herter's approach approved: "highest level USG approval") and `-7` (Congress on the refugees; perhaps the same sentiment). The cable's "approval" is patch 2's act; no entry here.
- `cal.1960-06-21.vietnam-2` (Lemnitzer picks McGarr) and `cal.1960-06-21.vietnam-saigon` bear on patch 2's `cal.1960-06-09.vietnam` (Parsons on Williams and McGarr).
- `cal.1960-06-19.japan` (the House passes the Price bill) should be followed by patch 3's `cal.1960-07-12.japan`, which may point back to it.
- `cal.1960-06-20.latin-america-2` (Saccio) may point back to patch 6's `cal.1960-05-31.latin-america` (Rubottom on Haiti) once it lands; if it is already in the tree at the merge, the link can go in now.
- `cal.1960-06-11.defense` and the port security entries from doc. 255's references (`cal.1960-05-16.defense`, `cal.1960-06-11.defense-2`, `cal.1960-06-15.defense`, `cal.1960-06-21.defense`, `-2`, `-3`) precede the 448th NSC meeting, which the list 5 audit enters; its item 1 may point back to them. If the list 5 audit enters the same memoranda, keep one of each.

## Duplicate flags

All 296 warnings are "one event?" and "a duplicate of ...?" notices on entries of the same day and thread. Each pair is a distinct act, by a different actor or a different step of the record (a telegram and the talk it reports; a draft and the paper sent; a meeting and a report told at it): settle each with `--take keep`. None is a true duplicate.

## The documents and what was added from each

Every document was read whole, notes included. The new entries, by the document that gives them:

- FRUS 1958–60, I, doc. 175: 6: `cal.1960-06-21.vietnam-saigon-2`, `cal.1960-06-21.vietnam`, `cal.1960-06-21.defense-4`, `cal.1960-06-21.vietnam-saigon-3`, `cal.1960-06-21.vietnam-2`, `cal.1960-06-21.vietnam-3`.
- FRUS 1958–60, III, doc. 256: 11: `cal.1960-06-20.testing-3`, `cal.1960-06-20.united-nations-2`, `cal.1960-06-20.united-nations-3`, `cal.1960-06-20.testing-4`, `cal.1960-06-20.testing-5`, `cal.1960-06-20.testing-6`, `cal.1960-06-20.testing-7`, `cal.1960-06-27.testing-12`, `cal.1960-06-27.testing-13`, `cal.1960-06-27.testing-14`, `cal.1960-06-27.testing-15`.
- FRUS 1958–60, III, microfiche supp., doc. 255: 6: `cal.1960-05-16.defense`, `cal.1960-06-11.defense-2`, `cal.1960-06-15.defense`, `cal.1960-06-21.defense`, `cal.1960-06-21.defense-2`, `cal.1960-06-21.defense-3`.
- FRUS 1958–60, III, microfiche supp., doc. 566: 18: `cal.1960-02-16.testing-2`, `cal.1960-04.testing-3`, `cal.1960-05-03.testing`, `cal.1960-05-07.testing`, `cal.1960-05-11.testing`, `cal.1960-05-30.testing-2`, `cal.1960-06.testing`, `cal.1960-06-02.testing-2`, `cal.1960-06-07.testing-4`, `cal.1960-06-07.testing-5`, `cal.1960-06-09.testing-2`, `cal.1960-06-09.testing-3`, `cal.1960-06-09.testing-4`, `cal.1960-06-09.testing-5`, `cal.1960-06-09.testing-6`, `cal.1960-06-09.testing-7`, `cal.1960-06-09.testing-8`, `cal.1960-06-09.testing-9`.
- FRUS 1958–60, III, microfiche supp., doc. 570: 2: `cal.1960-05.testing-5`, `cal.1960-06-21.testing-5`.
- FRUS 1958–60, IX, doc. 259: 14: `cal.1960-05.europe-and-the-alliance-federal-republic`, `cal.1960-06-15.europe-and-the-alliance-federal-republic`, `cal.1960-06-20.europe-and-the-alliance-federal-republic-3`, `cal.1960-06-20.europe-and-the-alliance-federal-republic-4`, `cal.1960-06-20.europe-and-the-alliance-federal-republic-5`, `cal.1960-06-20.europe-and-the-alliance-federal-republic-6`, `cal.1960-06-20.europe-and-the-alliance-federal-republic-7`, `cal.1960-06-20.europe-and-the-alliance`, `cal.1960-06-20.europe-and-the-alliance-2`, `cal.1960-06-20.japan-and-korea-treaty-4`, `cal.1960-06-20.europe-and-the-alliance-france-6`, `cal.1960-06-20.europe-and-the-alliance-federal-republic-8`, `cal.1960-06-20.europe-and-the-alliance-federal-republic-9`, `cal.1960-06-20.united-nations-4`.
- FRUS 1958–60, IX, doc. 260: 10: `cal.1960-06-20.europe-and-the-alliance-federal-republic-10`, `cal.1960-06-20.europe-and-the-alliance-federal-republic-11`, `cal.1960-06-20.europe-and-the-alliance-federal-republic-12`, `cal.1960-06-20.europe-and-the-alliance-federal-republic-13`, `cal.1960-06-20.europe-and-the-alliance-federal-republic-14`, `cal.1960-06-20.europe-and-the-alliance-3`, `cal.1960-06-20.europe-and-the-alliance-federal-republic-15`, `cal.1960-06-20.europe-and-the-alliance-federal-republic-16`, `cal.1960-06-20.europe-and-the-alliance-federal-republic-17`, `cal.1960-06-20.europe-and-the-alliance-federal-republic-18`.
- FRUS 1958–60, V, doc. 130: 2: `cal.1960-06-22.latin-america`, `cal.1960-06-22.latin-america-2`.
- FRUS 1958–60, V, microfiche supp., doc. HA–22: 3: `cal.1960-06-20.latin-america-3`, `cal.1960-06-20.latin-america-4`, `cal.1960-06-20.latin-america-5`.
- FRUS 1958–60, V, microfiche supp., doc. PE–44: 17: `cal.1960-06-17.latin-america-peru`, `cal.1960-06-18.cuba`, `cal.1960-06-20.latin-america-peru`, `cal.1960-06-21.latin-america-peru-2`, `cal.1960-06-21.latin-america-peru-3`, `cal.1960-06-21.latin-america-peru-4`, `cal.1960-06-21.latin-america-peru-5`, `cal.1960-06-21.latin-america-peru-6`, `cal.1960-06-21.latin-america-peru-7`, `cal.1960-06-21.latin-america-peru-8`, `cal.1960-06-21.latin-america-peru-9`, `cal.1960-06-21.latin-america-peru-10`, `cal.1960-06-21.latin-america-peru-11`, `cal.1960-06-21.latin-america-peru-12`, `cal.1960-06-21.latin-america-peru-13`, `cal.1960-06-21.latin-america-peru-14`, `cal.1960-06-21.latin-america-2`.
- FRUS 1958–60, VII, pt. 1, doc. 118: 15: `cal.1960.european-community-2`, `cal.1960-01.european-community-2`, `cal.1960-06-20.europe-and-the-alliance-britain`, `cal.1960-06-22.european-community-2`, `cal.1960-06-22.european-community-3`, `cal.1960-06-22.european-community-4`, `cal.1960-06-22.european-community-5`, `cal.1960-06-22.european-community-6`, `cal.1960-06-22.european-community-7`, `cal.1960-06-22.european-community-8`, `cal.1960-06-22.european-community-9`, `cal.1960-06-22.european-community-10`, `cal.1960-06-22.european-community-11`, `cal.1960-06-22.european-community-12`, `cal.1960-07-27.european-community`.
- FRUS 1958–60, VII, pt. 2, doc. 183: 6: `cal.1960-06-09.africa-3`, `cal.1960-06-13.europe-and-the-alliance-france`, `cal.1960-06-13.europe-and-the-alliance-france-2`, `cal.1960-06-13.europe-and-the-alliance-france-3`, `cal.1960-07.europe-and-the-alliance-france`, `cal.1960-09-20.united-nations`.
- FRUS 1958–60, VII, pt. 2, doc. 184: 2: `cal.1960-06-20.europe-and-the-alliance-france-4`, `cal.1960-06-20.europe-and-the-alliance-france-5`.
- FRUS 1958–60, VII, pt. 2, doc. 378: 1: `cal.1960-06-18.europe-and-the-alliance-britain-2`.
- FRUS 1958–60, XI, doc. 378: 4: `cal.1960-03-01.middle-east`, `cal.1960-03-01.middle-east-2`, `cal.1960-06-10.middle-east-6`, `cal.1960-06-20.middle-east-2`.
- FRUS 1958–60, XIII, doc. 154: 7: `cal.1960-04-14.middle-east-3`, `cal.1960-04-16.middle-east-6`, `cal.1960-04-18.middle-east-4`, `cal.1960-04-19.middle-east-3`, `cal.1960-06-10.middle-east-5`, `cal.1960-06-14.middle-east-3`, `cal.1960-06-22.middle-east-2`.
- FRUS 1958–60, XIII, doc. 310: 1: `cal.1960-06-14.africa`.
- FRUS 1958–60, XVI, doc. 137: 9: `cal.1960-06-16.cambodia`, `cal.1960-06-18.cambodia-2`, `cal.1960-06-18.cambodia-3`, `cal.1960-06-18.cambodia-4`, `cal.1960-06-18.cambodia-5`, `cal.1960-06-18.cambodia-6`, `cal.1960-06-18.cambodia-7`, `cal.1960-06-18.cambodia-8`, `cal.1960-06-18.cambodia-9`.
- FRUS 1958–60, XVI, doc. 139: 8: `cal.1960-05.cambodia`, `cal.1960-06-11.cambodia-2`, `cal.1960-06-13.cambodia`, `cal.1960-06-17.cambodia`, `cal.1960-06-21.cambodia-2`, `cal.1960-06-21.cambodia-3`, `cal.1960-06-21.cambodia-4`, `cal.1960-06-21.cambodia-5`.
- FRUS 1958–60, XVIII, doc. 186: 3: `cal.1960-06-17.japan-and-korea-treaty`, `cal.1960-06-18.japan-and-korea-treaty-2`, `cal.1960-06-18.japan-and-korea-treaty-3`.
- FRUS 1958–60, XVIII, doc. 187: 4: `cal.1960-06-19.foreign-aid`, `cal.1960-06-19.foreign-aid-2`, `cal.1960-06-19.japan`, `cal.1960-06-20.japan-and-korea-far-east`.
- FRUS 1958–60, XVIII, doc. 188: 4: `cal.1960-06-08.japan-and-korea-treaty-8`, `cal.1960-06-08.japan-and-korea-treaty-9`, `cal.1960-06-21.japan-and-korea-treaty-3`, `cal.1960-06-21.japan-and-korea-treaty-4`.
- FRUS 1958–60, XVIII, doc. 189: 5: `cal.1960-05.japan-and-korea-treaty`, `cal.1960-06-20.japan-and-korea-treaty-5`, `cal.1960-06-20.japan-and-korea-treaty-6`, `cal.1960-06-21.japan-and-korea-treaty-2`, `cal.1960-06-25.japan-and-korea-treaty-2`.

## What waits for a Sonnet reader

These records are named in the notes and dated there; the entries stand on the notes, with the record under "To check:". None is in the copy read. Each waits for a Sonnet reader, then an Opus audit:

- Telegrams: Paris 5737 (June 9); Topol 2493 (June 15) and Polto 2418 (June 9) on Spaak and the Council; despatch 1926 from Paris (June 15); Phnom Penh 1626 (June 16), 1607 (June 13), 1619, 1640 (June 19), 1656 (June 21); Department 1111 to Phnom Penh (June 11); Tokyo 4090 (June 8), 4278, 4336 (June 20), 3630; Department 4145 to Beirut (June 10); Beirut 2721 (Mar. 1); circular 1288 (Apr. 14) and the answers from Tel Aviv 976, Amman 1828, Cairo 3161; USCAR HC–LO 0251 (June 20).
- Memoranda and papers: Strauss with Gates (June 15, Central Files 762A.5/6–1560); the NSC memoranda of May 16, June 15 and June 21 on port security; the drafts of the refugee cable of June 10 and 14; Achilles's (June 17) and Rubottom's (June 20) briefing memoranda for Dillon on Beltrán; Manfull's memorandum for the file (July 27); FRUS 1958–60, VII, pt. 2, doc. 182 n.5 (the President's interim reply to de Gaulle); FRUS 1958–60, XVIII, doc. 184 n.1 and doc. 157 n.1.
- Printed texts: *Documents on Disarmament, 1960*, 126–42 (the Western plan, Khrushchev's and Gromyko's letters, the Department's statement); *Current Documents, 1960*, 516; Gerassi, *Venceremos!*, 92 (Guevara's speech of June 18); the Sulzberger articles; the *Herald Tribune* article of June 20; McKinney's report.

## The grounds for what has no entry

- Events of 1959 named in the documents (R1, before Jan. 1, 1960): the chronology's entries of Dec. 18 and Dec. 29, 1959; de Gaulle's declaration of September 1959 and the President's support of it; Herter's meeting with Hashimoto of Nov. 23, 1959, and the statements after it; the German alert legislation of June and December 1959; the German application of September 1959 on destroyer tonnage; the General Assembly's resolution 1456 of December 1959; Beltrán's taking office in 1959. Earlier still: the port security program of Apr. 21, 1958, the Bogotá riots of 1948, the West Indies federation of 1958, Israel's attack of Oct. 29, 1956.
- Bromley Smith's transmittal memorandum for the West Indies plan (R18, a transmittal).
- Events already in the tree, cited in the new lines: the Camp David declaration (`cal.1960-03-28.testing`), the Soviet offer of Mar. 19 (`cal.1960-03-19.testing`), the U.S. proposal of Feb. 11, the summit's failure, the NATO meeting at Istanbul and Lloyd's proposal there (`cal.1960-05-02.testing-2`), the principals' meetings of May 5 and May 10, Zhou Enlai's visit to Cambodia, Viet-Nam's island claim (`cal.1960-04-19.cambodia-2`), the postponement of Eisenhower's visit (`cal.1960-06-16.japan-and-korea-treaty-3`), Khrushchev's walkout (`cal.1960-06-27.testing`) and the reply of July 2.
- The chronology's "April to mid-May" (U.S. and British proposals while the Soviet Union "marks time") names no act it dates; it is cited in the entries of May 3 to June 3 and waits for a Sonnet reader of the delegation's reports for its acts.
- What the speakers said at a sitting stays in that sitting's line (ruling 114: a single sitting is not split by speaker); what a speaker reported as done elsewhere has its own entry, dated by the report (R15a).

## What I disregarded under R0

The reader's grounds for leaving four items out: "no substance in the note" (the Strauss–Gates conversation of June 15, now `cal.1960-06-15.europe-and-the-alliance-federal-republic`), "presumably" (Guevara's speech of June 18, now `cal.1960-06-18.cuba`), "a reference only" (USCAR's report of June 20, now `cal.1960-06-20.japan-and-korea-far-east`), and "not found" (Hashimoto's letter, the two draft replies, the drafts of the refugee cable, now `cal.1960-06-08.japan-and-korea-treaty-9`, `cal.1960-06-21.japan-and-korea-treaty-3` and `-4`, `cal.1960-06-10.middle-east-5`, `cal.1960-06-14.middle-east-3`). Each is now an entry, dated by its record or by the document that tells it (R15a, R18, ruling 128).
