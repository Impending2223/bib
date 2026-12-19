# Audit: frus-1961-03-5 (the uncited FRUS documents of Mar. 21–25, 1961)

Auditor: Claude, 2026-12-17. Patch `inbox/2026-12-17-frus-1961-03-5.yaml`; reader's note `notes/book-checks/frus-1961-03-5.md`; witnesses `inbox/witnesses/2026-12-17-frus-1961-03-5.yaml`.

All 32 documents of `notes/frus-reading/1961-03-5.tsv` were read in full, footnotes included, from `sources/frus-text/1961-03.json.xz`: FRUS 1961–63, V 49; VII 10; VII–IX supp. 371, 372; IX 209; X 70, 71, 72; X–XII supp. 49, 249; XII 206, 242, 304, 365; XIII 2, 380; XIV 12; XVI 89; XVII 25; XIX 11, 12, 13; XX 51, 52, 53; XXII 206; XXIII 398; XXIV 35, 37, 38; XXV 9, 359. For context only: XXIII 396 n.1 (the Eisenhower letter of Nov. 8, 1960) and XX 54 (Rusk–Nehru, Mar. 30, which belongs to batch `1961-03-6`). No page the reader did not reach was read; the reader reached every page, so no page waits for the next batch.

The patch held 165 ops (146 adds). It now holds 222: 200 adds (the reader's 146, less 7 struck, plus 61 new entries), 7 `add-words`, 7 `check`, 3 `to-check`, 2 `names`, 1 `place-key`, 1 `edit` (base f3c4123e) and 1 `follows`. Every op was checked against its page. Tags, places and threads were checked on every entry, as two faults turned up in the first five. `./bib dupes` was run; its high pairs are the seven duplicates below, the rest distinct events. `python3 tools/daybook/leaveouts.py` on the reader's note: 0 lines. `./bib patch-check`: 0 errors (the warnings are the merge's duplicate and one-event notices, all on distinct entries). The 7 struck ids were released (`./bib ledger drop`); the 61 new ids claimed (`./bib ledger add`). Register rows added to `sources/people.yaml`: `guillermo-salazar`, `sergio-rojas-santamaria`, `kim-to-yon`, `sam-moskowitz`.

## Faults, by kind

**C7, duplicates of the tree (7), struck:**
- `cal.1960-11-02.thailand-2` (XXIII 398): the "2" after "last November" is the footnote marker, not a day (C2). The letter is Eisenhower to Sarit of Nov. 8, 1960 (XXIII 396 n.1), the tree's `cal.1960-11-08.thailand`. The line of `cal.1961-03-21.thailand` now reads "of last November" and links it.
- `cal.1960-10-28.thailand-3` = `cal.1960-10-28.thailand`; `cal.1960-11-03.thailand-3` = `cal.1960-11-02.thailand` (telegram 624 is of Nov. 2, 10:23 p.m.; the note's Nov. 3 was wrong); `cal.1960-11-03.thailand-4` = `cal.1960-11-03.thailand`.
- `cal.1960-01.south-asia-4` (XIX 11) = `cal.1960-01-11.south-asia`; `cal.1960-09.south-asia` = `cal.1960-09-23.south-asia-5` (its new matter, the Afghan Government's force against dissident tribes, is now `cal.1961-03-20.south-asia-11`).
- `cal.1960-10.latin-america-7` (XII 365) = `cal.1960-10-18.latin-america-2` (telegram 124, the record).

**C7, two or more acts in one line (19 lines; 24 new entries):**
- `cal.1961-03-20.cuba-bay-of-pigs-2` (X–XII supp. 249): Barnes telling the chief of WH–4 is `cal.1961-03-21.cuba-bay-of-pigs-2`.
- `cal.1961-03-13.latin-america-11` (XII 206): the Fund's approval is `cal.1961-03-21.latin-america-9`.
- `cal.1961-01-28.europe-and-the-alliance-britain-2` (XIII 380): Rusk's memorandum of Jan. 28 is `-3`.
- `cal.1961-03-22.middle-east` (XVII 25): Johnston's suggestion is `cal.1961-03-22.middle-east-2`. The reader's `cal.1961-03-30.middle-east` (Johnston sees Rusk "a few days ago", Wilson, Mar. 30) stands, with a Check whether it is the same suggestion.
- `cal.1961-03-21.korea-7` and `-9` (XXII 206): the deferral on unification and the surplus food are `-18` and `-19`.
- `cal.1961-03-24.laos-2` (XXIV 37 n.2): the instructions cabled to Gavin are `cal.1961-03-24.laos-3`.
- `cal.1961-03-22.trade` and `trade-2` (IX 209): the industry's call for quotas is `-4`; the Working Party on Market Disruption, where India, Pakistan and France balk, is `-5`.
- `cal.1961-03-22.cuba-bay-of-pigs-2` (X 70): Artime's recruiting of Batistianos is `-6`.
- `add-words` on `cal.1961-03-20.cuba` (X 70): cut to the meeting's own matter (with the agents' call to hurry the attack, which it did not give); Miró Cardona's elation and words after the meeting are `cal.1961-03-20.cuba-2`, following it.
- `add-words` on `cal.1961-03-22.cuba` (X 71): the President's charge to the Working Group is `cal.1961-03-22.cuba-bay-of-pigs-7`. `cal.1961-03-25.cuba-bay-of-pigs` (X 72): Gray's designation is `-8`, By Mar. 22 (X 71 has him "representing the DOD" that day).
- `cal.1961-03-20.congo` (XX 51 n.2): four acts; the *Times* report, Stevenson's call to Cleveland and Cleveland's to Kennedy are `cal.1961-03-20.congo-3`, `-4`, `-5`, linked by `follows`.
- `cal.1961-03-22.congo-5` (XX 51): the indications on Ndjili and Kamina, and the claims to the Kitona arms and the Ndjili hangar, are `cal.1961-03-22.congo-9` and `-10`.
- `cal.1961-03-23.latin-america-3` (XII 365): the expulsions and the arrests are `-4` and `-5`.
- `cal.1961-03-24.berlin-and-vienna` (XIV 12 n.1): Bundy's request for the streamlined version is `cal.1961-03-30.berlin-and-vienna-2`, By Mar. 30.
- `cal.1961-03-28.congo` (XX 53): Dumontet's statement to Canup is `cal.1961-03-28.congo-2`.
- `cal.1961-03-29.congo` (XX 53): Cleveland's noon call to Martin and Martin's call back at 5:00 are `cal.1961-03-29.congo-4` and `-5`, with their times.
- `cal.1961-03.latin-america-6` (XII 365): its second sentence repeated `cal.1961-04-24.latin-america`; cut.

**C5, acts a report dates, missing from the patch and from the reader's rows (37 new entries):**
- X–XII supp. 249: the report on Puerto Cabezas due Mar. 23–24 (`cal.1961-03-23.cuba-bay-of-pigs-3`).
- XII 206: Kennedy agrees to receive Moreira Salles (`cal.1961-03-21.latin-america-8`).
- XII 242: PPP leaders' courier contacts; the United Force organized; the failed PNC–UF coalition efforts; the British agreement on independence; the redrawing of the districts (`cal.1961-03-21.latin-america-10` to `-14`).
- XIII 380: Labour split and Gaitskell under attack (`cal.1961-03-21.europe-and-the-alliance-britain-3`); the British disenchantment after the Moscow communiqué and Khrushchev's speech (`-4`), replacing the reader's two `to-check` ops on `cal.1961-01-06.berlin-and-vienna` and `cal.1960-12-01.soviet-union`, which put a page already read behind "To check:" (C24).
- XVII 25: Labouisse's planned talks with Jones and Johnston (`cal.1961-03.middle-east-4`, Mar., after the 22nd).
- XXII 206: the New Democratic Party's breakaway; the younger Democrats; the opposition and the press; North Korean broadcasts and literature; police purges; Chang's distance from the U.S.; the riot preparations publicized; the "pro-Japanese" charge (`cal.1961-03-21.korea-10` to `-17`).
- XIX 11: Pakistan's steps to normalize relations with China and the USSR; Ayub's November visit set; Harriman in Pakistan, Mar. 19–22; the Afghan use of force; the build-up opposite Bajaur; the Afghan complaint; the reconnaissance and bombing; Rountree's telegram 1621 (`cal.1961-03-20.south-asia-9` to `-14`, `cal.1961-03-19.south-asia`, `cal.1961-03-22.south-asia-4`). XIX 12 n.1: Harriman in New Delhi, Mar. 22–24 (`cal.1961-03-22.south-asia-5`).
- XX 51: Abbas's efforts on Matadi; the Indian troops arrived; the Government of India's terms (`cal.1961-03-22.congo-8`, `-11`, `-12`). XX 52: the representations to Belgium; the near-daily pressing of the Congolese; Abbas's arrival (`cal.1961-03-24.congo-3` to `-5`). XX 53: Seven Seas carrying munitions; the advance on Manono (`cal.1961-03-27.congo-2`, `cal.1961-03-28.congo-3`).
- XXV 9 n.1: Galbraith's appointment announced, Mar. 29 (`cal.1961-03-29.transition-and-staff`), with a Check against the hearing of Mar. 24 in the tree.
- XII 365 n.1: Newbegin's despatch of Jan. 30, the "two sorry alternatives" (`cal.1961-01-30.latin-america`).

**C8, a document's form and number in the line (33):** ops on `cal.1961-03-21.laos-5`, `cal.1961-03-16.thailand`, `cal.1961-03-20.laos-5`, `cal.1961-03-24.laos-2`, `cal.1961-03-22.latin-america-dominican-republic` (G-105), `cal.1961-05-08.yugoslavia`, `cal.1961-03-20.south-asia-5`, `cal.1961-03-18.south-asia`, `cal.1961-03-01.south-asia`, `cal.1961-03-03.south-asia`, `cal.1961-03-22.congo-3`, `cal.1961-03-23.soviet-union-4`, `cal.1961-03-23.latin-america-2` (Battle's covering memorandum, which adds nothing, stays in the cite), `cal.1961-04-11.latin-america`, `cal.1961-04-24.latin-america`, `cal.1961-03-24.european-community`, `cal.1961-02-28.european-community`, `cal.1961-03-23.european-community`, `cal.1961-03-11.european-community`, `cal.1961-03-23.south-asia-6`, `cal.1961-03-22.congo-6`, `-7`, `cal.1961-03-23.congo-2`, `-3`, `cal.1961-03-25.congo`, `cal.1961-03-27.congo`, `cal.1961-03-28.congo`, `cal.1961-03-22.testing`, `cal.1961-03-24.testing-2`, `cal.1961-03-20.testing-2`, `cal.1961-03-25.testing`, `cal.1961-03-25.cuba-bay-of-pigs` (CM–154–61), `cal.1961-03-28.cuba-bay-of-pigs`. The SNIE numbers in the lines of `cal.1961-03-21.latin-america-4` and `cal.1961-03-21.korea` are left: they are the estimates' titles, as the tree writes them.

**C8, the page's matter missing from the line (3):** Dearborn's argument on assassination, Hiroshima and the moment (`cal.1961-03-22.latin-america-dominican-republic`); Ayub not optimistic while Daud rules (`cal.1961-03-20.south-asia-2`); Nehru on Khrushchev and the waning zeal for conversion by force (`cal.1961-03-23.south-asia-3`).

**C26, a record a note names not behind "To check:" (44 entries):** `cal.1961-03-22.middle-east`, `cal.1961-03-30.middle-east`, `-2`, `cal.1961-03-23.korea`, `cal.1961-02-16.trade`, `cal.1961-03-03.yugoslavia`, `cal.1961-05-08.yugoslavia`, `cal.1961-05-11.yugoslavia`, `cal.1961-03-18.south-asia`, `cal.1961-03-01.south-asia`, `cal.1960-12-20.south-asia-4`, `cal.1961-03-03.south-asia`, `cal.1961-03-22.congo-3`, `cal.1961-03-20.congo`, `cal.1961-03-23.latin-america-2`, `cal.1961-02-14.latin-america-7`, `cal.1961-03.latin-america-6`, `cal.1961-04-11.latin-america`, `cal.1961-04-24.latin-america`, `cal.1961-02-28.european-community`, `cal.1961-03-23.european-community`, `cal.1961-03-11.european-community`, `cal.1961-02-27.berlin-and-vienna`, `cal.1961-03-13.berlin-and-vienna-2`, `cal.1961-03-24.berlin-and-vienna`, `cal.1961-03-23.south-asia-6`, `cal.1961-03-24.south-asia`, `cal.1961-03-22.congo-6`, `-7`, `cal.1961-03-23.congo-2`, `-3`, `cal.1961-03-25.congo`, `cal.1961-03-27.congo`, `cal.1961-03-28.congo`, `cal.1961-03-29.congo`, `-2`, `-3`, `cal.1961-03-30.congo`, `cal.1961-03-22.testing`, `cal.1961-03-24.testing-2`, `cal.1961-03-20.testing-2`, `cal.1961-03-25.testing`, `cal.1961-03-28.cuba-bay-of-pigs`; and on the tree, new `to-check` ops for the Appointment Books (`cal.1961-03-22.space`, XXV 359 n.1) and the JCS Chronology (`cal.1961-03-22.cuba`, X 71).

**C24 (1):** `cal.1961-03-30.south-asia`: Rusk's memorandum (XX 54) behind "To check:".

**C12, name tags (8):** Janet Jagan untagged (`cal.1961-03-21.latin-america-6`); Salazar and Rojas Santamaría untagged (`cal.1961-03-13.cuba-bay-of-pigs-2`, `cal.1961-03-22.cuba-bay-of-pigs-4`); Gilmore and Moskowitz untagged (`cal.1961-03-23.latin-america`); authors named only as sources tagged: Schlesinger (`cal.1961-03-20.laos-4`, also "Fitzgerald" for FitzGerald), McGhee (`cal.1961-03-03.yugoslavia`), McGhee and Kohler (`cal.1961-02-27.berlin-and-vienna`), Battle and Dungan (`cal.1961-03-23.latin-america-2`).

**C14, the place (12):** papers of the government with no place, now Washington with "Check: the place" (P4): `cal.1961-03-21.foreign-aid`, `cal.1961-03-21.cuba-bay-of-pigs`, `cal.1961-03-30.middle-east-2`, `cal.1961-03-23.korea`, `cal.1961-02-14.latin-america-7`, `cal.1961-04-24.latin-america`, `cal.1961-03-13.berlin-and-vienna-2`, `cal.1961-03-24.berlin-and-vienna`, `cal.1961-03-29.congo-2`, `-3`, `cal.1961-03-21.space-2`, `-3`.

**C14, the time (9 entries and 1 tree entry):** a part of the day silenced with `ok:fields-time` instead of its band: the Bonn meeting "that morning" (`cal.1961-03-22.foreign-aid-3`, `-4`, `-5`, Europe/Berlin); Hammarskjöld's meeting "this morning" (`cal.1961-03-22.congo`); the Rusk–Nehru lunch (`cal.1961-03-30.south-asia`, Asia/Kolkata); the Stevenson–Gromyko lunch (`cal.1961-03-24.soviet-union-2`, `-3`, `-4`, workday midday). The reader's `check` on `cal.1961-03-22.space` gave the record's hours (6:10–7:20 p.m., XXV 359 n.1) and left the kind range: an `edit` now sets the record range 23:10Z–00:20Z and drops the band.

**C14, the day's order (4):** `cal.1961-03-29.congo-2` followed the 7:10 p.m. call that reports it done; it now follows the noon call, and the 7:10 call follows it. `cal.1961-03-21.thailand` follows `cal.1961-03-21.laos-5` (the telegram answers circular 1436); `cal.1961-03-21.laos-5` follows `cal.1961-03-21.laos`; a `follows` op puts the tree's `cal.1961-03-21.laos` after Rostow's memorandum of that day (`cal.1961-03-21.laos-6`). Days checked: Mar. 20–30, and Jan. 28 and 30.

**C6, dates (3):** `cal.1961-02-27.berlin-and-vienna` is "By Feb. 27" (the note: "at the end of February"); `cal.1961-03-22.congo-7` and `cal.1961-03-23.congo-2` were the reporting telegrams, now the acts reported, "By".

**C2 and C22, words and pinpoints (6):** `cal.1961-03-21.foreign-aid` ("paras. 4"; now 3–4, with the documents Weiss gave Marshall); `cal.1960-12-15.europe-and-the-alliance-britain` (a garbled Check); `cal.1961-03-21.thailand` ("Nov. 2"); `cal.1961-03-20.laos-4` ("Fitzgerald"); `cal.1961-03-23.latin-america` (a Check asking what the page gives); `cal.1961-03-23.south-asia-2` (an "(n.2)" pinpoint for para. 1).

**C19, the form of `n` (13):** the source note's parenthetical printed twice in `cal.1961-03-21.latin-america-5` to `-7` and ten Korea entries (`cal.1961-03-02.korea-3`, `cal.1961-03-21.korea-2` to `-9`, `cal.1961-01.korea`); shortened.

**C29, the tree (2):** a `check` on `cal.1960-07-29.korea` (SNIE 42-61 gives 174 seats, the entry 177); `cal.1961-03-24.transition-and-staff` against the announcement of Mar. 29, noted on the new entry.

Counts: C7 duplicates 7; C7 lines split 19; C5 acts added 37; C8 form and number 33; C8 matter restored 3; C26 44 (+2 tree); C24 1 (+2 to-check ops struck); C12 8; C14 place 12; C14 time 9 (+1 tree); C14 order 4; C6 3; C2/C22 6; C19 13; C29 2.

## The reader's rows set aside (C9, C10)

One row: the NASA ten-year plan of 1959, outside the span (C9). It stands. No item was set aside on another ground; every addition above was an item the patch did not hold and the note did not set aside.

## C17

No cite's parenthetical gave the entry's own act beyond what the C8 and C26 mends above moved.

## Pages for the next batch

None. XX 54 (Rusk–Nehru, Mar. 30) belongs to batch `1961-03-6`.

## Disregarded under C1

Nothing in the assignment. The script-guessed column of candidate entries in the TSV was not relied on, by the reader or by this audit.

## Tokens

About 450,000 (estimate, two contexts).
