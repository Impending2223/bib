# Audit of the FRUS reading, Sept. 1–3, 1960 (patch `inbox/2026-12-03-frus-1960-09-1.yaml`)

Patch-check: 0 errors. The warnings left are 69 duplicate flags and 91 "one event?" notes on distinct acts, and the `polity:ddr` tag note. Nothing was disregarded under R0.

## What was read

- All 26 documents of `notes/frus-reading/1960-09-1.tsv`, whole, with their notes, from `sources/frus-text/1960-09.json.xz`.
- For the split of `cal.1960-09-07.congo`: FRUS 1958–60, XIV, doc. 199 and FRUS 1964–68, XXIII, doc. 19.
- To check the reader's Finland line: FRUS 1958–60, X, pt. 2, docs. 224 and 225.
- The Public Papers, 1960–61, item 285, pp. 687–88 (H.R. 5054).
- The open patches as they stand: `2026-12-03-frus-1960-09-2.yaml`, `-09-3`, `-09-4`, `-09-5`.
- The day order: `tools/times/day_order.py 1960 --from 1960-08 --until 1960-09`, for every tree day the patch touches.

## The counts

- The reader's patch had 95 ops: 1 place key, 76 adds, 13 primaries, 4 add-words, 1 names.
- Held as written: 17.
- Changed: 74. About 20 of these only lost a "Names:" sentence the reader had written twice. The rest were cut to about 100 words, had a second act split out, had note-cited records moved behind "To check: … (cited by FRUS …)", had a wrong "Made public" removed or a missing one added, or had their Names line and name tags brought into line.
- Struck: 3. The primary on `cal.1960-09-07.vietnam`, because that entry in 09-2 already cites doc. 189. The primary and the add-words on `cal.1960-09-13.latin-america`, replaced by an edit.
- Renamed: 1. The reader's `cal.1960-09-16.europe-and-the-alliance` (the OCB Board Assistants) is now `cal.1960-09-16.comecon-2`, on the Poland thread. Its ledger claim was dropped and a new one made.
- Added: 51 ops. These are 46 new entries, 2 edits, 2 checks and 1 to-check.
- The patch now holds 143 ops.

## Corrections of fact

- Aug. 31, Herter and Brucker: the reader said they differed on the flag item and that Brucker would not concur. The record says Brucker "did not wholly agree" in their talk. His refusal to concur came on Sept. 1, just before they went in to the President. That refusal is now in the Sept. 1 parent entry.
- Sept. 1, the flag argued: the reader gave Eisenhower the point that the Embassy flag must not look like a trade. It was Brucker's point, and the President agreed with it.
- Sept. 2, Chile: Herter's report came "on returning from Costa Rica", not from San José.
- Sept. 2, Thailand: Johnson writes "following my return", not "back from leave".
- `cal.1960-07.trade`: the Department had no copy of the statement, so the record does not bear out the reader's words on what it defended. Those words go, and the entry keeps its Check on the statement.
- `cal.1960-09-01.berlin-and-vienna`: its second sentence was the tree's Aug. 31 entry, and is dropped. The reader's place Check on the commandants' letter meant nothing, and is dropped.
- Sept. 16, OCB: the update sentence belongs to Smith's memorandum of Sept. 21, now its own entry. The reader's To check on *Current Documents*, and the link to the West Indies entry, are dropped.
- Ethiopia: Knight's talks were on June 14 and June 16, two entries. The place Check is dropped, because the record says Addis Ababa.
- The Sept. 2 approval of Herter's UNGA memorandum carried circular 341's hour, "that night". The approval and the circular are now two entries. The circular has the night band.
- `cal.1960-09-13.cuba`: the Foreign Ministry's notice and the embassy officer's meeting that evening are two acts, now two entries.
- `cal.1960-09-16.cuba`: John Eisenhower's answer to State is now its own entry, `cal.1960-09-16.cuba-2`.
- Sept. 26: the add-words are shortened. The Soviet delegate's account of Khrushchev's shout is now its own entry, Sept. 28.
- `cal.1960-09-13.latin-america`: an edit (kind correct). FRUS VI, doc. 580 settles the day and the vote, 19 to 1. Its "Check the date." is answered, and the Act is "approved", as the record says.
- `cal.1960-08-31.berlin-and-vienna`: a check op. FRUS gives the closing for the convention, Sept. 1–4. The *Times* gives five days from Aug. 31.
- `cal.1960-06-29.thailand-2`: a check op, asking whether the King's address to Congress is where he said that Thailand does not want aid indefinitely. Johnson recalls such a statement made in Washington. No new entry was made for it.
- Document forms and numbers were taken out of the lines (SNIE, CFEP 592/1, circular 341, NSC 5808/1). Ruling 114.
- "Made public" was taken off acts that were public at the time: Jan. 18, Feb. 2, the OECD conference of July 22–23, the GATT Council, Bunche's statement, the African conference. It was added to the Department's approval of Sept. 3 (Berlin).

