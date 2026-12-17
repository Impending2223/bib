# Audit of inbox/2026-12-16-frus-1961-09-5-r.yaml (FRUS batch 1961-09-5, Sept. 15-16, 1961)

Auditor, Dec. 17, 2026. Copy: `sources/frus-text/1961-09.json.xz`, cited by volume and document number (no page offset). Tokens: about 330,000 in, 30,000 out (estimate). Pages opened: all 25 documents of `notes/frus-reading/1961-09-5.tsv`, whole, with source notes and footnotes (I 132; VII 72; VII-IX supp. 53; X 263; XII 396, 397; XIII 113; XIV 151, 152; XVI 97; XIX 43; XX 109-116; XXI 385; XXIII 191-193; XXIV 182, 183). No page outside the 25 was read; a new reader has nothing to take up here.

## Checked

All 152 added entries and the 17 additive ops, each against its document and the rules; times and zones recomputed (all hold: Léopoldville UTC+1, Washington and New York EDT, Belgrade UTC+1). `./bib dupes` on the patch: every pair above 6 against a tree entry looked at (cal.1961-09-14.laos, 09-15.laos, 09-15.laos-2, 09-16.berlin-and-vienna-2, 09-13.berlin-and-vienna, 09-15.vietnam-hanoi, 09.laos): none the same act; the Finland reference in laos-12 overlapped 09-14.laos and is now said to be Pushkin's. Tags, places and times: all read. The day order of the days touched: same-day `follows` hold; no cross-day order is shown by the records; `day_order.py` does not see the patch.

## Faults, by kind

- C8/C25, the line misstates the record: 2. `cal.1961-09-15.yugoslavia` (Kennan, XVI 97: private programs to be ended unless strong people-to-people value, not "a study" and "the end of school milk"); `cal.1961-09-15.congo-9` (XX 110 item 7: it is the jet's pilot who is a Rhodesian, not Welensky).
- C8, substance of the record missing from the line: 4. `cal.1961-09-15.cuba` (Kubitschek's question whether to rely on aid or also contain Cuba; Castro strengthened by the failure of the invasion); `cal.1961-09-15.latin-america-panama` (the reason for Oct. 1: the pressure on Chiari before the Assembly); `cal.1961-09-15.berlin-and-vienna-7` (von Brentano's account, XIV 152, of Kennedy's luncheon statement); `cal.1961-09-15.congo-10` (Rusk's two talks with Bunche, the concern of the British and French, the mercenaries underground; XX 111).
- C14, a field inferred: 1. `cal.1961-09-15.congo-7`: "Washington time" for Fredericks's call; the note says only "that morning".
- C25, the line says more than the record: 1. `cal.1961-09-16.europe-and-the-alliance-2`: XIII 113 says "recent conversations with you and Stikker" (Finletter), not that Rusk and McNamara talked with Stikker; the entry's own Check said who was unknown.
- C12, tags and names: 3. `name:khrushchev-nikita-s` on testing-2 and `name:tito-josip-broz` on yugoslavia (neither named in the line); `name:fanfani-amintore` missing on berlin-and-vienna-17.
- C17, a cite's parenthetical not in `c`: 1. `cal.1961-08-28.congo` (Bunche's account of the Aug. 28 round-up, XX 110): add-words added.
- C11/C7, double count: 1. laos-12 (Finland, already in `cal.1961-09-14.laos`): reworded.
- C1/C5/C9, passed over on a ground that is not C9 or C10: 1 ground, 7 entries added below.

Total faults: 13 mended; 7 entries added. Nothing struck. Spot reading of 5 more than one in five of the script-set tags, places and times found the three tag faults only.

## Entries added by the audit

- `cal.1961-09-20.testing-3`: Nitze's Sept. 20 memorandum to McNamara (VII 72 n.6). The reader passed it over because no copy was here; that is not a C9 ground, and a transmittal whose text is unread is not known to add nothing. Entered, with "Check: the memorandum's own text".
- `cal.1961-09-15.laos-13`: Craig's tour of Southeast Asia at Lemnitzer's instruction (XXIV 183 n.1; the reader had it only as a lead). A dated act, by the report: an entry (C1, C6).
- `cal.1961-09-15.testing-6`: de Gaulle's view that disarmament talk while building up is nonsense (VII 72 para. 5), a word of a public figure reported (C5).
- `cal.1961-09-15.cuba-4` (part of the conversation): Kubitschek on the Brazilian press, the Communists, 500,000 of 20 million voters, Goulart (X 263).
- `cal.1961-09-15.cuba-5`: Kubitschek on the hope that Castro would be toppled and the strengthening from the failed invasion.
- `cal.1961-04.cuba-5`: Kubitschek in Europe at the time of the invasion, in touch with events.
- `cal.1961-09-15.latin-america-2`: Kubitschek's trip to several countries, Washington among them (X 263 n.0; the reader had the itinerary as a lead).
- Add-words: `cal.1961-08-28.congo`.

Ids claimed in the ledger first.

## Reader's skipped rows, rechecked (C9, C10)

Battle's Sept. 28 covering memorandum with the translation of Chiari's letter: a covering paper (C9), upheld. Nitze's Sept. 20 memorandum: entered (above). Rusk's mention of the Feb. 21 resolution, the Aug. 28 operation: cited on the existing entries (upheld; the Aug. 28 add-words added). The 1955 Bolz-Zorin letters, Brentano's 1958 NATO remark, the 1959 Geneva reference: outside the span (C3), upheld. May-Aug. matter cited on existing entries: upheld. Leads Doc. 384 (South African aide-memoire and Tabs), full names, UN S/ documents: left as leads, not in this batch's pages.

## Disregarded under C1

Nothing in the assignment narrowed C1. The TSV's "entries that may record it" column was used as a hint only, as the reader did.
