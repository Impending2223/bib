# FRUS May 23–26, 1960, list 7: the audit

Patch `inbox/2026-12-02-frus-1960-05-7.yaml`, audited in place by Opus, Dec. 3, 2026. `./bib patch-check` shows 0 errors and 145 warnings. The warnings are "one event?" notices, duplicate flags on new entries of a day that already holds entries of the same thread, and one notice that the edit of `cal.1960-05-24.soviet-union-u2` sets only `n`. Every duplicate flag is a distinct act (below). Nothing was merged, built, committed or pushed.

## What was read

All 27 documents of `notes/frus-reading/1960-05-7.tsv`, each in full: the text, the source note and every footnote. Doc. 318 of FRUS 1958–60, VII, pt. 1, was opened for its note 1 only, which settles what doc. 317 is. The tree's entries for each day the patch touches were read for duplicates, and so were the open patches 6 and 8 (`inbox/2026-12-02-frus-1960-05-6.yaml`, `inbox/2026-12-02-frus-1960-05-8.yaml`). No op was written on an entry that only another open patch adds.

## Counts

- The reader's patch had 54 ops: 53 adds and 1 edit.
- Kept as written: 9 adds.
- Corrected or trimmed: 43 adds and the edit.
- Struck: 1 add. `cal.1960-05-24.middle-east` (Jones at Athens, "By May 24") was dated by nothing in the record. The record is Cargo's memorandum of May 25, so it is now `cal.1960-05-25.middle-east-2` ("By May 25"). Zorlu's later approval is split off as `cal.1960-05-25.middle-east-3`. The old ledger claim was dropped.
- Added: 57 new entries and 7 ops on tree entries. The tree ops are 1 edit (the Norway protest of May 13), 2 `add-words`, 1 `check` and 3 `primary`.
- The patch now holds 109 adds, 2 edits, 2 `add-words`, 1 `check` and 3 `primary`: 117 ops. The ledger holds 109 claims for it. Four claims made during the audit and then not used were dropped: `cal.1960-05-24.cuba-15`, `cal.1960-04-14.cuba-11`, `cal.1960-05-26.laos-3` and `cal.1960-05-25.latin-america-dominican-republic-2`.

## Corrections to the reader's entries

- Dulles at the 445th meeting (`cal.1960-05-24.soviet-union-u2-2`): the reader wrote that the Soviets decided to wreck the summit after a "May 12–13 U.S. statement". The minutes say the decision came "on May 12 or 13", after the U.S. statement, which note 3 dates May 9. The line now says so, and adds that the C–47 was being returned.
- `cal.1960-05-24.defense`: the tag `name:symington-stuart-w` is now `name:symington-william-s`, the key of his Names entry. The line adds Twining (the forces readier than ever), that every service but the Navy had finished its budget testimony (doc. 102), and the approved paragraph 8.
- `cal.1960-05-24.berlin-and-vienna`: the line adds the approved paragraph 6, under which Merchant's group restudies the plans, economic pressure included.
- `cal.1960-05-24.space-2` and the parent: FRUS 1958–60, III, doc. 102, n.2 dates the President's approval of NSC Action No. 2238 May 31; IX, doc. 193, n.11 dates it May 26. The parent now carries a Check on this, not a single date.
- The parent edit (base a66a30ad, still current) now puts doc. 193 first, then Watson, then "Made public:" for Kistiakowsky's account (1976, by FRUS's notes), then "To check:" with Kistiakowsky and X, pt. 1, doc. 153, then the Check on the date.
- `cal.1960-05-24.cuba` (doc. 521): the line adds Miró Cardona, named but not yet arrived, and State's talks with Byrd.
- `cal.1960-05-24.japan-and-korea-treaty`: "the Socialist chairman" is not in the record and was dropped. "The text is in the Supplement" was moved out of the line into the note. The same was done for `cal.1960-05-12.laos-2`, `cal.1960-05-21.laos` and `cal.1960-05-26.indonesia`. `cal.1960-05-12.laos-2` also loses its reference forward to May 26.
- `cal.1960-05-23.japan-and-korea-far-east`: its "To check:" pointed to doc. 157, which patch 6 enters; patch 6's `follows` gives the order, so the pointer was dropped.
- `cal.1960-05-23.soviet-union-u2` (Brosio): the Check on the day was dropped. "Yesterday" and the file number both give May 23.
- `cal.1960-05-24.canada`: doc. 318, n.1 says the May 24 memorandum sent doc. 317 to the NSC. That settles the reader's Check. The line now names the paper, its date and the meeting of May 31.
- `cal.1960-05-25.latin-america` (GT–28): the reader joined two meetings of May 25 in one entry. Cruz Salazar with Stewart and the Chargé Sáenz with Stewart are separate memoranda (nn.2–3). Sáenz's meeting is now `cal.1960-05-25.latin-america-3`.
- `cal.1960-05-25.latin-america-dominican-republic` (DR–24): Hill's written comment of May 26 is now its own entry, `cal.1960-05-26.latin-america-dominican-republic`, because a talk and a comment written after it are separate acts (R8a). The line adds that the consultations with Farland confirmed State's view, since Farland was tagged but missing from the line.
- `cal.1960-05-26.cuba-2` (Rubottom to Bonsal): the reader's line had the sense of the letter reversed. The letter says Amoedo's efforts may have convinced Amoedo and others that dealing with Castro is futile, and that this view would help if it reached the other Latin American governments. The line also adds that Cooley's intransigence is beginning to melt.
- The breakfast of May 26 (doc. 154) is restructured. The parent is the breakfast itself. The statement Hagerty and Harlow drafted afterward is its own entry. `-2` now gives the President's own case on the U–2's loss: the bullet holes, no fighter able to reach 70,000 feet, and the suspension partly for the allies' sake. It also adds Bridges, the Scandinavians and Herter on the Pakistani and Norwegian protests. A new part, `-5`, holds the exchange on disavowal, Johnson's two questions and Rayburn's close.
- `cal.1960-05-26.space` (doc. 103): the line adds the President's limited view of intelligence needs and Goodpaster's directive. Kistiakowsky's pp. 245–46 were dropped from "To check:" because they treat the Feb. 5 meeting; p. 336 is kept.
- `cal.1960-05-26.laos`: Herter was dropped from Names and tags because he is not in the line. The line adds that State accepts Smith's suggestion to offer the advice "since you have asked for it".
- `cal.1960-05-24.europe-and-the-alliance-britain-2`: "through the Embassy at London, eyes only" moved from the line into the note.
- Trimmed to about 100 words: docs. 159, 162, 177, the Dulles and exchange parts of doc. 193, doc. 122 of May 25, doc. 59, doc. 349.

