# Audit: frus-1961-09-2-m (the FRUS documents of Sept. 6–8, 1961)

Auditor: Claude, 2026-12-17. Patch `inbox/2026-12-16-frus-1961-09-2-m.yaml`; reader's note `notes/book-checks/frus-1961-09-2-m.md`; reader's report `notes/book-checks/report-frus-1961-09-2-m.md`, which names the tree `/home/user/trials/m-2`. The patch is in `/home/user/trials/m-2-y`, and this audit was done there.

I read all 28 documents of `notes/frus-reading/1961-09-2.tsv` in full, with their notes, from `sources/frus-text/1961-09.json.xz`. I checked each of the reader's 43 ops against its page and each entry against its cites (C17). I checked each day's order (C14). I checked every tag, place and thread, because more than two faults turned up in the first fifth. The reader reached every document, so no page waits for the next batch.

The patch now holds 169 adds:
- 41 of the reader's 43, mended. Each was rewritten from its page.
- 2 re-ided: NSAM 91 is now `cal.1961-09-06.program` (was `cal.1961-09-06.intelligence-2`). Bowles's memorandum is now `cal.1961-09-22.program-2` (was `cal.1961-09-22.intelligence`). The thread was wrong; see below.
- 126 further new entries: 18 split out of the reader's lines and 108 acts the pages tell that the patch lacked.

The ledger is in step: 128 ids claimed and the 2 old ids released (`./bib ledger drop`). The patch's 169 ids and the ledger's claims for `frus-1961-09-2-m` are the same set. I added two register rows to `sources/people.yaml`: `richard-collins` (Maj. Gen. Richard Collins, Director of Intelligence, Joint Staff, VII 69) and `david-s-burgess` (ICA, XXIII 186 n.4).

Kennedy's direction to Taylor at the NSC of Aug. 8 (VII 70) is entered as its own entry, `cal.1961-08-08.testing-2`, following `cal.1961-08-08.testing`. An `add-words` op on that entry would need a FRUS card, and there is none.

`./bib patch-check`: 0 errors, 213 warnings. `./bib check` on the tree, with the two register rows: 0 errors. The warnings are all same-day "one event?" or "a duplicate ... at the merge" notices among the patch's own entries; `./bib fields --patch` gives 0 findings. I read the high-ranked pairs from `./bib dupes` against the tree. None is a duplicate:
- `cal.1961-09-07.berlin-and-vienna` is the Sept. 7 Steering Group meeting that NSAM 92 follows.
- `cal.1961-08-23.berlin-and-vienna` is the Soviet note that the Sept. 8 reply answers.
- `cal.1961-08-05.latin-america` is the Punta del Este opening and Dillon's pledge. The new `cal.1961-08-07.trade` is Dillon's remark on tin there, and links to it.
- `cal.1961-09.steel` is Kennedy with Blough, not Gudeman's letter.
- `cal.1961-08-29.laos` is the Cabinet Room meeting, not Harriman's instructions.
- `cal.1961-09-07.china-leadership-7` is Chen Yi to Stewart.

Cross-day `follows:` links were turned into "See" links (C14: `follows` is for the same day).

## Faults, by kind

**C14, fields (43 ops):**
- No op had a `place:`. 38 of the 41 kept entries now have one. The other three have no place their pages give: Rountree with Ayub (Sept. 2), Kennedy's statement (Sept. 8) and the air-corridor note (Sept. 8).
- Three ops were tagged `ok:fields-time` where the time was the cable's, not the act's: `cal.1961-09-06.congo` ("this a.m." is the briefing's; 8 p.m. is the telegram's), `cal.1961-09-06.united-nations` and `cal.1961-09-07.testing-2`. Each now has the act's time or band and no tag.
- In `cal.1961-09-07.berlin-and-vienna-3` the meeting's time was confused with the telegram's.

**C28, Made public (37 ops):**
- 34 private acts had no "Made public" line.
- 3 had the form "Made public: the FRUS volume. Check: its year".
- Each now has "Made public: FRUS 1961–63, <vol> (<year>)", with the microfiche supplements' years (VII–IX 1997, X–XII 1998).

**C26, To check (6 ops):** "citing X" in place of "To check: X (cited by FRUS …, doc. N n.M)". The ops: `cal.1961-09-02.congo`, `cal.1961-09-03.laos`, `cal.1961-09-06.south-asia`, `cal.1961-09-06.trade`, `cal.1961-09-08.berlin-and-vienna-2` and `cal.1961-09-15.africa-rhodesia`.

