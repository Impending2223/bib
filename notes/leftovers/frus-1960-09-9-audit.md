# FRUS, Sept. 23–26, 1960 (the ninth set): the audit

The Opus audit of the Sonnet reader's patch `inbox/2026-12-03-frus-1960-09-9.yaml`, done Dec. 3, 2026, under `notes/briefs/frus-1960-09-9-audit.md`. The patch was corrected in place.

## What was read

All 30 documents of the reader's brief, each whole, with their notes: FRUS 1958–60, II, docs. 188, 190, 191, 192; VII, pt. 2, doc. 279; IX, doc. 219; X, pt. 2, docs. 42, 43, 44; XII, doc. 359; XIII, doc. 314; XIV, docs. 74, 75, 76, 227, 228, 229, 230, 302; XV, docs. 171, 172; XVI, docs. 405, 406, 407, 408, 409; XVII, doc. 279; FRUS 1964–68, XXIII, docs. 27, 29, 31. Two documents those cite were also read whole: FRUS 1958–60, X, pt. 1, doc. 34 (Herter's memorandum of Nov. 10, which X, pt. 2, doc. 43 summarizes), and XIV, doc. 242 (the National Security Council meeting of Oct. 13, which XXIII, doc. 31 summarizes).

## Counts

The reader's patch had 99 ops: 93 adds and 6 ops on tree entries. The audited patch has 153: 136 adds and 17 other ops.

- Checked: all 99.
- Unchanged: 25 adds.
- Changed: 66 adds, and the reader's 6 ops on the tree kept.
- Struck: 2 adds. `cal.1960-09-26.soviet-union-un-5` was folded into `-4` (one item of the staff meeting, not two). `cal.1960-09-26.soviet-union-un-6` (Eisenhower and Nehru, II, doc. 191) is the meeting patch 10 adds as `cal.1960-09-26.south-asia-2`. Both claims were dropped from the ledger.
- Added: 45 new entries, and 11 new ops on entries already in the tree or in patch 10.

## What changed, and why

Length (R8a, ruling 114). Eighteen lines of 120 to 170 words were brought to about 100: the Olympio, Dillon (Mali), Dillon (Congo, 7:49 p.m.), Timberlake–Kasavubu, Herter–Hammarskjöld, Naim, Savannakhet, Dillon (Laos), three ministers on Laos, Luns, Oman, Segni, Grewe, staff meeting, Voutov, Wadsworth (Algeria), NSC and Satterthwaite lines. Telegram, Secto and despatch numbers were taken out of every line (`c`) and kept in the notes.

Errors the pages do not bear, corrected:
- XIII, doc. 314 n.4 relays reports that de Gaulle may cut off aid to Community states voting against France. It does not concern Yazid. `cal.1960-09-20.africa-algeria-morocco` is rewritten so, and Yazid's comments at Tunis are a new entry (`-26.africa-algeria-morocco-3`).
- XIV, doc. 302: Quaison-Sackey telephoned Satterthwaite, not the other way. Satterthwaite's morning request to call on Nkrumah is split out as `cal.1960-09-24.africa-3`.
- XV, doc. 171: Eisenhower suggested the U.N. might help, and Naim proposed the U.N. commission. The reader had the commission as Naim's request alone.
- IX, doc. 219 n.4: Erhard and Grewe put to Dillon the view Grewe gave Kohler. Erhard was not at the Kohler talk.
- XIV, doc. 229: Timberlake heard of Mobutu's wavering on his return to his office that day. So the entry is dated Sept. 26, not "By Sept. 26", and its Check of the day is answered.
- II, doc. 188: the time of Herter's press conference was garbled. It came about half an hour after Khrushchev finished, about 2 p.m.
- X, pt. 1, doc. 34: the Nov. 10 line is rewritten from Herter's own memorandum. Eisenhower's rejection, which the reader had put in the same line with "Check: the day", is its own entry, Nov. 15, from doc. 34 n.1.
- II, doc. 190: items 1, 2 and 4–8 were discussed, but the volume does not print the discussion. "Heading only" is corrected to say that.
- "Made public" is struck where the event was public at the time: the Bamako conference, Wadsworth on Alto Adige, and the warrant of Sept. 8. It is added to the Bajaur report and to the London telegram of Sept. 14. Place was set on the London telegram, on Lagos (Oct. 2, Oct. 4), and on the von Horn entry. The Public Papers link for the Nigeria message is now the govinfo volume, and the message's closing sentence is added.
- Names and tags that named no one in the line were removed: Cassilly; Merchant, Parsons, Lucet and Hoyer Millar on the three ministers' meeting; Kong Le; and the persons trimmed out of longer lines. Persons the lines now name were added: Lavallee, Schurmann, Gomułka, Trenou.

