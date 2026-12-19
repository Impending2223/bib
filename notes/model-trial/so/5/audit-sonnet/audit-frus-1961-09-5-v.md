# Audit of `inbox/2026-12-16-frus-1961-09-5-v.yaml` (FRUS documents of Sept. 15-16, 1961, `notes/frus-reading/1961-09-5.tsv`)

Auditor, Dec. 17, 2026. Tree `/home/user/trials/v-5-x`. Copy: `sources/frus-text/1961-09.json.xz`, cited by document number (no page offset).

## What was checked

Pages opened: all 25 documents of the list, whole, with source notes and footnotes (I 132; VII 72, suppl. 53; X 263; XII 396, 397; XIII 113; XIV 151, 152; XVI 97; XIX 43; XX 109-116; XXI 385; XXIII 191-193; XXIV 182, 183). Ops checked: all 132 adds, the 4 add-words, 3 checks, 2 primaries and the place-key, each against its page; the tags and Names lines of every add by script (names in `c` against `name:` tags) and by eye; places and times of every add. `./bib dupes` on the patch: no true duplicate among the new entries; one pair with the tree (below). Tokens: about 330,000 in, 40,000 out (estimate; the session's log is the count).

## Faults found, by kind (C-rule), and the mend

**C2/C25, the line says what the page does not (11):**
- cal.1961-09-13.congo-2: "resistance is heavy" not on the page (doc. 110: the Aug. 28 roundup was not seriously resisted; the UN could not anticipate such fighting). Mended.
- cal.1961-09-15.berlin-and-vienna-7: Couve "would fight, if the Soviets want war or think the West divided"; doc. 152: would fight if necessary, but unclear whether the Soviets want war or think the West divided. Mended.
- cal.1961-09-16.congo-12: the "Scandinavian calm" giving way to jubilation is Hammarskjöld's, not Adoula's (doc. 115). Mended.
- cal.1961-09-16.indonesia: "the Dutch, with the New Zealanders, may ask" misreads doc. 192 (the Dutch and New Zealanders had supported Res. 1514 at the 15th GA); "expects" two-thirds is "felt might be found". Mended.
- cal.1961-09-15.congo-9: "Hammarskjöld was not seen as having consulted the U.S." (doc. 111: the U.S. was not consulted). Mended.
- cal.1961-09-15.congo: "Most UN attacks" for most attacks on the UN. Mended.
- cal.1961-09-15.laos-4: "the Burmese Government ... is told"; doc. 182: it reacts favorably. cal.1961-09-15.laos-7: "where the factions negotiate" not on the page. cal.1961-09-16.south-asia-2: "the U.S. Ambassador" for Byroade (from memory, C2). cal.1961-09-15.latin-america-panama-2: "Bromley Smith decides" (doc. 397 n.1: it had been decided). cal.1961-09-15.congo-3: garbled Adoula/Nigeria sentence. All mended.

**C14, fields and order (10):**
- cal.1961-09-19.vietnam-2, -3: the hours (11 a.m., 3 p.m.) are in the editorial note; n said "the appointment book gives the hour". Hours put in n.
- cal.1961-09-15.berlin-and-vienna: the 10:30 a.m. of the first meeting set as time, not in n. Put in n.
- cal.1961-09-16.congo: "midnight" given by the telegram, `time` unset with `ok:fields-time`. Time set, tag struck.
- cal.1961-09-14.congo-4: "evening September 14" had no time band. Set (evening, New York).
- cal.1961-09-16.congo-13: "this evening" not in n. Added.
- cal.1961-09-03.yugoslavia: place unset though the page names the Belgrade conference. Set, `ok:fields-place` struck.
- Order: cal.1961-09-15.berlin-and-vienna-8 held the mixed-commission and treaty-reservation talk, which the page puts after Brentano's talk of East Germany (-9), so -9 followed it wrongly; split (see C7), -10 now follows the new part. cal.1961-09-16.congo-13 (Gullion's evening conference) now follows -9 and -11 on the telegram's words ("conferred earlier", "just concluded"); -12 follows -11.

