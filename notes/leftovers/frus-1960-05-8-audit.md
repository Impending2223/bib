# FRUS May 1960, list 8: the audit

The patch: `inbox/2026-12-02-frus-1960-05-8.yaml`. The reader's note: `notes/leftovers/frus-1960-05-8.md`. Audited on Opus, Dec. 2–3, 2026. `./bib patch-check` ends with 0 errors and 113 warnings. Every warning says "one event?" or "a duplicate of".

## What was read

All 24 documents on `notes/frus-reading/1960-05-8.tsv` were read whole, from `sources/frus-text/1960-05.json.xz`, notes included. Each entry was checked against its page, word for word. The checks covered the people, the figures, the date, the hour and zone, the place, the wording (R19), the threads, `follows`, `Names:` and the `name:` tags.

The documents were: III 104; IV 124; V 34, 35; V microfiche supplement HA–20; VI 523; VII pt. 1 318; IX 293; X pt. 2 156, 157; XIII 149, 258; XIV 30; XV 450; XVI 350; XVII 261–265; XVIII 164, 165, 167, 168.

## The counts

The reader's patch held 75 adds, 3 place-keys and 4 other ops: the three ops on `cal.1960-05-30.africa` and the tag op on `cal.1960-05-07.yugoslavia`.

- Checked: all 82 ops.
- Kept as they were: the 3 place-keys and the 4 other ops.
- Changed: 72 adds. In most of them the only change is the period after the cite's parenthetical, before "Made public:", which is the tree's usual form.
- Struck: 3 adds, listed below.
- Added: 29 entries and 11 other ops.

The patch now holds 101 adds and 18 other ops.

## Struck

- `cal.1960-06-11.canada` and `cal.1960-06-11.space` are folded into one new entry, `cal.1960-06-11.transition-and-staff-nsc`. That follows the precedent of `cal.1960-05-13.oil`: one entry for a meeting's approvals. Both claims are dropped from the ledger.
- `cal.1960-05-31.cuba-2` said "Mann is to take the oil deal up with Anderson". That is the meeting the June list 3 reader enters as `cal.1960-05-31.cuba-4`, Anderson's office on May 31. The claim is dropped. The merger should add doc. 523 to that entry: it says the meeting is "this morning" and is held at Dillon's request. The merger should also add `follows: cal.1960-05-31.cuba`.

## The main corrections

**The 446th NSC meeting, May 31.**
- The parent entry is rewritten from the agenda in III, doc. 104. It has six items. "Amory on Turkey" and Amory are dropped, since they come from X, pt. 2, doc. 366, which this list did not read. It now cites docs. 104, 318 and 168, and doc. 167 for the hour of 2:30 p.m.
- The tree's Turkey item, `cal.1960-05-31.europe-and-the-alliance-turkey`, gets `part_of` the parent (an edit, base 82591c24). It also gets `follows` japan-2, in agenda order.
- The order of the items is: Canada follows Turkey; space follows Canada.
- The trade remark (`cal.1960-05-31.trade`) is dated May 31, not "By May 31". It follows the CIA's Japan briefing, because it was made in the item 1 discussion. "His visit" is Dillon's own visit to Japan, by n.14.
- A new entry, `cal.1960-05.trade`, holds the West German–Japanese trade agreement itself, signed "last week".

**Japan.**
- The President's later deletion of the paragraph 60 words is cut from `japan-2`, together with its Check. The record gives it no date. FRUS XVIII, doc. 175 (NSC 6008/1, June 11) is on June list 3 and dates the approval, so it is left to that reader.
- `japan-2` now has the President's instruction that Country Teams stay non-committal. The unsupported "Anderson a three-year phase-out" is cut.
- "Sato" becomes "Satō".
- Sneider, the drafter, is taken out of `cal.1960-05-27.japan`.
- `cal.1960-05-26.japan-and-korea-far-east-3` now opens "In reply". Its Check notes that the file number dates it May 26.
- The reader's note says this entry answers patch 7's telegram 2786. That is wrong: telegram 2795 answers Tokyo's 3871 (doc. 164 n.4).

**Indonesia.**
- These words are not in doc. 262 and are struck: "chosen to give no offense" on `-27-3`, and "earlier in the day" on `-27-4`.
- The Cabinet entry names De Quay and Luns.
- The Eisenhower–Herter call (`-28`) now has:
  - the report of the declaration from John Eisenhower or Goodpaster;
  - the June 11 or 12 departure;
  - "Gettysburg" without a State.
