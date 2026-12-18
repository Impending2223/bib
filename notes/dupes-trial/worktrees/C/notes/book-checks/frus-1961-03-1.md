# FRUS 1961-63 documents of Mar. 1-6, 1961 (`notes/frus-reading/1961-03-1.tsv`): reading note

Reader, Dec. 17, 2026. Patch `inbox/2026-12-17-frus-1961-03-1.yaml` (143 new entries; 9 `primary`, 4 `check`, 1 `add-words` and 1 `edit` on entries already in the tree; patch-check 0 errors, 169 warnings, all "duplicate?" or "one event?" flags between distinct same-day, same-thread acts, and one "edit sets only n"). Witnesses `inbox/witnesses/2026-12-17-frus-1961-03-1.yaml` (33 new rows, one amend).

## The copy

The series' own `sources/frus-text/1961-03.json.xz`: the 34 documents of the list (V 39, 40; X 52, 53; XII 5, 205; XIII 324; XVI 247; XVII 17; XX 39-44; XXII 8, 9, 10, 201, 202; XXIII 23, 46, 150; XXIV 21, 22; XXV 119; the VII-IX supplement 4, 231, 232; the X-XII supplement 2, 244, 245; FRUS 1964-68, XXIII, 77, 78), with their source notes and footnotes, extracted to the scratchpad and deleted. No page offset: a FRUS document is cited by volume and document number. Made-public years checked against the volumes: V 1998; VII 1995; X 1997; XII 1996; XIII 1994; XVI 1994; XVII 1994; XX 1994; XXII 1996; XXIII 1994; XXIV 1994; XXV 2001; the supplements 1997-98 (docs. 244 and 245 of the X-XII supplement, 2021, as the neighbouring documents already in the tree give it); FRUS 1964-68, XXIII, 2013. The records the source notes name (central files, the Kennedy Library files, the CIA files) are not in the series: each is a witness row or a "To check".

