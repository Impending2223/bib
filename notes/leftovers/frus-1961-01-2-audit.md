# Audit of run frus-1961-01-2 (Opus, Dec. 10, 2026)

The patch audited: `inbox/2026-12-10-frus-1961-01-2.yaml`, a Sonnet reader's entries from 16 of the 44 documents of FRUS for January 1961, part 2. The reader's note: `notes/leftovers/frus-1961-01-2.md`. The patch is corrected in place. The reader's note is left as written. Sittings follow ruling 114 as amended on Dec. 10: a sitting is one parent entry, and each speech or item of business is a part. Nothing in the brief or in the sources narrowed what is an entry, so nothing was disregarded under R0.

## Counts

- The reader's patch: 67 ops (44 add, 10 follows, 6 add-words, 4 primary, 2 edit, 1 check).
- The patch now: 150 ops (98 add, 24 follows, 8 add-words, 6 names, 5 edit, 4 check, 4 primary, 1 also).
- Of the reader's 44 new entries, all 44 are kept under their ids, and all 44 are changed: lines cut to the event and to about 100 words or less, document forms and numbers taken out of the lines, Made public sentences set by ruling 121, tags matched to the Names line, and fields added where the record gives them.
- New entries added by the audit: 54. Most come from splitting a reader's line that told several acts, or from events the documents date that the reader did not enter.
- Struck: no new entry. The reader's `check` op on cal.1961-01-12.congo-lumumba became an `edit` (kind `correct`), and the reader's two `edit` ops on cal.1961-01-12.space and cal.1961-01-12.defense were rewritten with fresh bases.
- `./bib patch-check`: 0 errors, 145 warnings.

## What was read

- The 16 documents on history.state.gov, with their source notes and footnotes: FRUS 1961–63, V, docs. 3, 4 and 8; VII–IX, microfiche supplement, docs. 1 and 228; XX, docs. 5, 6 and 7; XXV, doc. 84; FRUS 1964–68, XXIII, docs. 54–58, 61 and 63.
- FRUS 1961–63, XX, doc. 4, for Dulles's Congo briefing at the 474th meeting.
- FRUS 1958–60, III, docs. 131 and 133, for the shelter and Polaris items of the 474th meeting.
- The *Department of State Bulletin*, Feb. 6, 1961, pp. 177–178, on archive.org, for the two notes on the tanker Sverdlovsk.
- The calendar entries of every day the patch touches, and the open patches frus-1961-01-1, -2b, -3 and -4, for duplicates.

## The Soviet and Berlin entries (V, docs. 3, 4, 8)

