# Audit: frus-1961-03-5 (the uncited FRUS documents of Mar. 21–25, 1961)

Auditor: Claude, 2026-12-17. Patch `inbox/2026-12-17-frus-1961-03-5.yaml`; reader's note `notes/book-checks/frus-1961-03-5.md`; witnesses `inbox/witnesses/2026-12-17-frus-1961-03-5.yaml`.

Pages opened: all 32 documents of `notes/frus-reading/1961-03-5.tsv`, read in full from `sources/frus-text/1961-03.json.xz` with their source notes and footnotes (VII–IX supp. 371, 372; X–XII supp. 49, 249; V 49; VII 10; IX 209; X 70, 71, 72; XII 206, 242, 304, 365; XIII 2, 380; XIV 12; XVI 89; XVII 25; XIX 11, 12, 13; XX 51, 52, 53; XXII 206; XXIII 398; XXIV 35, 37, 38; XXV 9, 359). No page left unread; none waits for a new reader. Tokens: about 450,000 (an estimate, over two context windows).

The reader's patch held 146 ops (124 adds, 9 `primary`, 4 `add-words`, 4 `check`, 3 `to-check`, 1 `place-key`, 1 `edit`); every op was checked against its page, and the tags, places and threads of all the adds (more than two faults in the first fifth). `./bib dupes` was run on the patch and every pair scoring 3.5 or more against the tree or another inbox patch was opened. The patch now holds 208 ops: 186 adds (120 of the reader's kept, 4 struck, 66 new), 9 `primary`, 5 `add-words`, 3 `check`, 3 `to-check`, 1 `place-key`, 1 `edit`. `./bib patch-check`: 0 errors (255 warnings, all "duplicate?" and "one event?" flags of distinct entries on crowded days). `leaveouts.py` on the reader's note prints one line, the heading of its new C31 section.

## Faults, by kind

