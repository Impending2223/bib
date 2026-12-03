# Audit of patch frus-1960-10-2 (FRUS documents dated Oct. 5–7, 1960, list 2)

Patch: `inbox/2026-12-03-frus-1960-10-2.yaml`. Reader's note: `notes/leftovers/frus-1960-10-2.md`. Audited Dec. 3, 2026. `./bib patch-check` ends with 0 errors and 172 warnings; every warning is a same-day neighbor flag, settled below.

## Counts

- The reader's patch held 80 ops: 69 adds and 11 ops on entries already in the tree. I checked all 80 against their pages.
- Struck: 4 adds (listed below).
- Changed: 38 adds and 4 ops on tree entries.
- Unchanged: 27 adds and 7 ops on tree entries.
- Added: 47 new entries and 5 new ops on existing entries. The patch now holds 128 ops.
- Edit bases: the reader's one edit (`cal.1960-10-13.cuba`, base d39f9de3) still matches the tree. My edit of `cal.1960-09-27.defense` carries base cc3e01a2, the tree's current rev.

## What was read

All 29 documents on `notes/frus-reading/1960-10-2.tsv`, whole, with their source notes and footnotes, from `sources/frus-text/1960-10.json.xz`. I also read the calendar's entries for each day the patch touches (`./bib show`, `./bib find`), the ledger for those days, and the matching entries in the other open patches (frus-1960-10-1, -3, -4, -5, -7 and -8; and the sequence-h16, cc-wenjian-1960-11 and after-merges-2 patches where they fall on these days). I did not read the microfiche supplement, the Eisenhower Library files, or the U.N. records the notes cite. They are named under "To check" in the entries.

## Struck

- `cal.1960-10-04.europe-and-the-alliance-4` (the Department sends Eisenhower the draft letter to Adenauer). It is a covering memorandum for the letter, which is entered (R18, R8a). Its drafting and clearances now sit in the note of `cal.1960-10-05.europe-and-the-alliance-3`. Claim released.
- `cal.1960-10-07.south-asia` (Herter talks with Nehru). The same meeting is `cal.1960-10-07.south-asia-2` in patch frus-1960-10-3, from the memorandum itself (FRUS XV, doc. 268). Replaced by a `primary` on that entry giving FRUS II, doc. 218 n.3. Claim released.
- `cal.1960-10-08.africa` (Eisenhower receives Balewa). The same meeting is `cal.1960-10-08.africa-2` in patch frus-1960-10-3 (FRUS XIV, doc. 77, 9 a.m.). Replaced by a `primary` on that entry giving FRUS II, doc. 218 n.6. Claim released.
- `cal.1960-10-17.defense-2`. On Oct. 17 Eisenhower approved both sets of actions of the Oct. 6 meeting, which is one act. It is folded into `cal.1960-10-17.defense`, which now gives both, the Dec. 15 target date included. Claim released.

## Changed (the main points)

- Lines brought to about 100 words. The longest that remain run 105 to 112 words: the Dillon–Davis talk, Herter–Kreisky, Brown with the King, the Sukarno calls, and the 462d NSC items. Each of those records holds that many distinct points of substance.
- `cal.1960-09-23.europe-and-the-alliance-2`: the line now says only what the briefing memorandum says, that the item was inscribed. The U.S. objection is left in the note, pointing to `cal.1960-09-23.italy`. Check on the day added. `italy` added to `also` here and on the other South Tyrol entries.
- `cal.1960-09-29.latin-america-3`: Herter's later remark, made on Oct. 7, taken out of the Sept. 29 line along with his tag.
- `cal.1960-10-05.indonesia`: it was Herter, not Eisenhower, who had hoped to hear from Gromyko. Kasavubu's refusal and reversal of the Indonesian troops are now their own entries.
- `cal.1960-10-05.indonesia-3` now `follows` `-2`: Eisenhower approved the call at the Dillon meeting, and the memorandum opens "At your invitation".
- `cal.1960-10-05.middle-east`: Majali was assassinated, not merely dead. Added the 15,000 youths a year and the 20 percent who would gain a skill.
- `cal.1960-10-06.defense-2`: the place is Washington only. `cal.1960-10-06.defense-3`: the Dec. 15 date is moved to the Oct. 17 approval, where the record puts it.
- `cal.1960-10-06.africa-2`: the scholarships are corrected (the complaint is that no students left at once, not that the scholarships went unused), and Diallo is added. The convention is moved to its own entries. The margin note "They did so reply" is given as a Check.
- `cal.1960-10.africa-2` is now the convention itself, late October (`at: before 1960-10-21`). The postponement is a new entry for Oct. 6.
- `cal.1960-10-06.laos-3`: Steeves's part is moved to a new entry, which follows it. Irwin's loan of the telegram and Lemnitzer are added.
- `cal.1960-10-06.laos-4`: the King's tag is added, and the sentence about Souvanna's later call is moved out. A Check records that Brown could not tell to whom the King spoke his last sentence.
- `cal.1960-10-06.laos-5`: the place is Luang Prabang only. Brown's comment, sent at 11 p.m. Vientiane time, is now its own entry (R25b).
- `cal.1960-10-07.laos-3`: it is now the arranging of the 2:30 p.m. meeting ("By Oct. 7", from the note at the foot of doc. 419), not the meeting itself. The meeting is patch frus-1960-10-4's `cal.1960-10-07.laos-2`.
- `cal.1960-10-07.vietnam`: "Diem" corrected to "Diệm". Palmer's tag added on `cal.1960-09-26.vietnam`.
- Forward "See" links removed from five entries. "Commissioner General" corrected to "Director" for Davis. Places the record does not give are taken out (four entries).
- `cal.1960-10-07.united-nations-3`: "it was never made" moved from the line to the note. `cal.1960-10-13.defense-abm`: the NSC action number taken out of the line.
- Ops on tree entries: the Spanish and Turkish add-words are rewritten around the statements' substance and figures ($352 million on the bases; $420 million in military and $1,281 million in economic aid; MAP shortfalls of about $140 million and $225 million). The add-words on `cal.1960-09-27.defense` lose the hour sentence, and Shoup is added. An `edit` sets that entry's time to 9:30 a.m. (Polk's memorandum), unsetting the morning range.
- Franco's tag is `name:franco-y-bahamonde-francisco` (coordinator's correction).

