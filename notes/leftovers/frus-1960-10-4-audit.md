# Audit of the FRUS reading, Oct. 11–13, 1960, list 4 (patch `inbox/2026-12-03-frus-1960-10-4.yaml`)

Patch-check: 0 errors, 195 warnings. The warnings are the "one event?" flags on distinct acts of the same day and thread, and the `city:nyc` tag notes. Nothing in the brief was disregarded under R0.

## What was read

- All 29 documents of `notes/frus-reading/1960-10-4.tsv`, whole, with their source notes and footnotes, and FRUS 1958–60, XV, doc. 555, which doc. 556 answers.
- The reader's patch, its note and its brief.
- The tree's entries of every day the patch touches, the ledger, and every open patch: frus-1960-10-1, -2, -3, -5, -6, -7, -8, `2026-11-29-sequence-h16.yaml`, `2026-12-03-after-merges-2.yaml` and `2026-12-03-cc-wenjian-1960-11.yaml`.

## The counts

- The reader's patch had 132 ops: 103 adds, 18 follows, 4 primaries, 3 add-words, 3 checks, 1 names.
- Held as written: about 45.
- Changed: about 77. Most lines were cut toward 100 words; document numbers and forms came out of every line; records named only in a FRUS note went behind "To check: … (cited by FRUS …)"; "Made public" came off the public events (the Cyprus strike, the Latakia ceremonies, the Innsbruck demonstrations, the Morocco proposal at the U.N.); names, tags and places were set right.
- Struck: 8 adds, all duplicates (below), and 4 other ops: the names op on `cal.1960-09-26.economy` (Erhard and Jacobsson now have entries of their own), the primary on `cal.1960-10-17.italy` (doc. 331 n.1 does not bear that entry's date; the reader's Check stays), and the follows on `cal.1960-10-12.korea-2` and on `cal.1960-10-12.congo` (neither record shows that order).
- Added: 40 new entries (two of them on ids freed by struck adds, `cal.1960-10-03.foreign-aid-2` and `cal.1960-10-12.congo-4`, their ledger claims dropped and made again), 3 place keys (Innsbruck, Latakia, Nouakchott), 3 edits, and 26 additive ops.
- The patch now holds 198 ops: 135 adds, 20 follows, 13 primaries, 12 add-words, 7 checks, 3 edits, 3 names, 3 place keys, 1 also, 1 to-check.

## Corrections of fact

- Mauritania (XIV, doc. 79): the reader called "November 28, 1961" a misprint. It is not. McClelland writes that the ceremonies at independence will be only symbolic and that the government plans its full celebration for Nov. 28, 1961, where he would have Villard represent the U.S. The Check is gone and the plan is its own entry.
- Ghana (XIV, doc. 304): the reader had the Embassy's telegram of Oct. 5 report Nkrumah's talk with the Ambassador. That telegram came before his return; it only asked guidance.
- Léopoldville (XIV, doc. 238): the morning of Oct. 10 is 05:00 to 11:00 UTC by the band, not from 07:00. The evening hours the reader gave Bomboko's meeting with the chiefs of mission are not in the record; the meeting keeps only its order, "immediately following" Timberlake's talk with Dayal.
- `cal.1960-10-11.congo-4` held two telegrams; telegram 950 (n.3) is now its own entry.
- Morocco (XIII, doc. 368): the afternoon at the Pentagon is now a time band, from the record's "in afternoon".
- Korea (XVIII, doc. 332): Chang's meeting with the editors is now in the evening band of Seoul, from "last evening". The Assembly takeover and the Department's telegram 319, one line in the patch, are two entries.
- Argentina (V, doc. 226): the Defense Minister's statement is split from the communiqué it came "shortly before"; both are in the night band of Buenos Aires.
- IV, doc. 206 n.1 dates Dillon's statement Sept. 27 and Anderson's Sept. 28: edits on `cal.1960-09-26.economy-4` and `-3` set the days and settle their "Check: the day."
- `cal.1960-10-11.laos` lost its Check on the call-back; the Check now sits on `cal.1960-10-08.laos-3`, whose day it concerns.

## Duplicates