Mislisting: XXIII doc. 23 (Bangkok telegram 1341) is dated March 6, **1962**, not 1961 (Felt and Unger call on Sarit on Mar. 5, 1962; the Thanat-Rusk statement is Mar. 6, 1962; Kennedy's message to Sarit is telegram 1288 of Feb. 28, 1962). It is entered under 1962, thread `thailand`. Headings with a footnote mark read as dates ("March 11" is Mar. 1 and note 1; "March 21" Mar. 2; "March 31" Mar. 3).

## Read

All 34 documents whole, each footnote included. No cite of any of them stood in `lists/cal` except the three named below. The "entries that may record it" column of the list for XXII doc. 10 is a list of false matches (Chinese leadership entries): the tree holds nothing on the guidance telegram or the Warsaw meeting it prepares.

## Cites held up (C29)

- `cal.1961-03-03.laos` ("Kennedy directs Lemnitzer to prepare a plan for retaking the Plain of Jars"): its "To check: McGhee for the Secretary of State" is XXIV doc. 22, now read. The document records the decisions of the meeting (plans to be formulated under the leadership of Defense for taking the Plain of Jars by RLG forces) and does not name Lemnitzer; the edit puts doc. 22 first, drops the To check, and says so. The sitting itself is a new entry, the decisions its parts.
- `cal.1961-03-02.testing-2` (Principals, "Editorial Note, VII doc. 4"): the supplement's doc. 4 is the memorandum of the meeting; it agrees with the line (32 present, only the number of inspections open) and adds the adjournment at 6:40 p.m.; the eight new parts hang from it.
- `cal.1961-03.defense` (the Joint Chiefs to McNamara, counterguerrilla training; "To check: JCSM-126-61"): the supplement's doc. 232 attaches it; it is dated Mar. 3, not "early March, before the 1st": a Check says so.

Five claimed ids were released after `./bib dupes` showed the event already entered, and their sources added to the entry: Malaya's acceptance (`cal.1961-02.laos-3`), Souvanna Phouma's departure from Phnom Penh (`cal.1961-02.laos-5`: the memorandum gives Feb. 21 where the entry says before the 19th, a Check), WSEG Report 50 (`cal.1960-12-27.defense`, with the command-system findings added), JCSM-126-61 (`cal.1961-03.defense`) and the reconvening of the Geneva Conference (`cal.1961-03-21.testing`).

## Entered

143 entries. The Congo (39: the Belgian talks of Mar. 1, Timberlake's telegrams of Mar. 2 and 4, Williams's visit and telegram 1845, the Mar. 3 White House meeting's Congo part, the Matadi fighting and the Task Force 88 / Solant Amity diversion chain of Mar. 3-7, the CIA estimate of Lumumba's death of Mar. 7); Latin America (15: Berle and Quadros, the Bolivian chain from Schlesinger's memorandum, the Gordon draft of the Alliance for Progress address); Laos (12: Rusk's memorandum of Mar. 1 and the Mar. 3 meeting, with seven parts); Korea (10: the status-of-forces chain and Farley's report); the test-ban talks (9: eight parts of the Principals' meeting and McCloy's memorandum of Mar. 8); defense (8); the Middle East (7: the Bakhtiar sitting and its parts); Cuba (7: the Argentine good-offices move of Mar. 4); China (6); Cyprus (6); Cuba, Bay of Pigs (5); Burma (5); the Soviet Union (4); and Portugal and Africa (3), USIA (3), Thailand 1962 (2), New Zealand (1), Indonesia (1). Each act of a footnote (a telegram, call, message, press conference) is its own entry (C5-C8); the sittings carry `part_of` subentries. Clock times are set as `time` or `time_range` where the record gives them; where only a part of the day is given, a band.

The day's order (C14): `tools/times/day_order.py` reads the tree only, so the patch's days could not be printed before the merge. The order within my own entries is set by `follows` only where the records give it (a telegram and its reply, a sitting and its parts); entries of other days named in a `follows` were taken out.

## Passed over

Rows by ground (C31). No item passed over on a ground other than C9/C10; "only referred to" is no ground.

| Item | Ground |
|---|---|
| The London-Zurich agreements, Feb. 1959 (XVI doc. 247 n.1) | outside the span (C9) |
| The JCS request of 1959 (SM-660-59), named in the JCSM-404 chain | outside the span (C9) |
| Siles's "just enough rope" remark, 1956-60 (X-XII supplement doc. 2) | outside the span (C9) |

The records the footnotes name and the series does not hold are each a "To check" in the entry that cites them: Embassy telegrams 1611, 1733, 1734, 1745, 1775, 1794, 1795, 1837 and airgram G-200 (XX docs. 20 and 42), Embtel 2154 (XXIII doc. 143), the Rusk-Holyoake memorandum, telegram 930 to Warsaw, the Committee of One Million petitions. The Rusk-Rossides memorandum on the Makarios visit and the Parsons-Hare memorandum on Farley are entries.

## Leads (C32)

Items the records place in no month: Dayal's quotation of a Hammarskjold telegram (*Mission for Hammarskjold*, pp. 224-25); the day of the Williams meetings in Leopoldville between Feb. 27 and Mar. 4 (entered by the bound, Mar. 4, with a Check); the days of Rusk's oral comments to Parsons on the Warsaw paper; the Committee of One Million's petitions, spring and summer of 1961.

Conflict for the owner: `cal.1961-03-01.africa-2` has Williams in Kenya on Mar. 1; XX doc. 42 n.2 has him at Leopoldville Feb. 27-Mar. 4. A Check is added.

## People rows added to `sources/people.yaml`

None: every key used exists (people register, the FRUS name lists or the tree). Persons the registers do not hold are untagged, with a Check ("which Hooper", the Thai ministers, Fernandes, Kazadi, Amoedo, Hare, the Korean desk officers).
