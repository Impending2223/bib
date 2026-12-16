# Audit: frus-1961-02-2 (the uncited FRUS documents of Feb. 6–9, 1961)

Auditor: Claude, 2026-12-16. Patch `inbox/2026-12-16-frus-1961-02-2.yaml`; reader's note `notes/book-checks/frus-1961-02-2.md`; witnesses `inbox/witnesses/2026-12-16-frus-1961-02-2.yaml`.

All 40 documents of `notes/frus-reading/1961-02-2.tsv` read in full, with their notes, from `sources/frus-text/1961-02.json.xz`. Each of the 185 ops was checked against its page; each entry was checked against its cites (C17), and each day's order (C14). Every tag, place and thread was checked, because more than two faults turned up in the first fifth. The reader reached every document, so no page waits for the next batch.

The patch now holds 231 adds and 22 additive ops:
- The adds are 168 of the reader's 170, after 2 struck, plus 63 new entries: 16 split out of the reader's lines and 47 acts the pages tell that the patch lacked, now entered.
- One add was re-dated and given a new id: `cal.1961-02-09.congo-3` is now `cal.1961-02-08.congo`.
- The 22 additive ops: 7 `primary`, 6 `add-words`, 4 `check` and 5 `names`.

The ledger has been brought into step: 64 ids claimed and 3 released (`cal.1961-02-11.congo-4`, `cal.1961-03-21.testing-2`, `cal.1961-02-09.congo-3`). Two register rows were added to `sources/people.yaml`: `john-finney` (apart from `finney-john-d-jr`) and `roderick` (apart from `roderick-george-h`).

`./bib patch-check`: 0 errors, 341 warnings. The warnings are the same-day "duplicate"/"one event?" notices; I checked the high-ranked pairs from `./bib dupes`, as recorded below.

## Faults, by kind

**C7, duplicates (2 struck, 2 cross-checks):**
- Op 169, `cal.1961-02-11.congo-4` (XXIII 71 n.), duplicates `cal.1961-02-11.congo-2` (frus-1961-02-3, in the inbox). Struck.
- Op 160, `cal.1961-03-21.testing-2` (VII 4), duplicates the tree's `cal.1961-03-21.testing`. Struck.
- NSC Action 2404-b (VIII 15) is already `cal.1961-02-09.foreign-aid` (frus-1961-02-3, inbox). Added a deferred `primary` op there, and named the entry in the sitting's line (op 61).
- The tree's `cal.1961-02-06.defense` has the administration's "no conclusion" on the missile-gap story. VIII 14 dates the denial Feb. 7. Added a `check` op on it.

**C7, two acts in one line (11 ops, 16 entries split out):**
- Op 10 (V 23): Lambert's departure / the Moscow censorship.
- Op 18 (VIII 12): McNamara's B-52 request.
- Op 33 (VIII 14): the Times story / the denial.
- Op 53 (XX 23): McIlvaine's meeting / his 6 p.m. telegram.
- Op 91 (XVI 88): Rankin's call on Tito / his telegram.
- Op 94: Ayub Khan's visit / Sékou Touré's visit.
- Op 108 (XXIII 69–70): the officer told / the contact's belief.
- Op 110 (I 10): the official tells Durbrow the evening of Feb. 6.
- Op 163 (X–XII supp. 113): the Ambassador's recommendation.
- Op 164: eight recognitions of El Salvador's junta, one entry each.
- Op 56: Hammarskjöld's items moved out of op 60.

**C5/C1, acts the pages tell that the patch lacked, now entered (47 entries):**
- XVII 8: Johnston's talks; Black after the Indus; Israel on the allocations; Congress on the refugee $23M.
- XX 24: Charpentier; Nigeria's support; Hammarskjöld cautions the Nigerians; the Conciliation Commission's run-around; the Africans on Lumumba; the CBS Dayal report; Hammarskjöld to see Loutfi and Jha (planned); three parties agree to the round table.
- VIII 11: the Chiefs' Feb. 10–20 budget review (planned).
- X 37: Varona's Feb. 9 meeting.
- XIII 363: Yturralde's report; Spain's uncertainty; his trip (planned).
- XVI 32: the fertilizer approach; the 1960 PL 480 grace period; the Polish press.
- XVI 88: Touré's visit.
- XXIII 68: the UN command cannot find Lumumba; newsmen's rumors.
- XXIII 70: July 1960, the Lumumbists kill a family.
- XVII 9: the line given in Cairo; Kamel on "Trumanism"; Israel's IAEA request.
- XIX 3: the Aid India Club (planned); India with the Bank.
- XIX 4: Pakistan on partition; Ayub's views.
- XXV 162: the East European suggestions to Boland.
- VII 4: Finney's and Marder's articles; the campaign promise; the JCAE in summer 1960; the Fisk Report to the JCAE; the Principals enlarged, twice.
- X–XII supp. 113: the Directorate's declarations.
- X 41: CIA's "watershed" paper.
- XXIII 71: Bomboko and Mobutu ask for funds; Katanga asks for arms; Bomboko to Belgium and to France; the Belgian Foreign Office's advice; the UAR's aid to Gizenga.