- The De Quay–Rahman talk and the joint communiqué are split into two entries.
- The British reaction is split from the Australian one.
- The Henderson tag becomes `henderson-john-w`, the Chargé at Djakarta, not Horace E. Henderson.
- Every Van Roijen tag becomes `roijen-jean-herman-van`. The tree's `roijen-jan-herman-van` does not resolve, and four tree entries carry it: `cal.1960-01-08.indonesia-9`, `cal.1960-03-10.indonesia-2`, `cal.1960-05-14.indonesia-2` and `cal.1960-05-17.indonesia`. Each now gets a `tag` op in this patch.
- Patch 4's wrong Young is fixed by `tag` ops on `cal.1960-05-16.indonesia` and `cal.1960-05-19.indonesia`: `young-kenneth-t-jr` out, `young-philip` in.

**Other threads.**
- Middle East:
  - Mansoura is now "an account the Embassy calls inaccurate" (R19). The Fulbright tag there is removed.
  - "Boghdadi" is written "Baghdadi", to match the name's key.
- Berlin: the Mission's inference about Khrushchev moves from May 20 to the May 28 airgram, where it belongs.
- Yugoslavia:
  - The Subotica toast loses "some read it as a tilt toward the East" and gains the Vojvodina tour.
  - May 26 says only what Rankin's words bear.
  - May 30 gains Rankin's statement that the U-2 flew without specific authorization from Washington, and that the cancellation was decided in Moscow.
- Laos: May 29 gains the Assembly figures, Phoumi's and the Embassy's.
- Cuba, May 31:
  - The line gains Mann's "steady pressure" remark.
  - The line said the sugar legislation had passed. In fact Rubottom wants it passed first.
- Canada:
  - The May 18 speech loses Dillon's comment and gains "To check: House of Commons Debates".
  - The President's letter of May 25 loses its place.
- Haiti:
  - `at:` is corrected on `cal.1960-03.latin-america-3` (to `before 1960-03-01`) and added to `cal.1960-05.latin-america-2`.
  - No place is set for June 3–4. Haiti has no polity in `sources/polities.yaml`, and the record does not name the city.
- Philippines:
  - The March entries lose their places.
  - "Garcia" is spelled one way throughout.
  - The Bulletin goes on its card.
  - Steeves and Mein, who are not in the line, leave `Names:`.
- GATT: the odd Check on May 17 is dropped. The session's opening on May 16 is a new entry. The *Current Documents* card stands behind "To check".
- Africa: `cal.1960-06-02.africa` is trimmed to about 100 words. Its Check says that the file number dates the undated report.
- Lines over about 125 words are cut to about 100 (R8a, ruling 114).

## Added

- Indonesia:
  - Subandrio at Havana, May 13.
  - Luns's joint session with the British, French and Australian envoys.
  - Young's telegram 1523.
  - Indonesia's request to Japan and the Philippines, and Japan's "silly".
  - The Dutch order against provocation.
  - Luns to see the Indian Ambassador.
  - Eisenhower's word to State.
  - The Dutch–Malayan communiqué.
  - Djakarta's 3396.
  - The Dutch Information Service release.
  - The British reaction.
  - The assurances passed to Van Roijen.
  - De Quay's cable to Van Roijen.
  - Mason's talk with De Quay.
- Middle East: Fulbright in Cairo, May 11–16; Reinhardt's despatch.
- Yugoslavia: the IMF–IBRD mission; the Soviet criticism of Tito's May 17 statement; Rankin's flight to Washington, June 1.
- Laos: Parsons's message of May 28; Smith to Addis; the DCM to Falaize.
- Cuba and oil: Rubottom's talks with the oil men; Crossland and Derby in Havana; Pérez Alfonso's statement.
- Trade: the GATT session opens; the West German–Japanese agreement.
- The NSC: the June 11 approvals.
- Additive ops on tree entries:
  - a Check on `cal.1960-05.cuba`: by doc. 523 the instruction came from the National Bank, by letter from Guevara, and no tonnage is given;
  - a Check on `cal.1960-05-12.middle-east`: Fulbright was in Cairo May 11–16;
  - a Check on `cal.1960-05.philippines`: Serrano's talk with Cooley may fall in June.

Not entered: the Turkel mission's planned departure "about June 2". It is a plan, and the June 3 talks show the mission arrived.

## Links to patches 6 and 7

