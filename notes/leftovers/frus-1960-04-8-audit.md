# Audit of FRUS, Apr. 25–30, 1960, list 8 (patch inbox/2026-12-02-frus-1960-04-8.yaml)

Opus audit of the Sonnet reader's patch, Dec. 2, 2026. I read all 27 documents of `notes/frus-reading/1960-04-8.tsv` again, whole, with their source notes and footnotes, from `sources/frus-text/1960-04.json.xz`. To check dates, order and duplicates I also read FRUS 1958–60, XV, doc. 94 (Rountree's call, Apr. 25), the openings of the editorial notes on the 442d NSC meeting (XVI, 338; XVII, 250; XVIII, 313; XIX, 331) and on the OCB meeting of Apr. 27 (X, pt. 2, 357), and the President's News Conference of Apr. 27 in `sources/ppp-text/` (pp. 360–61). Lists 5, 6 and 7 were merged into the tree while I worked, so I tested the patch against them as tree.

## Counts

- Ops read in: 52 (50 adds, 1 edit, 1 `names`).
- Held as written: 4 adds whose line, thread and tags stand (cal.1960-04-25.japan-and-korea-rhee, cal.1960-04-28.japan-and-korea-rhee-2, cal.1960-04-28.cuba-2, cal.1960-04-28.south-asia-2); their notes were still touched (a period before "Made public:", a forward "See" taken out, or "Made public:" struck where the act was public).
- Corrected: 46 adds and the edit. The `names` op on cal.1960-04-29.latin-america-panama is folded into the edit, which now sets the tags.
- Struck: no add. The Antarctica report's id changes with its thread (below); the ledger claim cal.1960-04-27.defense is released and cal.1960-04-27.testing claimed.
- Added: 56 ops. 49 new entries (the OCB parent of Apr. 20 among them), 2 edits on tree entries (cal.1960-04-26.united-nations; cal.1960-04-20.south-asia, now a part of the OCB parent), 1 `primary` (cal.1960-04-26.japan-and-korea), 2 `follows` on tree entries, 1 `place-key` (cochabamba).
- The patch now holds 106 ops. `./bib patch-check`: 0 errors, 101 warnings, every one a same-day or duplicate flag (below).

## The main corrections

- Lines held to about 100 words (ruling 114): Bunker, the Laos telegram, McConaughy and Huh, the Planning Board's questions, the Net Evaluation part, the canal, Herter and Lloyd, the Finland précis, the Antarctica report and the Vietnam plan were cut from 115–135 words to 100–112. Document numbers left the lines (telegrams 2555, 323, 869–871).
- NSC 442d, the Net Evaluation part. The line read as though Gray thought the fallout estimates low and wanted Polaris reloads and a restrike; it was the President. Twining's statement of the assumptions is in; Kistiakowsky's and McCone's asides are out of the line and their tags dropped. The parent now names all the matters of the meeting (Korea, Laos, Indonesia, Sino-Soviet relations and the Taiwan Strait, Cuba), with the editorial notes cited, and Hickey, who led the presentation.
- The Planning Board (Apr. 26) and the parent: Hickey is Lt. Gen. Thomas F. Hickey (doc. 97) and is tagged.
- The Cabinet (Apr. 29). Henderson, Nixon and Teller are named in the parent. The canal line adds Anderson, McCone and Nixon, who spoke; the edit's tags now hold all nine persons named.
- Korea. The evening of Apr. 25: Song's order restoring the curfew and releasing the students is its own entry, after the demonstrations (R17). Rhee's resignation telegram (Apr. 27): Henderson tagged. Eisenhower's news conference: checked against the Public Papers; "no evidence of Communist inspiration" is not in the text and is out; his brief call in Korea is in. McConaughy's telegram of Apr. 30 now points back to McConaughy's recommendations of Apr. 17 (cal.1960-04-17.japan-and-korea-rhee, list 5, merged). "Made public:" struck from the Assembly session, the professors' march, the evening demonstrations, the cabinet appointments and the joint statement, all public at the time.
- Bolivia. The $12 million deficit was La Paz's telegram 619 (n.3), not Rubottom's word; it is now in the telegram's own entry. Pitts and Andrade are tagged. The Cochabamba attack has a place now (a `place-key` op for Cochabamba).
- Dean's report (Apr. 28). The line gave as Dean's report the earlier dealings with Tunkin and the Latin Americans, which list 6 entered on their own days; it now gives the report: the loss by one vote, who voted how, 54 to 28 with 5 abstaining, the three-mile limit kept, the 12-mile pressure to come. The tree's entry for the close (cal.1960-04-26.united-nations) had "Check: the close and the plenary's votes"; an `edit`, `kind: correct`, settles it from the report and adds the vote.
- Meany and Hare (Apr. 28). Hare's keeping Justice out of the circuit court "yesterday" is now its own entry (Apr. 27), and Meany's morning talk with Paul Hall its own entry, which the call follows. The May 6 agreement's line now says the letters were released to the press, and "Made public:" is struck from it and from the *Cleopatra*'s unloading.
- Nepal. Henderson (Acting Secretary that day) and Shaha are tagged; Eisenhower's wish to help Nepal keep its democratic institutions is in.
- Finland. The Apr. 20 line no longer carries Hare's covering letter of May 2 (a transmittal, R18); Fagerholm is named and tagged in the précis line.
- Gray to Dillon (Apr. 29). "Mr. Hill" and "Bob Anderson" are tagged as John C. Hill, Jr. and Robert B. Anderson, with a Check, since the letter gives no first names.
- Vietnamese names written with their marks (Diệm, Ngô Đình Diệm). Forward "See" links (Apr. 8, Apr. 11, Apr. 20, Apr. 25–27 notes) are taken out; notes point back only.
- The State telegram to Caracas of Apr. 28 is signed by the Acting Secretary, whom it does not name; it is Henderson on Apr. 28 by XV, 284, not Dillon, so the line names no one.

