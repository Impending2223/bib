# FRUS 1961-63 documents of Mar. 11-15, 1961, third list (`notes/frus-reading/1961-03-3.tsv`): reading note

Reader, Dec. 17, 2026. Patch `inbox/2026-12-17-frus-1961-03-3.yaml`: 116 new entries and 11 additive ops (5 `primary`, 3 `add-words`, 3 `check`); patch-check 0 errors, the warnings all "duplicate?" or "one event?" flags between distinct acts of one thread and day, and the parts of one record. Witnesses `inbox/witnesses/2026-12-17-frus-1961-03-3.yaml`. New people rows in `sources/people.yaml`: `lubuma`, `manzikala`, `weregemere`, `quam-liem-ky`, `john-mason`, `a-g-dunn`.

## The copy

The series' own `sources/frus-text/1961-03.json.xz` (documents keyed `frus:frus1961-63vNN/dNNN`; no page offset: a FRUS document is cited by volume and document number, with the paragraph or note). The 32 documents of the list: I 18, 19; V 44, 45, 46; VII 7, 8; VIII 21, 22; IX 96, 297; XIII 96, 281; XVI 310; XVII 20, 21; XIX 9, 10; XX 48, 49; XXI 375; XXII 13, 203, 204; XXIV 30, 31, 32; XXV 309; the VII-IX supplement 5, 6, 367; the X-XII supplement 141.

## Read

All 32 documents whole, each footnote included. None was cited in `lists/cal` before (`./bib find` on each volume and document). Doc. 281 (XIII) is cited, as "see doc. 281", by `cal.1961-03-11.italy-2`, which now has it as its primary record; doc. 31 (XXIV) is the record of the Mar. 12 meeting that `cal.1961-03-12.laos` has from Kaplan, and is now its primary; doc. 8 (VII) is cited in notes for the Mar. 21 and Apr. 18 events of the Geneva conference (primary ops on `cal.1961-03-21.testing-2` and `cal.1961-04-18.testing`).

## Cites held up (C29)

None to hold up: no cite of these documents existed. The one entry that rests on a second print (Harriman's second talk with Fanfani) agrees with doc. 281 as to the day and the persons.

## Entered

116 entries: Congo (20: the Embassy's telegram 1894 on Stanleyville, with its parts, the Komba and Banalia incidents, the Secretary-General's letter and the telegrams about the reply), South Asia (11: Harriman and Daud, the Kabul telegram 859 and the Afghan events, Ayub's letter and Kennedy's reply, Shoaib), Laos (10: the Mar. 12 meeting, in parts, Rusk's message to Souvanna, Moore's talk with him), the Middle East (10: Harriman and the Shah, the Iranian events, the Jones-Bundy letters), disarmament (9: Cleveland and Rusk, Stevenson and Gromyko, telegram 1703, the Mar. 12 meeting, the summer talks), Korea (9: Farley's report and the comments on it, Seoul 1142), Vietnam (7: McGarr's letter to Thuan and the matters it names), COCOM (7), the Alliance (8), Italy (4), foreign aid (4), Latin America (4: the Honduran events), the Soviet Union (3), the United Nations (3), the confirmations (2), Africa (2), defense (2), intelligence (1). Dated acts that the documents give only in a footnote are entered on their own days, each with "Check: the day" where the footnote gives none.

## Passed over

Rows by ground (C31). No item passed over on a ground other than C9/C10; "only referred to" is no ground.

| Item | Ground |
|---|---|
| The Middle East Resolution of Mar. 9, 1957 (XVII, doc. 20 n.2) | outside the span (C9) |
| The Durand Line, 1893, and the 1955 flag incident (XIX, doc. 9) | outside the span |
| The Radford-Robertson mission, April 1955 (XXII, doc. 13 n.1) | outside the span |
| Voroshilov's and Hammer's talks of the 1920s that Khrushchev recalls (V, doc. 44) | outside the span |
| The Cairo declaration (XXII, doc. 13) | outside the span |
| Editorial notes VIII 22 and V 46 | not a record: each act they report (NIE 11-61, Apr. 6; telegram 2209, Mar. 16) is entered from the note |
| The covering transmissions of Rusk's memoranda | no content of their own; the memoranda they cover are entered |

Made by reading each footnote for a dated act and testing it against C9/C10.

## Leads (C32)

Items the records place in no month, or name without a date: Eisenhower's address to the General Assembly of Sept. 22, 1960 and its African program (VII, doc. 6 para. 7(d); the address is already `cal.1960-09-22.soviet-union`, which the paragraph does not describe, so no op); Khrushchev's talk with Hammer and his daughter Rada's return (V, doc. 44); Adzhubei's meeting with Kennedy (V, doc. 44); Garst's advice on urea plants (V, doc. 44); Farley's report on Korea, which the Mar. 5 and Mar. 10 memoranda comment on (XXII, docs. 203, 204); the Aide-memoire of Mar. 3 on the COCOM list (IX, doc. 297); Topol 1296 and the Dec. 1960 Pelen-Lebel exchanges (XXI, doc. 375; XIII, doc. 96); Bacon, who sent Steeves the memorandum of Mar. 10, is entered under `name:bacon-ruth-e` as the only Bacon of the Far East in the volume's list, unverified: the memorandum names her without a first name (XXII, doc. 203 n.).

## Pairs settled

`./bib dupes` on the whole patch: the pairs scoring 4 or over with the tree and with the patch's own entries. Merged: `ayub_feb15` (a second entry of Ayub's letter of Feb. 15, doc. 10 n.1) into `cal.1961-02-15.south-asia-5`, which already has the letter from XIX doc. 6; the Mar. 7 handing is its own entry; `usuk_draft` (the U.S.-U.K. draft treaty tabled Apr. 18, VII doc. 8 n.2) into `cal.1961-04-18.testing`, as a primary op; Rusk's letter of Feb. 4 (IX doc. 96 n.5) into `cal.1961-02-04.defense-2` as `add-words` and a check, since the letter that the volume calls "Not found" is, by Rusk's words, the policy guidance of that letter.