## Added

- From doc. 420 and doc. 419: Merchant and Steeves agree on a paper and a meeting (`cal.1960-10-06.laos-7`); Souvanna to see the King again in the afternoon (`-8`); Brown's 11 p.m. comment (`-9`); Brown told Souvanna that aid was suspended (`-10`); the 200 million kip borrowed (`-11`).
- From doc. 416: the Army attaché's own message (`cal.1960-10-05.laos-5`).
- From the 462d NSC meeting: local currency to pay Phoumi's forces (`cal.1960-10-06.laos-12`); Army training teams in Vietnam to train 4,000 instructors (`cal.1960-10-06.vietnam-2`); anti-guerrilla teams in Laos (`cal.1960-10-06.laos-13`); talks with the British on bases such as Singapore (`cal.1960-10-06.defense-4`).
- From doc. 330, vol. IX: Nehru's commitment to Tito (`cal.1960-10-06.soviet-union-un`); the report that Nehru would not oppose deleting the names (`-2`); Austria's support of the Secretary-General (`cal.1960-10-06.united-nations-4`).
- From doc. 330, vol. XIV: the convention put off (`cal.1960-10-06.africa-9`); the Soviet jeeps (`-10`); Touré's requests to Fria and Olin Mathieson (`-11`); his talks with Ambassador Morrow (`-12`).
- From docs. 284 and 286: the Indonesian battalion lands in the Congo (`cal.1960-10-06.congo-5`); Kasavubu refuses the Indonesian troops, then reverses himself (`cal.1960-10-05.congo`, `-2`).
- From doc. 171: Majali agrees UNRWA's three steps (`cal.1960-08-29.middle-east-7`); UNRWA's Advisory Commission at Beirut (`cal.1960-10-05.middle-east-2`); Davis's staff reforms (`-3`).
- From NSC 6016/1 (Spain): the June P.L. 480 agreement (`cal.1960-06.europe-and-the-alliance-4`); the fiscal 1960 Export-Import loans (`cal.1960-06-30.europe-and-the-alliance-6`); talks on the 1953 agreement proposed (`cal.1960-10-05.europe-and-the-alliance-5`); the GATT application (`-6`); measures to stimulate business (`-7`); the four DLF agreements (`-8`); the training of about 300 a year (`-9`); Morocco's pressure and claims (`cal.1960-10-05.africa-algeria-morocco`).
- From NSC 6015/1 (Turkey): unions freed (`cal.1960-10-05.europe-and-the-alliance-turkey-2`); Türk-İş allowed to join the ICFTU (`-8`); the labor law in preparation (`-3`); the new stabilization program (`-4`); spending cuts (`-5`); a planning mechanism (`-6`); the Balkan Pact restated (`-7`); senior officers retired (`-9`); the Constitution amended by the Committee of National Union (`-10`); political activity banned (`-11`); law professors asked to draft a constitution (`cal.1960-05.europe-and-the-alliance-turkey`); Menderes's budget relaxed, early 1960 (`cal.1960.europe-and-the-alliance-turkey`).
- From doc. 271: France accepts integrated air defense (`cal.1960-10-05.europe-and-the-alliance-france`), and a `primary` on the Sept. 6 stockpile agreement (`cal.1960-09-06.europe-and-the-alliance-france`).
- From doc. 201: the Self-Guard Youth Corps (`cal.1960-09-26.vietnam-2`); the Viet Cong's use of hostages in attacks (`-3`); Palmer's October visit (`cal.1960-10.vietnam`).
- A Check on `cal.1960-07-21.africa`: doc. 330 and its n.4 date the U.S. offer July 19.

