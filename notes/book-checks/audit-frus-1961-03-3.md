# Audit: frus-1961-03-3 (the uncited FRUS documents of Mar. 11–15, 1961)

Auditor: Claude, 2026-12-17. Patch `inbox/2026-12-17-frus-1961-03-3.yaml`; reader's note `notes/book-checks/frus-1961-03-3.md`; witnesses `inbox/witnesses/2026-12-17-frus-1961-03-3.yaml`.

All 32 documents of `notes/frus-reading/1961-03-3.tsv` read in full from `sources/frus-text/1961-03.json.xz`, with their source notes and footnotes. No page the reader did not reach; none left for a new reader.

The reader's patch held 156 ops (146 adds, 5 `add-words`, 2 `primary`, 2 `names`, 1 `place`); every op was checked against its page, and the tags, places and threads of all the adds (two faults in the first fifth, so all). The patch now holds 186 ops: 165 adds (142 of the reader's kept, 10 of them under new ids; 4 struck; 23 new), 9 `add-words`, 4 `names`, 2 `primary`, 2 `to-check`, 2 `check`, 1 `place`, 1 `edit`. The ledger was kept with `./bib ledger add` and `./bib ledger drop` only. `./bib patch-check`: 0 errors, 238 warnings (the same-day "one event?" and "duplicate of ...?" notices, the new ones all siblings of one record or tree entries read and found distinct). `./bib dupes` run before and after; each high pair read.

## Faults, by kind