**C8/C17, substance of the record missing from the line (9):** cal.1961-09-15.cuba (Kubitschek's question on containing Cuba, Castro strengthened by the invasion, Goulart, Kennedy on Colombia, his admiration of Kennedy); cal.1961-09-15.congo-9 (Rusk's talks with Bunche, the Sept. 19 hint, "terror tactics", contingency plans only); cal.1961-09-15.congo-3 (Wieschhoff on Lundula; duplicate Kibwe and Jadotville matter trimmed, those having entries of their own); cal.1961-09-15.berlin-and-vienna-7 (Rusk's "collision course"); cal.1961-09-16.africa-2 (the IMF drawing); cal.1961-09-16.congo (Bunche's reason for the show of force); cal.1961-09-15.yugoslavia (Kennan on the charitable programs: end them unless of strong people-to-people value); cal.1961-09-16.congo-13 (Gullion on Hammarskjöld's freedom to criticize); cal.1961-09-15.laos (add-words: Rostow's note on Khrushchev's analogy, Poland and Finland). WFMMC-3, a document number, taken out of the line of cal.1961-09-15.berlin-and-vienna-2 (C8). cal.1961-08-17.indonesia: "as Sukarno describes it" added.

**C8/C5, entries missing (6, added):** a report of a meeting or call made afterwards to others is an entry of its own (C8). Added: cal.1961-09-15.congo-13 (Gullion, telegram 658), -14 (Rusk, telegram 416, with the Department's own supposition on the Accra remark), -15 (Rusk, telegram 647), cal.1961-09-16.congo-14 (Rusk, telegram 661), cal.1961-09-17.congo-2 (Gullion, telegram 683); and cal.1961-09-16.indonesia-3 (Stevenson's own assessment of the Dutch position, doc. 192, an opinion: C5, "words and signs"). Ids claimed in the ledger.

**C7, one event, one entry (4):** cal.1961-09-15.berlin-and-vienna-8 held two items; the second made cal.1961-09-15.berlin-and-vienna-14 (part of the restricted session). cal.1961-09-17.congo carried the crash that the tree's cal.1961-09-18.congo records; cut to the departure, with a pointer. cal.1961-09-20.testing-2 (JCS memorandum of Sept. 20 on the Foster Plan) is probably the event of the tree's cal.1961-09.testing (Poole, 83; "Check: the day"): not merged on a guess; "Check" put on both (a `check` op on cal.1961-09.testing, a Check in n of -2). cal.1961-09-15.congo-3's line cut by the matter that has entries of its own.

**C12/C19, tags and Names (11):** `name:foster-william-c` on the three Foster Plan entries (an eponym, not tagged; C12), and a garbled "Smith, Foster. Names: Taylor, William Y." on -18; Tito in Names of cal.1961-09-15.yugoslavia, not in `c`; Komer and Schlesinger missing on testing-4, -5; Castro missing on cal.1961-09-15.cuba; Adoula (congo-10), Tshombe (congo-12) missing; Kibwe, Tshombe and Gizenga tagged on congo-3 though not in the mended line; Bunche for Hammarskjöld on congo-9; Bolz on berlin-and-vienna-8 (the agreement's name only). All mended.

Counts: C2/C25 11; C14 10; C8/C17 substance 9 (+ the WFMMC-3 line); C8/C5 missing entries 6 (added); C7 4; C12/C19 11. Ops checked 142; tags and places checked on every add (two faults found at the first sample, so all).

## Passed over (C9, C10)

The reader's table has no row that C9 or C10 fails to ground, so none is entered by me. `leaveouts.py` on the reader's note: 0 lines.

## Cites (C29, C25, C26)

Each cite read against its page. The cites of cal.1961-09-17.vietnam-2, cal.1961-09-15.laos, cal.1961-08-17.testing, cal.1961-08-28.congo and cal.1961-09-18.congo hold as the reader wrote them; cites to a footnote (n.2, n.3 and the like) support only what the footnote says; the records the notes cite stay behind "To check:". The Rostow cite on cal.1961-09-15.laos is now fuller (Poland, Finland, the note).

## Pages not reached

None: all 25 documents read. For the next batch: the 49 witness rows behind "To check:" (Department and Embassy telegrams, lot files), and the leads of the reader's note (telegram 774, Khrushchev's remarks to Nehru, XXIV doc. 180).

## Disregarded under C1

Nothing in the assignment.
