# FRUS, Sept. 3–7, 1960 (list 2): the audit

The patch is `inbox/2026-12-03-frus-1960-09-2.yaml`; the reader's note is `notes/leftovers/frus-1960-09-2.md`. Audited on Opus, Dec. 3, 2026.

## What was read

All 26 documents of the list, each whole with its notes, from `sources/frus-text/1960-09.json.xz`: I, docs. 190–193; II, docs. 154–156; III microfiche supp., doc. 262; V, docs. 221 and 222; V microfiche supp., ETA–50 and PM–53; X pt. 1, docs. 31 and 32; X pt. 2, doc. 109; XIII, doc. 262; XIV, docs. 72, 198 and 300; XVI, docs. 146, 387 and 388; XVII, doc. 275; XIX, docs. 349–351. Every op was held to its page. Every add was checked against the tree (list 1 was merged during the audit and is now in the tree), the ledger and the open patches (09-3, 09-4, 09-5, ednotes-4, cc-wenjian).

## Counts

The reader's patch held 134 ops: 123 adds, 10 `primary`, 1 `add-words`. The patch now holds 154 ops: 141 adds, 6 `primary`, 6 `edit`, 1 `add-words`.

Adds struck: 4. `cal.1960-09-02.cambodia-4` and `-5` were the same sitting as `cal.1960-09-02.cambodia` (Sihanouk to Trimble, split by topic; ruling 114); their words are now in that line. `cal.1960-02-26.trade` is the tree's `cal.1960-02-26.europe-and-the-alliance-2` (the Operations Plan for Poland, paragraph 52); an `edit` adds doc. 109 n.6 to its note. `cal.1960-08-20.africa-2` (Senegal leaves the Mali Federation) is ednotes-4's `cal.1960-08-20.africa`; a `primary` op gives that entry doc. 72 n.2 and waits in `inbox/deferred.yaml` until ednotes-4 merges. The ledger claims on all four are dropped.

Add moved to a new id: 1. `cal.1960-08-11.comecon` is now `cal.1960-08-01.comecon`. Vedeler answers "your letter of August 1"; the reader had the wrong day. The links to it from `cal.1960-09-07.comecon` and `-3` are changed.

Adds changed in their line, note, fields or tags: 66. Among them, the long lines are cut to about 100 words (R8a), and every Names line and name tag now follows ruling 130.

New adds: 22, listed below under "Events the reader missed".

`primary` ops: the four PM–53 ops on list 1's Panama entries are now `edit` ops (below); the `primary` on `cal.1960-09-08.china-3` is folded into an `edit` that also corrects its day. One new `primary` (on ednotes-4's `cal.1960-08-20.africa`).

## Errors found and fixed

