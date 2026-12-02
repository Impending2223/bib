# FRUS Aug. 25–31, 1960, list 6: the audit

Patch `inbox/2026-12-02-frus-1960-08-6.yaml`, audited in place by Opus, Dec. 2, 2026. `./bib patch-check` shows 0 errors. Its 137 warnings are the duplicate flags and the "one event?" notes on entries of one thread and day, and one note on the `edit` of `cal.1960-08-25.congo-2` (it takes FRUS out of "To check:" now that it is read, so it is more than an addition).

## What was read

All 26 documents of `notes/frus-reading/1960-08-6.tsv`, whole, with their source notes and footnotes, from `sources/frus-text/1960-08.json.xz`. Also read: FRUS 1958–60, III, doc. 260 (McCone's report of the London talks, for the duplicate with list 5); III, microfiche supp., doc. 592 (Farley's report of Aug. 12, for the date of Wadsworth's package); XVII, docs. 270–271 (the Djakarta telegram numbers of Aug. 1); XVIII, docs. 198–199 at history.state.gov (Kosaka's talks of Sept. 12); the *Department of State Bulletin*, Sept. 19, 1960, 440–41, at archive.org (the protest note and the Herter–Hammarskjöld letters); the Executive roster for Haiti (`executive/missions.yaml`). The calendar's entries of every day the patch touches were compared, with the ledger and the open patches 4 (merged into the tree during the audit) and 5.

## The ops

The reader's patch had 82 ops: 79 adds, 2 `primary`, 1 `place-key`. The audited patch has 123: 108 adds, and 15 ops on entries not of this patch.

- Held as written: 24 adds, and the `place-key` for Quito.
- Corrected: 50 adds. The lines, the notes, the tags, `when`, `follows`, the time band and the place, as below.
- Struck: 5 adds and 1 `primary`, below.
- Added: 33 new entries, and the Stanleyville beating moved to its own day as a new id; 15 ops on other entries.

## Duplicates found

