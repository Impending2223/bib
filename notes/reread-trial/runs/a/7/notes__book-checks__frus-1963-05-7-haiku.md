# FRUS 1961–63, May 22–25, 1963 (frus-1963-05-7, Haiku reader, Dec. 22, 2026)

Patch: `inbox/2026-12-22-frus-1963-05-7-haiku.yaml`. Witnesses: `inbox/witnesses/2026-12-22-frus-1963-05-7-haiku.yaml`.

## Copy and pages

The reading list `notes/frus-reading/1963-05-7.tsv`: 24 documents, May 22–25, 1963. Copy: `/home/user/readings/r1/texts/1963-05-7.txt` (634 lines; one block per document, its history.state.gov address on the heading line). Offset: none; cite by volume, document and footnote, not by page of the copy.

Read: all 24 documents, whole: III docs. 131–135; V doc. 326 (NIE 11-63); X–XII supp. docs. 206, 207, 208, 679; XI doc. 342; XII docs. 166, 167, 384; XIII docs. 197, 271, 450; XV docs. 190, 191; XVI doc. 282; XVIII docs. 255, 256; XXI doc. 293; XXIV doc. 472.

Years (from `sources/provenance.yaml`): III 1991; V 1998; XII 1996; XIII 1994; XV 1994; XVI 1994; XVIII 1995; XXI 1995; XXIV 1994. Not on hand: XI, and the microfiche supplement X–XII ("year not on hand", with a Check on each entry that cites it).

## Cites held up

- `cal.1963-05-25.economy`: its n cites FRUS IX, doc. 71, which says the memorandum of conversation is printed in full at XIII, 769–75. The copy's doc. 271 is that memorandum (11 a.m.; ends about 12:15). Held up. A `src` row and an `add-words` line now cite doc. 271.
- `cal.1963-07-11.vietnam-saigon`: its n cites Schlesinger, 989, not in the copy. The copy's doc. 134, note 2 states that Nolting "returned to Vietnam on July 11." Held up for the date; the Schlesinger cite was not checked. A `src` row and an `add-words` line now cite doc. 134, note 2.
- `cal.1963-05-18.vietnam-saigon`: its n cites the Church report and the Pentagon Papers, neither in the copy. The copy's doc. 131 (Nolting, May 22) reports the May 18 talk and supports the line's account of Diem's position on the Buddhists only in part. An `add-words` line now cites doc. 131 for Diem's account of the Huế incident and his deferral of a declaration.
- Not checked against the copy: the existing Gavin cite in `cal.1963-05-25.economy` (not in the copy).

## Facts corrected or noted

- Daybook: the day record for FRUS doc. 271 gives the time 10:00; the document's heading says 11 a.m. The entry takes 11 a.m. (the existing `cal.1963-05-25.economy` already has 15:00Z, 11 a.m. Washington). Discrepancy logged; the daybook was not changed.
- Dates by report (C6), marked "By" or "Check": `cal.1963-05-25.vietnam-operations` (Trueheart: Harkins's letter "about a week ago"); `cal.1963-05-22.berlin-and-vienna-2` (Adenauer's declaration, reported in Zorin's statement; the day is not in the copy); `cal.1963-05-22.canada-2` (the eleven-vote defense vote, referred to by Pearson; the day is not in the copy); `cal.1963-05-21.iran` (the May 21 meeting, dated from the May 22 memorandum's "yesterday").
- The Cyprus telegram 463 (May 23, 8:14 p.m.) is 00:14Z on May 24 in New York time; the entry's time is the Washington time, converted.
- Laos: the Legere contingency memorandum is dated May 23 by the footnote, not May 21 (the May 21 claim was released and `cal.1963-05-23.laos` claimed).

## Claims released (no entry)

- `cal.1963-05-06.cuba`: the May 6 State analysis is an enclosure described in a footnote to doc. 166, not printed. Released.
- `cal.1963-07-11.vietnam-saigon` (the id was in the tree): `cal.1963-07-11.vietnam-saigon-2` claimed, then released, since the existing entry covers Nolting's return. The footnote is added to that entry instead.

## Entries and people

Entries: about 60 new ids (see the patch). Subentries of the Couve talk (`cal.1963-05-25.economy`): `france`, `europe-and-the-alliance-2`, `laos`, `latin-america-haiti`. Subentries of the Nolting cable and letter: `vietnam-saigon-2` through `-5`. Subentries of the NIE: `soviet-union-2`, `-leadership`, `-3`. Subentries of the Special Group: `vietnam-pacification-2`.

Threads added: `mexico` (after `medicare`), `somalia` (after `sit-ins`).

People: rows added for `friedkin`, `serong` (names as the copy gives them; no first names in the copy). Identities taken from keys the tree already holds, not from the copy, and to be checked: `thurston-raymond-l` (Ambassador Thurston, Haiti), `torbert-horace-g-jr` (Ambassador Torbert, Somalia), `nguyen-ngoc-tho` (Vice President Tho), `vu-van-mau` (Foreign Minister Mau), `richardson-john-h` (John Richardson, Saigon), `connally-john` (Governor Connally, El Paso), `zorin-valerian` (Zorin), `makarios-iii` (Makarios), `suslov-mikhail-a`, `u-thant`, `kong-le`, `ho-chi-minh`, `norodom-sihanouk`. Not tagged (the register holds more than one man of the surname): Legere, Sayre, Weede; the entries name them in the note only. Wilkins (Cyprus) is not tagged (a warning; the register holds Wilkins, Fraser).

