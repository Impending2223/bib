# Audit: frus-1961-03-3 (the uncited FRUS documents of Mar. 11–15, 1961)

Auditor: Claude, 2026-12-17. Patch `inbox/2026-12-17-frus-1961-03-3.yaml`; reader's note `notes/book-checks/frus-1961-03-3.md`; witnesses `inbox/witnesses/2026-12-17-frus-1961-03-3.yaml`.

All 32 documents of `notes/frus-reading/1961-03-3.tsv` were read in full, footnotes included, from `sources/frus-text/1961-03.json.xz`: FRUS 1961–63, I 18, 19; V 44, 45, 46; VII 7, 8; VII–IX supp. 5, 6, 367; VIII 21, 22; IX 96, 297; X–XII supp. 141; XIII 96, 281; XVI 310; XVII 20, 21; XIX 9, 10; XX 48, 49; XXI 375; XXII 13, 203, 204; XXIV 30, 31, 32; XXV 309. Also opened: the head of V 41, for the hour of the Novosibirsk meeting, and the lists of persons of VII, IX, X–XII supp., XIII, XVII, XIX, XX, XXI, XXII, XXIV and XXV (history.state.gov), to identify the people the documents name. No page went unread. Tokens: about 450,000 (an estimate, over two contexts).

The patch now holds 204 ops. There are 168 adds: the reader's 107, less the 2 struck, with 3 given new ids, plus 63 new entries. The reader's 6 other ops stand (2 `primary`, 2 `names`, 1 `add-words`, and the `edit` on `cal.1961-03-12.laos`, base 92d79742, which matches the tree). The audit adds 6 `add-words` and 24 `follows` ops (58 links). The ledger was brought into line with the patch: 66 ids claimed and 5 released. `./bib patch-check`: 0 errors, 233 warnings. The warnings are "duplicate?" and "one event?" flags, between the parts of one sitting or between distinct acts of the same day and thread. `./bib dupes` was run on the patch, and every high pair against an entry outside the patch was read: the two below are duplicates and the rest are distinct. `python3 tools/daybook/leaveouts.py` on the reader's note now prints nothing (before: 1 line).

## Faults, by kind

**C7, duplicates (2), struck, their claims released:**
- `cal.1961-02-25.defense` (IX 93, cited in IX 96 n.) is the tree's `cal.1961-02-25.foreign-aid`, the same Rusk–McNamara meeting. What IX 96 adds goes into the tree's entry by `add-words`.
- `cal.1961-03-09.soviet-union-2` (V 44, the luncheon sitting) is the tree's `cal.1961-03-09.soviet-union`, the Novosibirsk meeting of noon, Mar. 9 (V 41: "12 pm March 9 ... nearly three hours"). The parts `-3` to `-8` are now `part_of` the tree's entry. They carry the record range 05:00Z–08:00Z, from V 41, and the parent gets an `add-words` naming them. Thompson's airgram itself, the act of Mar. 14, is the new `cal.1961-03-14.soviet-union-2`.

**C7, two acts in one line (15): the second act is now its own entry or part:**
- `cal.1961-03-11.laos-2` (XXIV 30): the message by another channel is now `cal.1961-03-11.laos-4`.
- `cal.1961-03-12.congo-6` (XX 48): the plan is now in `cal.1961-03-12.congo`.
- `cal.1961-03-13.vietnam-2` (I 18): the Sibley–Liem talk is now `-5`.
- `cal.1961-03-13.latin-america-5` (X–XII supp. 141): the visas are now `-8`.
- `cal.1961-03-14.south-asia-2` (XIX 9): Byroade with the Pakistani Ambassador is now `-4`.
- `cal.1961-03-14.south-asia-3` (XIX 9): the press, the aircraft and the restraint are now `-5`, `-6` and `-7`.
- `cal.1960.south-asia-2`: Pakistan's political agents are now `cal.1960.south-asia-3`.
- `cal.1961-03-07.south-asia`: "helpful and informative" is moved to the letter of Mar. 11, and the conversation is now `cal.1961-03-11.south-asia-4`.
- `cal.1961-03-15.middle-east` (XVII 21): the letters delivered and then returned are now `-2` and `-3`.
- `cal.1961-03-14.united-nations-2` (XXV 309): the reports of the Aga Khan are now `-3`.
- `cal.1961-03-14.testing-4` (VII–IX supp. 6): NATO to be informed, a plan, is now `-11`.
- `cal.1961-03-15.testing-2` (VII 8): Nusup 1083 sent is now `-3`.
- `cal.1961-03-09.soviet-union-3`, `-4` and `-8` (V 44): the statesmen's letters, Hammer's nephew, and Rada and Adzhubei are now `-9`, `-11`, `-10` and `cal.1961-03-07.soviet-union-2`.

