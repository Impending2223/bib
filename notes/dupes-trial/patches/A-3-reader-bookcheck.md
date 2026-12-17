# FRUS 1961-63 documents of Mar. 11-15, 1961 (`notes/frus-reading/1961-03-3.tsv`): reading note

Reader, Dec. 17, 2026. Patch `inbox/2026-12-17-frus-1961-03-3.yaml` (146 new entries; 5 `add-words`, 2 `primary`, 2 `names` and 1 `place` op on tree entries). Witnesses `inbox/witnesses/2026-12-17-frus-1961-03-3.yaml` (53 rows). No row added to `sources/people.yaml`: every `name:` tag used has a row; surnames with no row (Garst, Reilly, Marshall) carry `ok:name-untagged` and a "Check: who".

## The copy

The series' own `sources/frus-text/1961-03.json.xz` (FRUS is cited by volume and document; no page offset). The 32 documents of the list: XIII 281 and 96; XXIV 30-32; XVI 310; XX 48-49; I 18-19; VII-IX supp. 5, 6, 367; VIII 21, 22; X-XII supp. 141; XVII 20, 21; V 44-46; VII 7, 8; IX 96, 297; XIX 9, 10; XXII 13, 203, 204; XXV 309; XXI 375. Made public: the years of the volumes (I 1988; V 1998; VII 1995; VIII 1996; IX 1995; XIII 1994; XVI 1994; XVII 1994; XIX 1996; XX 1994; XXI 1995; XXII 1996; XXIV 1994; XXV 2001; VII-IX supp. 1997; X-XII supp. 1998).

## Read

All 32 documents whole, each footnote and source note included. Not read: what FRUS does not print (attachments and enclosures; the lines marked not declassified; Embassy telegrams 652 and 653 from Tegucigalpa; the documents named in footnotes, listed as held-open witnesses).

## Cites held up (C29)

None of the 32 documents was cited in the tree. The list's "may record it" column was checked with `./bib find`: the Mar. 12 Laos sitting (`cal.1961-03-12.laos`) and the Italy entries (`cal.1961-03-11.italy`, `-italy-2`, `-italy-3`) record the same events and now take the documents as primary record (`primary`, `add-words`, `place`, `names` ops; the sitting's parts are new entries `part_of` it). Doc. 31 is the memorandum named in the "To check" at `cal.1961-03-12.laos`; it is now read. The other events were not in the tree.

## Entered

146 entries, by thread: Congo 15 (docs 48, 49), South Asia 15 (docs 9, 10, 96 XIII), Laos 13 (docs 30-32), Middle East 11 (docs 20, 21), Vietnam 10 (docs 18, 19), testing 10 (docs 5-8), Italy 9 (doc 281), Korea 9 (docs 203, 204), Latin America 8 (doc 141), Soviet Union 8 (docs 44-46), defense 7, trade 7 (doc 297), China 6 (doc 13), Europe 9, Africa 3, foreign aid 2, United Nations 2, Berlin 1. Footnote acts that FRUS dates only loosely are entered as loose dates (C5, C6) with a Check. A record named only in a FRUS note stands behind "To check: ... (cited by FRUS ...)" (C26).

`./bib dupes` was run on the whole patch. Hits against the tree were compared one by one: the Italy and Laos sitting entries (handled above); `cal.1961-03-10.laos-4` (Thompson-Khrushchev talk of Mar. 10, a different act from Rusk's statement at the sitting); `cal.1961-03-14.laos-2` (Boun Oum's Ministers at Phnom Penh, not Moore's meeting with Souvanna); `cal.1961-03-11.vietnam` (Durbrow-Thuan, not McGarr's letter); `cal.1961-03-15.south-asia` (the bids for the road); `cal.1961-02-25.foreign-aid` (Bundy's urging, not the Rusk-McNamara meeting). All held as distinct. The `patch-check` duplicate warnings among the patch's own entries are the sibling paragraphs of one document, each one act.

Day order (C14): `./bib patch-check` reports the order clean. Times are set where the document gives the act's hour; where an hour appears only as the hour of a telegram or a sitting's start the entries carry `ok:fields-time`. Parts of one sitting follow one another by the printed order alone; that is said in each note. `tools/times/day_order.py` prints the tree only, not an unmerged patch, so the days were not printed whole.

Places left unset (no gazetteer key or none in the record): Komba, Banalia, Paulis and Bunia, Warsaw, Puerto Cortes. Three entries carry `ok:fields-place` because the place named in `c` is not where the act was done (Milan, Bonn, Havana, Novosibirsk, Warsaw, Paulis).

## Passed over (C31)

| Item | Ground |
|---|---|
| Radford-Robertson mission, April 1955 (doc. 203 context) | outside the span (C9) |
| Durand Line, 1893; Daud's accession, 1954; partition of India (docs 9, 10) | outside the span |
| Middle East Resolution, Mar. 9, 1957 (doc. 20) | outside the span |
| The 1955 flag incident, Cairo declaration (doc. 203) | outside the span |
| Hammer's accounts of the 1920s (doc. 44) | outside the span |
| Khrushchev-Thompson talk of Mar. 10 (doc. 31 n.1) | already in the tree (`cal.1961-03-10.laos`, `-4`); cited, not re-entered |
| Eisenhower's Sept. 22, 1960 address to the UN (doc. 6) | already in the tree (`cal.1960-09-22.soviet-union`) |

## Leads (C32)

- Embassy telegrams 652 and 653 from Tegucigalpa (doc. 141 notes); telegrams 1186 Phnom Penh, 1509 and 526 Athens, 1895 Leopoldville, 1770 to USUN, 3513 Rome, 1533 Karachi, Topol 1296, Nusup 1083, despatch 422, letter I-18109/61, the Jan. 30 COCOM memorandum (460.509/2-161): registered as witnesses, not held.
- The Mar. 12 Laos sitting (`cal.1961-03-12.laos`) still carries a time range; the record gives 2 p.m. Edit for the merger once the parts are in.
- Identities and keys not settled: Abbas, Lubuma, Gbenye, Manzikala, Weregemere, Vanni, Pelen, Mulliken, Bacon, Sheppard, Moore, Garst, Reilly, Marshall; Jones of doc. 13 (Deputy Under Secretary for Administration, not G. Lewis Jones).
- Documents 206 and 93 named in notes were not read.