## Ops on entries only another open patch adds (merge those patches first)

- `primary` on `cal.1960-10-07.south-asia-2` and on `cal.1960-10-08.africa-2` (patch frus-1960-10-3).
- Not in the patch, for the merger to add: a Check on `cal.1960-10-07.laos-2` (patch frus-1960-10-4), "Check: the hour: FRUS 1958–60, XVI, doc. 419 n.3 has the meeting set for 2:30 p.m. Friday in Gates's office." That entry is in patch -4, but its claim is missing from the ledger, so patch-check refused the op. I did not touch patch -4 or the ledger.

## Duplicates

- True duplicates, to combine at the merge, keeping ours:
  - Patch frus-1960-10-4's `cal.1960-10-06.africa-7` (Touré presses Satterthwaite, by Diallo's later account) is the meeting entered here as `cal.1960-10-06.africa` with its parts.
  - Patch frus-1960-10-5's `cal.1960-10-06.laos-14` (the King unwilling to act, from Parsons's account of Oct. 13) is Brown's 11:30 audience, entered here as `cal.1960-10-06.laos-5` from Brown's own report.
- Distinct (`--take keep`): every other flag patch-check prints for this patch. These are same-day entries in the same thread recording different acts:
  - `cal.1960-10-07.laos-3` (the arranging of the meeting) against `cal.1960-10-07.laos-2` (the meeting);
  - `cal.1960-10-05.middle-east-2` and `-3` against patch -5's `-4` (the Department's circular on identity cards);
  - the parts of the 462d NSC meeting and of the Cabinet meeting against each other;
  - the Oct. 6 Africa entries against patch -3's and -4's `-4` to `-8` (all except `-7`, above).

## What waits, and on what

- The texts these entries name only under "To check" or "Check": telegrams 671 and 601 and the Supplement papers (Irwin's presentation, Gray's note, Goodpaster's memorandum of Oct. 12); Durbrow's memorandum of Sept. 26; the Eisenhower Library memoranda; Kistiakowsky's and Jones's books; the *Bulletin* of Oct. 31, 1960; and U.N. docs. A/PV.878, A/PV.893 and S/PV.908. Each waits on a reader of that record.
- Day-order (R25c): `tools/times/day_order.py` reads the tree only, so the patch's order was checked by hand. The day's order is set by `follows` and times on the 462d NSC and Cabinet parts, the Laos telegrams and audience, the Kasavubu pair, the Sukarno memoranda and the two Nigeria votes.

## Items with their grounds (R1; already in the calendar; a source still to be read)

- Outside the span (R1): Nixon's 1953 visit to Indonesia; Macmillan's remark of 1959; the 1953 Korea and Offshore Islands decisions and the 1955 Dulles–Robertson–Radford trip; Turkey's EEC application of Oct. 31, 1959; the 150 scholarships of 1959; Spain's 1953 agreements, its 1955 P.L. 480 start and its July 1959 stabilization plan with its credits; Turkey's 1958 stabilization program; the Soviet objections to the 1946 South Tyrol treaty; the cuts in Turkey's NATO forces since 1957.
- Already in the calendar: Turkey's pledge to keep its obligations (May 28), the Soviet offers after the coup (June 28 and July 19), Turkey's refusal of the PCC mission (Aug. 13), Souvanna's move toward Soviet relations (Sept. 29 and Oct. 6), Kreisky's talk with Merchant on Oct. 4, Norstad's talk with Adenauer on Sept. 9, the Soviet loan offer to Guinea (`cal.1960-10-06.africa-3`).
- Spain's "sporadic outbreaks" of discontent and its "official visits, trade and cultural agreements" name no single act, place or time. Each act needs a source that names it. They wait on such a source.

## R0

The audit brief contained nothing that narrows what is an entry, so nothing in it was disregarded. The reader's note passed over Palmer's October visit because it might be entered elsewhere. That is no ground under R0, so the visit is entered (`cal.1960-10.vietnam`) with a Check.
