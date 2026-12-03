# FRUS 1960, Dec. 1–3, list 1: the audit

Opus audit, Dec. 3, 2026, of the Sonnet reader's patch `inbox/2026-12-03-frus-1960-12-1.yaml` (the reader's note: `notes/leftovers/frus-1960-12-1.md`). The patch was corrected in place. `./bib patch-check` ends with 0 errors.

## What was read

All 32 documents in `notes/frus-reading/1960-12-1.tsv` were read whole against the patch, with their source notes and footnotes: FRUS 1958–60, I, docs. 254–256; IV, docs. 137–139; V, microfiche supplement, docs. ES–42, ES–43, ES–44, VE–49, VE–50, GT–1, GT–2 and CO–38; VI, doc. 615; VII, pt. 1, doc. 275; X, pt. 1, doc. 361; X, pt. 2, doc. 228; XIV, doc. 274; XV, doc. 393; XVI, docs. 468–474; XVII, doc. 291; XIX, docs. 359–361; and FRUS 1961–63, V, doc. 1. Every op was checked against its page: who, what, the figures, who wrote to whom, the date, the time and zone, the place, the prose, the thread, `follows`, `Names:` and the tags.

## Counts

The reader's patch had 187 ops: 129 adds and 58 others. The audited patch has 222 ops: 169 adds and 53 others.

Adds: 55 stand as the reader wrote them. 72 were changed: 64 kept their ids, and 8 were moved to new ids because their dates or claims changed. 2 were struck. 42 entries are new. All the ids are claimed in the ledger, and the 11 claims no longer used were dropped with `./bib ledger drop`.

Other ops: 12 stand as written. 5 were changed. The reader's 41 `follows` ops were dropped, and 25 were written again from the records. 11 ops are new.

## Rules applied to every line

R8a and ruling 114: each line gives the substance in the record's own terms, in about 100 words, and names no document form or number. Lines of 150 to 250 words were cut to about 100. Telegram numbers, "memorandum" and "editorial note" were moved from the lines to the notes. Where a record has several acts, each act is its own entry. Where a meeting has several matters, the meeting is a parent entry and each matter is a `part_of` it (brief 1b). No sitting was split by speaker.

## Struck

- `cal.1960-05-09.south-asia-4` (Khrushchev's "Pakhtunistan" remark). The tree already has the day, `cal.1960-05-09.soviet-union-u2-2`. What doc. 393 adds is now an `add-words` op on that entry, citing XV, doc. 393 ¶ (b): Pakistan took the remark as Soviet encouragement of the Afghans.
- `cal.1960-12-01.laos-4` (fighting at Ban Sot). This is most likely the tree's Phoumi attack of Nov. 30, `cal.1960-11-30.laos`. It became three ops on that entry: `add-words` (reported Dec. 1, 12 miles south of the Nam Ca Dinh; the Department's two readings of it) citing XVI, doc. 468 ¶ 4 and n.5; `to-check` for Joint Situation Report 113; and a `check`. Merchant (doc. 470) puts the fighting twenty miles south of the truce line, its onus on Kong Le's forces.

## Changed, by volume

**I, docs. 254–256 (Vietnam, Cambodia).**
- The helicopter lines (`cal.1960-12-01.vietnam`, `-2`) and Wood's line of Dec. 2 were rewritten. Wood's line takes Parsons's assurance of Nov. 18 and the Anderson tag.
- The Cambodia line became "By Dec. 1", with a Check on the day.
- `cal.1960-12-12.vietnam-2` now records that Irwin was notified.

**IV, docs. 137–139 (economic policy).**
- Randall's name and tag came off four lines (Sept. 6, Oct. 28, Nov. 23, Dec. 1): the records do not name him in those acts.
- Document numbers were taken out of the lines.
- New: `cal.1960-11-23.economy-4`, the Defense letter on the small-business differential.
- New ops: a `primary` on `cal.1960-09-14.trade` (doc. 137 n.2, the revision distributed Sept. 14), and an `add-words` on `cal.1960-11-28.economy` (doc. 138: the German farm-products talks will continue).
- The reader's `add-words` on 11-2's `cal.1960-11-17.economy` was moved to the tree's `cal.1960-11-16.economy`, which is the President's directive itself, and reworded.