- The Cuban National Day reception of Jan. 2 is now a parent entry, cal.1961-01-02.soviet-union, with Khrushchev's remarks (-2) and Mikoyan's (-3) as parts. The congress put off to Oct. 17 is its own entry, cal.1961-01-02.soviet-union-leadership, dated by the review.
- Khrushchev's public statement on Berlin (cal.1961-01-04.berlin-and-vienna-2) is split from his talk with the Icelandic ambassador; the talk follows it.
- The Soviet note of Jan. 7: the Made public sentence is gone, since doc. 3 does not say whether the note stayed private; the entry carries a Check on whether it was published, and telegram 1570 stands behind To check.
- Jan. 12: the East German conclusions (cal.1961-01-12.berlin-and-vienna) and the renewed trade pacts (-2) are two entries. The CIA review is trimmed to its own reading. Bakayev's press conference loses its Made public sentence (it was public).
- The Sverdlovsk incident is three entries from the Bulletin: the encounter at sea on the night of Jan. 13 (cal.1961-01-13.soviet-union-2), the Soviet note of Jan. 14 (cal.1961-01-14.soviet-union, rewritten from the note's text) and the U.S. note of Jan. 19 (cal.1961-01-19.soviet-union).
- *Kommunist*'s printing of Khrushchev's speech (Jan. 17) keeps only the printing; the CIA's reading of it moved to the review of Jan. 18.
- The review of Jan. 18 (doc. 8) gave nine reports, now entries cal.1961-01-18.soviet-union-2 to -10, cal.1961-01-18.berlin-and-vienna-2 and cal.1960-12.berlin-and-vienna (Ulbricht to the SED Central Committee, December). The task force's test-ban advice (cal.1961-01-18.testing) and the press reports of it (-2) are two entries.
- Doc. 4: Stevenson's call to Kennedy (cal.1961-01-13.soviet-union) and his urging of Rusk and Bowles (cal.1961-01-13.soviet-union-3) are two entries.
- Check ops on cal.1960-10-04.berlin-and-vienna and cal.1960-11-07.europe-and-the-alliance-federal-republic, where doc. 3's account of the notes of the autumn differs from those entries.

## The NSC's 474th meeting (VII–IX supplement, docs. 1 and 228; XXV, doc. 84)

- The parent, cal.1961-01-12.transition-and-staff-nsc, now names who sat and is tagged for each of them. Its parts are the items of the minutes, in their order, linked by `follows`: space, testing, defense-2, intelligence to intelligence-5, defense, defense-4, intelligence-6, and the closing parts -2 (Gray's figures), -5 (Eisenhower's farewell) and -6 (Gates's thanks).
- The tree's cal.1961-01-12.space and cal.1961-01-12.defense are made parts by edit (bases bd8a5da0 and 9d847ef2). Each edit sets only `part_of` and `n`, and settles the Check the entry held. Add-words give the Polaris item and the shelter splits; names ops add the speakers.
- Boggs's memorandum (XXV, doc. 84) is cited on the Hull Board part. Gray's talk with Bundy, which it reports, is a new entry, cal.1961-01-12.intelligence-7.

## The Congo entries (XX, docs. 5–7; XXIII, docs. 54–58, 61, 63)

- Doc. 5 (Herter's telegram of Jan. 12) is trimmed to the instruction, and the acts it reports are their own entries: telegram 322 of Jan. 11 (cal.1961-01-11.congo), the Casablanca report (cal.1961-01-12.congo-3) and the Kivu kidnapping (-4).
- Doc. 54: the tree's cal.1961-01-12.congo-lumumba is rewritten by an edit of kind `correct` (base 3ee10482). The forecast of a garrison mutiny was the Congolese leader's opinion, not the Station's; the correcting sentence names doc. 54. New entries: the police near mutiny (cal.1961-01-10.congo-3), the leader's call with Mobutu (cal.1961-01-11.congo-lumumba-2), Devlin's return (cal.1961-01-12.congo-lumumba-2) and the meeting set for that afternoon (-3, with a Check on whether it was held).
- Doc. 55 is a primary and add-words on the tree's cal.1961-01-13.congo-lumumba. Tweedy's talks with State are a new entry (cal.1961-01-13.congo-lumumba-3).
- Docs. 56 and 57 (Jan. 14): the Thysville mutiny (cal.1961-01-14.congo-2), the government's pay pledge (-3) and the Department's instructions to Timberlake (-4) are entries; the reader's single line on the CIA–State note became five acts, cal.1961-01-14.congo-lumumba-2 to -6, ordered by `follows`.
- Doc. 56's later reports are entries: Camp Nkoklo (cal.1961-01-15.congo-lumumba), the Tshombe letters (-2, with the CIA's view of 1966 moved to a gloss under R19b), Tshombe's payment to Mobutu (cal.1961.congo, after the Coquilhatville conference) and the papers reviewed in 1963 and 1966.
- Doc. 58 and doc. 61: Bomboko's request to Belgium (cal.1961-01-16.congo), the Belgian proposal to NATO (-2), the planning with the French (-3), the briefing at Paris (cal.1961-01-16.congo-lumumba-2), Burgess's message (-3) and Tweedy's word to Satterthwaite (-4).
- Doc. 7, the briefing paper for the meeting of Jan. 19, dated nine events; they are cal.1961-01-18.congo and cal.1961-01-18.congo-2 to -9. The id cal.1961-01-18.congo, claimed by the reader for the paper, now holds the Manono invasion; its ledger row was dropped and claimed again with the new words. The paper itself is the same Stoessel memorandum that patch frus-1961-01-4 adds as cal.1961-01-18.berlin-and-vienna, so this patch makes ops on that entry rather than a second one.
- Doc. 6 (editorial note): the reader's lines that told several days are split one a day (the CIA reports of Feb. 7, 8 and 9; the Elisabethville telegrams of Feb. 9 and 10; the démarche to Munongo, Feb. 10). The escape announcement of Feb. 10 keeps only that act; the death announcement goes to the tree's cal.1961-02-13.congo by add-words. Resolution 1601 is cal.1961-04-15.congo. The tree's cal.1961-01-17.congo takes a primary, add-words and a gloss (the UN Commission's findings, and the Senate Select Committee's of 1975), and cal.1961-11-11.congo takes a primary, add-words and an edit (base 24b02970) that settles its Check on the day.
- Doc. 63: cal.1961-01-20.congo-lumumba-2 and cal.1961-01-21.congo-lumumba and -2 are rewritten; a `follows` link that the record does not support is removed.

## Ops on an entry that only another open patch adds

- cal.1961-01-18.berlin-and-vienna, added by patch frus-1961-01-4: an `add-words` (the Congo paper sent with it), an `also` (congo), a `names` op (Herter, Lumumba, Kasavubu, Stoessel, Goodpaster) and a `check` (whether both papers sit in the same file, 711.11–KE/1–1861). These wait until that patch merges.

## Duplicates and the other patches

- patch-check flags 61 duplicates. Every one is a sibling of the same day or a distinct act (a part of the 474th meeting, one of the reports of Jan. 18, one of the Jan. 14 acts). None is the same event. All 61 take `./bib resolve ID --take keep`.
- Patch frus-1961-01-1 adds cal.1961-01-12.congo-2, Dulles's Congo report at the 474th meeting. It is the same item as this patch's cal.1961-01-12.intelligence-6. That patch was not edited; at the merge, -1's entry should be combined into intelligence-6, or made a `part_of` cal.1961-01-12.transition-and-staff-nsc.
- Patch frus-1961-01-3 adds cal.1961-01-12.congo-5 (Belgium ready to aid Bomboko), cal.1961-01-14.congo-5, cal.1961-01-19.congo and -2, and cal.1961-01-22.congo. They are related acts, not the same ones. The request itself is this patch's cal.1961-01-16.congo; its Check notes that XX, doc. 9, n.5, in patch -3, has Belgium answer it on Jan. 12, before the day doc. 61 gives.
- The notes of Sept. 26 and Oct. 26, 1960, are already entered by small-readings-x5.

## The defaults taken

- Office-holders named for a title, by the roster or the tree (ruling 130): the Vice President is Nixon; the Attorney General, Rogers; the station chief, Devlin; the Ambassador at Léopoldville, Timberlake; the incoming Secretary, Rusk; the President, Eisenhower.
- The remarks at the Cuban reception are parts of one sitting, by ruling 114 as amended.
- The Coquilhatville conference is taken to open Apr. 24, 1961, so Tshombe's payment is `at: after 1961-04-24`, with a Check on the conference's dates.
- The Sverdlovsk encounter is timed in Havana's zone, the nearest; the entry's Check says so.

## Grounds for items in the documents that are not new entries

- Tweedy's covering memoranda (XXIII, docs. 55 and 61): transmittals, R18. Their contents are entered.
- Fields's memorandum for the record (doc. 57) and Boggs's memorandum (XXV, doc. 84) are the records cited, and each act they report is entered.
- The Senate Select Committee's findings of 1975: outside the span, R1. They are in the gloss on cal.1961-01-17.congo.

## What waits

- The 28 documents the reader marked "Not reached" wait for a Sonnet reader (patch frus-1961-01-2b). The audit made no first reading of them.
- The four ops on cal.1961-01-18.berlin-and-vienna wait for patch frus-1961-01-4 to merge.
- Records named in the entries' To check sentences, for a Sonnet reader: FRUS 1961–63, XX, doc. 8 (on the démarche to Munongo); telegram 1570 from Moscow; Polto 948 (not found by the FRUS editors); telegrams 322, 0636 and 1930; despatch 295; the UN Commission's report.

## People

- No rows were added to `sources/people.yaml` by the audit. The reader's three rows (viktor-bakayev, joseph-wolf, philip-clock) were checked and are correct. mason-norman-p is already in the names.
