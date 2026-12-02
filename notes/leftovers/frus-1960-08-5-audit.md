# FRUS Aug. 18–24, 1960, list 5: the audit

The patch is `inbox/2026-12-02-frus-1960-08-5.yaml`. The reader handed in 54 new entries and 1 other op (a `follows` on the tree's `cal.1960-08-18.congo-2`). After the audit it holds 94 new entries and 4 other ops: the reader's `follows`, an `edit` of the place of `cal.1960-08-18.congo-2`, and two `check` ops (on `cal.1960-08-16.laos-2` and `cal.1960-08-13.europe-and-the-alliance-federal-republic`). `./bib patch-check` shows 0 errors; its 130 warnings are all the merge's "one event?" flags on entries of one day and thread. Nothing in either brief narrowed what is an entry, so nothing was disregarded under R0. The reader's note left several dated events out "under R8a, topic only"; R8a says what a line holds, not what is an entry, so those events are entered here (R5).

## What was read

All 26 documents on the list, whole, from `sources/frus-text/1960-08.json.xz`, with their source notes and footnotes. To settle the 456th meeting's place: FRUS 1958–60, XIV, doc. 180 (its heading), XIX, doc. 346 (the editorial note on the same meeting), VI, doc. 577 (the Cuba meeting at the White House that morning, already cited in the tree), and the Public Papers of 1960–61, items 263–268. The tree's and the ledger's entries of every day the patch touches, and patches 4 (merged into the tree while the audit ran) and 6.

## Counts

- Held as the reader wrote them: 14 adds and the reader's `follows` op.
- Notes or tags only changed: 10 adds (forward "See" links taken out, back links and Checks added, a missing tag).
- Lines or fields corrected: 30 adds. The chief corrections are below.
- Struck: none. One add of the reader's was split (the Department's telegrams 214 and 215 of Aug. 20, two cables), and parts of two lines moved to entries of their own.
- Added: 40 entries, 1 `edit`, 2 `check` ops, listed below.

## Corrections of note

- The 456th NSC meeting, Aug. 18 (`cal.1960-08-18.africa-2`, `cal.1960-08-18.laos-3`): placed in Washington, not Newport. Volume XIV, doc. 180, alone prints "Newport, Rhode Island"; volume XVI, doc. 373, prints Washington; and the same principals (Gates, Dillon, Anderson, Lemnitzer, Dulles, Gray) met Eisenhower at the White House at 11:05 a.m. that morning (VI, doc. 577), while the Public Papers put his news conferences of Aug. 17 and 24 in the Executive Office Building. This is the evidence the list 3 audit weighed for the 455th. The hour, 9 a.m., is doc. 180's and is kept. The same correction goes to the tree's entry of the meeting's Congo item, `cal.1960-08-18.congo-2`, by an `edit` (place, and the same sentence in its note).
- `cal.1960-08-17.congo-6`: the record says only that the U.S. Mission at the UN talked with Hammarskjöld; the reader had made it Lodge. Lodge's tag is off. The reader's Check quoting Timberlake's denial is gone: Timberlake mistook the cable for one of his own.
- `cal.1960-08-17.congo-8`: Drake's detention is not dated "yesterday" in the record; it is now in the Aug. 18 call, where his papers were brought in.
- `cal.1960-08-19.testing-2`: the line had Eisenhower declining to engage if Kennedy won; the record says Kennedy would not wish to engage with this Administration.
- `cal.1960-08-20.latin-america`: Castro was in "Names:" and tagged but not in the line; out. Dreier, in the line, tagged.
- `cal.1960-08-22.latin-america` and `-2`, `cal.1960-08-22.united-nations`: dated "By" their reports (R15a), with "Check: the day". The Shaha request and Stebbins's word to Nepal's Acting Prime Minister are now two entries.
- `cal.1960-08-24.latin-america-2`: the line had the Embassy sending Lemus's telegram to Herter as part of Lemus's act; that was done at the meeting, and is in `-3`.
- Tags added for persons in the lines who have name entries: Abbot E. Smith, Haydn Williams (the Acting Assistant Secretary of Defense in doc. 353; the only Williams in International Security Affairs that year), Quinim, Addis, Calhoun, Goodpaster, McConaughy, Parsons, Stebbins, Dreier, Yun Po-sun, Timberlake, Hammarskjöld.
- Forward "See" links taken out (a note points back): Apr. 22 to Aug. 22, Aug. 15 to Aug. 16, Aug. 16 to Aug. 19, Aug. 19 to Sept. 10, Aug. 20 to Aug. 22, Aug. 22 to Aug. 24.
- The reader's Aug. 15 talk in patch 4 is now in the tree, so `cal.1960-08-19.testing` links `[[cal.1960-08-15.testing]]` in place of its sentence, and its Check names Merchant's London talks of Aug. 16 and 17.

## The name tags built from FRUS's lists of persons