- Links. The microfiche URLs were wrong: `.../frus1958-60v05mSupp/dpm_d53` and `.../deta_d50` are `pm_d53` and `eta_d50`. The cite form is now "FRUS 1958–60, V, microfiche supp., doc. PM–53" (and ETA–50), as list 1's Panama entries have it.
- `cal.1960-09-02.united-nations`: the reader had the Vietnamese Embassy inclined to bring Vietnam's application up again. Telegram 394 says the Department told the Embassy that it was so inclined. The line now says so, and the reader's Check on the point, settled by the text, is gone. The line also now holds the rest of the talk: the Department's answer to the Ambassador's doubts, and his report to his Foreign Office.
- `cal.1960-09-04.vietnam-2` and `cal.1960-09-05.vietnam-2`: "the Defense Department" there is the Vietnamese one (doc. 190: "the Vietnamese Department of Defense"). Both lines now say so. Both were cut to about 100 words.
- `cal.1960-09-03.indonesia` held two acts: the Japanese Foreign Minister's telephone call to his Ambassador, and the Ambassador's call on Luns, with Luns's refusal and lecture. The second is now `cal.1960-09-03.indonesia-4`, between the call and the lunch (`cal.1960-09-03.indonesia-3`). The Foreign Office's communiqué (`-2`) is something Luns says "will" be put out, so it carries "Check: that it was issued". The government's decision "later today" is now its own entry, `-5`, with "Check: whether it decided, and what". The ship's name is in italics in every line, as the tree has it.
- `cal.1960-08-22.middle-east-2` now holds Benson's talks with Marci alone. Benson's report to Eisenhower is a new entry, `cal.1960-08-22.middle-east-3`, and the President's memorandum (`cal.1960-08-22.middle-east`) follows it.
- `cal.1960-09-05.latin-america-4`: Bueno of Honduras (printed "Buess"; the participants list gives Jorge Bueno Arias) and Fuentes Mohr of Guatemala spoke, and the line now has them. Dillon's planned talk that afternoon with a man whose name is illegible is now its own entry (`-7`), as a scheduled act with "Check: whether they met". The `follows` on `-5` is gone; `-5` is a plan, with "Check: whether they met".
- `cal.1960-09-05.laos-3` now holds only Boun Oum's approach and Brown's silence; the Department's concurrence was already in `-2`.
- Congo. `cal.1960-09-05.congo-9` (Kasavubu's three notes) lost its `follows`: the notes were sent before Cook's meeting; only their arrival came at its end. `cal.1960-09-05.congo-12` is now Hammarskjöld's instruction to Cordier, "By Sept. 5", without `follows`: Cook was shown it, but it was sent earlier. `cal.1960-09-05.congo-10` (the late call) now follows the new `-17` (Cook's two questions), not `-12`. `cal.1960-09-04.congo-4` no longer calls Ileo "Prime Minister-designate" on Sept. 4.
- `cal.1960-09-10.soviet-union-un` now holds the delivery of the aide-mémoire alone. The Department's announcement and release of the text is a new entry, `-4`, following it. The Kádár aide-mémoire stays in `-2`.
- Places taken out where the record does not give them: `cal.1960-08-31.africa` (Abidjan), `cal.1960-09-06.united-nations-3`, `cal.1960-09-20.latin-america-panama`.
- `cal.1960-05.comecon-2`: `when` is now "May", and `at` is gone.
- `cal.1960-10.comecon`: the staff study is on Rumania alone (doc. 31); the Bulgarian approach is its own entry, `cal.1960-09-07.comecon-4`.
- `cal.1960-09-08.china-3` (tree): an `edit`, `kind: correct`, makes `when` "Sept. 8" (doc. 349 n.4: "a statement issued ... on September 8") and settles its "Check: the day of the statement." The doc. 349 cite goes first in its note.
- `cal.1960-09-06.china-3` (tree): the `add-words` is cut to about 55 words; the `primary` no longer carries "Made public" inside its parenthesis, and names telegram 402 (n.3).
- `cal.1960-09-07.defense` now holds Eisenhower's question whether he should build a shelter at his own home and Hoegh's answer, and Staats on the House committee's bar. The congressional funds, Gates's policy and the medical plan are in their own entries.
- `cal.1960-09-06.united-nations-2` now carries the telegram's hour (5 p.m., Budapest). The refusal of visas to Wan and Munro and Kádár's coming to the Assembly are their own entries.
- Names lines that named people not in the line were cut back: `cal.1960-09-07.china`, `cal.1960-07-28.defense-4`, `cal.1960-09-07.defense-2`, `-3`, `cal.1960-12.defense-4`, `cal.1960-09-05.latin-america-6`, `cal.1960-09-24.latin-america`, `cal.1960-09-02.cambodia-7`, `cal.1960-09-06.middle-east`, `cal.1960-09-17.indonesia`, `cal.1960-10.comecon`, `cal.1960-09-04.congo-4`. The doubled "Eisenhower, Eisenhower, John" in `cal.1960-09-08.soviet-union-un-12` and `cal.1960-09-09.latin-america-panama` is now "John Eisenhower".
- Ruling 130: every person a line names now has a `name:` tag. The reader's untagged names are tagged: Ackerson, Szarka, Oda, Ty Kim Sour, Bernbaum, Taboada, Dobrosielski, Vedeler, Wharton, Marci, Anschuetz, Ayeh-Kumi, Alexander, Lazareanu, Cook; and Nagy, Maléter, Kong Le, Staats, Bueno, Wan, Munro, Diefenbaker.

## Events the reader missed (new adds)