**C7, two or more acts in one line (14 ops; 18 entries split out):**
- XIX 39, `cal.1961-09-05.south-asia`: the Department's instruction / Byroade's reply (`-09-02.south-asia-3`).
- XIX 39, `cal.1961-09-06.south-asia`: the break / Talbot's memorandum (`-09-06.south-asia-2`).
- XX 103, `cal.1961-08-23.congo`: the ordinance / Tshombe's public support (`-09-06.congo-2`).
- XX 103, `cal.1961-09-02.congo`: the Consular Corps' démarche / Canup's call to O'Brien (`-09-02.congo-2`).
- XX 103, `cal.1961-09-06.congo`: the briefing / USUN's report and comment (`-09-06.congo-11`).
- XX 104, `cal.1961-09-08.congo`: the talk / Gullion's report (`-09-08.congo-3`).
- X–XII supp. 272, `cal.1961-09-06.cuba`: the report / the meeting at Castro's apartment / the instructions to Dorticós (`-cuba-2`, `-cuba-3`).
- X–XII supp. 273, `cal.1961-09-08.cuba`: the meeting / Ball's initials on each recommendation (`-cuba-2`).
- XIV 142, `cal.1961-09-07.berlin-and-vienna-3`: the meeting / Thompson's telegram and the Kozlov rumor (`cal.1961-09-07.soviet-union`).
- XXIII 360, `cal.1961-09-07.philippines`: Romulo's plea / his call to Kennedy (`-philippines-2`).
- XXIII 186, `cal.1961-09-08.indonesia`: the briefing / Johnson's memorandum (`-indonesia-2`).
- XXI 323, `cal.1961-09-15.africa-rhodesia`: Kaunda's return / the delivery (`-africa-rhodesia-2`).
- XXIV 176, `cal.1961-09-07.laos-3`: the three ambassadors' meeting / the telegram (`-laos-6`).
- XVII 105, `cal.1961-09-07.middle-east`: the Iran Task Force line ran to about 150 words. It is now the sitting with five parts (`-middle-east-10` to `-14`), each with `part_of`.

**C25/C16, the line misstates its page (9 ops):**
- `cal.1961-09-07.berlin-and-vienna-3` (XIV 142): the Kozlov rumor was given to Gromyko. It is Thompson's report of Moscow rumor.
- `cal.1961-09-08.indonesia` (XXIII 186): Burgess's remark was reversed. He said "we have taken a too defeatist attitude".
- `cal.1961-09-06.congo` (XX 103): "Dean (UK, Campbell)" was garbled. Dean and Campbell of the UK delegation were present, with Wieschhoff and Wachtmeister.
- `cal.1961-09-07.laos-3` (XXIV 176): "Brown and the Ambassador prefer Plan 5" is wrong. The Ambassador and Nolting preferred it, and Brown dissented.
- `cal.1961-09-07.philippines` (XXIII 360): Romulo did not "press Rusk". He pleaded for a brief statement by Rusk.
- `cal.1961-09-08.africa` (XXI 274): Italy's reaffirmation on arms was dated Sept. 8. It came during Osman's visit to Rome in late August, now `cal.1961-08.africa-2`.
- `cal.1961-09-06.cuba` (X–XII supp. 272): the line made the memorandum's sources the actors. The meeting and the instructions are now entries of their own.
- `cal.1961-09-06.united-nations` (XXII 59): the telegram number was in the line (C8). It is now in the cite.
- `cal.1961-09-07.latin-america` (XII 255): "Check: which telegram" was unneeded; n.4 settles it (the quoted telegram 1181). The Check is struck and the answer is cited.

**C20, the primary record (2 ops):**
- Kennedy's statement of Sept. 8 is in the 1961 Public Papers at p. 596. FRUS n.1 says p. 833. The reader left it in To check. It is now cited first from the Public Papers.
- NSAM 91, released Sept. 7, is at Pub. Papers 591–92. It is now cited and entered as its own release.

**Names and tags (about 30 ops):**
- 15 ops had no `name:` tag.
- Others lacked persons named in their lines: Taylor, Kennedy, Rountree, Talbot, Bruce, Jagan, Johnson, Battle and others.
- "Names:" lines were out of step with the tags. Both are now in step.
- Bare surnames the documents give no fuller form of are named but not tagged: Burnstan, Bobozo, Campbell, Lardner, Stoops, Welk, Thurston, Bennett, Spain, Polk, and "Young?" at Bangkok.
- The Dean of VII–IX supp. 57 is ambiguous. The FRUS index gives Patrick Dean. He is left untagged, with a Check.

**Threads (2 ops):** NSAM 91 and Bowles's answer are about publishing the diplomatic record, not intelligence. Both are now `program`. A thread for the government's own records and information (Foreign Relations, declassification) would hold them better; it is a question for the owner, not made here.