**V, microfiche supplement (El Salvador, Colombia, Guatemala, Venezuela).**
- ES–42 is now one meeting: a parent, `cal.1960-12-01.latin-america-7` (Dillon and Irwin see Eisenhower, Goodpaster present). Its two parts are El Salvador (`-4`, cut, with ES–40 n.4) and Yugoslavia (`cal.1960-12-01.yugoslavia`, which the record names but omits).
- `-5` now reads "Mann, for the Acting Secretary, to Kalijarvi", with a See to Oct. 27.
- In `cal.1960-12-02.latin-america-4`, the "essence" remark moved to a gloss, and the Merchant tag was dropped (he is not in the record).
- New: `cal.1960-11-21.latin-america-3` (Osorio gives Stewart the assurances, ES–43) and `cal.1960-12-02.latin-america-6` (the Presidential Determination for Colombia drafted and sent for clearance, CO–38).
- A new `primary` on the tree's `cal.1960-10-27.latin-america` (ES–43: the recognition note acknowledges the Foreign Minister's note).
- Devine was dropped from Dec. 2 `-5`, and an empty Check from Nov. 30 `-9`.
- GT–1 and GT–2: the reader's entries stand under R1 and ruling 121, as the brief confirms.

**VI, doc. 615 (Cuba).** The 5412 Group line takes Douglas's tag. Dillon's memorandum takes Eisenhower's, as he is the addressee whose approval it asks.