- III supp., doc. 262: `cal.1960-09-07.defense-4` (Congress's civil defense funds: matching funds of about $1 million a month, under a third of the shelter money asked, the $3.8 million for the protection program not appropriated); `cal.1960-09-07.opinion` (the Gallup poll on shelters, 71 and 38 percent); `cal.1960-09-07.defense-5` (Diefenbaker building a shelter); `cal.1960-09-07.defense-6` (25 governors building shelters).
- X pt. 1, doc. 31: `cal.1960-09-07.comecon-4` (the Bulgarians press for embassies).
- X pt. 2, doc. 109 n.8: `cal.1960-09-06.trade-4` (the two other Polish approaches, of which no record was found; one entry for the two, with a Check, since nothing distinguishes them).
- XIII, doc. 262: `cal.1960-08-22.middle-east-3` (Benson to Eisenhower); `cal.1960-09-06.middle-east-3` (a White House staff member to Jones).
- XIV, doc. 72: `cal.1960-09-05.congo-16` (Tshombe appeals to Nkrumah).
- XIV, doc. 198: `cal.1960-09-05.congo-17` (Cook's two questions); `cal.1960-09-05.congo-18` (Wigny's "We hail him" of Kasavubu); `cal.1960-08-30.congo-6` (Hammarskjöld's report to the Security Council on the Belgian withdrawal, n.6), with "Check: whether the report is, or carries, the note to Belgium" of the tree's `cal.1960-08-30.congo`.
- II, doc. 154: `cal.1960-09-06.united-nations-4` (Kádár to come to the Assembly); `cal.1960-09-06.united-nations-5` (Hungary's refusal of visas to Wan and Munro; "Check: the days of the refusals").
- II, doc. 156: `cal.1960-09-10.soviet-union-un-4` (the Department's announcement).
- V, ETA–50: `cal.1960-09-05.latin-america-7` (Dillon to see the man arriving that afternoon).
- V, doc. 222: `cal.1960-09-04.latin-america` (Frondizi and Alsogaray on civil aviation, "the day earlier"); `cal.1960-09-06.latin-america-5` (Alsogaray's questionnaire to the meatpackers); `-7` (the highways and airports program sent to the Ambassador at Washington); `-8` (Alsogaray's earlier proposal to Bernbaum to add housing).
- XVII, doc. 275: `cal.1960-09-03.indonesia-4` and `-5` (above).

## Cross-day links put back

The reader took out links that pointed to list 1's entries, then not in the tree. With list 1 merged, these "See" links point back and are restored: `cal.1960-09-02.vietnam` and `cal.1960-09-07.vietnam` to `cal.1960-09-01.vietnam-2`; `cal.1960-09-06.latin-america-panama` to `cal.1960-09-01.latin-america-panama`; `cal.1960-09-07.latin-america-4` to `cal.1960-08-09.latin-america` and `cal.1960-09-02.latin-america-2`; `cal.1960-09-01.indonesia` to `cal.1960-08-31.indonesia-5`; `cal.1960-09-05.vietnam-saigon` to `cal.1960-08-09.laos` (the Kong Le coup it cites).

## The three `follows` pairs in the reader's note

- `cal.1960-09-07.latin-america-4` after `cal.1960-09-07.latin-america-3`: good. The letter went out on the President's approval of the memorandum that proposed it. Written into the patch, with its basis, now that `-3` is in the tree.
- `cal.1960-09-06.latin-america-panama` after `cal.1960-09-01.latin-america-panama-6`, and `cal.1960-09-02.vietnam` after `cal.1960-09-01.vietnam-2`: different days. `follows` runs within one day only (R25c); the dates give the order. No link; the "See" links above stand in their place.

## Day order

`tools/times/day_order.py 1960 --from 1960-08-29 --until 1960-09-14` ran in 2 minutes 10 seconds and prints the tree's entries only, so each day of the patch was checked by hand against it. Within the patch: Sept. 3, Indonesia (the Foreign Minister's call, the Ambassador's call on Luns, the lunch at noon, then the communiqué and the decision); Sept. 4, Vietnam (the morning meeting, the revised paper, Lampert's evening departure); Sept. 5, Vietnam (telegram 539 at noon, telegram 538 at 1 p.m., Durbrow's departure); Sept. 5, Congo (the note to the Soviets, Cook at 6 p.m., Cook's questions, the late call); Sept. 5, Bogotá (the 3:30 meeting, then Dillon's afternoon talk); Sept. 7, the 458th NSC meeting (the China, Laos, defense and trade items in the order of the memorandum; `cal.1960-09-07.laos` now states its basis, Dulles "turning finally to Laos"). The `follows` the reader wrote on `cal.1960-09-08.china-4` and `cal.1960-09-06.latin-america-panama-2` are gone: neither line shows its place in the day.

## Ops on other patches' entries, and what the merge must do

- Panama, list 1 (now in the tree). The reader's four `primary` ops for PM–53 were checked against list 1's lines: decision 1 matches `cal.1960-09-01.latin-america-panama-2` (the board), decision 2 matches `-3` (civilian Governors), decision 3 matches `-4` (the Ambassador's primacy), decisions 4 and 5 match `-6` (the flag and the Embassy flag). PM–53 does not bear `-6`'s Nixon and Lodge statement or "Herter choosing the day"; the parenthesis on `-6` now names only what PM–53 bears. A `primary` puts its record first in the note, ahead of PM–52, the meeting's own record. So the four are now `edit` ops (bases `d3f3af80`, `76f04188`, `ee29647e`, `c0c670cc`) that put PM–53 after PM–52. patch-check warns that they set only `n`; that is intended.
- List 1's three deferred `primary` ops on this patch's `cal.1960-09-07.transition-and-staff-nsc`, `cal.1960-09-07.defense` and `cal.1960-09-07.trade` (in `inbox/deferred.yaml`) were read against III, doc. 119 and IV, doc. 132: each bears its entry. They land when this patch merges, and each will go first in the note, ahead of the memorandum of discussion (III supp., doc. 262). After the merge, move each to second place. The reader's note says list 1 also held an op on `cal.1960-09-07.vietnam`; the merged list 1 holds none, and `deferred.yaml` has none.
- List 1's `cal.1960-09-07.congo-19` (the Congo item of the same 458th meeting, from XIV, doc. 199) has no `part_of`. After the merge, give it `part_of: cal.1960-09-07.transition-and-staff-nsc`; its place among the parts is not shown in the documents read here.
- ednotes-4: the `primary` on `cal.1960-08-20.africa` waits in `deferred.yaml` until ednotes-4 merges.
- 09-3. Its audit struck its own duplicates of this patch's Khrushchev entries and put `primary` ops (X pt. 1, doc. 166) on `cal.1960-09-10.soviet-union-un`, `cal.1960-09-13.soviet-union-un` and `-2`, so this patch merges first. The doc. 166 op on `cal.1960-09-10.soviet-union-un` names the Department's statement too; after the merge, put that part as a cite on the new `cal.1960-09-10.soviet-union-un-4`. 09-3's `cal.1960-09-08.latin-america-panama-2` (PM–54, Herter's draft letters) is a different act from anything here.

## Duplicate flags: all distinct

patch-check's "duplicate?" and "one event?" warnings were each read. All are different acts on a busy day or thread, and each takes `./bib resolve ID --take keep` if the merge flags it. There is no true duplicate left in the patch. The ones nearest to each other: `cal.1960-09-05.latin-america-4` against the tree's `-3` (the Committee of 21 opens) and `cal.1960-09-06.latin-america-3` (Herrera to the delegates); `cal.1960-09-05.congo-18` (Wigny's word) against the tree's `-5` (Wigny's cable to Hammarskjöld); `cal.1960-09-05.congo-16` (Tshombe to Nkrumah) against the tree's `-4` (Tshombe's overtures to Kasavubu); `cal.1960-08-30.congo-6` (the report to the Council) against the tree's `cal.1960-08-30.congo` (the note to Belgium; Check written); `cal.1960-09-19.soviet-union-un` (the Department to Budapest) against the tree's `cal.1960-09-19.soviet-union` (Khrushchev's arrival); `cal.1960-05.comecon-2` (Vedeler and Wharton at Paris) against the tree's `cal.1960-05.comecon` (Schaff); `cal.1960-07-19.cambodia-2` (Trimble at Newport) against the tree's `cal.1960-07-19.cambodia` (Tep Phan's note).

## Rows added to the register (`sources/people.yaml`)

No name entry held any of these under any form (`./bib find`, grep of `lists/`, `sources/people.yaml` and the FRUS persons lists):

- `szarka`: Szarka (II, doc. 156: "Foreign Minister Szarka").
- `takia-oda`: Takia Oda (XVII, doc. 275 n.1: "Japanese Ambassador Takia Oda").
- `ty-kim-sour`: Ty Kim Sour (XVI, doc. 146).
- `diogenes-taboada`: Diogenes Taboada (V, doc. 222: "Dr. Diogenes Taboada").
- `dobrosielski`: Dobrosielski (X pt. 2, doc. 109 n.8).
- `marci`: Marci (XIII, doc. 262).
- `ayeh-kumi`: Ayeh-Kumi (XIV, doc. 300).
- `h-t-alexander`: H. T. Alexander (XIV, doc. 72 n.3: "Major General H.T. Alexander").
- `lazareanu`: Lazareanu (X pt. 1, doc. 31 n.5).
- `jorge-bueno-arias`: Jorge Bueno Arias (V supp., ETA–50, the participants).

Keys used that already had a name entry: `ackerson-garret-g-jr`, `bernbaum-maurice-m`, `vedeler-harold-c`, `wharton-clifton-r`, `anschuetz-norbert-l`, `cook-charles-d`, `nagy-imre`, `maleter-pal`, `staats-elmer-b`, `diefenbaker-john-g`, `wan-waithayakon-krommun-naradhip-bongsprabandh`, `munro-leslie-knox`, `kong-le`.

## What waits

- Every "Check:" and "To check:" the lines carry. The reader's records not yet read (the telegrams and memoranda in the notes, the U.N. documents, the Bulletin texts) stand behind "To check:".
- Eisenhower's and Khrushchev's accounts of the restrictions (II, doc. 156: *Waging Peace*, 577–578; *The Last Testament*, 467–468, 476–478) are now under "To check:" on `cal.1960-09-08.soviet-union-un-12`.

## Disregarded under R0

The reader gave the transmittals of the Warsaw meeting (telegram 402, airgram G–93) R18 as their ground; that is a ground R0 allows, and telegram 402 is now named in the `primary` on `cal.1960-09-06.china-3`. Every other event the documents date is an entry, or is cited in the entry that holds it. `python3 tools/daybook/leaveouts.py` finds no line in the reader's note or this one that leaves an event out without a ground R0 allows.
