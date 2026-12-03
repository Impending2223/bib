# FRUS 1960-11-5: the audit

The Opus audit of `inbox/2026-12-03-frus-1960-11-5.yaml` (the Sonnet reader's patch for FRUS documents of Nov. 14–17, 1960). Ids below are `cal.1960-` plus the part shown, unless written in full.

## What was read

All 34 documents on `notes/frus-reading/1960-11-5.tsv`, whole, with their source notes and footnotes, from `sources/frus-text/1960-11.json.xz`. Also GT–37 n.2 (for the hour of Muccio's call on Ydígoras), FRUS 1958–60, V, doc. 134 and VII, pt. 1, doc. 273 (for the place of the NSC's 467th meeting), and the tree's entries for every day the patch touches. I read the ledger and every open patch in `inbox/`: frus-1960-10-1 to 10-4 and 10-6, frus-1960-11-1 to 11-4 and 11-6 to 11-8, after-merges-2, cc-wenjian-1960-12 and sequence-h16.

## Counts

The reader's patch had 90 ops: 77 adds, 6 primary, 2 add-words, 1 check, 2 edits, 2 names. All 90 were checked against their pages. The audited patch has 130 ops: 106 adds, 9 primary, 5 add-words, 2 check, 4 edits, 1 place, 3 names.

Of the reader's 77 adds, 11 stand as written, 61 were changed, and 5 were struck: 3 as duplicates of other patches' entries, 2 because their ids changed with a new date or a split (the events stay, under new ids). There are 34 new adds, claimed in the ledger under this patch; 3 of them carry events of struck adds (the redated request, and the two halves of Phoui's talks). The 5 old claims were released with `./bib ledger drop`.

New ops on entries: a second primary on 11-17.latin-america (GT–42 n.4, the statement issued at Augusta), a `place` op on it (augusta-ga), a check on 12-01.congo (the hour of Lumumba's capture), an edit on 11-17.europe-and-the-alliance (`part_of` the new NSC parent), an edit on 11-11.vietnam (the Colby gloss, moved there from 11-16.vietnam-2), and six ops on entries that only other open patches add (below). patch-check: 0 errors.

## Duplicates struck

- 11-11.congo (the Credentials Committee's 6 to 1 vote) is the event of frus-1960-11-3's 11-10.congo-2, which dates the meeting Nov. 10. Struck. The vote by country and the failed postponement motions, from doc. 264, go to that entry as a `primary` and an `add-words`.
- 11-19.latin-america-3 (Ydígoras thanks Eisenhower) is frus-1960-11-8's 11-19.latin-america-2. Struck; nothing to add.
- 11-28.latin-america-3 (Eisenhower to Ydígoras) is frus-1960-11-8's 11-28.latin-america. Struck. GT–42 n.3 (the message stands in place of a reply to Alejos's note; sent by telegram Nov. 30) goes to that entry as a `primary`, an `add-words` and a `names` op for Alejos.
- 11-10.laos (Phoui's letter to Corcoran) was checked against the tree, the ledger and every open patch, and is in none of them. It stays.

## Ops on entries that only another open patch adds (the merge order)

- cal.1960-11-10.congo-2 (frus-1960-11-3): `primary` and `add-words` from doc. 264.
- cal.1960-11-08.congo (frus-1960-11-6): `add-words` from doc. 264 (Kasavubu asked in his speech that his delegation be seated).
- cal.1960-11-28.latin-america (frus-1960-11-8): `primary`, `add-words` and `names` from GT–42 n.3.

So frus-1960-11-3, 11-6 and 11-8 should merge before this patch, or these ops wait in `inbox/deferred.yaml` until they do. Ops in other patches on this patch's entries: frus-1960-11-4 has a `primary` and an `add-words` on 11-14.latin-america-2, whose line is kept word for word for them; frus-1960-11-6 has primaries on 11-15.latin-america-4 and 11-17.vietnam-2, and frus-1960-11-8 one on 12-07.latin-america (none names words of the line). This patch should merge before those three.

Two `follows` links wait for frus-1960-11-4 to merge, since patch-check refuses a link to an id not yet in the tree: 11-14.latin-america-2 follows cal.1960-11-14.latin-america-13 (Herter's 9:10 a.m. call to Gates, GT–39), and 11-14.latin-america-7 follows cal.1960-11-14.latin-america-16 (Herter's 9:50 a.m. call to Muccio, GT–37 n.2). Each note gives the order in words now; the links are to be added by `follows` ops once frus-1960-11-4 is in.

## Duplicate flags at the merge

patch-check prints 73 duplicate flags. All of them are same-day, same-thread entries for separate acts, and all are to be settled as distinct with `--take keep`. The three true duplicates are struck above.

## Corrections, entry by entry

Latin America:
- 14.latin-america (Krebs): the remark on where FRUS prints the memorandum taken out of the line.
- 14.latin-america-2: `place` now Washington and Augusta (the President's end of the call); the Check says between 9:10 a.m. and 2:50 p.m. The line is unchanged, for frus-1960-11-4's op.
- 14.latin-america-3: trimmed; the carrier goes round the west end of Cuba, as the record has it; tag for Eisenhower, whose approval it records.
- 14.latin-america-4: the telegram numbers moved to the note.
- 14.latin-america-6: now the radio address alone; what Somoza told the Embassy of captured Communists is a separate act, dated by its report, now 16.latin-america-11 ("By Nov. 16").
- 14.latin-america-7: the hour set, about 8:55 a.m. at Guatemala City (14:55Z, approximate), five minutes after Herter's 9:50 a.m. call (GT–37 n.2); "of the Department" after Barall dropped (the record does not say it); the Barall–Johnston visit split off as 13.latin-america-9 (Nov. 13–17).
- 14.latin-america-8: corrected. It was the government that failed to land troops at Barrios to retake the base, not the rebels; and the record says the military are loath to fight brother military, not air force against army. The Ydígoras tag dropped (he is not in the line).
- 14.latin-america-9 and -10: "Check: who" for the unnamed Foreign Minister. -10 corrected: the Foreign Minister spoke to the Embassy "last evening"; Higdon's telephone conversation "last night" is a separate act, now 14.latin-america-14 (night). -10 is now evening, place Guatemala City.
- 16.latin-america-3 (the Department's request for a roundup of evidence) redated to "By Nov. 15" as 15.latin-america-3: the request asks for information through Nov. 15 to reach Washington Nov. 16, and its file number reads 11–1560.
- 15.latin-america-4 (Kimmel): trimmed; "Check: who" for Costa Rica's Foreign Minister.
- 16.latin-america-2 (Whelan): the men in olive-green uniforms with "Patria o Muerte" insignia added; the copy is broken at that sentence, which takes a Check.
- 16.latin-america-6 (Herter to Eisenhower): trimmed; Lemnitzer tagged; it now follows Mann's memorandum (16.latin-america-9, new).
- 17.latin-america-5 (Lincoln White): "Made public" removed (a public statement); it follows the President's statement; the Department's circular sending the text to all Latin American posts is now its own entry, 17.latin-america-8.
- 12-07.latin-america: "Made public" removed (a White House release). The tree's 11-17.latin-america keeps its words "Withdrawn Dec. 7"; the withdrawal is now also an entry of its own day.

Laos:
- 14.laos-5: the replacement of Kouprasith is now "By Nov. 14"; his quarrels with the Pathet Lao and Kong Le ("in past two days" on Nov. 15) are a separate entry, 13.laos-5 (Nov. 13–15).
- 09.laos and 10.laos: places removed (the record gives none). 10.laos: the transmission of the letter's text moved to the note.
- 14.laos-6: Herter tagged; it follows Souvanna's word to Brown (14.laos-3), as doc. 455 n.2 shows.
- 15.laos-2 split in two, both "By Nov. 14", since Phoui was at Luang Prabang on Nov. 14: his meeting with Thanom (14.laos-7) and his talk with Corcoran at Bangkok (14.laos-8). Corrected: the resistance groups seemed to Phoui to merit his own active support, not Phoumi's.
- 15.laos-3 (Corcoran and Phoumi at Savannakhet): trimmed, with Felt at Bangkok; Corcoran's 6 p.m. telegram, with his remark that they talked at cross purposes and his question whether to stand pat on troop pay, is a separate act, 15.laos-11.
- 15.laos-5 (Herter, 8:47 p.m.): trimmed; Britain, France and Australia added; it follows Corcoran's telegram, whose question it answers.
- 16.laos-4: Herter's mention of an encouraging cable added; Merchant tagged.

Congo:
- 15.congo-2 (Timberlake): trimmed.
- 16.congo (the CIA station): trimmed.
- 16.congo-2 (Wadsworth): trimmed; the Department's circular of the same day is a separate act, 16.congo-3; the link to the struck 11-11.congo removed.
- 18.congo-2: reworded to the record: Penfield asks that Ferguson discuss the telegram with the Embassy.

Vietnam:
- 07.vietnam: the garbled sentence fixed (in his Oct. 26 message Diệm did not answer Durbrow's démarche of Oct. 14); trimmed. FitzGerald's cover note of Nov. 11, holding the aid cable, is now 11-11.vietnam-26.
- 16.vietnam-2: the Colby gloss moved to 11-11.vietnam, the coup itself, which it is about.
- 17.vietnam-4: French leaves for Manila that day if Lansdale agrees.
- 17.vietnam-6: now Lansdale's summary for Gates alone; Knight and Dabney seeing the telegram, dated by its report, is 11.vietnam-3 ("Nov., after the 17th"), tagged knight-robert-h and dabney-john-a, with a Check on which Knight.
- 17.vietnam-7: trimmed; Diệm's wish to send Thuận to Washington added, and Thuận tagged.
- 22.vietnam: now the Country Team meeting alone; the marginal notes, apparently Mendenhall's, are 11.vietnam-2 ("Nov., after the 17th").

France, Algeria and the NSC:
- 15.africa-algeria-morocco: rewritten to the record (de Gaulle's talks with Houphouet-Boigny and others for the Abidjan Conference, which seem to have gone satisfactorily); the place and the claim about the U.N. resolution removed.
- 17.africa-algeria-morocco: trimmed; now `part_of` a new parent, 17.transition-and-staff-nsc (the NSC's 467th meeting), with the tree's 11-17.europe-and-the-alliance (the missiles) put under the same parent by an edit (base 70b73e97). The Check on Atlanta removed: the editorial note says Atlanta, but the memoranda in V, doc. 134 and VII, pt. 1, doc. 273 both say Augusta, where the President was; the parent's note says so.

Finland:
- 10.europe-and-the-alliance-britain: now "By Nov. 10"; the Foreign Office representative's concession split off as 10.europe-and-the-alliance-britain-2.
- 14.europe-and-the-alliance (Herter to Sessions): trimmed; Herter tagged. Kekkonen's statement after Khrushchev's visit is a new entry (14.europe-and-the-alliance-2, "By Nov. 14"), and so is Kekkonen's invitation to Sessions (14.europe-and-the-alliance-3).
- The edit on 10-26.europe-and-the-alliance is kept, base fd6b72de checked, with Sessions's report of Sept. 9 kept in the line.

Others:
- 15.south-asia: trimmed. 10-15.south-asia-2: place and the unrelated link to 09-26.south-asia-7 removed.
- 16.united-nations, 16.economy-2, 16.cuba-2, 16.africa: trimmed.
- 16.economy-2: Galbreath, to whom the memorandum is addressed, tagged; the Managing Director's word to Southard is a separate act, 16.economy-3 ("By Nov. 16", "Check: who", since the memorandum names no Managing Director).
- 16.cuba-3: reworded; its Check points to the tree's Sept. 12 entry on Wu Xiuquan's report of the Popular Socialist Party's eighth congress.
- 16.africa-2: place removed (the record gives none).
- 10-13.testing: the span Oct. 13–Dec. 20 was too long for one entry. It is now the opening of the First Committee's debate; the debate's close (12-20.testing) and the Assembly's adoption of Resolutions 1576–1578 (12-20.testing-2, with a Check on the day) are their own entries.

## New entries for events the reader did not enter

From GT–39: Wright to Burke (14.latin-america-19). From GT–40: Barall and Johnston in Guatemala (13.latin-america-9), and Mann to Dillon of Nov. 17 (17.latin-america-7). From GT–41: Higdon's telephone conversation (14.latin-america-14). From GT–42: Mann to Herter (16.latin-america-9), and Herter's separate memorandum to Eisenhower (16.latin-america-10). From NI–25: Somoza to the Embassy (16.latin-america-11). From NI–26: the circular with White's statement (17.latin-america-8). From doc. 456: the notes cleared at Bangkok (15.laos-7), Phoumi's refusal of Ouane's stopover (15.laos-6), Kouprasith's quarrels (13.laos-5), Corcoran's telegram (15.laos-11). From doc. 457: Souvanna's public assertion about the King (15.laos-8), the King's remark through Phoui (15.laos-9), the radio delivered to Luang Prabang (15.laos-10). From doc. 263: the Embassy's replies sent through other channels (15.congo-3). From doc. 264: the circular of Nov. 7 (07.congo-5), the circular of Nov. 16 (16.congo-3), Kasavubu's letter to Dayal (16.congo-4), Kasavubu to the Advisory Committee's members (16.congo-5), Congo (Brazzaville) and Cameroun sending Chief of State and Foreign Minister (16.congo-6). From doc. 242: FitzGerald's note (11-11.vietnam-26). From doc. 240: Knight and Dabney (11.vietnam-3). From doc. 243: the marginal notes (11.vietnam-2). From doc. 227: Kekkonen's two acts above, and the concession at London. From doc. 321: the NSC parent. From doc. 60: the Managing Director to Southard. From doc. 265: the two Dec. 20 entries.

## Name tags

Every person named in a line has a tag; all keys were found in the register, so no register rows were added. Holt takes the key `holt`, as in the tree's Oct. 21 entry. Johnston (with Barall) and the Foreign Ministers of Guatemala and Costa Rica, and the IMF's Managing Director, have no name in the record: each takes "Check: who" and no tag.

## What waits, and on what

- The Guatemala item of the NSC's 467th meeting (FRUS 1958–60, V, doc. 134) is cited in the tree's 11-17.latin-america but has no subentry under the new parent. Doc. 134 is not on this run's list: it waits for a Sonnet reader, then an Opus audit.
- The two `follows` links above wait for frus-1960-11-4 to merge.
- Colby's remark to Nhu, in the gloss on 11-11.vietnam: dated by its report, the 1984 interview, it falls after the calendar's span (R1). It stays in the gloss as a lead (R50).

## Items given their ground under R1 or R18

- PM–1 (Panamanian students in the Canal Zone, May 2, 1958): before Jan. 1, 1960, outside the span (R1).
- Kekkonen's public refusal of $5 million in U.S. aid during the Fagerholm cabinet crisis (doc. 227): 1958, before Jan. 1, 1960 (R1).
- General Sing sitting on the porch at Phoumi's headquarters (doc. 456), and Ydígoras's mood (GT–40): R18, a sight and a description, no act.
- Echandi's belief on Nov. 11–12 that a Cuban invasion was under way (CR–28): R18, a state of mind; his act of those days, Costa Rica's appeal, is already entered in frus-1960-11-6 (11-12.latin-america-4).

## On the reader's note

The reader's note says the NSC's 467th meeting has three standalone entries (Algeria, Latin America, Vietnam); the patch held only the Algeria one. It says no other FRUS patches were in the inbox; seven were, and three of the reader's adds duplicated two of them.