## The Antarctica report

The reader filed it under `defense` for want of an Antarctic thread. The tree files the Antarctic Treaty itself, the Senate's approval in August 1960, under `testing`, and the report's chief matter is the Treaty (peaceful use, no nuclear explosions, inspection, claims). It is now cal.1960-04-27.testing, `also: defense` for the Navy and Air Force operations. A thread fits, so no new thread is proposed.

## The eleven people left untagged

- Loy Henderson: has a name entry, `henderson-loy-w`; tagged and named on the four entries that name him.
- Shaha (Rishikesh Shaha): `shaha-rishikesh`; tagged.
- Andrade (Víctor Andrade): `andrade-victor`; tagged. The register also holds the form `andrade-uzquiano-victor`.
- Pitts (Henry L. Pitts, Jr.): `pitts-henry-l-jr`; tagged.
- Lt. Gen. Hickey: `hickey-thomas-f`; tagged (not `hickey-john-j`).
- Hill: `hill-john-c-jr`; tagged, with a Check.
- Anderson: Robert B. Anderson (`anderson-robert-b`) on the Gray letter and the Cabinet; Daniel V. Anderson (`anderson-daniel-v`) on the OCB meeting of Feb. 17. Both tagged.
- Sessions (Edson O. Sessions) has an entry, but he is no longer in a line: the covering letter is out.
- Rana (Subarna Shamsher Rana): no name entry; the register's only Rana is Daman Shamsher Jung Bahadur Rana, another man. Left untagged.
- Clark (George J. Clark of the IMF): no name entry. Left untagged.
- Tanner (Väinö Tanner): no name entry (only Paul Francis Tanner). Left untagged.

## Entries added (events the reader missed)