**VII, pt. 1, doc. 275 (the NATO ministerial meeting, Dec. 14–18).**
- Herter's tag came off two lines where he is not named, and Kennedy's name and tag came off a third.
- The Cahto report came out of the Dec. 14 afternoon line and became its own entry: `cal.1960-12-14.europe-and-the-alliance-7`, Herter to the President. A Check notes that FRUS dates Cahto 1 Dec. 13.
- Dec. 15: Herter's dinner with Couve de Murville is a new parent, `-11`. The atomic test in the Sahara (between Dec. 20 and 25) and the reactor for Israel are its parts, and a Check asks whether this was the tripartite Congo dinner.
- Dec. 16 afternoon: finishes item I (Spaak's summing up), then Herter's statement on the missile proposals.
- Dec. 17 morning:
  - The session is a parent, with two parts: `-11`, the defense resolution and the Armaments Committee's paragraph 12; and `-12`, the £250 million infrastructure ceiling, cost-sharing put off.
  - Three new "By" entries for the papers before the ministers: `-9`, Spaak's progress report; `-10`, the Military Committee and Annual Review reports; and `cal.1960-12-15.europe-and-the-alliance-12`, the International Staff's infrastructure paper.
- Dec. 18: the final session is a parent, with three parts: `-8`, the Turkish resolution; `-9`, the communiqué changes; and `-10`, Portugal's objection and cost-sharing referred to the Permanent Representatives.
- Two `primary` ops (`on: time`) give the times from doc. 275 to two entries that only 12-5's patch adds: Hillenbrand with Brentano at 4 p.m. (`cal.1960-12-17.berlin-and-vienna`) and with Grewe at 5:30 p.m. (`cal.1960-12-17.europe-and-the-alliance-federal-republic`).

**X, pt. 1, doc. 361 (Cyprus).** "Dillon, for the Department". Atherton's tag was dropped (ruling 131).

**X, pt. 2, doc. 228 (Finland).**
- The reader's Nov. 26 Maakansa entry was cut down to the editorial.
- The Munkki–Rossi tour became `cal.1960-11.europe-and-the-alliance-2`, "Nov., after the 25th".
- New: `cal.1960-11-21.europe-and-the-alliance-3` (Maakansa's earlier line); `cal.1960-11-30.europe-and-the-alliance` and `cal.1960-12-01.europe-and-the-alliance-2` (the Embassy's two reports on the trade agreement); and `cal.1960-12-03.europe-and-the-alliance-2` (the Saimaa Canal committee).
- The Dec. 3 line was cut, and names Miller.

**XIV, doc. 274 (Congo).**
- Barco's talk with Hammarskjöld was cut to about 100 words.
- Each act the telegram reports at second hand is now its own entry:
  - `cal.1960-11-30.congo-9`: the UN refuses budget help;
  - `cal.1960-12-02.congo-4` to `-9`: the budget crisis overcome; the British advice on the Conciliation Commission; Hammarskjöld's staff moves; Dayal's cables; the regrouping in Orientale; the line on Congolese trips abroad;
  - `cal.1960-12-03.congo-6`: Menon's arrival over the weekend.
- `cal.1960-11-30.congo-8` is now the Embassy's warning alone.
- The Menon tag came off the Dec. 2 telegram line.

**XV, doc. 393 (Pakistan).**
- Jones's memorandum was cut.
- The Pakistani memorandum's line (Nov. 25) was cut, with Qadir's tag.
- Naim's talk at Kabul became `cal.1960-11.south-asia`, "Nov., after the 19th".
- New: `cal.1960-11-25.south-asia-4` (the Afghan demand, by Pakistan's account); `cal.1960-12-02.south-asia-4` (Soviet hints of aid; friendlier broadcasts); and `-5` (the road toward Gilgit).
- The `add-words` on `cal.1960-06-02.south-asia` now says only that Qadir suggested raising the force goal.
- A `to-check` on `cal.1960-07-07.south-asia` names the memorandum cited in n.5.

**XVI, docs. 468–474 (Laos).**
- `cal.1960-11-22.laos-6` is now Abramov's arrival alone, with a Check on the day. His gift offer is an `add-words` on the tree's `cal.1960-11-23.laos`, which has the meeting, and the reader's `primary` on that entry gave way to it.
- A new parent, `cal.1960-12-01.transition-and-staff-nsc`: the NSC's 468th meeting. Dulles's briefing on Laos (`-8`, cut) is a part of it. So is the tree's NATO item, `cal.1960-12-01.europe-and-the-alliance`, by an `edit` that sets only `part_of`.
- From Dulles and Usher's telegram, new: `cal.1960-12-01.laos-11` (IL–14s due at Hanoi); `-12` (Southep's column changes sides; the two records differ on whose side, and the line gives both); and `-13` (Phoumi asks the King to call the meeting).
- From Parsons's telegram 578, new: `cal.1960-11-30.laos-3` (State withholds its assent to the Chiefs' confirmation, "Nov. 30–Dec. 2" from "72 hours") and `cal.1960-12-03.laos-2` (the revised directive).
- Brown's two telegrams, which the reader made one entry on Nov. 28: Nov. 28 (`laos-2`) now has his questions, and Nov. 29 (`cal.1960-11-29.laos-2`) his recommendation not to cross the river. A Check on both: the text gives only his later account.
- CINCPAC's message became 282316Z, Honolulu time. State's later act and Brown's objection came out of that line.
- Merchant's memorandum (doc. 470) and Dillon's telegram 571 (doc. 471) were redated from Dec. 2 to Dec. 1, with Nov. 30 for the meeting with Defense and the draft telegram. The grounds are the file number 751J.00/12–160, "following the NSC meeting" (the 468th was Dec. 1), and doc. 472 n.3. Each line carries a Check on the day.
- The memorandum is now six entries: the meeting with Defense (`cal.1960-11-30.laos-4`), the draft (`-5`), Irwin before the NSC meeting (`cal.1960-12-01.laos-14`), Merchant with Dillon after it (`-15`), Merchant telling Parsons (`-16`, new) and Irwin's telephone call (`-17`). Telegram 571 is `-18`, at 9:35 p.m. Eastern.
- Other changes:
  - Phoui's group was added to the Savannakhet line, with a Check on FRUS's "Phoumi [Phoui?]".
  - The meeting with the British and French Ambassadors now has a Check on who attended and what was said.
  - Brown's and Parsons's Dec. 2 telegrams were cut. Heintges's tag came off Parsons's line, as he is only mentioned there.

**XVII, doc. 291 (Indonesia).**
- Jones's telegram was cut, and Khrushchev's tag dropped with the cut words.
- New: `cal.1960-11-26.indonesia-2` (Nasakom put under the Pantjasila); `cal.1960-12-03.indonesia-4` (the PKI decision expected within a week or ten days); and `-5` (Nasution in Sumatra).

**XIX, docs. 359–361 (China).**
- The tree's `cal.1960-12-01.china` (the 102nd Beam–Wang meeting) has an `edit` of kind `correct`, settling its Check: the meeting was held that day. The line now gives the substance, and Names are in Pinyin (R19a).
- The Aug. 1 line points to `cal.1960-08-01.china-leadership-3` for Zhou Enlai.
- Yeh's tag is now `yeh-george-k-c`, with "the Nationalist Ambassador" (R19a: the Republic of China's names as the tree writes them).
- A Check on Oct. 9.
- Beam's and Parsons's letters were cut.
- New: `cal.1960-12-02.china-7` (the talk with an informant whose name is withheld).