**C25 and C2, words the page does not bear (8):**
- `cal.1961-03-11.italy-4` (XIII 281) gave Fanfani's conclusion of Mar. 11 to the earlier meeting.
- `cal.1961-03-11.italy-2`: the reader's `add-words` held the Saragat exchange, which belongs to `cal.1961-03-11.italy` and is moved there.
- `cal.1961-03-12.laos-3` (XXIV 31) read "no more than eight hours"; the page reads "no less than".
- `cal.1961-03-12.congo-6`: its Check asked "whether it met"; n. 3 of the page shows that it did.
- `cal.1961-03-15.africa-2` (XXI 375): two of Naudé's answers were merged into one.
- `cal.1961-01-30.trade`: its To check gave a date, Feb. 1, that the page does not give.
- `cal.1961-03-14.vietnam` (I 19) and `cal.1961-03-14.testing-4` (VII–IX supp. 6) were dated "Mar. 14"; the page shows only "By Mar. 14".

**C6, dates (3):**
- The Shah's talks with Harriman are dated by the Prime Minister's statement of "last night" (XVII 21), so they are "By Mar. 13". They now have the id `cal.1961-03-13.middle-east-3`, with its part `-4`, and the telegram of Mar. 14 is `cal.1961-03-14.middle-east-3`.
- Home's promise to the Shah had the id `03-08` but the date `03-06`; its id is now `cal.1961-03-06.middle-east`.
- The fall of 1960 had `at: before 1960-12`; it is now `before 1960-09`.

**C14, the day's order:**
- 2 links taken out: `cal.1961-03-15.korea-4` following `korea-2`, and `cal.1961-03-14.testing-2` following `testing`. No record gives the order of either.
- 24 `follows` ops added (58 links), on every day the patch touches. Each report now follows the acts it tells that are dated by it ("By Mar. N"). The acts so placed: Byroade's telegram (XIX 9), nine; Timberlake's telegram 1894, six; the testing chain of Mar. 14, eight; the Honduran, Iranian, Vietnamese, Chinese, U.N., COCOM, Naudé and Korean reports; Rusk's telegram to Moore; and the luncheon at Novosibirsk.
- `cal.1961-03-11.italy-3`, the announcement "at the visit's close", now follows `italy-2`.

**C12, tags and names (24):**
- `abbas-ferhat` was wrong, since the page's Abbas is not identified; the tag is removed and the entry has a Check.
- `jones-g-lewis` should be `jones-roger-w`, the Deputy Under Secretary for Administration, on the memorandum of Mar. 21.
- `home-earl-of` names no one; it is replaced by `douglas-home-alec`.
- The Shah (`pahlavi-mohammed-reza`) was untagged.
- 20 named persons were untagged: Alphand (the "unnamed Ambassador", from the XIII list), Bacon, Buffum, MacDonald, Pelen, Beigel, Dunn, Sibley, Liem, Salumu, Weregemere, Vanni, Mollet, Togliatti, Tshombe, Kasavubu, Chiang, Ledward, López, and Gizenga's chief of cabinet Lumumba.
- Register rows added: `vanni`, `weregemere`, `lumumba` (apart from Patrice Lumumba), `colonel-lopez`, `a-g-dunn`, `ky-quam-liem`, `rada-adzhubei`.
- Sheppard of ICA is "William Sheppard" in the XXII list. He is left untagged, with a Check on whether he is the register's `sheppard-william-j`.