- From Calhoun's report (V, 78): Calhoun's list of Mar. 22 and Goodpaster's approval of Mar. 30; Operation Big Slam (late March); Dillon to Muñoz Marín (by Mar. 22); Chile's arms-limitation proposal in the OAS Council (Apr. 6); Beaulac with the CAB (Apr. 14); the Committee of Nine's organizing session (Apr. 18); the air talks set for Apr. 28; Mallory to Irwin, Mallory to Miller, Donnelly to the steel industry and Beaulac to Frondizi (each "By Apr. 28"); Calhoun on Ambassador Woodward (Apr. 29); Goodpaster's approval (May 4) and his closing of the presidents' meeting (May 5); State's instruction to Santiago on the copper tax (by May 13).
- From Dean's report (II, 429): the 1:15 a.m. refusal to Ecuador and the 10:30 a.m. corridor ultimatum (Apr. 26, both timed), Chile's switch on Alessandri's instruction, Krishna Menon's cable to Sen, Correa's medal to García Robles, the Ago–Quiroga–Bailey proposal of a convention, and South Africa's delegate silenced after Sharpeville (late March).
- From the Finland plan (X, pt. 2, 222): Tanner's reelection (Apr. 17); the Skogists' break on the SAK executive (by Apr. 20); and an OCB parent for the meeting of Apr. 20, with the tree's Byroade–Rountree entry (cal.1960-04-20.south-asia, by an `edit` setting `part_of`) and the Finland approval as its parts.
- From the Antarctica report (II, 326): the ten interim meetings of the signatories; the Bellingshausen Sea expedition; the *Glacier* freeing the *Kista Dan* (all "By Apr. 27", the last two with "Check: the day, and that it falls after Jan. 6, 1960").
- Korea (XVIII, 307, 312): Song's curfew order (Apr. 25); MacArthur's telegram 3470 from Tokyo (Apr. 27); an American correspondent's question to Huh (by Apr. 28); a `primary` op putting doc. 312 n.2 under the Apr. 28 part of the tree's cal.1960-04-26.japan-and-korea (Yi Ki-pung's death).
- NSC (III, 97): Twining's sending Lay the Net Evaluation report (Apr. 22); Gray telling Eisenhower it would be the last such report (Apr. 23).
- Cabinet (V supp., PM–43): Herter's departure (Apr. 26) and return (May 6).
- Bolivia (V supp., BL–30): the Patiño–COMIBOL talks at Montreal (March); La Paz's telegram 619 (Apr. 27).
- Nepal (XV, 284): Herter's briefing memorandum (Apr. 20); the King's official visit (Apr. 27–30); the joint communiqué (Apr. 28, after the call).
- Dominican Republic (V supp., DR–21): Trujillo's refusal to renew the tracking-station agreement; six army officers imprisoned; an air force officer's defection (each "By Apr. 26").
- Cuba (VI, 511): a Soviet tanker unloads fuel oil (by Apr. 28).
- Vietnam (I, 147): CIA's précis of Feb. 9 (Annex C).

## The day's order

Written: the Apr. 25 Korea chain (Assembly, march, evening, Song's order); Meany's call after his morning talk with Hall; the communiqué after the King's call; the Ecuador, corridor and Chile entries of Apr. 26, and the tree's close of the conference after Chile's switch (a `follows` op on the tree's entry); the *Glacier* after the Bellingshausen mission; and, by a `follows` op on the tree's cal.1960-04-25.south-asia-2 (list 7, merged), Rountree's 8:45 a.m. call after Bunker's talk (doc. 94: the President "had talked with Ambassador Bunker"). Left open, the pages read and giving no order: Gray's talk with Eisenhower against the NSC meeting (VI, 512 n.2 gives an hour before and an hour after); the King's address to Congress against his call (XV, 284); Herter's departure against de Gaulle's farewell (V supp., PM–43; IX, 138); MacArthur's telegram against State's telegram to Seoul (XVIII, 311, 312). Gray's Apr. 23 meeting may be the one at which Eisenhower approved NSC Action 2221 (cal.1960-04-23.transition-and-staff-nsc); nothing read says so, and no link is written.

## Duplicates and the merge

No add duplicates an entry in the tree, the ledger or another patch. Lists 5, 6 and 7 are merged, and I read their entries of these days; none records an event of this patch. At the merge take `keep` on every duplicate flag: each pairs separate acts of one day and thread, or this patch's entry with a different tree entry (cal.1960-03.defense, Snark; cal.1960-03.latin-america, Willauer; the seven of Apr. 6 in Latin America; cal.1960-04-14.latin-america, Betancourt's deal; cal.1960-04-26.europe-and-the-alliance, the Working Group's report; cal.1960-04-27.south-asia, Iliff; the three of Apr. 27 in Latin America; cal.1960-04-28.congo, Hare and Burden; cal.1960-04-28.middle-east, CENTO; cal.1960-04-26.united-nations-6, the fisheries resolution). None is a true duplicate.

## Ops on another patch's entries

None now. The link from cal.1960-04-30.japan-and-korea-rhee to cal.1960-04-17.japan-and-korea-rhee is written, list 5 having merged. The links to list 6's cal.1960-04-19.vietnam-5, cal.1960-04-22.vietnam and cal.1960-04-21.united-nations-3, and to list 7's cal.1960-04-22.labor-disputes, are written too, all now in the tree.

## What waits

- For a Sonnet reader, then an Opus audit (the standing rule: an audit makes no first reading): the editorial notes on the 442d NSC meeting that no entry yet records, XVII, 250 (Indonesia) and XIX, 331 (Sino-Soviet relations, the Taiwan Strait), which should be parts of cal.1960-04-28.transition-and-staff-nsc; the tree's entries citing XVI, 338 and XVIII, 313 might be made parts of it too; X, pt. 2, 357 (the OCB meeting of Apr. 27, on Turkey); X, pt. 2, 103 (the Polish claims talks, which opened Apr. 27). None of these is on any list or cited by the tree, though the parent now cites XVII, 250 and XIX, 331 for its list of matters.
- Every "To check:" record is unread; FRUS prints none of them (the telegrams 619, 615, 620, 819, 967, 968, 1011, 1024, 2555, 3470; Gray's memorandum of Apr. 27; the Mar. 22 and Apr. 29 Calhoun memoranda; Herter's briefing memorandum; the Bulletin of May 23, 1960, for the King's address and the communiqué; the Antarctic summary records).
- The "By" entries carry "Check: the day"; the two Antarctic operations also need a check that they fall inside the span.
- Times not set where the record gives none: the NSC meeting, the Planning Board, the King's call and address, Bunker's talk (before 8:45 a.m. by doc. 94, but no hour of its own), the Lychowski and Rubottom talks. Places left unset where the record gives none: Tanner's reelection, the Chile, Beaulac and Committee of Nine entries, the "By" entries in the Dominican Republic and Cuba, Dillon and Muñoz Marín (tagged `ok:fields-place`).
- Passed over: Dean's thanks to his staff and the Navy and Interior officers, and his wish for a memorandum by Witman (housekeeping in the report, R8a); Shaha's courtesy to Henderson after the King's call; the Committee of Nine's meeting "expected" in early June (no date set; the tree's cal.1960-06-06.latin-america may be that meeting).

## Under R0

Nothing in the brief narrowed what is an entry, and nothing was disregarded. The standing rule that an audit makes no first reading kept the editorial notes above for a Sonnet reader; it does not narrow what is an entry.
