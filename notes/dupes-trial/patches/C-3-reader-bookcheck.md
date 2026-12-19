# FRUS 1961-63 documents of Mar. 11-15, 1961 (`notes/frus-reading/1961-03-3.tsv`): reading note

Reader, Dec. 17, 2026. Patch `inbox/2026-12-17-frus-1961-03-3.yaml` (107 new entries; 2 `primary`, 2 `names`, 1 `add-words` and 1 `edit` on entries already in the tree; patch-check 0 errors, 114 warnings, all "duplicate?" or "one event?" flags between distinct same-day, same-thread acts). Witnesses `inbox/witnesses/2026-12-17-frus-1961-03-3.yaml` (32 new rows).

## The copy

The series' own `sources/frus-text/1961-03.json.xz`: the 32 documents of the list, with their source notes and footnotes, extracted to the scratchpad. No page offset: a FRUS document is cited by volume and document number. Made-public years: I 1988; V 1998; VII 1995; VIII 1996; IX 1995; XIII 1994; XVI 1994; XVII 1994; XIX 1996; XX 1994; XXI 1995; XXII 1996; XXIV 1994; XXV 2001; VII-IX supplement 1997; X-XII supplement 1998. The records the source notes name (central files, Kennedy Library files) are not in the series: each is a "To check" in the entry that cites it, and none is registered as a witness, since no copy of it was read.

## Read

All 32 documents whole, each footnote included.

## Cites held up (C29)

No cite of any of the 32 documents stood in `lists/cal` except the two below. The "entries that may record it" column of the list is false matches for nearly every document.

- `cal.1961-03-11.italy-2` (Harriman and the Italian Ministers): XIII doc. 281 is the memorandum of the conversation; the patch adds it as primary, with the participants and the substance (add-words, names). `cal.1961-03-11.italy-3` (the announcement) gets a primary cite.
- `cal.1961-03-12.laos` (the Rusk meeting, "To check: Memorandum of conversation ... Kaplan 237 n.31"): that is XXIV doc. 31, now read. The edit puts it first, drops the To check, adds the substance, the participants, place and the 2-4 p.m. range. Conflict: doc. 31 has Lemnitzer against bombing missions and does not give the T-6 point as Kaplan has it; the line follows Kaplan and a Check says so.

Two claimed ids were released after `./bib dupes` showed the event already entered: Rusk's letter of Feb. 4 on military assistance (`cal.1961-02-04.defense-2`) and Ayub's letter to Kennedy (`cal.1961-02-15.south-asia-5`); the entries that cite them now "See" those.

## Entered

107 entries. Congo (about 14: Timberlake's telegram 1894 and its acts, Carlucci, Gizenga, the arrests, the journalists, Kashamura, Manzikala, Banalia, the U.N. withdrawal, Hammarskjold's letter and the reply); Iran (about 8); Korea (9); Afghanistan and Pakistan (about 9); Laos (about 9, with the six parts of the Mar. 12 meeting); Soviet Union (the luncheon sitting with six parts, the Dobrynin conversation, telegram 2209); COCOM (6); Honduras (4); Vietnam (about 8, with the Nolting chain and his confirmation); disarmament (5); Greece (5); NATO (sitting and 3 parts); the U.S.-U.K. talks on China (sitting and 3 parts); test-ban instructions (2); refugees (2); MAP review (2); South Africa (2); Italy (1); foreign aid (1); defense (2, one a NIE 11-61 under `intelligence`). Each act of a document or footnote is its own entry (C5-C8); sittings carry `part_of` subentries.

The day's order (C14): `tools/times/day_order.py` reads the tree only, so the patch's days could not be printed before the merge. The order within my entries is set by same-day `follows` only where the records give it; entries of other days named in a `follows` were taken out (the link is in "See").

## Passed over

| Item | Ground |
|---|---|
| The Radford-Robertson mission of April 1955 (XXII doc. 13 n.1) | outside the span (C9) |

The Acheson, Berle and Defense studies named in IX doc. 96 are under Leads.

## Leads (C32)

Records not in the series: the central files and Kennedy Library papers the source notes name (Embtels 1509 and 526 of Athens, Seoul 1142, Topol 1296, Nusup 1083, Karachi 1533, Rome 3513, Phnom Penh 1186, telegram 1770 to USUN, the Bundy letter I-18109/61, Embtels 652 and 653 of Tegucigalpa). The day of Moore's meeting with Souvanna Phouma (telegram 1186); the Harriman-Ayub meeting; the full text of Ayub's letter (XIX doc. 6); the Rusk-McNamara meeting of Feb. 25 (IX doc. 93); the Acheson, Berle and Defense studies (IX doc. 96: under way in March); the days of the loosely dated entries (each has a Check).

## People rows added to `sources/people.yaml`

`giovanni-malagodi`, `lubuma`, `manzikala`, `paul-j-fontana`. Persons the registers do not hold are untagged, with a Check (which Sheppard of ICA, which Aga Khan, the unnamed Ambassador).