Fifteen of the patch's `name:` keys come only from FRUS's lists of persons (`sources/frus-names/persons.json`), not from Part III, the rosters or the register (`sources/people.yaml`): Alejos, Bendfeldt, Bunche, Falaize, Green, Koirala, Lemus, Moekarto, Ormsby-Gore, Ortiz Mancía, Porras, Sarit, Shaha, Turkel, and Addis (added in the audit). Each has a name entry on the Names pages (`lives.everyone`), and each list's description fits the man the line names, by post and date: Bendfeldt, Guatemala's Finance Minister from 1960; Green, Senator from Rhode Island; Moekarto, Indonesia's Ambassador; Porras, Peru's Foreign Minister to September 1960; Shaha, Nepal's Ambassador to the United States; Turkel, Ambassador to the Inter-American Economic and Social Council from December 1959; Falaize, French Ambassador to Laos; Addis, British Ambassador to Laos; Lemus, President of El Salvador; Ortiz Mancía, its Foreign Minister; Alejos, Guatemala's Ambassador; Koirala, Nepal's Prime Minister; Bunche, the UN's Under Secretary-General in the Congo; Sarit; Ormsby-Gore. All are kept. None is in `sources/people.yaml`; if the register alone is meant to hold such tags, these fifteen are the ones to take out, and four of them (Bendfeldt, Green, Moekarto, Porras) appear in the calendar for the first time in this patch. Not tagged: Lavallee (the lists' Jerome R. Lavallee is of 1952–54 and the Office of African Affairs; not proved the same man), Tiao Khamphan (the lists' Khamphan Panya is another man), and those with no entry (Grootaert, Kettani, Kashamura, Mbuyi, Zellweger, Rubio Melhado, Rodríguez Ruiz, Supeni).

## Long lines cut

Rich lines were held to about 100 words (ruling 114). Cut from over 100: the NSC on Laos (116 to 108), Brown's telegram of Aug. 22 (108 to 100), the Africa item (101 to 100), the Department to the African posts (107 to 100), the Board of National Estimates (107 to 102, its line on Lumumba's possible assassination added), the Adenauer telegram (110 to 104), the points for Chang (115 to 99). The Department's answer of Aug. 22 stays at 104, rewritten to add its rejection of Brown's Premier-designate point. Lines the reader wrote at 93–102 that the audit rewrote to give the record's substance stand at 101 to 108: the Lumumba call (108) and Grootaert (103), Timberlake's answer (101), the McCone report (102), Porras (102), Lemus and Kalijarvi (102), the Korea membership cable (104). Each gives several separate points the record treats as its substance; none runs to the 125–150 words the brief warns of.

## Added entries

- From doc. 182: Lumumba's choice of Mbuyi as Ambassador, "decided yesterday" (`cal.1960-08-17.congo-12`).
- From doc. 183 n.3: Lumumba's press conference of Aug. 19 (`cal.1960-08-19.congo-3`), which Timberlake's telegram cites and now follows.
- From doc. 33: the Joint Chiefs' views of July 28 (`cal.1960-07-28.africa-2`); Reid's amplification of Stans's remarks, Aug. 29 (`cal.1960-08-29.africa`); Reid's proposals to Gerard Smith, Sept. 9 (`cal.1960-09-09.africa-2`). Johnson's transmittal of Aug. 30 is a transmittal (R18) and is not entered.
- From doc. 353: Crowe's telegram of Aug. 6 (`cal.1960-08-06.africa`); the Aug. 15 entry now carries the agreements Hare reached with Knight and Yates, with a Check on their day.
- From doc. 373: the Australians' advice of Aug. 17 against a U.S.-backed attack on Vientiane (`cal.1960-08-17.laos-16`).
- From doc. 374: Allen Dulles's call to Parsons and Parsons's talk with Dillon before it (`cal.1960-08-18.laos-8`, `-9`), split from the memorandum under R8a (a call, and what was written after it).
- From doc. 376: Falaize's proposal and the French démarche in Paris, both reported Aug. 18 (`cal.1960-08-18.laos-6`, `-7`); State's word to Brown, Kong Le's threat to the British attaché, Souvanna's failed first overture, all by Aug. 19 (`cal.1960-08-19.laos-4`, `-5`, `-6`). The King's hope for a negotiated settlement is a state of mind, not an act, and is left in the synopsis's line.
- From docs. 377–379: telegram 215 apart from 214 (`cal.1960-08-20.laos-3`); the military attaché's call on Ouane (`cal.1960-08-22.laos-6`, which Brown's telegram follows); Souvanna's moves against Kong Le, his public appeal, and the Palace Secretary's word to Zellweger, all by Aug. 22 (`cal.1960-08-22.laos-7`, `-8`, `-9`).
- From doc. 148: Stebbins and the Acting Prime Minister (`cal.1960-08-22.united-nations-2`).
- From doc. 147: McConaughy's talk with the Vice Minister of Aug. 16 (`cal.1960-08-16.korea`); Chang Myon's interviews of Aug. 19–20 (`cal.1960-08-19.korea`), with a Check on the note's date for telegram 216.
- From doc. 272's source note: Moekarto's farewell call on Herter, Aug. 10 (`cal.1960-08-10.indonesia-2`); Herter's briefing memorandum, Aug. 12 (`cal.1960-08-12.indonesia`).
- From PM–51: the President's approval of the nine-point program, Apr. 19 (`cal.1960-04-19.latin-america-panama`); the wage and teachers' raises of May 1 (`cal.1960-05-01.latin-america-panama`, `-2`); the water rate of July 1 (`cal.1960-07-01.latin-america-panama`); the relief act signed July 14 (`cal.1960-07-14.latin-america-panama-2`, "Check: the statute"); the apprentices of July (`cal.1960-07.latin-america-panama`); Green's letter of Aug. 12 (`cal.1960-08-12.latin-america-panama-2`); McCabe's reply and Goodpaster's request, Aug. 15 (`cal.1960-08-15.latin-america-panama`, `-2`).
- From PE–48 n.3: Herter's proposal on the Dominican Republic at the Sixth Meeting, Aug. 18 (`cal.1960-08-18.latin-america-dominican-republic`), its text behind "To check:".
- From GT–30: the Guatemalan bank loan, the development plan, and Ydígoras's refusal of the Petén project, all by Aug. 19 (`cal.1960-08-19.latin-america-3`, `-4`, `-5`); the Finance Minister's call now follows the loan.
- From ES–18: Kalijarvi's talk with Lemus's aides before the audience and with Rubio Melhado after it (`cal.1960-08-24.latin-america-4`, `-5`), and the students sent out of the country, by Aug. 24 (`cal.1960-08-24.latin-america-6`).

