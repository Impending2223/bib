# Audit: 2026-12-17-frus-1961-03-3 (the uncited FRUS documents of Mar. 11–15, 1961)

Auditor: Claude, 2026-12-17. Patch `inbox/2026-12-17-frus-1961-03-3.yaml`; reader's note `notes/book-checks/frus-1961-03-3.md`; witnesses `inbox/witnesses/2026-12-17-frus-1961-03-3.yaml`.

All 32 documents of `notes/frus-reading/1961-03-3.tsv` were read in full, with their source notes and footnotes. Each of the reader's 127 ops (116 adds, 5 `primary`, 3 `add-words`, 3 `check`) was checked against its page (C25, C26). Each entry was checked for the act on the page, its date as the page gives it, its place and time (C14), one act an entry (C7), its substance (C8), its pinpoint (C22) and its tags (C12). Tags, places and threads were checked on every entry, not one in five, because faults were found in more than two. The patch now holds 195 ops. `./bib patch-check` reports 0 errors. The 245 warnings left are "a duplicate of … at the merge?" and "one event?" prompts, which were settled under "Pairs settled".

Op numbers are the reader's, counted from 0 in the patch as it came in.

## Faults, by kind

**C7, duplicates of the tree (3).** Each was struck and its claim released in the ledger:
- op 100 `cal.1961-02-25.foreign-aid-5` (IX 96 n., the Feb. 25 meeting) is tree `cal.1961-02-25.foreign-aid`. The meeting's point from IX 96 goes to the tree entry by `add-words`.
- op 58 `cal.1961-03-14.soviet-union` (V 44, the Thompson–Khrushchev luncheon) was dated by the telegram's day. The luncheon belongs to the Novosibirsk meeting of Mar. 9 (tree `cal.1961-03-09.soviet-union`). It is replaced by that meeting's parts: `cal.1961-03-09.soviet-union-2` (the luncheon), `-3` (Berlin, "one night's work"), `-4` (Stevenson and Lodge) and `-5` (the troika).
- op 86 `cal.1960-10.south-asia-2` (XIX 9) duplicated the Bajaur incursion of tree `cal.1960-10-06.south-asia-4` (with `cal.1960-09-23.south-asia-5`). Byroade's account goes to `cal.1960-10-06.south-asia-4` by `add-words`. Op 86 keeps only Pakistan's follow-up, dated Oct. and placed after Oct. 6.

