# Audit: 2026-12-17-frus-1961-03-1 (the uncited FRUS documents of Mar. 1–6, 1961)

Auditor: Claude, 2026-12-17. Patch `inbox/2026-12-17-frus-1961-03-1.yaml`; reader's note `notes/book-checks/frus-1961-03-1.md`; witnesses `inbox/witnesses/2026-12-17-frus-1961-03-1.yaml`.

All 34 documents of `notes/frus-reading/1961-03-1.tsv` read in full, with their source notes and footnotes. Each of the reader's 175 ops (162 adds, 6 `primary`, 4 `add-words`, 3 `check`) was checked against its page (C25, C26). Each new entry was checked for the act on the page, its date as the page gives it, one act per entry (C7), the record's substance (C8), house prose (C11) and the fields (C14). Tags, places and threads were checked on every entry, since more than two faults turned up. Each entry was checked against its cites (C17) and each day's order was checked (C14). `./bib dupes` was run on the patch and every same-day pair it scored above 3 was settled (below). The mended patch has 263 ops: 236 adds, 12 `add-words`, 4 `primary`, 4 `check`, 4 `to-check`, 2 `edit` and 1 `names`. Of the reader's ops, 12 were struck and 100 were added. `./bib patch-check`: 0 errors. Its 324 warnings are all of two kinds, "a duplicate of … at the merge" and "also holds … (one event?)". Each is a part, or a pair settled below.

Op numbers are the reader's, counted from 0 in the patch as it came in.

## Faults, by kind