**C7, duplicates (3), struck (ids dropped from the ledger):**
- XIX 11: `cal.1961-03-11.south-asia-3` (the President's letter to Ayub) = `cal.1961-03-11.south-asia` of patch frus-1961-03-3.
- XXIII 398 n.: `cal.1960-11-01.thailand` (Eisenhower writes Sarit) = tree `cal.1960-11-08.thailand`.
- XIX 11: `cal.1960-09-01.south-asia-2` (the Bajaur fighting) = tree `cal.1960-09-23.south-asia-5`; Ayub's account of it is now an `add-words` on the tree entry.

**C6, dating (2):** X 70 item 3: `cal.1961-03-22.cuba-bay-of-pigs-4` gave Miró's words of "the meeting today" (the Miami meeting of Mar. 20) the memorandum's day; struck and re-entered as `cal.1961-03-20.cuba-bay-of-pigs-3`, following `cal.1961-03-20.cuba`. XII 365: the Berle meetings with Haitian exiles, "early March", had `at: before 1961-03-10`; now `before 1961-03-11`.

**C7, a line holding another act, another person's act or another entry's words (23):**
- X–XII supp. 249: `cal.1961-03-20.cuba-bay-of-pigs-2` held Barnes passing the points on (new `cal.1961-03-21.cuba-bay-of-pigs-2`).
- XII 206: `cal.1961-03-13.latin-america-11` held the IMF's approval (new `cal.1961-03-21.latin-america-5`).
- XII 242: `cal.1961-03-21.latin-america-3` held the Cuban loan offer (new `-7`).
- XXII 206: `cal.1961-03-02.korea-2` held Chang's urging (new `cal.1961-03-21.korea-5`); `cal.1961-03-21.korea-3` held Kim To-yon's defeat and Chang's confirmation of August 1960, already in the tree (`cal.1960-08-17.korea`, `cal.1960-08-19.japan-and-korea`): trimmed, linked.
- XIX 12 n.2: `cal.1961-03-22.laos-3` restated Harriman's talk with Souvanna (`cal.1961-03-21.laos-4`) and held Nehru's meeting and the Gavin cable: now the first Harriman–Nehru meeting only; new `cal.1961-03-22.laos-4`, `cal.1961-03-24.laos-3`, `-4`.
- XIX 12: the Harriman–Nehru sitting of Mar. 23 (`cal.1961-03-23.south-asia-2`), about 190 words, split: parts `-3` (China, the Soviet Union) and `-4` (Kashmir, Iran, the Congo, Laos); Nasser's attempts to supply Gizenga a new entry, `cal.1961-03-23.congo-3`.
- XIX 11: `cal.1961-03-20.south-asia-4` held the Ayub–Nehru talks in London (new `-8`).
- XX 51: `cal.1961-03-22.congo-3` (the Wieschhoff briefing) was made a part of the Secretary-General's meeting, with its morning time, and held the British suggestion: now its own entry following the meeting; new `cal.1961-03-22.congo-11`.
- XX 51 n.2: `cal.1961-03-20.congo` held the *New York Times* report (new `-4`).
- XX 52: `cal.1961-03-22.congo-5` (two telegrams and Ileo's comment), `cal.1961-03-23.congo-2` (two telegrams), `cal.1961-03-24.congo-2` (Hoffman talk and Bowles's review): split (new `cal.1961-03-22.congo-12`, `cal.1961-03-23.congo-4`, `cal.1961-03-24.congo-3`).
- XX 53: `cal.1961-03-28.congo` held Dumontet's account to Canup (new `cal.1961-03-28.congo-2`); `cal.1961-03-29.congo` told Cleveland's two calls (noon, 5 p.m.) and the Commerce order without their own entries (new `cal.1961-03-29.congo-3`, `-4`, `-5`, with hours).
- VII 10 n.4: `cal.1961-03-22.united-nations` held two telegrams of two days (new `cal.1961-03-24.united-nations-4`).
- IX 209: `cal.1961-03-22.trade-2` held the Working Party and the Article XXXV item (new `-3`, `-4`).
- X 70: `cal.1961-03-22.cuba-bay-of-pigs-3` held Varona's camp visit (new `-7`); `-6` held Rojas Santamaria's departure, a named person's act (new `-8`).
- XIV 12 n.1: `cal.1961-02-27.berlin-and-vienna` and `cal.1961-03-24.berlin-and-vienna` each held Bundy's act (new `cal.1961-02-27.berlin-and-vienna-2`, `cal.1961-03-30.berlin-and-vienna-2`).
- V 49: `cal.1961-03-23.soviet-union-2` held the figure of correspondents expelled, which belongs to `-4`'s sanction: moved.
- XII 365: `cal.1961-03-23.latin-america-3` held the expulsions and the arrests (new `-4`, `-5`).

**C7, acts and states of affairs in the documents, now entered (36 new entries, beyond those above):** XII 206 (Cabot to Quadros; Moreira Salles's IMF talks and requests); XII 242 (the United Force; the British independence undertaking; the districts redrawn; Jagan's boycott threats); XXII 206 (North Korean broadcasts and subversion; police purges; the anti-corruption drive; the students' outcry; the students' unification calls; the National Construction Service; surplus food; the 25–30 younger Democrats; the opposition's demands; the government's riot preparations; the "pro-Japanese" charge); XIX 11 (Rountree's summary telegram; Pakistan's China-border decision; the city demonstrations; the riots in India; the military-spending studies); XIX 12 n.1 (Harriman in New Delhi, Mar. 22–24); XX 51 (Coquilhatville closed; Ileo's Kitona threat; Abbas's Matadi efforts; the Indian troops by air; India's terms for the sea passage); XX 52 (the Belgian representations); IX 209 (the textile industry's quota demand; the President's Advisory Committee); XII 304 (the Consulate General's reporting from August 1960); XXV 9 (the Bolivia mission); XIII 380 (the Anglo-American talks and agenda; Macmillan's topics list; Labour's split).

**C8, document numbers in lines (21):** telegram, despatch and SNIE numbers moved out of the line into the cite in `cal.1961-03-21.latin-america-2`, `cal.1961-03-21.korea`, `cal.1961-03-23.korea`, `cal.1961-03-21.laos-6`, `cal.1961-03-20.south-asia-6`, `cal.1961-03-18.south-asia`, `cal.1961-03-03.south-asia`, `cal.1961-03-22.congo-4`, `-5`, `cal.1961-03-23.congo-2`, `cal.1961-03-25.congo`, `cal.1961-03-27.congo`, `cal.1961-03-28.congo`, `cal.1961-01-30.latin-america`, `cal.1961-04-11.latin-america`, `cal.1961-04-24.latin-america`, `cal.1961-03-23.european-community`, `cal.1961-03-11.european-community`, `cal.1961-03-23.laos-4`, `cal.1961-03-22.united-nations`, `cal.1961-03-25.united-nations`.

**C8, substance (2):** XII 365: `cal.1961-01-30.latin-america` (Newbegin's despatch) gave no substance; now its two "sorry alternatives". XIX 13: `cal.1961-03-30.south-asia` carried the FRUS page reference in the line; now in the note, behind "To check:".

**C14, the day's order and times (4):** XXIII 398, XXIV 38: `cal.1961-03-21.laos-8` followed `-6` without basis, now follows `cal.1961-03-21.laos`; `-6` follows `cal.1961-03-21.laos`; `-5` follows `-6` (telegram 1442 cites circular 1436), basis in its note. XX 51: `cal.1961-03-22.congo-3` carried the meeting's morning range for a later briefing: removed.

**C13, names and characters (3):** "Xinjiang (Sinkiang)" now "Xinjiang" (`cal.1961-03-20.south-asia-5`); "周恩来", not on the page, removed with its Check (`cal.1961-03-23.south-asia-2`); "Kim Toyon" now "Kim To-yon", the tree's form, and the register key the reader added `kim-toyon` now `kim-to-yon` (patch-check [register]).

**C12/C19, Names and tags (8):** Bell and Weiss named but no actors (`cal.1961-03-20.foreign-aid`); Cabot and Berle (`cal.1961-03-21.latin-america`), McGhee (`cal.1961-03-03.yugoslavia`), Gaitskell (`cal.1961-03-21.europe-and-the-alliance-britain`), Chang (`cal.1961-03-02.korea-2`), Rojas Santamaria (`cal.1961-03-22.cuba-bay-of-pigs-6`) tagged for acts not in the line: moved with the acts. Daud tagged `daud-sardar-mohammad-khan` against the series' `daud-mohammed` (`cal.1961-03-20.south-asia-3`). Maffitt, the telegram's signer, named in the Harriman–Nehru sitting: dropped.

**C25/C17, words the page does not bear (3):** X–XII supp. 249: the quotation in `cal.1961-03-20.cuba-bay-of-pigs-2` ("not for any purpose other than to bring to your attention") misquoted; now in the line's own words. XXIV 35: `cal.1961-03-20.laos-4` said "Hilsman also discusses the JCS objections", a later book's treatment, not an act: struck. VII 10 n.1: the `add-words` on `cal.1961-03-18.laos` said more than the note: trimmed to Gromyko's suggestion.

**C26, a cite to a note for the record (2):** XX 53: `cal.1961-03-29.congo-2` and `cal.1961-03-30.congo` cited *American Foreign Policy: Current Documents, 1961*, 801, through the editorial note; now behind "To check:".

**Ops on existing entries (2):** the `check` on `cal.1960-11-02.thailand` asked a day the record settles (FRUS 1958–60, XV, doc. 560: Nov. 2): struck. The `check` on `cal.1961-03-22.cuba` reworded to the one open question.

**C30, witnesses (40 rows' fields):** all 32 rows had `kind: memorandum`; now telegram (13, the airgram with them), report (2, the SNIEs), other (4, the editorial notes, `where` "see FRUS editorial note"), study (2), statement (1), the rest memorandum. The four supplement rows had their subject lines as `where`; now their files. XIV 12 dated Mar. 24: the printed text was drafted Mar. 30; date and `what` corrected. Four `what` fields doubled the date.

**C31, the section of leave-outs (missing; 6 rows):** the reader's note had no "## Passed over" section and gave "C10 (no act)" as a ground (C10 is the owner's list of cut classes, not "no act"); the items it covered that were acts are now entries. Rows added to the reader's note: 1953 and 1957 in British Guiana, the correspondents since 1945, the Berlin crisis since November 1958 (outside the span), Battle's covering memorandum (C9), the Moscow communiqué and Khrushchev's speech (already in the tree).

**Links to another patch (5):** the mended lines' links to entries of patch frus-1961-03-3 (`cal.1961-03-11.south-asia`, `-2`, `cal.1961-03-02.korea`, `cal.1961-02-28.korea`, `cal.1961-03-02.latin-america`) fail patch-check until that patch is merged; dropped. The merger may add them back as "See" once frus-1961-03-3 is in.

## Counts

C7 duplicates 3; C6 2; C7 a line holding another act 23; C7 acts now entered 36; C8 numbers 21; C8 substance 2; C14 4; C13 3; C12/C19 8; C25/C17 3; C26 2; ops 2; C30 witness rows 40; C31 1 section (6 rows). Faults in all: 154 (the new entries counted once each). Entries added: 66.