**C7, more than one act in an entry (7):**
- XIII 281: op 0 split (`cal.1961-03-11.italy-7`, Fanfani on his government's life and on Nenni). Op 3 was cut back to the Milan congress.
- XXIV 31: op 35 split (`cal.1961-03-12.laos-10`, Felt's plan, paras. 7–8). Op 36 split (`-11`, the T-6s, paras. 9–10).
- XX 48: op 18 split (`cal.1961-03-12.congo-13`, Salumu's return). Op 19 split (`-14`, the Yugoslav journalists).
- XVII 21: op 76 split (`cal.1961-03-13.middle-east-5`, Home's promise to the Shah).

**C14, dates (5):**
- ops 75 and 76 (XVII 21, Harriman's talks with the Shah) were dated Mar. 14, the telegram's day. The Prime Minister's statement "last night" (Mar. 13) shows the talks were over by then. They are re-entered as `cal.1961-03-13.middle-east-3` and `-4` ("By Mar. 13", with a Check). The telegram itself (1164, 2 p.m. Tehran) is now `cal.1961-03-14.middle-east`.
- op 38 (XXIV 32): `when` changed to "By Mar. 14".
- op 67 (VII–IX supp. 6): the page gives only "early summer", so the entry now reads `date: '1961'`, `when: 1961, early summer`, `at: before 1961-06-21`.
- op 86: redated (see above).

**C14, places (5):**
- op 47 (VIII 22, NIE 11-61): place washington, with a Check.
- op 23 (XX 48): place banalia.
- op 25 (XX 48): place [paulis, bunia].
- `place-key` ops were added for Banalia and Bunia (Africa/Lubumbashi, in zr).
- op 59 (V 45, Dobrynin "returning from" Novosibirsk): place removed, tagged `ok:fields-place`.
- op 22 (Komba): left unplaced, since the place cannot be identified, with a Check.

**C14, time (1):** tree `cal.1961-03-12.laos` (XXIV 31: 2 p.m., two hours) gets an `edit` (base 92d79742) setting `time_range` 19:00Z–21:00Z and America/New_York, and unsetting the band.

**C14, the day's order (1 fault, 8 `follows` added):**
- op 105's `follows` (korea-2 after korea) had no basis in the words and was replaced by korea-2 follows korea-3.
- Added where the words show the order:
  - congo-10 after congo (Mar. 12)
  - vietnam-3 after vietnam-2 (Mar. 13)
  - testing-2 after testing (Mar. 14)
  - foreign-aid-2 after foreign-aid (Mar. 15)
  - the Salvadoran message `latin-america-8` after latin-america-2 (Mar. 13)
  - middle-east-3 after middle-east-2 (Mar. 13)
  - korea-6 after korea-4 (Mar. 15)
  - tree `cal.1961-03-11.italy-2` after italy-6 (additive `follows`)

**C12, C25, persons misidentified (5):**
- ops 104–112 (XXII 203, 204) tagged Philip J. Farley, but the page names Hugh Farley of ICA. They are now `name:farley-hugh-d`.
- ops 110–111 tagged Ruth E. Bacon, but the volume's list of persons gives Leonard L. Bacon, Office of Northeast Asian Affairs. They are now `name:bacon-leonard-l`.
- ops 101–102 (XIII 96) gave the French Ambassador's words to Lebel, who is Minister Counselor. They now read "the French Ambassador", with a Check on his name.
- ops 91–92 (XXII 13): Swihart's tag and the Names did not agree, and were set to agree.
- op 102: Acheson's tag was removed, since he is not on the page.

**C8, C17, substance missing from the entry (12):**
- op 0 (Saragat and British Labor; Malagodi's fear).
- tree `cal.1961-03-11.italy` (`add-words`, Saragat's disappointment, para. 4).
- op 18 (the claim about the UN camp).
- op 48 (Villeda's mood; "this afternoon").
- op 68 (those present; Reilly's watch).
- op 93 (those present).
- op 94 (Dunn and Penfield; the close).
- ops 101 and 102 (points the page makes that the entries lacked).
- op 91 (Peking in the test talks; the offshore islands).
- op 30 (a See to `cal.1961-03-10.laos-4`).
- tree `cal.1960-09-22.soviet-union` (`add-words`, the African program's second point, VII–IX supp. 6 para. 7(d)).
- op 54 (reworded to the page).

**C22, pinpoints (4):**
- op 1: para. 7 changed to para. 9.
- op 2: paragraph corrected.
- op 84: para. 8 changed to para. 11.
- op 85: para. 12 changed to para. 13.

**C5, C32, dated acts the patch lacked as it came (52 entries added).** In the list below, (L) marks an act the reader listed under "Leads" although the page dates it:
- XXIV 30: `cal.1961-03-11.laos-4`
- XXIV 32: `cal.1961-03-12.laos-12`, `-13`
- XX 48: `cal.1961-03-11.congo-6`, `cal.1961-03-12.congo-12`
- I 18: `cal.1961-03-13.vietnam-5` to `-8`
- I 19: `cal.1961-05.vietnam-2` (planned)
- VII–IX supp. 367: `cal.1961-03.foreign-aid-5` (planned)
- X–XII supp. 141: `cal.1961-03-13.latin-america-7`, `-8`, `-9`
- V 44:
  - `cal.1961-03-09.soviet-union-6` (L, Hammer's nephew)
  - `-7` (L, Garst)
  - `-8` (L, Adzhubei)
  - `cal.1961-03-07.soviet-union-2` (L, Rada)
- VII 7: `cal.1961-03-14.testing-6`, `-7`, `-8`
- VII 8: `cal.1961-03-15.testing-3` to `-8`
- IX 297: `cal.1962-03.trade`, `-2`
- XVII 21: `cal.1961-02-24.middle-east-4`
- XIX 9: `cal.1961-03-14.south-asia-5` to `-10`, `cal.1961-03-10.south-asia-2`
- XIX 10: `cal.1961-03-15.south-asia-2` (telegram 1533, which adds its own instruction, so the reader's "covering transmissions" row does not hold for it)
- XXII 13: `cal.1961-03-14.united-nations-4`, `-5`
- XXV 309: `cal.1961-03-14.united-nations-6`, `-7`
- XIII 96: `cal.1961-03-15.europe-and-the-alliance-france-4` to `-7`
- XXI 375: `cal.1961-03-15.africa-4`, `-5`
- XXII 204: `cal.1961-03-05.korea-2` (L, Farley's paper), `cal.1961-03-15.korea-5`, `-6`

**Counts by kind:**

| Kind | Count |
|---|---|
| C7 duplicate | 3 |
| C7 two acts | 7 |
| C14 date | 5 |
| C14 place | 5 |
| C14 time | 1 |
| C14 order | 1 |
| C12/C25 person | 5 |
| C8/C17 substance | 12 |
| C22 pinpoint | 4 |
| C5/C32 act missing, now entered | 52 |

Four of the reader's adds were struck (ops 58, 75, 76, 100). Ops 75 and 76 live on under new ids.

## Passed over (C3, C9)

Every row of the reader's table was checked against C9 and C10:
- The outside-span rows hold: the 1957 Resolution, the Durand Line and 1955, Radford–Robertson, the 1920s talks, and Cairo.
- The editorial-notes row holds, since the acts those notes report are entered.
- The "covering transmissions" row fails for telegram 1533, which was entered (above).

Items the reader passed over without a row, all outside the span (C9): Daud's rise in 1954, the 1947 partition referendum and Ayub's coming to power (XIX 9); the FAO conference of 1945 and the postwar proposals (V 44).

For a later reader:
- Kennedy's statements on a new policy toward neutrals (XVII 21): the page names no occasion. A To check on `cal.1961-03-13.middle-east-3` sends them to a reader, who is to enter the statements themselves.
- The reader's lead "Dec. 1960 Pelen–Lebel exchanges" is not in the documents.
- The leads "Aide-memoire of Mar. 3" and "Topol 1296" are already entered, as ops 69 and 73.
- The planned Macmillan talks (Apr. 5–8) and Adenauer talks (Apr. 12–13) are already in the tree.

No page was left unread.

## Pairs settled (`./bib dupes`)

All pairs scoring 7.5 or over against the tree were reviewed, on the reader's entries and on mine.

Struck as duplicates: op 100 and op 58 (above).

Kept as distinct:
- The Italy entries of Mar. 11 against `cal.1961-03-11.italy`, `-2`, `-3` and `cal.1961-03-09.italy`: other talks, or parts of the second Fanfani talk.
- `cal.1961-03-09.soviet-union-2` to `-5` against their parent `cal.1961-03-09.soviet-union`: parts of one sitting.
- `cal.1961-03-12.laos-2` against `cal.1961-03-10.laos-4`: they are linked by a See.
- `cal.1961-03-14.laos-6` against Keesing's entries: other acts.
- `cal.1961-03-13.vietnam-2`, `-3` against `cal.1961-03-11.vietnam`: other records.
- `cal.1961-03-13.vietnam-6` against `cal.1961-03-11.vietnam`: kept, with a See and a Check on whether it was said at the talk of Mar. 11.
- `cal.1961-03-13.foreign-aid-3` against `cal.1961-03.foreign-aid-4`: other acts.
- The South Asia entries of Mar. 14 and 15 against `cal.1961-03-15.south-asia`: other acts.

## For the merger

- The tree's `cal.1961-03-10.laos-4` (Thompson and Khrushchev on Laos, "Check: the day") is very likely the Laos part of the Novosibirsk meeting of Mar. 9 (`cal.1961-03-09.soviet-union` and its new parts). V 44 does not say so, so it is not changed here. Settle it when the telegram (2138) is read.
- The `primary` on `cal.1961-03-21.testing-2` (op 126) depends on patch `2026-12-17-frus-1961-03-1`, which must merge first.
- `cal.1961-03-14.middle-east` was released and then claimed again by `./bib new-id` for telegram 1164. The id was never in the tree, so this is no reuse.
- Shared file: `sources/people.yaml` gains `rada-adzhubei`. The reader's 28 rows stand. My trial rows `hugh-farley` and `leonard-l-bacon` were taken out again, because the register already has `farley-hugh-d` and `bacon-leonard-l`.
- Ledger: four claims dropped (`cal.1961-02-25.foreign-aid-5`, `cal.1961-03-14.soviet-union`, `cal.1961-03-14.middle-east`, `-2`). 64 were added through `./bib ledger`.

Disregarded under C1: nothing. The assignment set no limit on what is entered.

## Pages opened, tokens

| Item | Count |
|---|---|
| Pages opened | 33: the 32 FRUS documents, plus the persons list of FRUS 1961–63, XXII (history.state.gov) |
| Tokens | about 400,000 (estimate) |

Faults by kind, as counts:

| Kind | Count |
|---|---|
| C7 duplicate | 3 |
| C7 two acts | 7 |
| C14 date | 5 |
| C14 place | 5 |
| C14 time | 1 |
| C14 order | 1 |
| C12/C25 person | 5 |
| C8/C17 substance | 12 |
| C22 pinpoint | 4 |
| C5/C32 act missing, now entered | 52 |