## New entries

All 57 come from documents on the list. Each is dated by its record or, where the record reports an act without a day of its own, given "By" the report's day, with a Check.

- Doc. 193: the Cabinet of May 12; Soviet jamming of the Voice of America, its start early in the week of May 16 and its cut by May 24; *Pravda* on the military budget; Gates on the Berlin plans, May 21; Stans's visit canceled; Kosygin's visit canceled; the C–47 released May 25.
- Doc. 102: Symington's attempt to add $4 billion; Jackson's letter on the satellites; Johnson's call for a crash program.
- Doc. 521: Castro's attack of May 13; the Archbishop of Santiago's letter of May 17; the placards; the plane shot down; Cuba's announcement that it fired on a U.S. ship, and the U.S. protest; the last two independent papers seized; the refineries; Cooley on the Sugar Act; State's talks with Byrd; Freeport Sulphur; Dorticós's tour; Sukarno's visit to Cuba; the new pesos; the refugees' broadcasts.
- Doc. 522: Amoedo's visit to Palm Beach; Bonsal's letters of Apr. 12, 14, 22, 25, May 2 and May 4; López-Fresquet's request; Lobo's talk with Bonsal; Castro on Miró Cardona; the Cuban note on Guantánamo wages.
- Doc. 374 and doc. 375: Cook's article of May 23 and Middleton's of May 24; Macmillan's letter to Whitney.
- Doc. 260: Sukarno's letter of May 24; the arrests of 72 Communist leaders.
- Doc. 147: Jones and Kural at Athens; Zorlu's approval; Jones and IO on Barco after the meeting.
- Doc. 148: Jones's memorandum of May 21.
- Doc. 154: Pakistan's protest note of May 19; the statement after the breakfast; the new part on disavowal.
- Docs. 162 and 163: Fukuda's salmon talks at Moscow; the leak in the Japanese press.
- Doc. 122: the Francis Committee in January; the Budget Bureau's new procedure.
- Doc. 198: State's request to the African missions.
- DR–24: Trujillo's words to an American, dated "By May 13" because Dillon quotes them that day; Hill's comment.
- GT–28: Sáenz's meeting with Stewart.

## Ops on tree entries