**FRUS 1961–63, V, doc. 1 (NIE 11–4–60).** The line was cut, and its tags cleared (the Estimate names no one). Its note ends: "To check: the body of the Estimate. Check: the day the Intelligence Board concurred."

## The order of the day

Every `follows` op was written again from what the records say. 25 remain. Where two entries both carry hours, the hours order them and no `follows` op was written. Each op's `basis` names the words or the order in the record. Parts follow only their siblings.

## Duplicates

- The tree: patch-check flags 118 entries as possible duplicates. Each is a different act on the same day and thread, or a part and its parent, so all should be settled `--take keep` at the merge.
- The other open patches, checked against their state at 11:50 a.m.:
  - 12-7's patch has turned its Dec. 3 El Salvador entry into a `primary` on this patch's `cal.1960-12-03.latin-america-2`. Only this patch adds that entry, and the op needs it.
  - 11-7's `cal.1960-12-01.latin-america-3` (Eisenhower approves recognition of the Junta by notation) is the same act as this patch's `cal.1960-12-01.latin-america-4`. Combine at the merge: KEEP `cal.1960-12-01.latin-america-4`, DROP 11-7's `cal.1960-12-01.latin-america-3`.
- Related, not duplicates (`--take keep` if flagged):
  - 11-6's `cal.1960-11-18.vietnam-diplomacy-6`;
  - 11-3's departure of Nov. 20;
  - the tree's `cal.1960-12-07.cuba`;
  - 11-8's Brazzaville agreement;
  - 11-7's `cal.1960-11-20.latin-america-4` (Stewart's visit);
  - 12-3's `cal.1960-12-02.laos-9` (the Lao note of Dec. 2; Souvanna's request in `cal.1960-12-01.laos-7` came earlier and in another form);
  - 12-2's Dec. 3 Congo entries and NIE 13–60 of Dec. 6;
  - 12-4's `cal.1960-12-01.vietnam-3`.

## Ops on entries that only another open patch adds

- On 11-2's `cal.1960-11-17.economy`: the reader's op 176, kept.
- On 11-7's `cal.1960-12-01.latin-america-3` and `cal.1960-12-02.latin-america-3`: ops 183–186, kept.
- On 12-5's `cal.1960-12-17.berlin-and-vienna` and `cal.1960-12-17.europe-and-the-alliance-federal-republic`: the two `primary` ops with `on: time`.

## To set at the merge

These parts belong to entries in other patches, so they can be set only once those patches are in:
- 11-1's `cal.1960-12-01.berlin-and-vienna` (Berlin at the NSC's 468th meeting) should become a part of `cal.1960-12-01.transition-and-staff-nsc`.
- 12-5's `cal.1960-12-14.congo-10` should become a part of `cal.1960-12-14.europe-and-the-alliance-5` (the tripartite talk at 3:30 p.m. on Africa, Laos and the Caribbean).
- 12-5's `cal.1960-12-15.congo-4` and 12-7's `cal.1960-12-15.laos-2` should become parts of `cal.1960-12-15.europe-and-the-alliance-10` (the tripartite talks of Dec. 15), once the memoranda US/MC/20 to 22 show which meeting each was.

## What waits, and on what

- Laos: Boggs's memorandum of the NSC's 468th meeting (the hour, who attended); telegrams 982, 1005 and 1014; CINCPAC 282316Z; Joint Situation Report 113; the Joint Chiefs' revised directive.
- NATO: Cahto 1, 3 and 4; Polto 865, 870, 873, 877, 879 and 880, and G–909; the US/MC memoranda; and the reports C–M (60) 103, 104, 110 and 111 and MC–5/15. These set the hours and the part-of links on Dec. 14 and 15.
- Pakistan: the memorandum 790D.5–MSP/7–760.
- The Soviet estimate: its body, which FRUS does not print.

Each of these is listed under "To check" or "Check" on its entry.

## Register

No rows were added to `sources/people.yaml`. Every name key in the patch is already a tag in the tree or a row in the register.

## R0

Nothing in the brief or the files read narrowed what is an entry beyond R0 and the reader's brief. Nothing was disregarded under R0.