Kept as distinct, with reasons:
- The Italy entries of Mar. 11 (Fanfani on the Socialists, on the new Administration, the three Ministers) against `cal.1961-03-11.italy`, `-2`, `-3`: the first two are parts of the second Fanfani talk (`part_of italy-2`); the Ministers' presentation is a separate act; `italy` is the Saragat talk.
- `cal.1961-03-11.south-asia` (Harriman and Daud at Rome) against the Italy entries: another conversation, another man.
- `cal.1961-03-12.laos-2` to `-9` against `cal.1961-03-12.laos`: the parts of one sitting (`part_of`), one act each (C7).
- `cal.1961-03-14.laos-6` (Moore and Souvanna) against `cal.1961-03-14.laos`, `-2` and `cal.1961-03-15.laos`: the Pathet Lao statement, the arrival of the second delegation and Keesing's report of Souvanna's remark are other acts.
- `cal.1961-03-13.vietnam-2` to `-4` against `cal.1961-03-13.vietnam` and `cal.1961-03-11.vietnam`: McGarr's letter, his memorandum, and the Sibley talk; William Bundy's memorandum and Durbrow's talk with Thuan are other records.
- `cal.1961-03-10.korea-2`, `-3` against `cal.1961-03-10.korea`: Sheppard's and Bacon's memoranda, not Gilpatric's answer.
- `cal.1961-03-12.congo` and its parts, `cal.1961-03-11.congo-2` to `-4`, `cal.1961-03-13.congo` against `cal.1961-03.congo`: the Embassy's telegram and its incidents; Hammarskjöld's letter and the telegrams about the reply are another record than the March telegram to Dayal.
- `cal.1961-03-14.testing` to `-5`, `united-nations`, `-2`, `-3` among themselves and with `cal.1961-03-14.laos-4`, `-5`: one act each (the call, the talk, the telegram, the Caccia sitting and its part), sharing names and the thread.
- `cal.1961-03-15.foreign-aid`, `-2`, `africa-2`, `-3`, `korea-2` to `-4`, `europe-and-the-alliance-france` and its parts, `testing`, `-2`: one act each (Rusk's letter and his asking Marshall; the Caccia and Dunn talks; the Korea memoranda; the three parts of Lebel's talk; the instructions and their approval).
- `cal.1961-03-14.middle-east`, `-2`, `-3` and `cal.1961-03-13.middle-east-2`: the Shah conversation, its part, the Iranian statement.
- The Honduran entries (`latin-america-2` to `-5`) against `cal.1961-03-13.latin-america`: other acts from telegram 657.
- `cal.1960-08.europe-and-the-alliance-2` against `cal.1960-08-03.europe-and-the-alliance-4`: the summer's negotiation as a whole (telegram 526) against one day's hold-up of Gazis.

Day order: `follows` is set where the words show it (Rusk's approval after Gullion's memorandum, Rostow's after Komer's, the parts of the Mar. 12 telegram); no other order is shown by the records, and the volumes' printed order is not used.

Disregarded under C1: nothing; no word of the brief was taken as a limit. Made-public year: the X-XII supplement is given as 1998 and the VII-IX supplement as 1997, as the tree has them; the patch of `frus-1961-03-1` writes 2021 for the X-XII supplement, which differs.