## The split of `cal.1960-09-07.congo`

- The tree entry held two events, the station's meeting with Mobutu and the NSC.
- The kept entry: an edit with base d3a2a004, kind correct. Its place is Léopoldville. The line now gives the Presidential Palace and Mobutu's points from FRUS 1964–68, XXIII, doc. 19. Its src and cuts are unset. The Church report and doc. 199 move.
- The new entry, `cal.1960-09-07.congo-19`: the NSC on the Congo at 2:30 p.m. (18:30Z), from XIV, doc. 199, with the Church report, p. 62. It follows `cal.1960-09-07.congo-9`, Bomboko, whose asylum the NSC briefing reports.

## The day order

The day_order check reads only the tree. These are the follows links set from it and from the records:

- the Berlin talk of Sept. 1 after the 9 a.m. Panama meeting ("following a meeting on another subject");
- Sept. 2, Berlin: Dowling's request after Berlin's telegram 120, his telegram 357 after his request, and the tripartite paper after 357;
- each report after the act it reports: the Peru talk after Neal's word to other leaders; Richards's call after Britain and France were told; the communiqué after Richards's call; Calhoun's memorandum after the Emperor's steps and the Somali reassurance; the JCS paper after Gates's review; Johnson's telegram after his Country Team review; Totan 2 after Wyndham White's conversation; Cumming's memorandum after the four reactions; the Argentina memorandum after the Benson and Chargé talks; the Chile call after Alessandri's letter; the OCB Board Assistants after the Working Group;
- `cal.1960-09-01.cuba` after Merchant's suggestion;
- the Dominican telegram 299 after Brazil and Uruguay's doubts;
- the Douglas memorandum after the J-2 brief.

## Duplicates and the other open patches