## Duplicates

- No add in this patch duplicates an entry of the tree on its own day; every "one event?" flag the merge raises on this patch is a distinct act: settle each `--take keep`. That includes `cal.1960-08-19.korea` against the tree's `cal.1960-08-19.japan-and-korea` (the House's vote; these are Chang's interviews).
- Patch 4's `cal.1960-08-15.testing` (Eisenhower and McCone before London): this patch holds no Aug. 15 entry of that talk. Its `cal.1960-08-19.testing` (the London talks) mentioned it in words; it now links it.
- Probable duplicate across patches: patch 6's `cal.1960-08-22.testing-2` (by Aug. 22, McCone and Merchant with Ormsby-Gore and Makins in London) records the same London talks as this patch's `cal.1960-08-19.testing` (by Aug. 19, the same two with Macmillan and Ormsby-Gore): the same moratorium of two years plus three to six months, the British view of about ten inspections, the fallback set aside. This patch's entry is kept, as the earlier bound. Patch 6 is not edited. Once both are merged: `./bib combine cal.1960-08-19.testing cal.1960-08-22.testing-2`, unless patch 6's audit finds that its Tabs A and B date a separate sitting.
- Possible duplicate across days: the tree's `cal.1960-08-16.laos-2` (the Assembly votes Souvanna Prime Minister, Aug. 16, from Marolda and Guan) and this patch's `cal.1960-08-17.laos-11` (the investiture, the morning of Aug. 17, from the Joint Situation Report). The record and doc. 368 (the vote expected "tomorrow" on the night of Aug. 16) point to Aug. 17; Aug. 16 may be the presentation only. Both entries carry a Check; the merge will not flag the pair, since the days differ.

## Ops on entries another open patch adds

None. Patch 4 is now in the tree, so the links to its entries (`cal.1960-08-15.testing`, `cal.1960-08-16.europe-and-the-alliance-france`, `cal.1960-08-17.europe-and-the-alliance-france`, `cal.1960-08-17.congo-11`, `cal.1960-08-17.laos-14`, `cal.1960-08-18.laos-5`, `cal.1960-08-16.congo`) were tested by patch-check.

## What waits

- FRUS 1958–60, XIX, doc. 346, the editorial note printing Allen Dulles's briefing on the Sino-Soviet dispute at the 456th meeting and Eisenhower's remarks on China, is on no reading list and is not in the calendar. It goes to a Sonnet reader first and then to an audit (the standing rule for an item that missed the first pass).
- The records the notes name and the series does not hold, all behind "To check:": telegrams 434, 453 and 495 (the Congo), 93 from Pretoria, 197 and 216 (Korea), 225 to Djakarta, 332 from Vientiane and 651 from Paris, Herter's memorandum of Aug. 12, the JCS memorandum of July 28, and the Bulletin's text of Herter's statement of Aug. 18.
- The Check sentences: the days of the "By" entries; who at the Mission saw Hammarskjöld on Aug. 17; the day of Hare's agreements with Knight and Yates; Souvanna's commander in chief (Ouane, by doc. 378); the statute of July 14; telegram 216's date; the day of Brown's delivery to Souvanna (doc. 382 is headed Aug. 25, midnight); the investiture's day.
- Not entered, as undated in the record or not an act: the Van Der Meersch calls (doc. 182, no day); Lemus's earlier requests for tear gas and the coast guard vessels; Phoumi's radio and his new administration in the south (continuing); Eisenhower's talk with Ambassador Young on West Irian (doc. 272 n.2, no day or record); the Peruvian decision to ask for the Seventh Meeting (PE–48, no day); Nepal's moves at the 1959 General Assembly (before the span).