Ruling 130 (titles). Each title standing for a person now names and tags its holder:
- the Chief of Station: Devlin;
- the King: Savang Vatthana (four entries);
- the King of Afghanistan: Zahir Shah;
- the White House press secretary: Hagerty;
- the Ambassador, at Léopoldville: Timberlake (Oct. 7, Oct. 8);
- the Ambassadors at Bangkok and Saigon: Johnson and Durbrow;
- the Sultan of Muscat and Oman: Said bin Taimur;
- the Shaikh of Abu Dhabi: Shakhbut;
- the Secretary, on the luncheon: Herter;
- the Secretary-General's special representative: Dayal (by a names op on `cal.1960-10-11.congo-lumumba`);
- Ghana's Foreign Minister: Ako Adjei, named in the tree's entry of Apr. 23, with "Check: that Ako Adjei still held the office".

Four register rows were appended to `sources/people.yaml`: `trenou`, `ako-adjei`, `mme-blouin` (apart from `blouin-f-j`), and `mr-shapiro` (apart from `shapiro-samuel-h`). Where neither the record nor the rosters name the holder, the entry says "Check: who": the Congo's Attorney General; the Ghanaian commander; Ghana's Ambassador to the Congo; the Nawab of Dir and the Khan of Khar; Bulgaria's Foreign Minister; and the British and U.S. representatives on the General Committee, Oct. 25.

## Duplicates