- None of our adds is in the tree.
- Most of the 69 duplicate flags are entries of this patch flagged against each other, or against tree entries of the same day and thread on other matters. Each is distinct. The merge settles each with `./bib resolve ID --take keep`.
- One flag shows a shared sitting: `cal.1960-09-16.comecon-2` is the same Sept. 16 meeting of the OCB Board Assistants as the tree's `cal.1960-09-16.latin-america` (the West Indies). These are two matters of one sitting. Take keep at the merge; a parent for that sitting waits.
- 09-3's `cal.1960-09-02.congo-3` ("JCS paper of Sept. 2 on the Congo", known only through Merchant on Sept. 9) is the same paper as our `cal.1960-09-02.congo-2`, read from the paper itself. Keep ours. At 09-3's merge: `./bib combine cal.1960-09-02.congo-2 cal.1960-09-02.congo-3`, so that doc. 203 becomes a cite on ours.
- 09-5's `cal.1960-09-12.latin-america-2` (Herter on Bogotá, a part of its Sept. 12 parent) is the same report as our `cal.1960-09-12.latin-america-6`. Keep 09-5's id, because it is the part. After both merge: `./bib combine cal.1960-09-12.latin-america-2 cal.1960-09-12.latin-america-6`, and take our line where the text conflicts (it gives Herter's words and the $30 billion).
- 09-2 has dropped its own Panama entry for the Sept. 1 sitting. It now puts four primaries on our parts `cal.1960-09-01.latin-america-panama-2`, `-3`, `-4` and `-6`. So 09-1 must merge before 09-2, and those ids stay as they are.
- 09-2's `cal.1960-09-07.vietnam` is the 9 a.m. Pentagon talks that doc. 189 set. It already cites doc. 189, so our primary on it is struck.
- 09-2's `cal.1960-09-02.vietnam` (MAAG's position paper "after the Joint Chiefs' message") cites only doc. 193. If that message is JCS 982211, the merge should add "See [[cal.1960-09-01.vietnam-2]]" to it.
- 09-2's `cal.1960-09-07.latin-america-4` (Eisenhower's reply to Frondizi) follows our `cal.1960-09-07.latin-america-3` (the approval). It answers the Check on our `cal.1960-09-02.latin-america-2`: the letter is Frondizi's of Aug. 9. Settle that Check at the merge.
- 09-2's Poland MFN entries (Aug. 30; Sept. 6, three) and 09-5's `cal.1960-09-14.cuba` (Herter's staff meeting) are distinct from ours.
- 09-3's primary on `cal.1960-09-01.soviet-union-un` (X, pt. 1, doc. 166) dates the Soviet announcement Sept. 1. That settles the tree entry's Check.

## Ops on another patch's entries (patch-check cannot test them)

- `primary` on `cal.1960-09-07.transition-and-staff-nsc`, `cal.1960-09-07.defense` and `cal.1960-09-07.trade`. All three are added by 09-2, so 09-2 must merge first or the ops wait.
- At 09-2's merge: `cal.1960-09-07.congo-19` should become `part_of: cal.1960-09-07.transition-and-staff-nsc`, following `cal.1960-09-07.china`. 09-2's `cal.1960-09-07.laos` should then follow it in place of `china`. The record of action has the Congo after the Sino-Soviet briefing and before Laos.

## Name keys with no name entry (ruling 130)

These rows were added at the end of `sources/people.yaml`:

- `kettani: {name: Kettani}` (FRUS XIV, doc. 197: "Kettani");
- `grieve: {name: Grieve}` (PE–49: "Minister of Development Grieve");
- `zarak: {name: Zarak}` (PE–49: "Minister of Agriculture Zarak");
- `lorraine-corcoran: {name: Lorraine Corcoran}` (VI, doc. 581: "Lorraine Corcoran, White House Secretary").

## What waits, and on what

These items are for a Sonnet reader, then an Opus audit. The audit found them in records outside its list, so they missed the first pass:

- From FRUS 1964–68, XXIII, doc. 19: Mobutu's second meeting with the station, Sept. 8; the station's telegram 0927 of Sept. 13 (an informal channel, funds, Timberlake's clearance); the Stanleyville commanders reaching Léopoldville, Sept. 8.
- From FRUS 1958–60, XIV, doc. 199 n.2: Timberlake's CRITIC telegram of Sept. 7 asking protection for Bomboko; Wallner's memorandum for the record of Sept. 7, with Hammarskjöld's cable to Cordier.
- From X, pt. 2, doc. 224 n.2: Sessions's Helsinki telegram 172 of Sept. 5.

Other waits:

- The parent for the Sept. 16 OCB sitting waits on the session.
- `cal.1960-09-07.trade-3` (H.R. 5054) is entered on the day of release, Sept. 7, as FRUS and the Papers list it, with a Check that the memorandum is dated Sept. 6.

Left for the merge as transmittals (R18): Hoover's covering memorandum of Sept. 7 (its one fact, Merchant's suggestion, is entered), and Lay's memorandum of Sept. 26 covering Smith's. Knight's covering letter of Sept. 2 is a transmittal (R18), and its one fact, Gates's review of the draft, is entered.