- `cal.1960-09-27.economy` and `cal.1960-09-28.economy` were the tree's `cal.1960-09-26.economy-4` and `-3`: struck, the source given as primary and add-words, with the edits above.
- `cal.1960-10-03.foreign-aid-2` (the DAG's third meeting) was the tree's `cal.1960-10-03.foreign-aid`: struck, its substance given as add-words, a primary and a names op (Kristensen). The U.S. talks on the Congo and Afghanistan outside that meeting take the freed id as a new entry.
- `cal.1960-10-12.congo-4` (telegram 654) was the tree's `cal.1960-10-12.congo` (the U.S. request of "Wednesday night"): struck; an edit (base c8c84b0b, kind correct) gives the tree entry the telegram's substance, the hour 8:05 p.m., the places and the names, and settles its Check on who asked and where and its "To check: the record of the request". It now follows `cal.1960-10-12.congo-5`, since telegram 654 cites telegram 962.
- `cal.1960-08-28.south-asia` (Price in Nepal) was the tree's `cal.1960-09-22.south-asia-3`: struck, with a primary, add-words and a Check that the tree entry's date may move to Aug. 28.
- `cal.1960-10-06.africa-7` (Touré pressing Satterthwaite on the dam) is frus-1960-10-2's `cal.1960-10-06.africa`, as the coordinator found: struck, and doc. 331 carried as a primary on that entry. Its claim was released.
- `cal.1960-10-09.thailand-2` (the draft letter to Sarit) is frus-1960-10-3's `cal.1960-10-09.thailand`: struck; frus-10-3 keeps it.
- `cal.1960-10-12.africa-algeria-morocco-2` (Hassan with Penfield in the morning) is frus-1960-10-6's `cal.1960-10-12.africa-algeria-morocco`: struck; frus-10-6 keeps it, and this patch adds to it (below).
- `cal.1960-10-07.laos-2` (the meeting in Gates's office) stays. The coordinator holds that frus-1960-10-2's `cal.1960-10-07.laos-3` is the arranging of the meeting, a separate act. Its ledger claim was missing and is now made, and it carries the coordinator's Check on the hour (doc. 419 n.3: 2:30 p.m.).

## Ops on entries only another open patch adds (the merge order follows from them)

- On frus-1960-10-6's `cal.1960-10-12.africa-algeria-morocco`: add-words (the morning meeting and the three U.S. points), a primary, names (Dillon, Eisenhower), also defense, a to-check (the memorandum with Dillon) and a check on Dillon's share. The reader's follows from the Pentagon meeting (`cal.1960-10-12.africa-algeria-morocco-3`) back to that entry cannot be written until it lands; the merger should add it, basis the morning and afternoon of doc. 368.
- On frus-1960-10-2's `cal.1960-10-06.africa`: a primary (doc. 331).
- `cal.1960-10-13.intelligence` and `cal.1960-10-13.laos-4` are items 1 and 2 of the 463d NSC meeting, whose parent `cal.1960-10-13.transition-and-staff-nsc` only `2026-12-03-after-merges-2.yaml` adds. Patch-check refuses a `part_of` on an entry not yet in the tree, so the merger should set `part_of` on both once that patch lands; frus-1960-10-3's `cal.1960-10-13.latin-america-4` (Argentina) belongs to the same parent. `laos-4` follows `intelligence`, item 1 before item 2.
- `cal.1960-10-20.latin-america-3` (Dulles on Argentina, 464th meeting) belongs under frus-1960-10-6's `cal.1960-10-20.transition-and-staff-nsc`, for the same reason left to the merger.
- frus-1960-10-5's `cal.1960-10-12.united-nations` (Subandrio's suggestion on the Secretariat, from FRUS II, doc. 230 n.2) is likely the same sitting as `cal.1960-10-12.indonesia` (Waldorf Towers, 11:30 a.m.); its memorandum is filed apart. The merger should make the two parts of one sitting if a record shows one meeting.

## Flags for the merge

- True duplicates: none left in the patch.
- Distinct, `--take keep`: every "one event?" flag. These are separate acts of one day: the Brosio talk, Kreisky's speech and the Innsbruck demonstrations; the Cyprus airgram and the Embassy's and the Labor Minister's acts it reports; the four Nasser entries; the ten Léopoldville acts of Oct. 10 and those of Oct. 11; the parts of the Segni and the Danish calls (parents and parts); the Somali, Guinean and Ghanaian entries of Oct. 12–13; the 463d NSC item 1 and the acts its speakers report; the Argentine acts of Oct. 12–13; Korea; Dhahran; Thailand; the JSTPS papers of Sept. 13–15, apart from the tree's NSC entries of those days; frus-10-3's `cal.1960-10-11.laos-2` to `-4`, `cal.1960-10-12.indonesia-3`, `cal.1960-10-13.latin-america-2` to `-4`; frus-10-5's `cal.1960-10-11.congo` and `cal.1960-10-17.africa`; frus-10-6's `cal.1960-10-20.middle-east-2` to `-5` and `cal.1960-10-17.africa-3`, `-4`; the tree's `cal.1960-10-12.congo-2` and `-3` (the U.S. requests), which differ from `cal.1960-10-12.congo-4` (the Congolese request).

## New entries

- IV, doc. 206: Jacobsson's and Erhard's addresses (`cal.1960-09-26.economy-8`, `-9`); the Bonn and Bundesbank statement that the mark will not be revalued (`cal.1960-09-26.europe-and-the-alliance-federal-republic-2`); the U.S. talks on aid to the Congo and Afghanistan (`cal.1960-10-03.foreign-aid-2`). Add-words on `cal.1960-01-12.european-community` (the DAG founded Jan. 14) and a primary on `cal.1960-03-11.foreign-aid` (n.2, Mar. 9–11).
- IX, doc. 331: primary and add-words on `cal.1960-10-31.italy` (n.1, the diluted resolution, adopted by acclamation). Timmons added to the Brosio talk.
- X, doc. 359: Pissas refuses Khartoum; the Labor Minister's proposal of a joint committee; the Embassy's soundings of the company and the Turkish Federation; the Embassy's word on training; its request for an American unionist (`cal.1960-10-11.cyprus-3` to `-7`).
- XIII, doc. 265: the tentative go-ahead for a tour (`cal.1960-10-11.middle-east-5`); Nasser's cancelled appearances (`-6`).
- XIV, doc. 238: Lumumba's tour of the city, Oct. 9 (`cal.1960-10-09.congo`); the arrests of his distributors (`cal.1960-10-10.congo-8`); Timberlake's word to Mobutu and Bomboko (`-9`); Rom's appointment as Attorney General (`cal.1960-07.congo-2`); telegram 950 (`cal.1960-10-11.congo-9`). Nussbaumer, Cordier, Rahman, Huber and Cardoso named and tagged.
- XIV, doc. 239: Tshombe's statement and Wigny's insistence on the officers' leaving (`cal.1960-10-11.congo-10`, `-11`).
- XIV, doc. 240: Mobutu's letter to Lumumba (`cal.1960-10-11.congo-12`); Khrushchev's bear hug (`cal.1960-10-03.soviet-union-un-9`).
- XIV, doc. 241: the U.N. Command's refusal of the Congolese request (`cal.1960-10-12.congo-4`).
- XIV, doc. 54: the British–Italian military mission, the banana quota, the Somali claim of 37 million somalos (`cal.1960-10-12.africa-4` to `-6`).
- XIV, doc. 79: Mauritania's plan for Nov. 28, 1961 (`cal.1960-10-13.africa-algeria-morocco-3`).
- III, doc. 271: the Israeli shipment stopped, the pouch agreement, Dulles's supervisor system, the Planning Board's discussion, the President's approval of actions c and d (`cal.1960-10-13.intelligence-2` to `-5`, `cal.1960-10.intelligence`).
- VII, pt. 2, doc. 280: Khrushchev leaves New York, Oct. 13 (`cal.1960-10-13.soviet-union-un`); primary and add-words on `cal.1960-10-11.soviet-union-un` (the special session proposed, n.2); on `cal.1960-09-03.italy`, add-words, names and a Check that n.6 dates the Paris meeting Sept. 2.
- V, doc. 226: the Defense Minister's statement (`cal.1960-10-12.latin-america-2`); Toranzo Montero's aide, Mendez Delfino, Aramburu's mediation, and the business, political and labor statements with Balbín's (`cal.1960-10-13.latin-america-5` to `-8`).
- XV, doc. 556: Parsons's concurrence at Bangkok (`cal.1960-10-13.thailand-4`).
- XVII, doc. 288: the Department informs The Hague (`cal.1960-10-13.indonesia`).
- XVIII, doc. 332: the Department's telegram 319 (`cal.1960-10-11.korea-2`); the party's division agreed (`cal.1960-10-13.korea-4`).

## Items given their ground under R1 or R18

- X, doc. 359: the British labor adviser's proposal of a joint union council, some eighteen months before Oct. 1960, falls in 1959, outside the span (R1).
- VII, pt. 2, doc. 302 n.1: Krag's approach to Herter on Sept. 29, 1959, is 1959, outside the span (R1).
- III, doc. 270: the note of the JCS secretaries and Spivy's memorandum transmit the JSTPS papers, which are entered; a covering note (R18).
- XIII, doc. 265: the memoranda going by pouch to Cairo are a transmittal (R18).

## Register rows appended to `sources/people.yaml` (ruling 130)

sam-sims, knuth-winterfeldt, mhammedi, ash (apart from ash-a-russell and ash-roy-l), william-h-martin, bernon-f-mitchell, larcher, toranzo-montero, mendez-delfino, balbin, rom, rahman (apart from three other Rahmans), huber (apart from huber-robert-j).

## What waits

- The merger: the `part_of` links and the follows named above, on entries other patches add.
- The tree entry `cal.1960-09-22.south-asia-3` may move to Aug. 28 by an edit once the merger is sure a date change between month files is safe.
- Every "Check: the day" on entries dated by their report waits on the records the notes cite, now behind "To check:".