- Patch 10's `cal.1960-09-23.africa-9` (Eisenhower and Olympio, from II, doc. 193 n.4 and XV, doc. 267) is the same meeting as this patch's `cal.1960-09-23.africa`, which has the printed memorandum (XIV, doc. 74). Keep this patch's. The merger should run `./bib combine cal.1960-09-23.africa cal.1960-09-23.africa-9`. Patch 10's later remark ("a sensible man") is its own act and stays with patch 10's sources.
- Patch 8's `cal.1960-09-23.europe-and-the-alliance-2` (Herter and Luns, from II, doc. 184 n.2) is the same meeting as this patch's `cal.1960-09-23.indonesia-3`, which has the memorandum (XVII, doc. 279) and now carries `also: europe-and-the-alliance`. Keep this patch's: `./bib combine cal.1960-09-23.indonesia-3 cal.1960-09-23.europe-and-the-alliance-2`.
- Eisenhower and Nehru, Sept. 26: this patch's add is struck. Its record now goes on patch 10's entries as ops on entries only another open patch adds. They wait in `inbox/deferred.yaml` until patch 10 lands:
  - `primary` II, doc. 191 and `add-words` (Nehru's stay) on `cal.1960-09-26.south-asia-2`;
  - `primary` and `add-words` (Nehru on the last-minute attack; Eisenhower's early speech and its U.N. part, aid to Africa through the U.N.) on `cal.1960-09-26.soviet-union-un-2`;
  - `primary` on `cal.1960-09-26.africa`.
- Every other duplicate flag patch-check prints for this patch is a distinct event on the same day and thread. Settle each with `--take keep`. These include the parts of the staff meeting; the several Laos, Congo, Italy and Berlin entries of Sept. 26; and the Sept. 23 Congo entries.
- Ops on tree entries: `cal.1960-09-24.congo-lumumba` gets the two primaries, the reader's time edit (rev `d063a7c3`; 04:29Z, Washington), the cable's ¶¶2–3 as added words, Tweedy and Mobutu as names, and a "Check:" on its quotation's words. `cal.1960-10-06.congo-lumumba` gets a primary and the "stakes" sentence. `cal.1960-10-11.congo-lumumba` gets a primary, the reader's added words and the names op. A `follows` op puts Khrushchev's speech (`cal.1960-09-23.soviet-union`) after Nkrumah's (`cal.1960-09-23.congo-4`), on II, doc. 190 n.2.

## What was added (missed events, R17, R25b)

- XIV, doc. 74: the Togo–Dahomey economic union; Olympio's earlier Assembly speech on Togo's admission.
- XXIII, doc. 27 n.2: Mobutu's arrest of two plotters.
- XIV, doc. 230: Hammarskjöld's order to the U.N. troops; the Ghanaian and Guinean troops' order to keep Lumumba in Léopoldville; Dayal's view as the U.S. paper gives it.
- XIV, doc. 242: the U.S. request to the U.N. on Lumumba's residence, the refusal, and the renewed request of Wednesday night, Oct. 12; the Accra plane; the Soviet plane; Mme. Blouin; Mobutu's statements; the UAR diplomats; the five Ghanaian IL-14s.
- XV, docs. 171 and 172: Daud's visit to Tehran; Pakistani air operations near the border; the fighting in Bajaur.
- XVI, doc. 405: Phoumi's warning to civilians and embassies to leave Vientiane.
- XVII, doc. 279: Luns and Parsons, Sept. 15; Luns and Allen Dulles; Luns and Hammarskjöld; the Dutch battalion; Sukarno and Subandrio.
- XII, doc. 359: the Muscat treaty in force June 11; de Ribbing's mission.
- IX, doc. 219: Shapiro's forecast to the Germans; Grewe and Erhard; Norway in NATO on East German travel; Adenauer's return from Italy; British and French acceptance of the U.S. line on travel documents.
- VII, pt. 2, doc. 279: the Alto Adige wording changed in the General Committee; Austria's border note; Segni's offer to Raab; Seebohm; the Innsbruck propaganda; de Gaulle's private talks with the Italian Government, two days before Sept. 5.
- II, doc. 190 (and VII, pt. 2, doc. 279): Couve de Murville's return to Paris; Nasser's visit to Castro.
- X, pt. 2, doc. 42: the Bulgarian Foreign Minister's order on the Plovdiv Fair, withheld.
- XIII, doc. 314 n.2: France's refusal of Tunisia's good offices; the Provisional Algerian Government's suggestion of union with Tunisia. Both are Sarper's account, as the U.N. Mission reported it.

## What waits, and on what

- The October run should add the NSC meeting of Oct. 13 as a parent, with `cal.1960-10-13.congo` as its Congo part. That line now rests on XIV, doc. 242, read here.
- The Iran–Afghanistan water talks and Iran's election troubles (XV, doc. 171) were not entered. Naim gives no date or act beyond Daud's visit, which is entered, and the Iranian elections are in the tree (`cal.1960-08-25.middle-east`).
- Novotný's Assembly speech of Sept. 26 (IX, doc. 219) is a forecast in the record, not a report of the speech. It waits on the Assembly's record.
- Hammarskjöld's Assembly speech of the morning of Sept. 26, mentioned in II, doc. 191, is in the tree (`cal.1960-09-26.soviet-union-un`) from its own record.
- X, pt. 2, doc. 44 (Feb. 15, 1958) is before the calendar's span. The reader's ground was R18; the right ground is R1.
- The ratification of the Muscat treaty, May 1959 (XII, doc. 359), is also before the span (R1).
- Herter's earlier talk with Eisenhower and Segni "last year" (VII, pt. 2, doc. 279 n.3) is 1959, before the span (R1).
- Each "By" entry carries "Check: the day". Each "Check: who" waits on a roster or the record.
- The reader set this patch's time on the Dulles cable (04:29Z) by an edit on the tree entry. The tree entry's quotation differs from FRUS, as its existing Church-report variant also shows. The new "Check:" asks a second reader to settle the words.