**C16/C17, the line misstates its page or leaves out what the cite gives (27 ops):**
- 0: NSAM 12 is only "presumably" Kennedy's.
- 14: the Japanese bases (answered, not "no"); the second-strike question.
- 15: Clifton's "deliberate".
- 20: Eisenhower approved the SIOP, by FRUS's note.
- 26: Decker's memorandum (not "special warfare").
- 34: the Dirksen quotation.
- 43: the 1958 NSC decision.
- 54: Bomboko's lecture.
- 58: "would have to persuade" Nehru.
- 71: Surrey and Williams.
- 81: Truman; the regime's support.
- 85: the Adenauer call at "9 a.m.", which was the delivery time.
- 88: Gottesman presses.
- 94: the communiqué.
- 110: Diem jokes.
- 116: McGhee; the North African bases.
- 118: Kamel's view of Truman.
- 122: the Dimona entry, which is Jones telling Kamel on Feb. 7.
- 126: "under study"; who was present.
- 139: USUN's list; Khrushchev.
- 147: "[not declassified] is unhappy", not the Station.
- 150: passive voice, no Seaborg.
- 155: the leaks.
- 156: Doyle Northrup, one man.
- 159: no actor given.
- 161: Strom's exchange "to be" made.
- 167: a `follows` with no basis.

**C8, a number, classification or transmission in the line (19 ops):** 41, 49, 50, 51, 83, 95, 96, 106, 107, 111, 112, 113, 119, 138, 139, 147, 148 and two others. Each line was reworded; the number was moved to the cite.

**C12/C19, names (about 45 entries):**
- Names spelt "Mcnamara/Mccloy/Mcsweeney/Mcbride/Mcghee/De", in about 30 lines.
- Eponyms tagged (Jackson ×3, Johnston, Black).
- Persons untagged: Eisenhower, Truman ×3, Kennedy ×3, Khrushchev, Jha, Williams, Rapacki, Touré, Cottam, Jacques, Adams, Okito, Mpolo, Slim, Sendwe ×2, and six congressional leaders in op 154.
- Seaborg and Kandolo were mis-tagged.
- The register forms C. R. Hartley and Charpentier are tagged to the FRUS persons `hartley-charles-r` and `charpentier-pierre-albert`.
- Five `names` ops were added for the people the reader's `add-words` ops name.

**Places, P3/C14 (38 entries):**
- 25 guessed places struck.
- Moscow, New York (×2), Paris (×2), Cairo (×2) and Washington (Yturralde) set from the record.
- 6 needless "Check: the place" struck where the dateline gives Washington.
- `ok:fields-place` on 10 entries whose named city is not the act's place.

**C14, times and the day's order (17 ops):**
- The telegram's hour was given as the meeting's hour (ops 53, 56).
- 6 `ok:fields-time` were replaced by band ranges.
- The CIA cable of 0137Z Feb. 9 is 8:37 p.m. Feb. 8 at Washington, so it is re-dated with a new id.
- Orders set: Varona; McIlvaine's and Rankin's telegrams after their talks; Durbrow; USUN after Stevenson and Dean (op 139).
- A `follows` onto a non-subentry was changed to the "this morning" basis in the line.
- `at: after 1961-09-26` on the ACDA addition.

**Typography:** 20-odd `"))` doubled parentheses.

**Counts:** C7 duplicates 2; C7 splits 11; C5 missing acts 47; C16/C17 27; C8 19; C12/C19 about 45; places 38; C14 17. 206 faults in all, against 185 ops.

## The reader's rows outside the span (C3)

Every row passes on "outside the span" (C3).
- Rows the reader did not list, also outside the span: the Jackson Subcommittee's founding (1959); the Committee of Principals' founding (1958); the Tripartite Declaration (1950); NSC 5906/1 (1959); MC-70.
- The note's statement that "every other dated act … is entered or cited" was untrue: 47 acts lacked entries (above).

## Leads (kept from the reader's note)

- Anderson's Inter-American visit.
- The day of Tito and Khrushchev at New York.
- The Special Group minutes of Feb. 9.
- Deptels 1764/1765.

## Pages opened

The 40 documents of the tsv, from the JSON text, and no other copy. Tokens: about 400,000.