**C7, duplicates of tree entries (4), struck:**
- XX 48: `cal.1961-03-12.congo-3` (the Songolo group shot by Salumu) = tree `cal.1961-02-22.congo-3` (Songolo and 14 others executed at Stanleyville). Now an `add-words`, a `names` (Salumu, `bernard-salumu`) and a `check` on the tree entry.
- VII–IX supp. 367: `cal.1961-03-13.foreign-aid-4` (Ball to visit Bonn) = tree `cal.1961-03.foreign-aid` (Ball's mid-March trip, pressing Erhard). Now an `add-words`, a `names` and a `check` on the tree entry: Rostow calls the visit forthcoming on Mar. 13, against the tree's `at: before 1961-03-11`.
- IX 96: `cal.1961-02-25.defense` (the Rusk–McNamara meeting) = tree `cal.1961-02-25.foreign-aid` (FRUS IX, doc. 93). Now an `add-words` on the tree entry; `cal.1961-03-15.defense` points to it.
- XIX 10: `cal.1961-02-15.south-asia-7` (Ayub's letter) = tree `cal.1961-02-15.south-asia-5`. Links moved.

**C7, a line holding another's act or another entry's words (12):**
- XIII 281: the `add-words` on `cal.1961-03-11.italy` (the Saragat meeting) carried Harriman telling Fanfani, an item of the Fanfani sitting. The item is now a part, `cal.1961-03-11.italy-12` (para. 4 and the start of para. 5), between `-5` and `-6`; the `add-words` now gives the Saragat meeting's own words.
- XXIV 30: `cal.1961-03-11.laos-3` made the telegram's FYI an act of Rusk's, at the telegram's hour; it is now the other-channel message itself, with no hour.
- XVI 310: `cal.1960-08-31.europe-and-the-alliance-2` repeated the Embassy's appraisal, the act of `cal.1960-08-31.europe-and-the-alliance`; trimmed to the Greek act.
- XX 48: `cal.1961-02-28.congo-2` (the Banalia landing) also held the undated rumors of three Russians and Timberlake's "very little aid"; moved to the telegram's line, `cal.1961-03-12.congo`.
- X–XII supp. 141: `cal.1961-03-13.latin-america-7` held Colonel Lopez's earlier report to Villeda Morales (new entry `-10`); `-9` repeated `-4`'s rejection of the expulsion demands (trimmed).
- V 44: the luncheon items `cal.1961-03-14.soviet-union-2` … `-7` made a new "By Mar. 14" sitting of the Novosibirsk meeting the tree holds, `cal.1961-03-09.soviet-union`. Now `cal.1961-03-09.soviet-union-2` … `-7`, parts of it (the old ids dropped from the ledger); items 1, 2, 4 and 9 an `add-words` on the tree sitting; `cal.1961-03-14.soviet-union` is now the airgram itself (Moscow). Rada's arrival, in `-6`, is its own entry, `cal.1961-03-07.soviet-union-2`.
- VII–IX supp. 5: `cal.1961-03-14.testing-4` repeated `-3`'s words (Stevenson and Gromyko); trimmed.
- XIX 10: `cal.1961-03-11.south-asia` (the President's letter) carried telegram 1533's "White House desires text this message not become public"; that is now the telegram's own entry, `cal.1961-03-15.south-asia-2` (1:04 p.m., 18:04Z).
- XXII 204: `cal.1961-03-15.korea-4` held Rostow's request to Robert Johnson; new entry `-5`, which `-4` follows.
- XVII 21: `cal.1961-03-13.middle-east-6` (formerly `cal.1961-03-14.middle-east-4`) held the Shah's orders to his new Ministers: new entry `-8` (the reshuffle and the orders). `cal.1961-03-15.middle-east` held the National Front's unsigned letters and the Embassy's return of them: new entry `cal.1961-03-15.middle-east-2`.
- XIII 96, XXII 13: two parts of about 250 and 280 words, each of several exchanges (C7, C8): `cal.1961-03-15.europe-and-the-alliance-france-4` and `cal.1961-03-14.china-5` split; new parts `-france-5` and `cal.1961-03-14.china-7`.

**C7, acts of named persons, and items, not entered (14 new entries):**
- XX 48: `cal.1961-03-11.congo-5` (Lumumba, Gizenga's chief of cabinet: the Army almost turned on the authorities).
- XXIV 32: `cal.1961-03-12.laos-12` (the press at Phnom Penh: Souvanna's world trip).
- I 18: `cal.1961-03-13.vietnam-7` (McGarr discussed the points with Durbrow), `-8` (Durbrow told Thuan MAP materials cannot be ordered; a Check names `cal.1961-03-11.vietnam`).
- VII 7: `cal.1961-03-14.testing-8` (McCloy approves), `-9` (Bundy sees a preliminary draft), `-10` (Nitze consulted, his suggestions in the draft).
- VII 8: `cal.1961-03-15.testing-3` (Dean and McCloy approve), `-4` (Defense concurs), `-5` (the AEC staff's three points), `-6` (McCloy reviews them and would go ahead), `-7` (the JCAE and SFRC advised). The information copies to the Principals and Bundy, a covering act (C9), are named in `cal.1961-03-15.testing`'s line.

**C8, a report made afterwards entered as the meeting, or not at all (3):** I 19: Clifton's memorandum to Bundy, now `cal.1961-03-14.vietnam-2`. V 44: Thompson's airgram (above). XVII 21: Harriman's telegram 1164: the talk with the Shah is re-identified as `cal.1961-03-13.middle-east-3` with parts `-4` … `-7` (the old `cal.1961-03-14.middle-east-2` … `-5` dropped from the ledger), and `cal.1961-03-14.middle-east` is now the telegram (Tehran, 2 p.m., 10:30Z).

**C8, document numbers in lines (8):** `cal.1960-08-31.europe-and-the-alliance` (telegram 526), `cal.1961-03-21.congo` (telegram 1770), `cal.1961-02-23.middle-east-2` (letter I-18109/61), `cal.1961-03-12.testing` and `cal.1961-03-14.testing-6` (telegram 1703), `cal.1961-03-15.trade` (Topol 1296), `cal.1961-03-15.testing-2` (Nusup 1083), `cal.1961-03-15.korea-2` (telegram 1142).

**C6, dated by the report (3):** XXIV 32 n.3: `cal.1961-03-14.laos-6` (Moore and Souvanna) now "By Mar. 14", with "Check: the day". I 19: `cal.1961-03-14.vietnam` (Kennedy and Clifton) the same. XVII 21: the Shah–Harriman talk, already reflected in the Prime Minister's statement of "last night", is "By Mar. 13".

**C14, places, times and the day's order (11):**
- Places: XX 48, `cal.1961-03-11.congo`, `-2`, `-3`, `cal.1961-03-12.congo-2` were at Léopoldville for acts at Stanleyville; XX 49 `cal.1961-03-21.congo` and VIII 21 `cal.1961-03-14.defense` had none (now Washington, the Check kept).
- Times: XXIV 31, the tree's `cal.1961-03-12.laos` kept a kind range against the record's "began at 2 p.m.": an `edit` (base `92d79742`) sets `time` 19:00Z and drops the range. XXIV 30, `cal.1961-03-11.laos-3` carried another act's hour (above). X–XII supp. 141, `cal.1961-03-13.latin-america-3` … `-7` silenced "this afternoon" with `ok:fields-time`; now the afternoon range (18:00Z–00:00Z, America/Tegucigalpa). XVII 21, the Prime Minister's statement `cal.1961-03-13.middle-east-2` now the evening range and follows the talk. V 44, `cal.1961-03-09.soviet-union-6` "at the luncheon": the midday range.
- Order: VII 7, `cal.1961-03-14.testing-5` (the cable, 6:08 p.m.) now follows `-7` (Rusk asks approval of the cable "sent unchanged"); XX 48, `cal.1961-03-12.congo-6` follows `cal.1961-03-12.congo` ("today"); V 44, the reader's "printed order" links among the luncheon items were not the order at table (the airgram's items are "miscellaneous", item 3 after item 11): removed.

**C17, lines short of their cites (8):** XIII 281 `cal.1961-03-11.italy-2` (the Viminale, Walters: `add-words`); XIII 281 pinpoints off by one in `cal.1961-03-11.italy-6` … `-10` and `cal.1961-03.italy` (the reader's paras. 4–9 are paras. 5–10); XXIV 32 `cal.1961-03-12.laos-11` (the chargé; Rusk's closing warning); XX 48 `cal.1961-03-11.congo-3` (no one in the UN camp, never attacked the UN); IX 297 `cal.1961-03-14.trade` (Mason, Rennie, Beale, Dozier); XXV 309 `cal.1961-03-14.united-nations` (Pelen, Mulliken, Buffum, MacDonald; the Aga Khan exchange); XIX 9 `cal.1961-03-14.south-asia` (the successors and the opposition groups forming); XXI 375 `cal.1961-03-15.africa-2` (Dunn's office).

**C25, words the page does not bear (2):** VII 8 n.2: the `add-words` on `cal.1961-03-21.testing` said "under the instructions Rusk approved on Mar. 15" (reworded; Documents on Disarmament behind "To check"); the `add-words` on `cal.1961-04-18.testing` ("coordinated from January to April") was no act of Apr. 18: now a `to-check` op.

**C28, Made public (1):** `cal.1961-03-12.testing` cited FRUS VII (1995) and the supplement (1997) but gave the supplement; now FRUS VII (1995).

**C12, Names (34 persons):** wrong men tagged (3): `sibley-john-a` for Alden K. Sibley (`cal.1961-03-13.vietnam-6`), `reilly-john-r` for Sir Patrick Reilly (`reilly-patrick`), `dunn-carroll-h` for A. G. Dunn of the South African Embassy. Untagged though the series holds them (23): Mollet, Malagodi, Fontana, Gbenye, Pelen, C. B. Marshall, G. Mennen Williams, the Shah (`pahlavi-mohammed-reza`, 13 entries), Robert H. Johnson, MacDonald, Garst, Ledward (`ledward-richard-t`, R. T. D. Ledward), Mulliken (`mulliken-otis-e`), Buffum (`buffum-william-b`), Beigel (`beigel-edgar-j`), Rennie, Salumu, Sheppard (`sheppard-william-j`), Swihart, Bowles (the Under Secretary), Roger W. Jones, Aziz Ahmed, Ruth E. Bacon (with a Check). Untagged with no row (8), rows made at the end of `sources/people.yaml`: `lubuma`, `manzikala`, `weregemere`, `lumumba` (apart from `lumumba-patrice`), `vanni`, `a-g-dunn`, `rada-adzhubei`, `john-mason`. The reader's "Check: first name" where FRUS gives it (Gbenye, Sibley, Mulliken, Sheppard) struck.

**C31, Passed over (8 rows missing):** the FAO conference of 1945; Lenin's terror; Castro's 1959 visit; the first postwar nuclear proposals; France's decision before de Gaulle; the 1959 ten-nation forum; Khrushchev at Garst's farm, 1959; the Battle Act. All outside the span; added to the reader's note. `leaveouts.py` on the note prints only its "Passed over" heading.

## Counts

C7 duplicates 4; C7 a line holding another's act or words 12; C7 acts not entered 14 new entries; C8 reports 3; C8 numbers 8; C6 3; C14 11; C17 8; C25 2; C28 1; C12 34 (3 wrong men, 31 persons untagged, 8 of them given register rows); C31 8. Faults in all: 108 (the new entries counted once each).

Left, with their Checks: Moore, the chargé at Phnom Penh (no key; the surname is four men in FRUS's lists); Colonel Lopez (no key; López Arellano not named); Ky Quam Liem (the letter's spelling); Abbas (`abbas-m-m` has no description); Weiss. `cal.1961-03-14.south-asia-2` is a second line of the one telegram 859 (C7, a question for the owner, not mended). The register's row `ledward` is kept apart from `ledward-richard-t`; FRUS XXII, doc. 13 gives "R. T. D. Ledward, Counselor", so the 1960 entries tagged `ledward` may be the same man (for the owner).

Not faults, on reading: the reader's pairs `cal.1961-03-10.laos-4`, `cal.1961-03-14.laos-2`, `cal.1961-03-11.vietnam`, `cal.1961-03-15.south-asia`; `cal.1960-09.trade` and `cal.1960-10-01.trade` (a plan and the act); `cal.1961-03-21.congo` and `cal.1961-03.congo`; Nolting's nomination and confirmation; `cal.1961-03-14.soviet-union-8` (Dobrynin).

## Pages opened

FRUS 1961–63, I, docs. 18–19; V, docs. 44–46; VII, docs. 7–8; VII–IX supp., docs. 5–6, 367; VIII, docs. 21–22; IX, docs. 96, 297; X–XII supp., doc. 141; XIII, docs. 96, 281; XVI, doc. 310; XVII, docs. 20–21; XIX, docs. 9–10; XX, docs. 48–49; XXI, doc. 375; XXII, docs. 13, 203–204; XXIV, docs. 30–32; XXV, doc. 309 (the 32 of the reading list, from `sources/frus-text/1961-03.json.xz`).

Tokens: about 420,000 (two contexts).