Patch 7 was merged while this audit ran. Its "See" and `follows` links are therefore now in this patch, and patch-check accepts them:
- `cal.1960-05-26.japan-and-korea-far-east`: See the two May 25 entries.
- `cal.1960-05-29.indonesia-2`:
  - See `cal.1960-05-24.indonesia`, `cal.1960-05-25.indonesia` and `cal.1960-05-29.indonesia`;
  - `follows` `cal.1960-05-29.indonesia` and `-4`, since telegram 1732 cites Djakarta's 3397 and 3396.
- `cal.1960-05-30.indonesia-2`: See `cal.1960-05-25.indonesia`.
- `cal.1960-05-31.canada`: See `cal.1960-05-24.canada`.
- `cal.1960-05-31.space`: See `cal.1960-05-26.space`.
- `cal.1960-05-31.middle-east`: See `cal.1960-05-26.middle-east`.
- `cal.1960-05-29.laos`: See `cal.1960-05-26.laos`.
- `cal.1960-05-28.berlin-and-vienna`: See `cal.1960-05-25.berlin-and-vienna-2`.
- `cal.1960-05-31.cuba`: See `cal.1960-05-24.cuba-7`.

Left for the merger, because patch 6 is still open: add to `cal.1960-05-26.indonesia-4` (op: edit of `n`, or a See) "See [[cal.1960-05-19.indonesia-2]]". The basis: doc. 261 n.3, Deptel 2022, the Dillon–Subandrio talk.

Two more things for the merger:
- The tree's `cal.1960-05-24.canada`, from patch 7, still has "To check: doc. 318". Doc. 318 has now been read (n.1: the May 24 memorandum sent doc. 317 to the Council), so that line can become a cite.
- The tree's `cal.1960-05-25.berlin-and-vienna-2` (the C-47 released, by Dulles's word of May 24) has a Check asking whether it is the release by the protocol of May 24 in this patch (`cal.1960-05-24.berlin-and-vienna-3`). Doc. 293 n.1 puts the meeting with the Soviets on May 24 and has the protocol release the crew. The two may be one event, but the records do not settle which day the crew went free. Both are kept.

## Overlaps with open June patches

- June list 3's `cal.1960-06-11.japan` (the President approves NSC 6008/1) and this patch's `cal.1960-06-11.transition-and-staff-nsc` (Actions 2243 and 2245) may be one act: the approvals of the 446th meeting. If so, combine them at the merge.
- June list 3's `cal.1960-05-31.cuba-4` is discussed above, under "Struck".

## Waiting for a Sonnet reader

Two documents hold other items of the 446th meeting. They are not on any list read, and an audit never makes the first reading:
- FRUS 1958–60, X, pt. 2, doc. 366: the editorial note on the Turkish coup at the meeting. The tree entry already cites it.
- FRUS 1958–60, XVI, doc. 351: the editorial note on Laos, which mentions the meeting. Nothing cites it.

## Duplicate flags: settle each with `--take keep`

Each flag names a distinct event, checked against the tree. The entries are:
- `cal.1960-03-17.philippines-2`
- `cal.1960-03.latin-america-3`
- `cal.1960-04-20.latin-america-2`
- `cal.1960-05-12.middle-east-2`, `-3`, `-4`
- `cal.1960-05-24.berlin-and-vienna-2`, `-3`
- `cal.1960-05-25.latin-america-2`
- `cal.1960-05-26.indonesia-2`, `-3`, `-4`
- `cal.1960-05-26.japan-and-korea-far-east-2`, `-3`
- `cal.1960-05-27.indonesia-2` through `-9`
- `cal.1960-05-27.japan-and-korea-far-east-2`
- `cal.1960-05-27.latin-america-2`, `-3`
- `cal.1960-05-27.trade-2`
- `cal.1960-05-28.indonesia`, `-2`, `-3`, `-4`, `-6`
- `cal.1960-05-29.indonesia-2` through `-7`
- `cal.1960-05-29.laos-2`, `-3`
- `cal.1960-05-30.indonesia-2`
- `cal.1960-05-30.yugoslavia-2`
- `cal.1960-05-31.cuba-3`, `-5`, `-6`
- `cal.1960-05-31.indonesia-2`, `-3`
- `cal.1960-05-31.japan-2`
- `cal.1960-05.latin-america-2`
- `cal.1960-06-07.latin-america-2`
- `cal.1960-06-08.middle-east-2`

## Disregarded under R0

Nothing.