- `cal.1960-05-13.soviet-union-u2-4` (Norway), an edit, base 194aa12b. Doc. 154, n.9 says Lange handed Willis the note at Oslo on May 13. `when` becomes "May 13", the note gains the record, and the Check on the day and on the formal protest is settled (`settles:`).
- `cal.1960-05-09.soviet-union-u2`: `add-words` gives the President's account of the Soviet Ambassador telling de Gaulle the USSR expected a fruitful summit, with a `check` asking whether that call is this one.
- `cal.1960-05-06.soviet-union-u2-2`: `add-words` adds that the presses of *USSR* were stopped and the welcome replaced (Dulles, doc. 193).
- `primary` on `cal.1960-05-15.soviet-union` (doc. 193, for the May 15 sentence), `cal.1960-05.cuba-2` (doc. 521, for the appointment) and `cal.1960-06-29.latin-america` (GT–28, n.5, for the signing).

## Duplicate flags (all distinct: `--take keep` at the merge)

- `cal.1960-05-23.soviet-union-u2` (Brosio) against `cal.1960-05-23.soviet-union` (another act).
- The parts of the 445th meeting, `cal.1960-05-24.soviet-union-u2-2` to `-5`, against each other and against `-6` (the jamming cut): each is a separate item or report.
- `cal.1960-05-24.space-2`, `-3` and `-4` against `cal.1960-05-24.space` (Midas in orbit): distinct.
- `cal.1960-05-24.defense-2` against `cal.1960-05-24.defense`: Symington's act, and the Council's talk of it.
- The Cuba entries of May 24 (`cal.1960-05-24.cuba` and `-2` to `-14`), of May 26 (`-2`, `-3` against the tree's `cal.1960-05-26.cuba`), of May 13 and 17, and of Apr. 12, 14, 22 and 25 and May 2: each a separate act.
- The Japan entries of May 25 (`-far-east` to `-far-east-4`): a telegram, a call, a reply and a press report.
- `cal.1960-05-25.foreign-aid` against `-2`; `cal.1960-05-25.indonesia` against `-2`; `cal.1960-05-24.indonesia` against `-2`; the middle-east entries of May 24 and 25; `cal.1960-05-25.latin-america` against `-3`; `cal.1960-05-26.latin-america` against `-2`; `cal.1960-05-30.latin-america-2` against the tree's Villeda Morales entry; `cal.1960-05-26.laos` against `-2`; the britain entries of May 24 and June 2; the breakfast parts of May 26; `cal.1960-05.soviet-union-u2-2` against `cal.1960-05.soviet-union-u2` (Thompson); `cal.1960-05-12.soviet-union-u2-4`, `cal.1960-05-16.soviet-union-u2-13`, `cal.1960-05-19.soviet-union-u2-6` and `cal.1960-05-13.latin-america-dominican-republic-3` against the tree's entries of those days.

## What waits, and on what

- FRUS 1958–60, X, pt. 1, doc. 153 (the 445th meeting, item 3: Time of May 23, the Soviet officials sent home, INR's paper of May 26 on espionage, Lodge's statement) is unread. On the coordinator's instruction it was not read or entered. It stays under "To check:" in `cal.1960-05-24.soviet-union-u2` and waits for a Sonnet reader, then an Opus audit.
- FRUS 1958–60, VI, doc. 509, to which FRUS refers for Bonsal's letter of Apr. 25, is unread. `cal.1960-04-25.cuba-2` holds only the letter's existence and carries the document under "To check:". It waits for a Sonnet reader.
- `cal.1960-05-25.berlin-and-vienna-2` (the C–47 released May 25) carries a Check: it may be the release by the protocol that patch 8 enters under May 24 (`cal.1960-05-24.berlin-and-vienna-3`). Whoever merges patch 8 should compare the two.
- Passed over as undated: the President raising Berlin with Adenauer; Macmillan's question about going to war for Berlin; Khrushchev's homecoming without a speech; Ben-Gurion's remarks to Gore and McGee; de Gaulle chiding Khrushchev about the Soviet satellite in Paris; Rubottom on Roa's inaccessibility; the "clambake" with Castro (n.3, not found). The Swan Island station's testing, by May 24, was not entered because the tree's `cal.1960-05-17.cuba` holds the station ready to broadcast. Britain and Australia's plan to approach Nash is a plan, not an act, and is in the line of `cal.1960-05-26.laos-2`.

## R0

Nothing in the brief or in the caller's messages narrowed what is an entry, except the coordinator's instruction about doc. 153. That instruction applies the owner's rule on models ("an audit never makes the first reading of anything"), not a limit on what is an entry, so it was followed.
