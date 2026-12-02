# FRUS, March 1960, batch 7: the audit

Patch: `inbox/2026-12-02-frus-1960-03-7.yaml`, corrected in place. `./bib patch-check`: 0 errors, 157 warnings (the "one event?" and duplicate notices of busy days, and nothing else). Lists 5, 6 and 8 were merged into the tree while the audit ran, so every op now tests against the tree. All 28 documents of `notes/frus-reading/1960-03-7.tsv` were read whole again, with their notes, from `sources/frus-text/1960-03.json.xz`. The title pages at history.state.gov give the years used in "Made public:": I 1986; VI 1991; V microfiche supplement 1991; XIII and XIV 1992; VII pt. 1, IX, X pt. 2 and XII 1993; XVIII 1994; III microfiche supplement 1998.

## The reader's ops

- 69 ops read. 64 adds held, all but a few rewritten. 1 add struck. 3 ops on `cal.1960-03-26.defense` folded into one `edit`. 1 `primary` reworded.
- Struck: `cal.1960-03-28.testing-2`. The "meeting at the Embassy on Monday morning" is the Anglo-American meeting of Mar. 28 already in the tree (`cal.1960-03-28.europe-and-the-alliance-britain-3`). Doc. 551 is now cited there by a `primary`. The British group's study of the paper before that meeting is a sentence of the Mar. 26 line. The ledger claim is released.
- `cal.1960-03-26.defense` (list 5, now in the tree): one `edit` (base 7ab18209, kind: correct) replaces the reader's `primary`, `add-words` and `names`. The line is now the call itself, from III supp. 245: the hour (time 16:30Z, America/New_York), the $171 million for three attack submarines, Stans's figures, the deferral, and the meeting with Stans and Persons. The edit settles "Check: the subject of the call". It adds a Check that III doc. 93 n.1 dates the memorandum Mar. 28. The reader's add-words had put the $171 million into Eisenhower's question; in the record the figure is Burke's.
- `cal.1960-03-18.middle-east-2` (list 5, not list 2, now in the tree): the `primary` from XII 217's attachment is kept. Its parenthetical now names what the attachment bears out: the Group's findings and the policy judgment, not Jones's review.

## The main corrections

- Lines brought to about 100 words. Document numbers and NSC Action numbers moved into the notes (R8a).
- Forward pointers taken out: Mar. 24 to Apr. 1 (Romanian refugees), Mar. 24 to Mar. 30 (Morocco), Mar. 25 to Apr. 5 (Colombia), Mar. 23 to Mar. 24 (Lee and Beale).
- "Made public:" taken off acts that were public at the time: the Guevara and Dorticós speeches, the pastoral letters, the January plot, Agadir, the Libyan parliament, Mann's arrival.
- Jaroszewicz's arrival: no longer placed at Washington (FRUS gives no place). Dated Mar. 23, not a 15-day span. `comecon` added to the Polish entries.
- Dillon and the EFTA envoys: only Sweden and Switzerland objected to the Eisenhower–Adenauer statement. The others objected to the EEC proposals. Cromer said it was "taken amiss". Martin's press briefing after the meeting is now its own entry.
- Whitney's telegram 4657 (doc. 110): Amory's and Lloyd's remarks "since Monday" are now two entries of their own (Mar. 21–24). The telegram's line keeps Whitney's analysis: the Dillon talk of January, and the press reports that set off the reaction.
- The 438th NSC meeting: the parent now names item 2 (missile testing, FRUS III doc. 249) and lists `testing` in `also`. An `edit` on list 6's `cal.1960-03-24.testing-2` (base 9284a5cb, kind: reword) sets `part_of` the parent. Its line opens "Item 2 of the 438th meeting:". patch-check accepts a `part_of` to the parent this patch adds. The order of the parts is set by the agenda: item 2, then item 3; item 5, then item 6.
- The Iraq part: Herter's answer on Iraq and Iran is added. The Ambassador is the Shah's son-in-law, and Dulles calls him the son of the leader of the coup against Mossadeq. Kassem is written Qassim, as the tree has it.
- Doc. 551: Kohler's remark on the Tass piece and the planned Penney session are now in the line. The Mar. 28 Penney entry is reworded as a scheduled session.
- Durbrow's Mar. 21 call, Williams's telegram, the Morocco memorandum, the Libya letter, the UNRWA meeting, the Finland despatch, McIntosh's reaction, the INR note and the Colombia memorandum: each checked word by word and trimmed.
- The DR–18 January entry now holds only the conspiracy. The arrests are already in the tree as "By Feb. 9" (`cal.1960-02-09.latin-america-dominican-republic-5`). An `add-words` there gives DR–18's account: thousands arrested, mostly middle class, still going on.
- Williams's account of the commando directive differs from Felt's. Two `check` ops record it: on `cal.1960-02-20.vietnam` (Williams says he asked Thuận, and Diệm never raised the subject with him) and on `cal.1960-02-24.vietnam-4` (Williams gives "about 25 February").
- See-links to entries of lists 5 and 6 that are now in the tree. Herter to Lloyd, Mar. 19; the Iraq Group, Mar. 18; Brandt and the chiefs of mission, Mar. 21; Roa's trip; the Department to Helsinki, Mar. 23; the principals, Mar. 22; SNIE 85–60.