**C13 (1):** "Diem" and "Thuan" are now "Diệm" and "Thuần" in the Vietnam entries, except where a title is quoted.

**C28 (1):** `cal.1961-03-12.testing` gave the 1997 supplement as "Made public"; the record is first printed in FRUS VII (1995).

**C8 and C17, entries short of their cites (17).** The substance the page gives was added to:
- `cal.1961-03-11.italy-2`, `cal.1961-03-12.laos-3`, `cal.1961-03-11.congo` and `-3`, `cal.1961-03-13.foreign-aid-3`, `cal.1961-03-13.defense`;
- the Shah's talks;
- `cal.1961-03-14.china-2` (the Cairo point) and its new part `cal.1961-03-14.china-5` (the British position);
- the two NATO parts `europe-and-the-alliance-france-2` and `-3`;
- `cal.1961-03-14.testing-3`, `cal.1961-03-14.testing`, `cal.1961-03-14.trade`, `cal.1961-03-14.soviet-union`;
- the Greek entry (XVI 310);
- Kennedy's question why Nolting cannot go directly to Viet-Nam (I 19).

The cites now give the transmission data (drafting, clearance and approval dates) and do not make it entries, as C8 requires.

**C32, dated events filed as leads (2):**
- The Rusk–McNamara meeting of Feb. 25 is already in the tree, and the audit cites it.
- The Acheson, Berle and Defense studies (IX 96) are entered: by `add-words` on `cal.1961-02-22.europe-and-the-alliance` and `cal.1961-02-02.latin-america-2`, and as `cal.1961-03-15.defense-2`.

**C1 and C5, acts the pages date that the reader did not enter (about 43 new entries; the other 20 new entries are the splits above).** Examples:
- Fanfani's accounts of Malagodi and Saragat, and the Milan congress (XIII 281);
- Rountree's instructions and report (XIX 9);
- the Lumumba remark and Hammarskjöld's "rash words" (XX 48, 49);
- Rusk's telegram's statements of Souvanna Phouma (XXIV 32);
- the President's bomb authorization, to be taken up Mar. 13 (XXIV 31);
- López, the coded message and the Cuban refugees (X–XII supp. 141);
- Sibley, McGarr and Durbrow (I 18), and despatch 422 of Mar. 23;
- Cleveland with Kennedy and Bundy, and McCloy, Nitze and Bundy on the instructions (VII–IX supp. 5; VII 7);
- the Warsaw talks and the Formosa studies (XXII 13);
- the British COCOM instructions, and the 1962 Battle Act report (IX 297);
- Naudé's approach before Jan. 21, and his reply to friends (XXI 375);
- Stevenson's sending of Hammarskjöld's letter (XX 49);
- Ayub's November visit (XIX 10).

Each is in the list of new ids above. Where the reports are of the same day, the act is "By" that day, with a Check on the day.

**C9 and C10, "Passed over":** the reader's one row (Radford–Robertson, 1955) stands. Eleven rows were missing, all outside the span, and are now added in the reader's note: the Durand agreement (1893); the 1947 referendum; Daud in power (1954); the flag incident and the Soviet initiative (1955); P.L. 85-7 (1957); Rusk's remark on 1949; the FAO conference; Garst's farm (1959); the Foreign Ministers' 10-nation forum (1959); Hammer's concession (the 1920s); Lenin and the terror.

## Counts

| Kind | Faults |
|---|---|
| C7 duplicates | 2 |
| C7 two acts in one line | 15 |
| C25/C2 words not on the page | 8 |
| C6 dates | 3 |
| C14 links wrong / links missing | 2 / 58 (24 ops) |
| C12 tags and names | 24 |
| C13 | 1 |
| C28 | 1 |
| C8/C17 short of the cite | 17 |
| C32 events filed as leads | 2 |
| C1/C5 dated acts missing (each is entered) | about 43 new entries |
| C9/C10 "Passed over" rows missing | 11 |

## Pages not reached

None. All 32 documents were read whole, by both the reader and the auditor.