- `cal.1960-08-12.middle-east` (Caccia gives Herter the Foreign Secretary's message on the Israel–UAR arms race) is the noon meeting already in the tree, `cal.1960-08-12.europe-and-the-alliance-britain`: FRUS XIII, doc. 166 n.2 names a memorandum of "Caccia's conversation with Herter on the occasion of its presentation". Struck; its words go into the tree's entry by `add-words` (FRUS doc. 166 as their source), with `also: middle-east`, Ben-Gurion's name and the unread records under "To check:". The two memoranda of the day (tripartitism, 396.1/8–1260; the arms race, 780.56/8–1260) are taken for two records of one sitting.
- `cal.1960-08-09.testing` (Wadsworth's package) is the tree's `cal.1960-08-10.testing-2`. Struck; Farley's memorandum goes on the tree's entry as `primary` for its first sentence, with a "Check:" that Farley's report of Aug. 12 has the meeting Aug. 10 and his memorandum of Aug. 27 has Aug. 9. A `variant` of the date was tried and refused (a FRUS document is not a registered witness); the Check stands for it. Usachev's dinner remark, which the reader had put in the same line, is its own entry.
- `cal.1960-08-11.testing-4` (the Soviet Annex I counterproposal) is the tree's `cal.1960-08-11.testing`. Struck; Farley's words go in by `add-words` (the agreement on phasing; inspection groups after the Phase I posts), and a `src` row ties doc. 595 to the clause on the 15 posts. Usachev's remark to Popper is its own entry.
- `cal.1960-08-22.testing-2` (the London talks, "By Aug. 22") is patch 5's `cal.1960-08-19.testing` (McCone and Merchant with Macmillan and Ormsby-Gore, "By Aug. 19", from doc. 260): one set of London meetings. Patch 5's entry is kept; this patch's add is struck and its substance goes onto patch 5's entry by `add-words` (Makins present; the recess and the coordination of tactics agreed; the British view of seismic shots and disclosure; no test announced during or just after the recess; Ormsby-Gore "stern" on the quota), with a `names` op (Makins) and a `to-check` op (Tabs A and B). These three ops are on an entry only another open patch adds: patch-check cannot test them, and they wait in `inbox/deferred.yaml` until patch 5 merges. If patch 5's audit renames or strikes `cal.1960-08-19.testing`, the three ops must follow it.
- `cal.1960-08-29.congo-2` (the Stanleyville beating) is not a duplicate but was misdated: the U.S. protest note in the *Bulletin* dates the attack Saturday, Aug. 27. It is now `cal.1960-08-27.congo-3`; the freed id `cal.1960-08-29.congo-2` now holds Hammarskjöld's letter to Herter of Aug. 29. Every pointer to the old id was moved.
- The `primary` on `cal.1960-08-01.congo-3` (Hare's restatement of the NSC decision of Aug. 1) is struck: a later memorandum restating the decision is not its primary record, and the op would have put it ahead of the minutes (doc. 156) in the note. Hare's entry points back to it.
- The `primary` on `cal.1960-08-25.congo-2` became an `edit` (base 3876fa43) that cites FRUS XIV, doc. 191 n.3 first and takes it out of "To check:", leaving telegram 469 itself there; a `src` row and `add-words` ("Ten planes, carrying "food."") with the same record.
- No other add has an entry in the tree, the ledger or patch 5. Every duplicate flag patch-check prints is a distinct act and should be settled at the merge with `./bib resolve ID --take keep`: the same-day entries of `testing` (Aug. 22, 27), `congo` (Aug. 25–31, Sept. 1, 3, 9), `laos` (Aug. 27–31), `indonesia` and `japan` (Aug. 24–31), `latin-america` (Aug. 26, 31), `africa` (Aug. 30), `middle-east` (Aug. 26), `south-asia` (Sept. 7), and `europe-and-the-alliance-france` (Aug. 30).

## Corrections of substance

- `cal.1960-09-12.japan`: the reader had "Kosaka and Dillon talk", from the airgram's "his talk with Under Secretary". FRUS XVIII, doc. 199 shows the trade talk was with Merchant (with MacArthur, Parsons, Adair); the line is now its substance from doc. 199, Dillon's tag removed.
- `cal.1960-08-30.laos` (Johnson and Sarit): the reader gave the points as those of telegram 243; the note says Johnson made "the points as the Department suggested in the telegram printed here", Brown's of Aug. 28. The line now says only that he made the points the Department suggested, the note quoting FRUS. The band is "morning" (the record's word), not "workday morning".
- `cal.1960-08-31.indonesia-2` (Sukarno at Bogor): FRUS's July 30 for Embassy telegram 589 is settled as wrong. Djakarta's own numbers ran 287 and 289 on Aug. 1 (XVII, docs. 270–271), 494 on Aug. 24, 511 on Aug. 25, 615 and 616 on Aug. 31; 589 was therefore sent between Aug. 25 and Aug. 31, and the file number printed with it (798.00/7–3060) carries the same slip of the month. The note says so; "Check: the day of the meeting" stays, now bounded. The date "By Aug. 31" stands.
- `cal.1960-08-29.indonesia` (Luns to Young): the reader's Check on the telegram's number is settled the same way. FRUS n.2 prints 615, the number of Djakarta's telegram in n.1; The Hague's numbers ran 246 on Aug. 26 and 256 on Aug. 28, so the text's "The Hague telegram 268" of Aug. 30 is right.
- Conversations reported without a day of their own now take "By" (R15a): `cal.1960-08-24.indonesia-2`, `cal.1960-08-27.japan`, `cal.1960-08-28.japan`, `cal.1960-08-30.japan-2`.
- `cal.1960-07-11.latin-america-5`: the place Washington is taken out. FRUS says "at the White House", but Eisenhower was at Newport that day with Herter (`cal.1960-07-11.latin-america`); a Check says so. Drew is tagged as Gerald A. Drew, the Haiti roster's ambassador to July 16, 1960.
- `cal.1960-08-26.europe-and-the-alliance-france`: Houghton's changes and the two added sentences were not of Aug. 26 (they came by telegram 862 of Aug. 30); they are now `cal.1960-08-30.europe-and-the-alliance-france-2`, "By Aug. 30", and the letter follows it.
- `cal.1960-08-30.laos-6`: the sitrep's three acts are split: the second paratroop battalion paid Aug. 29 (`cal.1960-08-29.laos-3`), the 5th Military Region being paid Aug. 30 (kept), Brown's message to Ouane (`cal.1960-08-30.laos-12`).
- `cal.1960-08-30.laos-7` (the investiture) and `cal.1960-08-30.laos-5`: the document numbers and the talk about telegrams are out of the lines.
- `cal.1960-08-30.africa` (the Sudan estimate): its number is out of the line, in the note.
- Follows across days taken out: `cal.1960-08-29.congo-3` and `cal.1960-08-29.congo-4` no longer follow the beating, which is of Aug. 27.
- Tags and Names added where a person in the line has a name entry: Flake, Woodward, Walmsley (Walter N. Jr., by the roster), Satterthwaite, Riddleberger, Unger, Johnson (U. Alexis), Jones (Howard P., the Ambassador at Djakarta), Young (Philip, at The Hague), Yamada, Asakai, Abdulgani, Djuanda, Newbegin, Duvalier, Trujillo, Velasco, Chiriboga, Fromer, Merchant, Parsons, Farley, Stelle, Popper, Castro. Jones of the Afghanistan Action Group is left untagged: the page does not say which Jones.
- The Wieschhoff "Check: the name" is dropped: the tree writes Wieschhoff nine times.

## The long lines cut

Brought from 105–117 words to 100–104: `cal.1960-08-29.europe-and-the-alliance`, `cal.1960-08-25.africa`, `cal.1960-08-26.latin-america-2`, `cal.1960-08-26.middle-east-2`, `cal.1960-08-27.testing`, `cal.1960-08-27.congo`, `cal.1960-08-30.africa`, `cal.1960-08-29.berlin-and-vienna`, `cal.1960-08-28.laos`, `cal.1960-08-30.laos-3` (to 93, its reported acts now entries of their own), `cal.1960-08-31.laos-2`, `cal.1960-08-30.vietnam`, `cal.1960-08-30.japan`, `cal.1960-08-31.indonesia-6`, `cal.1960-08-30.europe-and-the-alliance-france`, `cal.1960-08-31.latin-america`, `cal.1960-08-31.latin-america-5`. Cut: asides, color and what other entries now hold; kept: the proposals, the arguments, the decisions and the figures. Figures added from the records: the $5 million the UN spends on imports (Aug. 27), the 21, 17 and 2 meetings on the Congo (Eisenhower to de Gaulle), the tariff averages (the GATT airgram).

## The new entries

- Bowie: `cal.1960-02-20.europe-and-the-alliance` (White to Merchant on the invitation to Bowie).
- Ghana: `cal.1960-03-03.africa` (Flake's despatch), `cal.1960-04-28.africa` (the country paper for Tangier), `cal.1960-05-30.africa` (the Chiefs of Mission conference at Tangier, May 30–June 2). The reader had held the two despatches as leads for want of substance; R0 and R50 make a dated record an entry.
- Test ban, all "By Aug. 27" from Farley's memorandum: Usachev at dinner on the package (`-2`), Usachev to Popper on Annex I (`-3`), Usachev on the parties article (`-4`), the British views on budget shares (`-5`), AFTAC's seismic estimate (`-6`), the working group's two meetings (`-7`); and `cal.1960-08-22.testing-2`, the informal U.S.–U.K. delegation meeting at Geneva (Tab D). Farley's memorandum follows the six.
- Congo: `cal.1960-08-27.congo-3` (the beating, re-dated), `cal.1960-08-29.congo-2` (Hammarskjöld's sympathy to Herter), `cal.1960-08-31.congo-2` (Herter's thanks), with "Made public:" from the press releases of Aug. 30 and 31; the protest note's line now gives its terms.
- Tunisia: `cal.1960-09-07.africa` (the first Soviet Ambassador presents his letter, as Walmsley expected; Check: that he did).
- Laos: `cal.1960-08-27.laos` (the Department's two readings of the Phoumi–Souvanna agreement), `cal.1960-08-27.laos-2` (Johnson back in Bangkok that night), `cal.1960-08-28.laos-2` to `-5` (the Thai Ambassador evacuating Thai nationals; Souvanna ready to resign and enlarge the cabinet; the agreement that the Assembly meet at Luang Prabang; Radio Savannakhet's moderate tone), `cal.1960-08-29.laos` (Brown's optimism), `cal.1960-08-29.laos-2` (Fromer: the Phoumi group's hope of Somsanith), `cal.1960-08-29.laos-3` (the paratroop pay), `cal.1960-08-30.laos-8` (Kong Le's threat), `-9` (the Pathet Lao radio), `-10` (Merchant at the Secretary's Staff Meeting; the interagency meeting follows it), `-11` (Anderson's briefing memorandum), `-12` (Brown's message to Ouane).
- *Karel Doorman*: `cal.1960-08-28.indonesia` (Young finds Yamada's proposal reasonable), split from the reader's Aug. 28 line; `cal.1960-08-27.indonesia` now follows `cal.1960-08-27.japan` ("Foregoing drafted prior receipt Tokyo's 650").
- de Gaulle: `cal.1960-08-30.europe-and-the-alliance-france-2`, above.
- Ecuador: `cal.1960-06-05.latin-america` (Velasco elected, Check: the returns), `cal.1960-08-31.latin-america-6` (Chiriboga and Vance Brand on a $5 million housing loan, "By Aug. 31"), `cal.1961-10-31.latin-america` (the DLF's $5 million loan agreement with the Ecuadoran Housing Bank, from EC–18 n.3).

## What waits, and on what

- The three ops on patch 5's `cal.1960-08-19.testing` wait on that patch's merge.
- FRUS XVIII, doc. 198 (Kosaka with Herter, Sept. 12) waits for the September run; it is under "To check:" in `cal.1960-09-12.japan`.
- JCSM–232–60 of June 6 and Felt's memorandum of June 30 (FRUS I, doc. 178) wait for the June run; both are under "To check:" in `cal.1960-08-30.vietnam`.
- The telegrams FRUS XVI and XVII print only in their microfiche supplements are not online (history.state.gov returns 404 for those volumes' supplements); they stay under "To check:".
- The day of the Bogor meeting (telegram 589 sent Aug. 25–31), the day of the Luang Prabang investiture and vote, the Velasco returns, who met at Tangier, the Soviet Ambassador's credentials at Tunis, and Usachev's three remarks each carry a "Check:".
- The *Bulletin* of Sept. 12, 1960, 421 (background to the Stanleyville note) is not read.
- Nothing in the brief narrowed what is an entry, so nothing was disregarded under R0.