**C1/C5, acts the pages tell that the patch lacked, now entered (108 entries):**
- XIX 39: Rusk's offer of good offices (Aug. 31); the chargés called in; Pakistan's closing of the consulates; Afghanistan's warning; the Department's authorization to Byroade (Sept. 2).
- XX 103: Tshombe's statement; the Belgian warnings; the UN's two requests and Belgium's answer; Munongo on the radio; the 15,000 refugees; Tshombe's refusal to arrest Munongo; Kasavubu's endorsement; the Katanga Parliament's resolution.
- XX 104: Hammarskjöld's talks at New York (Sept. 8); Bobozo; Mobutu's "orders"; the Indian battalion's move; Linner to Brussels (planned).
- XXII 59: Chiang's letter of Aug. 26; the delivery at Taipei (Sept. 7).
- XXV 41: Rusk to Bowles, Feb. 23; the White House release, Sept. 7; the Treasury's assurances; Bowles's memorandum.
- XXV 90: Charyk to McNamara, July 24; the McCone–Gilpatric agreement of May 2, 1962; the NSC 5412/2 Group's and 303 Committee's recommendation against the co-directorship (`cal.1962.intelligence`, 1962–64, Check: the dates).
- VII–IX supp. 240: Taylor's request; the ICBM and Tyuratam firings; the East German divisions; the retention of men due for discharge; the attachés' exercise; the GDR recruiting drive; the Czechoslovak and Polish call-ups; the troops' return; the GDR air force; the forces in Germany.
- VII–IX supp. 50 and VII 69: SNIE 11-9-61 (Apr. 25); the Soviet decision of late July (by the estimate).
- VII–IX supp. 57: USUN's discussion with the Department (Oct. 7).
- VII 70: Kennedy's direction to Taylor, Aug. 8.
- VII 68: Macmillan's statement of Aug. 26; his letters of Aug. 28 and Sept. 5; Caccia's covering note; the message of Sept. 7; the joint statement of Sept. 9 (Pub. Papers 596).
- XIV 144: Kennedy's separate question to Dillon.
- X 259 and X–XII supp. 273: the Department's July position on the CRC; Miró Cardona's demand; the CRC's broadening; Kennedy to Goodwin on the pensions; the trials in Cuba.
- XII 214: the Rio telegrams of Sept. 6 (702 and the exchange report).
- XXIII 360: Romulo's assurance to Garcia; the White House staff's recommendation; McConaughy's memorandum.
- XXIV 176: Diem and Mau to Nolting; Sarit and Thanat; the Soviet pressure on Bangkok; the Thai pressure for joint action; the cooperation between South Vietnam and Phoumi.
- XXIV 177: Souvanna to Falaize; Harriman's two instructions; the decision to approach Souvanna; the French and British misgivings; Harriman's return to Geneva; Addis; the instructions to Bangkok and Saigon; Johnson with the SEATO representatives.
- XXI 274: the tripartite budget aid (1960); Abdirascid in June; the bloc aid; the Ethiopian incursions; the Cabinet crisis; the army commander's appeal; the Italian Parliament's adjournment.
- XXI 323: Kaunda's message.
- XXIII 186: Kennedy's proposal to Sukarno (April); the Humphrey team; Rostow with Humphrey (Sept. 9); the interim report (Nov. 3).
- IX 343: the tin agreement signed and in force; Dillon at Punta del Este; Blumenthal–Burnstan–Foley letters; Gudeman to Blough; the GSA's recommendations to Congress; the tin price.
- XVII 105: Miner to Talbot; Talbot with the Shah; Amini on elections; the Shah on the court officials; the German protocol; Holmes's pressure (two); the joint budget task force; the Central Bank governor; Meyer's letter of Aug. 11; Holmes's reply; the show of force against the National Front (July 21).

**C9/C10, "Passed over" rows (2 rows):** the reader passed over the Belgian undertakings and the UN's Sept. 9 target (XX 103), and the Task Force's remarks (XVII 105), on grounds C9 and C10 do not give. All are now entered: `-09-06.congo-4`/`-5`, and the five parts of the sitting.

## Counts by kind

C14 fields 43; C28 Made public 37; C7 multi-act lines 14 (18 entries split out); C25/C16 misstatements 9 (one also C8); C26 To check form 6; C20 primary record 2; names and tags about 30; threads 2; C9/C10 passed-over rows 2; C1/C5 acts lacked 108 (entered).

## Leads

- `cal.1961-08-08.testing` could cite VII 53, the NSC record of Aug. 8, by an `edit`. This batch does not include it.
- To check: Haines, *NRO: The National Reconnaissance Office, Its Origins, Creation, and Early Years* (1997), 19–22 (XXV 90 n.2); *Documents on Disarmament, 1961*, 403–04 (VII 68 n.3); [[w.state-documents-on-germany-1944]], 789–793 (XIV 142 n.3). None of these has a card yet.
- Documents referred to and not in this batch: XIX 37; VII 53; XX 94, 97, 102; XVII 102; XXV 17; XXIV 138, 143; XXII 253, 254.
- Papers named in XII 214's notes: Rio despatch 140 (Aug. 22), telegram 1499 (Apr. 27) and the Dillon–Mariani release (May 17). They are named in the Sept. 8 entry's note only; a reader of XII should enter them from their own pages.

## Pages opened

The 28 documents, from the copy `sources/frus-text/1961-09.json.xz`: XIX 39; XX 103, 104; X–XII supp. 272, 273; XXII 59, 243; XXV 41, 90; VII–IX supp. 240, 50, 57; VII 68, 69, 70; XIV 142, 144; XII 255, 214; X 259; XXIII 360, 186; XXIV 176, 177; IX 343; XXI 274, 323; XVII 105. Also the 1961 Public Papers (`sources/ppp-text/PPP-1961-book1.json.xz`), pp. 591–92 and 596. The extracted copies were deleted after reading.

Tokens: about 450,000.

Disregarded under C1: nothing in the assignment.