## Passed over

Not entered, and no ground C1 allows for leaving them out; each goes to the merger to enter, or to a reader (the leave-out check, `tools/daybook/leaveouts.py`, prints every such line here):

- Doc. 326 (NIE 11-63), paragraphs 13–19 (Soviet tactics in general) and 34–41 (the longer run): summarized in the three subentries, not item by item.
- Doc. 133 (Wood contingency plan), sections II–IV (purposes, continuing embassy responsibility, crisis indicators). Section V (types of change) is entered as `cal.1963-05-23.vietnam-saigon-5`; the June 6 approval is entered.
- Doc. 134 (Nolting cable), Mau on Thailand (10,000–15,000 Vietnamese residents returned; 38,000 still there), undated in the sense of no day of its own. Mau on Cambodia is in `cal.1963-05-23.vietnam-saigon-4`.
- Doc. 135 (Trueheart letter), Richardson's proposal for deeper cross-border intelligence operations, before Diệm, no day given.
- Doc. 167 (Bundy, May 25): the draft Declaration (Tab A, dated May 24) and the scenario (Tab B, May 23). A dated entry for the paper on May 25 is the natural form.
- Doc. 190 (Kohler's remark that the Soviets seek a "splitting maneuver" between the U.S. and the FRG).
- Doc. 207 (Carrillo Flores on Baja California and Mexico's presidential choice).
- Doc. 271 (Kennedy and Couve): the payments balance and tourists are in the line of `cal.1963-05-25.economy`; Couve on Israel and uranium, on Guinea and Algeria, on de Gaulle's press conference of Jan. 14, and on Skybolt and Nassau are not entered.
- Doc. 450 (Pearson, May 22): the Canadian Development Corporation, municipal borrowing, the wheat price and the UN weighted-voting point are not entered; the Commonwealth, Quebec and defense items are.
- Doc. 472 (Rusk to Vientiane), items 5 (Meo) and 6 (the French role): objectives, not separately entered.
- Doc. 132 (Special Group minutes), items 1 (Forrestal report), 2 (Indonesia) and 4 (Colombia): "Here follows," not printed in the copy. (This ground is the copy's, not a C1 ground; to a reader.)

## Leads

- Kozlov's illness: NIE 11-63, paragraph 12, "whether real or political," undated in the NIE.
- The Unna article (Nhu's objection, doc. 134; "Unna's questions," doc. 134; Harkins mentions "the Unna and Halberstam articles," doc. 135, note 3; "see footnote 2, Document 122"): not in the copy, undated here.
- Halberstam's NYT article of May 14 (doc. 135, note 3): not in the copy. The entry is marked "apparently."
- NIE 85-63, "Situation and Prospects in Cuba" (forthcoming, doc. 326 note 4; conclusions at doc. 331): not in the copy.
- Legere memoranda to Bundy, May 21, 22, 23 and 23 (doc. 472, note 2): not in the copy. Also the Summary Record of the 6th Standing Group, May 21 (doc. 342 note 0).
- US/MC/7-D (the May 20 MLF record), US/MC/9 (Rusk and Pearson), and the Rusk–Martin memorandum of May 21 (doc. 450 note 1; doc. 197 note 0): not in the copy. Martin's identity is not given in the copy.
- Harkins's letter to Diệm (doc. 123, cited at doc. 135 note 2): not in the copy; its date is by report.
- Telegrams not in the copy: 601 from Mogadiscio (May 25; doc. 293 note 2); 1151 from Athens (May 11); 573 from Nicosia (May 21); 996 from Tehran (May 15); 1719 from Vientiane (May 18); the May 17 Kennedy memorandum (doc. 166 note 2); the May 6 State analysis (doc. 166 note 3).
- The U.S. Military Survey Team report on Somalia (doc. 293, note 1): not in the copy.
- Adenauer's declaration (doc. 190): the day is not in the copy.
- Bundy's draft Declaration against Soviet penetration of the hemisphere (doc. 167): a dated entry for May 25 is possible; the Tab B scenario is dated May 23.
- The eleven-vote Canadian defense vote (doc. 450): its day is not in the copy.
- Made public: FRUS XI and the microfiche supplement X–XII: the year is not on hand. Each entry that cites them carries a Check.
- Thailand estimate (doc. 134, Mau): no date.
- Richardson's cross-border intelligence proposal (doc. 135): undated.
- The Ricketts mission (doc. 197, Thorneycroft): not in the copy.
- Kohler's remark on the Soviet "splitting maneuver" (doc. 190): analysis, passed over.
- Identities to check (see People): Thurston, Torbert, Tho, Mau, Richardson, Connally, Zorin, Makarios, Suslov, Thant; Legere, Sayre, Weede (three surname rows in the register, none confirmed); Wilkins (Cyprus).

## The press

- Halberstam, The New York Times, May 14, 1963: entered as `cal.1963-05-14.press-and-broadcasting`, with its quoted sentence. Known from the footnote only ("apparently the one printed").
- The Unna article: not in the copy; see Leads.
- No press guidelines are entered; the Chase memorandum's press guidelines (doc. 679) are summarized in `cal.1963-05-24.cuba`.

## Leaveouts and day order

Run before the merge: `python3 tools/daybook/leaveouts.py` on this file; `python3 -I tools/times/day_order.py 1963 --from 1963-05 --until 1963-05` on the days touched (May 11–25, June 6, July 11).