## Added on a second reading (58 entries, all claimed in the ledger under the patch's name)

- Doc. 110: Amory's and Lloyd's remarks to Whitney (Mar. 21–24); London's telegram 4543 (Mar. 17) and 4590 (Mar. 21).
- Doc. 111 and its notes: the EEC Commission's proposals (Mar. 3); State's endorsement (Mar. 4); the Swiss note (Mar. 9) and the U.S. reply (Mar. 16); the EFTA ministers at Vienna (Mar. 11–12); the German cabinet (Mar. 14–20); Norway's aide-mémoire (Mar. 21); Martin's press briefing (Mar. 24).
- Doc. 102: Caccia's report to Lloyd (by Mar. 24).
- XII 217: Eisenhower approves the Council's action on Iraq (Mar. 31).
- XIV 23: NSC 6005 sent to the Council (Feb. 29); the Chiefs' memorandum (Mar. 14); Schmidt's article in the *Times* (Feb. 3); the meeting set for Apr. 15.
- VI 492, 493 and 494: the plane incident and Hoover's report (by Mar. 24); Herter's statements as UPI and AP report them (by Mar. 22); Figueras fired, the helicopter licenses denied, the inspectors withdrawn (by Mar. 25); Fernández's later call to Bonsal.
- XIII 139: Davis's call to the UN Secretariat; Gore questions Dillon (by Mar. 24); Moe's consultations (Mar. 25–26).
- XIII 364: Ben Slimane given up; the Chiefs' objectives in Morocco (both by Mar. 24).
- I 123: Thuận sounds out Williams (Feb. 13); Khánh's remark; Thơ's talk with Williams and his reported advice; the Ministers' Conference; the British Ambassador's advice (all by Mar. 25); the U.S. visitor's question (Mar. 14–20).
- I 124: the first agroville (by Mar. 21).
- DR–18: the Trujillo family's withdrawals from the Reserve Bank; the dissidents' proposal for a junta.
- CO–25: Lleras to the Embassy; the reports of Senators Morse and Aiken; the Embassy's and USOM's reports (all by Mar. 25).
- CO–26: the survey team's working paper (Feb. 1).
- X 98: Jaroszewicz with Benson (by Mar. 25).
- X 221: Finland's invitation to Eisenhower (by Mar. 25).
- III supp. 550: Eaton's two approaches to the Russians (by Mar. 25).
- III supp. 551: the Tass piece (by Mar. 26).
- IX 104: Brandt with Carstens (Mar. 25); Adenauer's second letter, from Honolulu (by Mar. 25); Lübke in Berlin (Mar. 25).
- XVIII 151: the LDP's factional strife (by Mar. 8); the Yoshida–Satō–Ikeda meeting (by Mar. 16); Kōno backs the treaty, and his rumor about Kishi; Ishibashi's "wait and see" (all by Mar. 27). Yoshida's view of Kishi's backing is added to the Mar. 23 line.

## Duplicates and the merge

- None of the 122 adds records an event already in the tree, the ledger or another open patch. The one that did, the Mar. 28 Embassy meeting, is struck (above).
- Every duplicate flag patch-check prints is a distinct act of a busy day; settle each `--take keep`. That includes `cal.1960-03-17.european-community-2` against list 8's Amory letter, and `cal.1960-03-25.europe-and-the-alliance*` against Castiella's travel. Same-day entries of one telegram are separate acts (R17).
- The same week's entries of the other lists (5, 6 and 8) do not overlap these.

## Waits and leaves

- Pairs of one day left without a `follows` link, the pages read giving no order. Eisenhower's and Dillon's talks with Jaroszewicz (docs. 97, 98). Eaton's question to the Russians, his talk with Ormsby Gore, and the luncheon (doc. 550; the luncheon follows his two approaches). Dulles's briefing and items 2 and 3 of the NSC meeting.
- Not done: no `src` claim maps or witness rows. FRUS VII pt. 1, doc. 107 (an editorial note that is not in the month's text file) stands behind "To check:".
- Nothing was passed over on R18 except covering notes and transmittals: Caccia's covering note (IX 102); the Executive Secretary's memorandum of Mar. 15 (XIV 23); Jones's submission of the Iraq report, Mar. 22 (XII 217); telegram 1756 of Mar. 31 carrying the Morocco letter.