**C7, duplicates of the tree (5), struck and their claims released in the ledger. Each was replaced by `add-words`, with a `check` or `to-check` where the tree needed one:**
- op 26 `cal.1961-02-21.laos-4` (XXIV 21, Souvanna leaves Phnom Penh) is tree `cal.1961-02.laos-5`. That entry gets a `check` on the day.
- op 60 `cal.1961-03-09.laos-2` (XXIV 22 n., the Phoumi–Souvanna talks) is tree `cal.1961-03-09.laos-3`. The tree entry gets "Mar. 9 and 10" and a `to-check` on telegram 1671.
- op 85 `cal.1961-03-07.congo-lumumba-3` (1964–68 XXIII 78, Kazadi) is tree `cal.1961-02-08.congo-lumumba-2`.
- op 86 `cal.1961-02-09.congo-lumumba-5` (Kalonji's representatives) is tree `cal.1961-02-09.congo-lumumba-3`, which also gets a `check`.
- op 91 `cal.1960-12-27.defense-2` (VII–IX supp. 231, WSEG 50) is tree `cal.1960-12-27.defense`. The tree entry gets `add-words` and a `to-check` on Enclosures A–J.

The tree's `cal.1961-03-03.laos` (Kennedy directs Lemnitzer) records the same item as the meeting in op 45. An `edit` (base 072f6001) makes it `part_of: cal.1961-03-03.laos-2`. The reader's `primary` on it (op 165) claimed more than VII–IX supp. 232 bears (C25) and was struck.

**C8, C9, a covering note entered as an act (1):** op 93 `cal.1961-03-03.defense` (Chapla's transmittal of WSEG 50 to Bundy) was struck, and op 92 was reworded to carry the transmittal.

**C7, an entry holding two acts or a sitting split wrongly (31):**
- X–XII supp. 244: ops 3 and 4 made parts of op 0.
- XVII 17: op 9, the Shah's letter, made its own entry ("By Mar. 1"). Op 11, the Bakhtiar–Dulles meetings, made its own entry, and "very satisfied" moved to op 8.
- XX 39: op 17, Belgium's publication, split off (`cal.1961-03-01.congo-4`). Op 18: Scheyven's charge taken out. Op 16 split (`cal.1961-03-01.congo-3`).
- XXIV 21: op 23 split. Malaya became a `primary` on `cal.1961-02.laos-3`, Cambodia `add-words` on `cal.1961-02-23.laos`, and two new entries were made (`cal.1961-03-01.laos-5`, `-6`).
- VII–IX supp. 4: op 34 split (`cal.1961-03-02.testing-11`), and Wiesner's surprise moved to op 29.
- XX 40: op 37 split into `cal.1961-03-02.congo-6`, plus `-7` and `-8`, both planned. Op 36: Adoula taken out.
- XX 41–44: op 58 trimmed, with the reaffirmation moved to op 55. Further splits: op 66 (`cal.1961-02-27.congo-5`), op 70 (`cal.1961-03-05.congo-5`), op 79 (`cal.1961-03-07.defense`). Op 78 gained its part `cal.1961-03-07.congo-6`.
- X 52, 53: op 110 made a part of op 109.
- XII 205: op 102 split (`cal.1961-03-03.latin-america-8`). Op 111 reworded as Guevara's gift.
- XVI 247: op 115 made a part of op 113.
- XIII 324 and X–XII supp. 2: op 128 split into `cal.1961-03-04.cuba-7` (the press conference) and `-8` (the circular telegrams). Op 127 gained `cal.1961-03-04.cuba-6` (Rubottom's telegram of comment).
- Op 132 split (`cal.1961-02-12.latin-america`, the mission).
- XXII 202: op 151 split (`cal.1961-03-07.burma-2`, Bundy's margin note). Op 154 split (`cal.1961-02-28.korea-4`, Magruder). Op 159 split (`cal.1961-03-06.korea-3`, `-4`). Op 160 split (`cal.1961-02-28.korea-5`).
- XXIII 23: op 142 gained part `cal.1962-03-05.thailand-5`.
- 1964–68 XXIII 77, 78: op 82 gained Dulles's request (`cal.1961-03-07.congo-lumumba-4`).
- XX 44: op 136 gained Elbrick's report (`cal.1961-03-07.africa-2`).

**C14, dates, times, places and the day's order (24):**
- XX 42, 43: op 70 timed 20:10Z, with place Léopoldville. Op 71 timed 22:30Z, and "[resume his course]" was taken out.
- XXII 202: op 150 (`cal.1961-03-06.burma-3`, released) is dated Feb. 26 by its page. It is now `cal.1961-02-26.burma`.
- X 52: op 127's time came from the 11 p.m. telegram. The act is now in an afternoon band. Op 128's time was removed.
- "By" dates the pages give: op 136 By Mar. 7, op 69 By Mar. 6, op 44 By Mar. 4 (the démarche), op 88 By Feb. 3, op 89 By Feb. 24, op 131 By Feb. 28.
- Places not on the record were removed from ops 160 (Seoul), 9, 11, 25, 107, 114 and 133. Op 19: its "Check: the place" was removed.
- Day order: op 72 follows `cal.1961-03-05.congo-5`, op 73 follows op 72, and op 71 follows op 73. `cal.1961-03-04.cuba-7` follows op 128, and `cal.1961-03-07.burma-2` follows op 151.

**C8, document numbers or transmission in the line (22):** ops 17, 36, 58, 68, 69, 74, 76, 78, 87, 88, 89, 112, 124, 131, 134, 136, 139, 146, 149, 153, 154 and 155. The telegram number is now in the note only.

**C12, tags and names (27 entries):**
- Wrong tags:
  - op 47: "Ambassador Johnson" is now `johnson-u-alexis`, with a Check.
  - op 145: General Johnson (CHJUSMAG) is now `general-johnson`, a new row with `apart: [johnson-g-griffith-jr]`.
  - op 123: Jones is now `jones-howard-p`.
  - op 138: Snow is now `edgar-snow`.
  - op 124: Coombs is now `coombs-philip-h`, with a Check.
  - op 6: Alejos is now `alejos-roberto`.
  - op 45: Vice President Johnson was kept and the line's head trimmed.
- Missing tags added: Dulles, Esterline and Smathers (X–XII supp. 244, 245); Rusk and Roberts; Lechín and Stephansky (XII 205); Eisenhower and White; McGovern; the Thai participants, Wallop and Dawee (XXIII 23); Farley, Rhee and Chang (XXII 202); the covering letters' names; Mpolo and Okito; Hooper; Miner and Atherton; Thorp; Bunche; Mobutu; Amoedo, Fernandes and Palacios (X 52).
- A `names` op added for `cal.1961-03-02.testing-2`'s participants, with Grant added to "Present".
- op 152: "Chang Government" became "the present Government", as the page has it.
- `sources/people.yaml` gains 27 rows for persons tagged. The rows with `apart:` are `admiral-dudley`, `howard-brown` and `general-johnson`.

**C26, footnote cites not in the tree form (45):** ops 10, 13, 14, 15, 20, 42, 43, 44, 61, 68–80, 88, 89, 115–118, 125, 131, 132, 136, 139, 140, 146, 149, 151, 153–156, 160 and 161 were rewritten to the tree form: page and note, Made public, To check the record cited.
- Op 173's `primary` became `add-words` and a `to-check` on A/4701.
- Op 174's `primary` became `add-words` ("released Mar. 6") and a `to-check` on AFP *Current Documents*.
- Op 169's `primary` gained `on:`, and Dean's statement became `cal.1961-03-21.testing-2`.
- Op 55: the Lemnitzer Papers were moved behind "To check".

**C16, a month-only tree entry the page dates (1):** VII–IX supp. 231 dates the WSEG transmittal Mar. 3.
- An `edit` on `cal.1961-03.defense` (base 751c89b3) sets "Mar. 3" and `1961-03-03`, and a `primary` was re-added.
- Ops 170 and 172 were struck. "The memorandum is dated Mar. 3." was removed from op 171.

**C17, lines short of their cites (17):** ops 0, 1, 8, 16, 35, 47, 55, 62, 87, 99, 109, 123, 142, 144, 148, 161 and 163. Op 163 now holds McCloy's remark that the Fisk panel's final report came only that morning. That remark could not go on `cal.1961-03-02.testing`, whose map is stale.

**C1, C31, acts on the pages that the patch did not hold (80 new entries):**
- X–XII supp. 244, 245: `cal.1961-03-02.cuba-bay-of-pigs-3`.
- VII–IX supp. 4, the Mar. 2 meeting on testing: `cal.1961-03-02.testing-11` to `-18`, among them Macmillan's eight inspections (`-12`).
- XX 39–44 and 1964–68 XXIII 77–78, the Congo:
  - `cal.1961-03-01.congo-3`, `-4`; `cal.1961-03-02.congo-6` to `-9`; `cal.1960-07.congo-3`
  - `cal.1961-01-26.congo-14`; `cal.1961-02-14.congo-10`; `cal.1961-02-16.congo-5`; `cal.1961-02-21.congo-11`; `cal.1961-02-24.congo-10`; `cal.1961-02-27.congo-4`, `-5`
  - `cal.1961-03-03.congo-9`; `cal.1961-03-04.congo-8`; `cal.1961-03-05.congo-5`; `cal.1961-03-06.congo-5`; `cal.1961-03-07.congo-4` to `-6`; `cal.1961-03-23.congo`
  - `cal.1961-03.congo` (the Hammarskjöld telegram); `cal.1960-11.africa`; `cal.1961-01.africa-2`
  - `cal.1961-02.congo-lumumba`, `-2`; `cal.1961-03-07.congo-lumumba-4` to `-6`
- XXIV 21, 22: `cal.1961-03-01.laos-5`, `-6`; `cal.1961-03-11.laos-2`.
- VII–IX supp. 231: `cal.1961-03-07.defense`; X–XII supp. 2 and others: `cal.1962-03.defense`.
- V 39, 40: `cal.1961-03-03.soviet-union-4` to `-6`; `cal.1961-03-21.testing-2`.
- XII 205, X 52, 53: `cal.1961-03-03.latin-america-8` to `-10` (`-9` is Siles's remark); `cal.1961-02-27.latin-america`; `cal.1961-02-12.latin-america`.
- XVI 247: `cal.1961-03-03.cyprus-4` (the Cypriot parliament's decision).
- XXII 8, 9, 10: `cal.1961-03-03.china-4`; `cal.1961.china-6`.
- XXIII 150: `cal.1961-03-03.indonesia-2` to `-6`.
- XIII 324, X–XII supp. 2: `cal.1961-03-04.cuba-6` to `-9`.
- XX 44: `cal.1961-03-04.africa-4` to `-6`; `cal.1961-03-07.africa-2`.
- XXIII 23: `cal.1962-03-05.thailand-5` to `-8`.
- XXII 201, 202: `cal.1961-03-06.burma-4`, `-5`; `cal.1961-03-07.burma-2`; `cal.1961-02-26.burma`; `cal.1961-02-28.korea-4`, `-5`; `cal.1961-03-06.korea-3`, `-4`.

Under C1, the reader's leads that are dated acts are entries now. These were Macmillan's eight inspections, Siles's remark, the Cypriot parliament's decision and the Hammarskjöld telegram. The reader's note also held that Barnes's points in X–XII supp. 244 are separate acts. They are one memorandum's recommendations and are now parts of op 0.

**Counts:** C1/C31 80; C26 45; C7 splits 31; C12 27; C14 24; C8 numbers in the line 22; C17 17; C7 duplicates 5 (and one tree `part_of`); C8/C9 1; C16 1. In all 253.

## Passed over (C3, C9)

The reader's first two rows (the 1959 request SM-660-59; the London-Zurich and Lancaster House agreements of 1959) stand: before Jan. 1, 1960. The third row, the Eisenhower-era papers, stands only for those before Jan. 1, 1960. Papers of 1960 named in the footnotes are in the span, and they are entered now: `cal.1960-07.congo-3`, `cal.1960-11.africa`, `cal.1960-12.cyprus` (op 117) and the WSEG 50 line on `cal.1960-12-27.defense`. Nothing else is set aside.

## Pairs settled (`./bib dupes`)

Duplicates (struck above): the Laos talks of Mar. 9, Souvanna's departure (`cal.1961-02.laos-5`), the Congo entries of Feb. 8 and Feb. 9, WSEG 50, and `cal.1961-03-03.laos` (now a part). The following are distinct and were kept:
- the Mar. 2 and Mar. 4 testing entries;
- Thorp on Cyprus, Dec. 7;
- the Middle East NIE of Feb. 28;
- `cal.1961-03-07.latin-america-3`;
- `cal.1961-02-27.cuba`;
- Smathers's tree entry, `cal.1961-03.cuba-bay-of-pigs`, which is his own later account, against `cal.1961-03-01.cuba-bay-of-pigs-2`.

The remaining scores pair the parts of one sitting or memorandum.

## For the merger

- `notes/frus-reading/1961-03-1.tsv` dates XXIII 23 1961-03-05. The page is dated Bangkok, Mar. 6, 1962, and tells of the call on Sarit on Monday, Mar. 5, 1962. The reader's 1962 dates are right, and the table's date is wrong.
- The ledger holds the 81 new ids, and the 7 struck ids were released with `./bib ledger drop`.
- The tree gets two `edit` ops, on `cal.1961-03-03.laos` and `cal.1961-03.defense`. Their bases are 072f6001 and 751c89b3.
- `sources/people.yaml` was edited in this worktree; 23 rows were appended at its end.

## Pages opened, tokens

The 34 documents of the reading list, opened whole. No other pages were opened. Tokens: about 1.5 million, estimated across three contexts. Scratch copies deleted.
