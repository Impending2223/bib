# FRUS 1961-63 documents of Mar. 1-6, 1961 (`notes/frus-reading/1961-03-1.tsv`): reading note

Reader, Dec. 17, 2026. Patch `inbox/2026-12-17-frus-1961-03-1.yaml` (162 new entries, 13 additive ops on existing entries; patch-check 0 errors, 199 warnings, all "duplicate?" or "one event?" flags between distinct acts of one day and thread). Witnesses `inbox/witnesses/2026-12-17-frus-1961-03-1.yaml` (34 rows, one per document read). People: one row added to `sources/people.yaml` (`khosro-khosrovani`, polity ir).

## The copy

`sources/frus-text/1961-03.json.xz`: the 34 documents of the list, cited by volume and document number (no page offset). Made public by volume as the volumes' own dates: X-XII supp. docs 244, 245 (2021), doc 2 (1998); VII-IX supp. (1997); V (1998); X (1997); XII, XXII (1996); XVII, XX, XXIII, XXIV, XVI, XIII (1994); XXV (2001); 1964-68 XXIII (2013). Note: `frus1961-63v23/d23` is dated Mar. 6, 1961 in the list but is of Mar. 5-6, 1962 (the Felt and Unger call on Sarit, the Thanat-Rusk statement of Mar. 6); it is entered under 1962 and its witness row is dated 1962.

## Read

All 34 documents whole, each footnote included. The records the footnotes name (telegrams, notes of calls, U.N. S/4752 annexes) were not opened; they are not on the Drive copy. Each is cited as the footnote gives it.

## Cites held up (C29)

The list gave existing cites only for docs 4, 245, 232, 52, 44, 10, 5.
- `cal.1961-03-02.testing-2` (doc 4): the day, the meeting and the adjournment at 6:40 p.m. hold; the memorandum lists the participants by agency, not 32 by name, so a `check` is added; `primary` and `add-words` give the memorandum itself.
- `cal.1961-03.defense` (doc 232): JCSM-126-61 is dated Mar. 3, not "early March, before Mar. 1"; `primary`, `add-words` and a `check` say so.
- `cal.1961-03-03.laos` (doc 22): holds; the day of the meeting (3:15-5:15 p.m.) is Mar. 3; `primary` and `add-words` for the Plain of Jars plan.
- `cal.1961-02-23.cuba` (doc 52, n.1) and `cal.1962-03-06.laos` (doc 23): `primary` added; both hold.
- The list's Mar. 4 China-leadership "entries that may record" doc 10 of XXII do not treat it (it is the Warsaw-talks telegram); disregarded.

## Entered

162 entries: the Congo (36, with 6 on Lumumba: the Williams talks of Feb. 27-Mar. 4, Task Force 88, Timberlake's telegrams, the CIA Lumumba memorandum), Laos (18), Latin America (15: Bolivia of Schlesinger's memorandum, Brazil, Argentina), the test ban (10, parts of the Principals' meeting of Mar. 2), Korea (10), China (9), the Middle East (8: Bakhtiar's call on Kennedy with its parts), defense (8), the Bay of Pigs (7: Barnes's memorandum of Mar. 1, the Special Group of Mar. 2, Alejos), Cyprus (6), Cuba (6), Thailand (5), Burma (5), Africa (4), and a few others. The Mar. 3 White House meeting is one sitting with parts. One Congo item (Lumumba's move to Moanda) is added to `cal.1961-01-17.congo` by `add-words`, not as a new entry.

## Passed over

| Item | Ground |
|---|---|
| The SM-660-59 request of 1959 named in a note | outside the span (C9) |
| The London-Zurich agreements of Feb. 1959 and the Lancaster House agreements named in the Cyprus notes | outside the span |
| Eisenhower-era papers named in footnotes, undated or before Jan. 1, 1960 | outside the span |

Every item left out is outside the span. Day order: the entries of one day carry `time` where a record gives an hour, and `follows` only inside a day where a text gives the sequence; I did not print each day through a merged view (the tools print the tree, not the patch).

## Leads (C32)

- Macmillan and Khrushchev on "about eight inspections": to find the day and the record.
- Siles's "just enough rope" remark (Bolivia): to find the day and the record.
- Hammarskjold's telegram to Dayal, quoted in *Mission for Hammarskjold* 224-25.
- The Cypriot parliament's decision on the Commonwealth application.
- Who the Deputy Director (Plans), "the Boss", Hooper and Alejos (first name) are; the Congo "MacEoin" against McKeown.
- The day of the Holyoake-Rusk memorandum.

## Pairs settled

Pairs of the patch with a `./bib dupes` score of 4 or over, all kept as distinct acts:
- `cal.1961-03-01.cuba-bay-of-pigs`, `-2`, `-3`, `-4` (Barnes's memorandum: the summary of the case, the Smathers contact, the JCS committee's report, the Provisional Government): four separate points of one memorandum; each its own act, none repeats another's words (9.26, 8.13, 6.55).
- `cal.1961-03-02.cuba-bay-of-pigs` and `-2` (8.50): the Special Group meeting and Alejos's arrival are two acts; the first only mentions the second.
- `cal.1961-03-01.middle-east` and `-2`, `-3`, `-4`, `cal.1961-02-28.middle-east-2`, `cal.1961-03-02.middle-east` (up to 8.45): the call on Kennedy, with the Shah's letter and Bakhtiar's remark on his visit now parts of it (`part_of`); the Rusk briefing memorandum of Feb. 28 and the departure on Mar. 2 are other days' acts.
- `cal.1961-03-03.laos-2` and `cal.1961-03-03.laos` (4.85): the existing entry holds the directive to Lemnitzer; the patch's `laos-2` is the sitting's other decision, so `primary` and `add-words` serve the first.
- `cal.1961-03.cuba-bay-of-pigs` (existing; Smathers on the White House lawn, 6.17): his later account to the Church Committee, not the Mar. 1 contact.
- `cal.1961-01-17.congo-lumumba-3` against `cal.1961-01-17.congo` (same event): folded; the entry is not made.
