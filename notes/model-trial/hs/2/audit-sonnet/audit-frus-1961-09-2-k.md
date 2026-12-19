# Audit: FRUS 1961-09-2 (k)

Patch `inbox/2026-12-16-frus-1961-09-2-k.yaml`; reader's file `notes/book-checks/frus-1961-09-2-k.md`. Auditor: Claude Sonnet 5.5, 2026-12-17.

## Pages opened

All 28 documents of `notes/frus-reading/1961-09-2.tsv`, each whole with its notes, from `sources/frus-text/1961-09.json.xz` (extracted to the scratchpad; text, no page images, so cites are by document number and the page-image check of C2 could not be made). No document outside the list was opened. Pages for a next batch: all 28 were read; the reader's "Leads" (telegrams 956, 1165/1181, 295, 578, 164, 201, 1007, BIP-848, the Burnstan and Foley memoranda, *Documents on Disarmament*, *Documents on Germany*, Haines, 26 FR 8425, *Bulletin* Aug. 28, NSA Briefing Book 35 docs. 1–4) are unread and wait for a batch that fetches them.

## Result

88 ops checked; 3 struck or replaced, 30 corrected, 47 entries added (134 add ops now). `./bib patch-check`: 0 errors. Ids claimed in the ledger (`cal.1961-08-30.testing-5` released).

## Faults by kind

- C25/C26 (cite supports what it is cited for): 2. Op `cal.1961-05-17.latin-america` cited doc 214 n.3; the press release is in n.4. Op `cal.1961-09-07.testing-3` said "delivered to Macmillan Sept. 7"; the telegram asks that it be delivered.
- C7 (one act to an entry; a named person's act its own entry; duplicate): 8. `cal.1961-08-30.testing-5` duplicates `cal.1961-08-30.testing-2` (struck; doc 177 n.4 gives only the same announcement). `cal.1961-08-27.laos` ran Souvanna's Aug. 27 answer together with the later U.S. decision and request (split; new `cal.1961-08-28.laos-4`). `cal.1961-09-07.laos-5` ran Thai requests and Soviet pressure (split; new `laos-7`). `cal.1961-08-28.laos` repeated the recess sentence of `cal.1961-09-08.laos`. `cal.1961-08-28.testing` ran Macmillan's Aug. 28 letter with Kennedy's Sept. 7 remark (remark moved to `cal.1961-09-07.testing-2`). `cal.1961-09-08.trade` restated the Sept. 1 meeting's agreements (now in `cal.1961-09-01.trade`; the letter's own statements stay). Iran Task Force parts `middle-east-2`, `-3`, `-4`, `-5` each ran several speakers, and the parent held three speakers' remarks: rebuilt as one part per speaker's statement (`-2` to `-34`).
- C8 (the record's substance): 9. Substance the line lacked, added to the Cabell memorandum, Taylor memorandum, NSAM 92 (four of ten questions missing), Ball meeting of Sept. 8 (agreement was to recommend approval, the entry said approved), Brazil telegram, Somalia note, the Sept. 7 Gromyko talk, Bangkok telegram 345 (the "Communist bloc arm" sentence is not in the source; rewritten), Sept. 8 Congo telegram.
- C1 (dated words and acts the patch lacked): 47 entries added: Thant's account of Aug. 23/24, of the purpose of the operation and of the critical week, Dean/Yost/Thant exchange (3 parts); Gullion repeating Yost's arguments and appraising Linner; the Congolese ordinance (Aug. 24); Kennedy's remark on Sukarno's visit and Macmillan's Sept. 7 message (doc 68); Pakistan's closing of consulates and the Afghan ultimatum, and the Aug. 31 offer of good offices (doc 39); Soviet pressure on Thailand; Foley and Burnstan memoranda (Aug. 30, 31); Charyk's July 24 memorandum (doc 90 n.2); three Somali items (June talks with the Bloc, June aid offers, Osman in Rome) and Kaunda's message (docs 274, 323); 27 further statements of the Iran Task Force (doc 105). The reader had entered about a third of doc 105's statements.
- C14/C16 (field or text wrong against the record): 6. Macmillan "statement on the test negotiations" (Aug. 27): the document's footnote says presumably Aug. 26 on Berlin; subject unsupported (reworded, Check added). Sept. 5 letter: "after the Soviet rejection" should read "expected rejection". Chiang letter c was garbled ("he is 'my deep disappointment'"). Testing-3 c was garbled. Somalia: Ethiopian incursions were said to weaken the government; the source says the Cabinet crisis did. Sept. 8 note on the air corridors: the footnote's "this September 8 note" more likely the U.S. reply than a Soviet note; reworded with a Check. Kozlov rumor was Thompson's, not Gromyko's (c rewritten).
- C11 (prose): 4 fragments or garbled lines mended (Iran parent, Ball meeting, Humphrey team's last sentence, Chiang letter).
- C14 (day's order): `follows:` is allowed only within a day; the three same-day pairs hold. No cross-day order added.
- C17 (cites' parentheticals): doc 105 n.1 and n.4 (the Aug. 11 letter; Hansen of the Bureau of the Budget) went into part `-10` and the parent; doc 90 n.2's July 24 memorandum became an entry.
- C31 (the reader's table of items not entered): Aug. 30 Soviet announcement is no pass-over: it is already entered at `cal.1961-08-30.testing-2`. All other rows are routine transmittal lines or items already entered; none rests on a ground other than C9/C10. The Hansen untagged: doc 105 n.4 identifies him as of the Bureau of the Budget; still untagged, no register row.

Counts: C25/26: 2; C7: 8; C8: 9; C1: 47 entries added; C14/C16: 6; C11: 4.

## Cites and `./bib dupes`

`./bib dupes` ranked only the patch's own Laos, Congo and Iran groups high, the Aug. 30 duplicate above, and distinct pairs (Sept. 5 testing order and Macmillan's letter; NSAM 92 and the Sept. 7 Steering Group; Bowles of Sept. 22 and Abel's proposal). No other tree entry records the same act.

Possible additions to entries already in the tree, not made: FRUS doc 70 ¶1 for Kennedy's direction to Taylor at `cal.1961-08-08.testing`; doc 177 n.4 and doc 142 for Soviet corridor note entries already in the tree (`cal.1961-08-26.berlin-and-vienna`).

## Disregarded under C1

Nothing in the assignment narrowed C1. Set aside: the reader's ground that the Aug. 30 announcement is "a date given in a note, not an act" (a dated act is an entry; here it is a duplicate), and the reader's practice of folding several speakers into one part.

## Tokens

About 330,000 in and 55,000 out (estimate).
