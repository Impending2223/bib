# FRUS survey, Apr. 14–19, 1960, list 5: the audit

Patch `inbox/2026-12-02-frus-1960-04-5.yaml`, audited Dec. 2, 2026 (Opus). `patch-check`: 0 errors. The 10 errors the reader left (`part_of` and "See" links to list 4's entries) resolved once list 4 merged; the `part_of` fields and those "See" links are kept, at the coordinator's word. The one warning left that is not a duplicate flag is the edit on `cal.1960-04-05.vietnam-2`, which must be an edit because it takes out a Check.

## What was read

All 28 documents of `notes/frus-reading/1960-04-5.tsv`, whole, with their source notes and footnotes, from `sources/frus-text/1960-04.json.xz`; FRUS 1958–60, XIV, doc. 23 and its n.10 (for the Africa meeting); the tree's and the ledger's entries of every day the patch touches; list 4's patch (merged during the audit) and the ledger claims of lists 6–8.

## Counts

- Ops read in: 96 (89 adds, 7 additive ops).
- Held as written: 34 adds and 2 additive ops (the `primary` on `cal.1960-04-14.canada`, now in the tree, and the `primary` on `cal.1960-04-05.vietnam-2`, its "Made public" sentence taken out).
- Corrected: 53 adds and 3 additive ops (the primaries on `cal.1960-01-07.indonesia-8`, `cal.1960-03-25.berlin-and-vienna` and `cal.1960-04-19.japan-and-korea-rhee`, each a second or a wrong "Made public" sentence taken out).
- Struck: 2 adds and 1 additive op, all as duplicates (below).
- Added: 21 entries, 1 `add-words`, 1 `check`, 2 edits.
- The patch now holds 108 adds and 9 other ops.

## The main corrections

- **The Africa meeting of Apr. 15 was already in the tree.** `cal.1960-04-15.africa` held it as a meeting "set for Apr. 15", with doc. 29 under "To check" and "Check: that the meeting took place". Doc. 23 n.10 points to doc. 29 as that meeting. The reader's parent `cal.1960-04-15.africa-2` is struck (its ledger claim released), and an `edit` (`kind: correct`, `settles` the Check) makes the tree's entry the meeting: who took part, the matters, doc. 29 first, and a sentence that doc. 29 prints French and American participants only (the tree's line had "with Britain and France"). The reader's `check` op on it is struck. The six parts now carry `part_of: cal.1960-04-15.africa`.
- **The Apr. 1 Zellerbach–Segni talk at Rome was a second entry for one conversation.** List 4's `cal.1960-04-01.italy-2` (now in the tree) is the same talk and cites the same memorandum (despatch 951). The reader's add `cal.1960-04-01.italy` is struck and its matter, dollar discrimination and the note verbale, goes into `italy-2` by `add-words`, with doc. 271 n.1 in `text:`.
- **The settling edit on `cal.1960-04-05.vietnam-2`.** Its Check, "whether the meetings were held and who attended", is answered by doc. 137 (`cal.1960-04-05.vietnam-4`): the edit takes the Check out (`settles`) and says where the meetings are entered.
- **One act an entry (R17, R25b).** The Apr. 13 entry held Dung's 7 p.m. telephone call and Durbrow's call on him: split (`cal.1960-04-13.vietnam-5`, the call on Dung, after the telephone call; Durbrow's call to Williams now follows it). McConaughy's word to Kim and his press statement of Apr. 19 split (`-rhee-7`, the statement, after the talk with Kim and before the call on Rhee). The Shah's remark of Apr. 16 and Nasser's return from Pakistan taken out of Wailes's and Reinhardt's lines into entries of their own. The Baguio talks taken out of the CIA memorandum of Apr. 14 (`cal.1960-04-06.china-foreign`, by Apr. 6).
- **Facts set right from the page.** Dung was Assistant Secretary of State for Defense, not Acting Defense Minister (doc. 140 n.2). Thuận asked for an "outstanding" general to replace Williams, and Lemnitzer promised one; the 15 L–19s were missing. The MAAG plan's date-time group, 120811Z, is Apr. 12, against Durbrow's Apr. 11: a Check. Henderson dates the attack on Sukarno's palace Mar. 5, where the tree has Mar. 9: a `check` on `cal.1960-03-09.indonesia`. Wood's monthly reports go to the Vietnamese Government and the Ambassador, not "the President". The Civil Guard battalions total 1,264 men; they are not each of that size.
- **The series' forms.** Sichuan, Guizhou, Xikang for Szechwan, Kweichow, Sikang; Peking for Peiping (R19a); Đà Nẵng, Sông Mao, Kiến Hòa; Hammarskjöld.
- **"Made public" taken out** where the act was public at the time: the Franco-Soviet atomic agreement, Khrushchev's Lenin Stadium speech, the Mali and Madagascar agreements, the Dutch announcement of Mar. 31, the White Book of Apr. 26, McConaughy's press statements, Rhee's statement of Apr. 20. Also taken out of the `primary` texts on entries that already have the sentence.
- **Places not on the record taken out**: Paris for the Mali and Madagascar agreements (the memorandum names no place).
- **Names and tags.** Taken out where the person is not in `c`: Parsons (three Indonesia entries), Felt (Thuận at Defense), Durbrow and Usher (Apr. 4), Wailes (Ankara, Apr. 21), Couve de Murville (Mali, Madagascar), Debré (the consultation part), Drumright, Felt and Parsons (Apr. 14 memorandum, now in the Baguio entry). Added where the person is in `c` and has a name entry: Segni (three entries), Stabler, Phelan, Van Roijen, Huydecoper, General Ty, General Myers (two), Kim Chung-yul and Hong Jin-ki, Alphand, Senator Anderson and Strauss, Douglas, Lumumba. Lines rewritten to name Alphand, Allen, Lay and Ladejinsky where the record shows their part.
- **Lines brought toward 100 words** (ruling 114): Thuận at Defense, Henderson, Wood, the NSC's item 4, Herter to Bonn, the Community part, the Korea recommendations, Tweedy, the GRC plans, Reinhardt, Wailes. Thirteen lines stay at 106 to 119 words: McCone at the Commissariat, Durbrow to Williams, the Dillon–Segni EEC part, and others; each is a record whose separate proposals, figures and replies would be lost by a further cut.

## Added entries (21)

The reader's note passed some of these over as undated or "before the span". Under R0 and R15a they are entries, dated by the report:

- `cal.1960-03-23.africa-3`: the Community presidents attack Khrushchev on Chinese expansion at Paris during his visit (Check: the day).
- `cal.1960-03-23.congo-2`: Ngalula cautioned in Washington against U.S. officials (by Mar. 23).
- `cal.1960-03-29.vietnam-5`: Durbrow's telegram 2803 (doc. 143 n.3).
- `cal.1960-03-29.middle-east-2`: the Iranian Prime Minister's relief at the deferred CENTO command decision (doc. 82 n.1).
- `cal.1960-04-05.vietnam-5`: Comstock reports Khoi's talk to Durbrow (Check: the day).
- `cal.1960-04-06.china-foreign`: the CIA man at Baguio with Felt and Parsons.
- `cal.1960-04-11.europe-and-the-alliance-france-2`: the AEC's letter on parts for the diffusion plant (by Apr. 11).
- `cal.1960-04-11.europe-and-the-alliance-france-3`: Renou told in Washington that the relation between Euratom and France is for them to decide (by Apr. 11).
- `cal.1960-04-13.vietnam-5`: the split described above.
- `cal.1960-04-14.indonesia-2`: Subandrio's warning to Hasselman (by Apr. 14; the reader had passed it over as before the span, but the record gives no date).
- `cal.1960-04-14.indonesia-3`: Nasution's public statement (by Apr. 14).
- `cal.1960-04-14.africa-3`: a Somali minister's aid requests at Rome (doc. 48).
- `cal.1960-04-15.africa-algeria-morocco-2`: Debré's speech on partition.
- `cal.1960-04-15.africa-algeria-morocco-3`: the FLN's call for volunteers.
- `cal.1960-04-16.middle-east-3`: the Shah's remark.
- `cal.1960-04-16.middle-east-4`: Nasser's return from Pakistan, in the afternoon.
- `cal.1960-04-16.middle-east-5`: Nasser's talks with Ayub Khan (by Apr. 16).
- `cal.1960-04-18.congo-3`: Kasavubu's swing round the Congo and the MNC men held.
- `cal.1960-04-19.japan-and-korea-rhee-7`: the split described above.
- `cal.1960-04-29.indonesia`: The Hague's telegram 1398 (doc. 247 n.9).
- `cal.1960-05-04.congo`: CIA telegram 27945 to Leopoldville (doc. 5 n.2).

## Times and order

Each hour and zone was checked with zoneinfo; all the reader's were right. The audit set an evening range on McConaughy's call on Rhee ("tonight", telegram at midnight) and an afternoon range on Nasser's return. `follows` was added or changed for:

- the Apr. 13 Saigon chain;
- the Apr. 19 Seoul chain (Kim, then the statement, then Rhee, then the statement to the press; the first after the day's riots);
- Wailes after the Shah;
- Reinhardt after Nasser's return;
- telegram 2983 after 2979, its basis now in the note.

The Couve de Murville parts keep the order of each matter's first place in doc. 29, said to rest on the printed order alone.

## Ops on another patch's entries

- `add-words` on `cal.1960-04-01.italy-2` (list 4, now merged).
- `part_of: cal.1960-04-14.canada` (Sky Shield, `cal.1960-04-14.defense-2`; US/MC/47, `cal.1960-04-14.canada-3`), the `primary` on `cal.1960-04-14.canada`, and `part_of: cal.1960-04-14.transition-and-staff-nsc` on `cal.1960-04-14.africa-2`. All list 4's, all now in the tree; patch-check tests them.

## Duplicates at the merge

The merge flags all 69 adds that share a day and a thread with another entry. All are distinct: take `--take keep` on each. They are separate documents or separate acts, checked against each flagged entry's line. True duplicates found and dealt with in the patch: `cal.1960-04-15.africa-2` (the tree's `cal.1960-04-15.africa`) and `cal.1960-04-01.italy` (list 4's `cal.1960-04-01.italy-2`). No add here repeats a claim of lists 6–8.

## What waits

Nothing waits on a source. The records not printed in FRUS stay behind "To check" (the Supplement's telegrams, the memoranda of conversation, the agreements). These Check sentences stand for a later reader:

- the place of the Mali and Madagascar signings;
- the day of Comstock's report;
- the days of the Baguio talks;
- the Apr. 11 / Apr. 12 date of the MAAG plan;
- the Mar. 5 / Mar. 9 date of the palace attack;
- the place where the MNC men were held.

## Disregarded under R0

The reader's note passed over Subandrio's warning, the undated acts of docs. 29, 48, 82, 163, 257 and the Congo papers, and the Apr. 29 and May 4 telegrams, as undated, "before the span" or outside the run's days. Under R0 and R15a these are entries, and the audit entered them. Nothing in the audit's own brief narrowed an entry.
