# Audit of frus-1960-10-6 (FRUS, Oct. 19–22, 1960: 29 documents)

The patch is `inbox/2026-12-03-frus-1960-10-6.yaml`. The audit read all 29 documents on `notes/frus-reading/1960-10-6.tsv` again, whole, with their source notes and footnotes, from `sources/frus-text/`. It also read the calendar's entries for each day the patch touches, the ledger, the open patches frus-1960-10-1 to -8, and the audit notes of patches -1 to -5, -7 and -8. `./bib patch-check` shows 0 errors. The warnings left are the duplicate and "one event?" flags covered below.

## Counts

- The reader's patch had 115 ops: 111 entries added and 4 `primary` ops.
- Kept and checked: 112. Of these, 109 were corrected in place: lines cut to about 100 words, names, tags, places, times and notes. The other three are the reader's `primary` ops on patch -10-5's entries of Oct. 16, Oct. 17 and Oct. 12, kept unchanged.
- Struck: 3. The attack on Ndele (`cal.1960-10-19.congo-4`) and Souvanna Phouma's emissary to Phoumi (`cal.1960-10-20.laos-4`) were already entered in patch -10-5; the facts they added now go on those entries as ops. The `primary` on `cal.1960-10-24.south-asia-2` cited telegram 330 to Kabul for the White House's approval of the letter, which is a separate act; telegram 330 is now its own entry.
- Added: 53 entries, and 14 ops on other entries: 7 `primary`, 4 `check`, 2 `add-words` and 1 `names`.
- Ledger: two claims released (`cal.1960-10-19.congo-4`, `cal.1960-10-20.laos-4`). 53 new claims made, all under `2026-12-03-frus-1960-10-6.yaml`. The patch now holds 162 claims. I first struck `cal.1960-10-12.africa-algeria-morocco` and `cal.1960-10-05.africa-3`, then claimed them again and restored them after reading the audits of patches -10-4 and -10-3 (see "Duplicates").
- Register rows added at the end of `sources/people.yaml`: three. They are `nguyen-van-si` (Nguyễn Văn Sĩ), `tran-van-dinh` (Trần Văn Đĩnh) and `richard-m-herndon` (Richard M. Herndon), the last set apart from `herndon-charles`, whom the reader had tagged by mistake. No row was added for Zahir Shah: he is tagged `zahir-shah-mohammed`.

## What was corrected, and why

- Every note: the full stop before "Made public:" was missing, and two records in a row were run together with no separator. Telegram and airgram numbers were taken out of the lines and left in the notes only (R8a).
- Lines of 115 to 150 words were cut to about 100. The Timberlake telegram, the U.S. memorandum, the Hammarskjöld meeting, Bohlen's comment, both parts of the NSC meeting, Parsons's draft, the Six-Seven appraisal, Satterthwaite's memorandum, telegram 375 to Seoul, the Kádár remarks and the Tubman talk were all checked word by word against the page. Housekeeping was taken out: the NSC action number, and the Council "noted and discussed."
- The Congo part of the NSC meeting said Ileo was "touring Parliament" and that Stans, Franke and McCone "asked" about the mines. The page has Ileo touring the country, and McCone saying that mining in Katanga goes on normally. Both corrected.
- The Department's telegram of Oct. 19 now names Herter as the sender. Sisco, who only drafted it, was taken out of the Names line.
- The note verbale of Oct. 19 to Loridan: the reader gave it the substance of Hammarskjöld's earlier note. It now says only what the page gives, that the new note explains more clearly the basis of his stand.
- The meeting with Hammarskjöld of Oct. 21: the reader's "3 p.m." is not on the page. It is now "afternoon", as a time range. The memorandum is set in the morning, when Wadsworth telephoned. Bohlen's comment is timed by its telegram (Oct. 22, 3 p.m.). The U.K. delegation's talk is dated "By Oct. 22".
- Split, because the acts were separate: Ileo's tour and Mobutu's dropping of the plan to reconvene Parliament; the army's pillage and the *Washington Post*'s report of Dayal's remark; Wieschhoff and Bunche's criticism and Wadsworth's report of Oct. 26; Parsons's talks with Thuận, the British Ambassador, the Australian Ambassador, and Durbrow with the country team; the cabinet changes and Trần Văn Đĩnh taking charge of Information on Oct. 20; the JUSMAG chief's message of Oct. 7, the Department's deferral of the Thai fuel money and Defense's reclama; the Oct. 28 draft to de Gaulle and the decision in November not to send it.
- Hammarskjöld's "stiff letter" (op 11) is the letter of Oct. 8 in patch -10-5. It is now a `primary` on that entry. The entry that remains records what is new in the meeting: the letter printed in a Brussels paper, and no answer from Tshombe known.
- Guinea's resolution: Guinea introducing it is patch -10-3's `cal.1960-10-11.congo-7`, which now gets a `primary` and a `check` on whose delegation it would seat. The reader's entry keeps only the African states' caucus.
- Vietnam:
  - Riley was present at the talks with Diệm and is added.
  - The cabinet changes are dated "By Oct. 19", since the Embassy learned of them after the talk of Oct. 18.
  - Lễ gave the Cần Lao party "an important role" in national unity. The reader had written "an agent of it"; corrected.
  - Mẫu's two factors (from doc. 209) and Dr. Đán were added to Mẫu's call.
  - The reader's line that "the record gives no substance" was taken out of the Thuận entry. Thọ's absence from Parsons's meetings was moved to Parsons's draft.
- Korea: the Ambassador-designate "Chung" is not Foreign Minister Chyung. The wrong tag was taken off, and a Check asks whether he is Chang Lee-wook. Liem is written Limb, his name in the register.
- Laos:
  - Dillon and Dulles were taken out of the Names lines of the events they only reported.
  - Abramov and the King are named in the line on the Soviet Ambassador's first meeting. A Check was added there, and a matching `check` on the tree's `cal.1960-10-27.laos`: Fursenko dates the first meeting Oct. 27, but Dulles reported it as already held on Oct. 20.
- The demonstration of Oct. 13 now follows Abramov's arrival (`cal.1960-10-13.laos-3`). Meir's talk follows the U.S. statement at the pledging session.
- Thread: the Kádár entries go to `comecon`, with `soviet-union-un` or `soviet-union` as `also`.
- Wang Bingnan is now tagged `wang-bingnan`, the key the tree uses, not `wang-ping-nan`.
- Places that were the receiving end and not the scene were taken out: Washington on telegrams sent from abroad, and the reader's places for Grimes and the 466th NSC.

## Events entered that the reader missed (R5, R15a, R17)

- Congo:
  - Union Minière's threat to Tshombe in August, and Hammarskjöld's advice to him.
  - Tshombe's word that he needs only 50 Belgian technicians, and Belgium's 100.
  - Several items from the NSC meeting: the half million dollars for public works; the money for spare parts; Cordier's statement; the halt to Western technicians; the U.N. official repulsed over a returning Belgian; Herter's talk with Palmer; the Presbyterian missionaries' return; Mobutu dropping the plan to reconvene Parliament.
  - Timberlake telling Dayal that Lumumba must be isolated.
  - The documents on Lumumba made public and never disavowed.
  - The *Washington Post* story.
  - Wadsworth's report of Oct. 26.
- Gizenga's release: a `primary` and a `check` on the tree's `cal.1960-09-29.congo-5`. Timberlake says Kettani of the U.N. took Gizenga and Mpolo from the army. Hammarskjöld says Mobutu himself released them, together with two of his own men.
- Hammarskjöld's remarks of Oct. 15 (patch -10-5's `cal.1960-10-15.congo-4`) get a `primary` from Herter's account at the NSC and from doc. 249.
- Sino-Soviet: the Yugoslav who called Khrushchev's U.N. visit a fiasco; the Soviet push for Chinese representation at the IAEA in Vienna; four items from Cabell's briefing at the NSC on Nov. 7 (the *Problems of Philosophy* article, Khrushchev's speech, Kozlov's speech, Madame Sun Yat-sen's article). A Check on the Kozlov entry asks whether it is his report of Nov. 6.
- Vietnam: Thọ's public meetings with business groups; Diệm's call for officials to volunteer for the countryside, and the quotas he set for each ministry; MAAG's review of the 20,000 men.
- Thailand: the deferral of the fuel money, Defense's reclama, and defense support raised to $19.5 million.
- Cambodia: Lon Nol's visit postponed again. Korea: the Korean item placed fifth on the First Committee's agenda.
- Europe: the Germans reaffirm their stand on the Rome Treaty; de Gaulle's proposals are changed.
- Lebanon: the aid agency's forecast, earlier in the year, of closing the aid mission.
- Israel: the two Arab papers' stories on enlarging the Conciliation Commission.
- Algeria: Bourguiba's decision, as Satterthwaite reads it, to tie Tunisia's fortunes to the Algerians'.
- Africa:
  - Houphouet tells the Embassy privately of his aim.
  - The Embassy reports Soviet visitors due in the Ivory Coast.
  - Three of Tubman's complaints: the survey team's report, the Guinea arms request and the Export-Import Bank road bid. Each carries "Check: the day, which may be before 1960."
- Hungary: the police cancel Kádár's boat trip; Kádár visits Grant's Tomb; Khrushchev ignores Kádár at a reception; Tito's boat ride, as Kádár heard of it.
- Nicaragua: the shooting of a policeman, and the plot uncovered.
- Afghanistan: telegram 330 of Oct. 24 sending the letter to Kabul. A `primary` from doc. 177 was put on patch -10-5's `cal.1960-10-17.south-asia`, Maiwandwal's delivery of the King's letter.

## Items the audit gives a ground for: R1, or already entered

- R1: events before Jan. 1, 1960. These are the SOFA negotiations of 1955–59 (doc. 358), Nhu's work with the unions in 1956–58, Tubman's grievances over the First World War and lend-lease, Johnson's letter to Sarit of Nov. 7, 1959, and Kádár's visit to China.
- Already in the tree:
  - Zhou Enlai's nuclear-free-zone message (`cal.1960-07-30.china`) and the Foreign Ministry statement of Sept. 13 (`cal.1960-09-13.china`), now linked from the Beam–Wang meeting.
  - The Red Flag article (`cal.1960-10-31.china-leadership-3`) and the Chinese delegation's arrival in Moscow (`cal.1960-11-05.soviet-union`), linked from Cabell's briefing.
  - Durbrow's suggestions of Oct. 14 (`cal.1960-10-14.vietnam`).
  - Kádár's voyage on the Baltika (`cal.1960-09-19.soviet-union`) and the restriction to Manhattan (`cal.1960-09-16.soviet-union-un-3`).
  - Unger's letter of July 1 (July 1960).
- The periodic meetings of the Six's heads of state are a term of de Gaulle's changed proposals and are already entered in that entry's line (`cal.1960-10-20.european-community-3` in this patch). Hammarskjöld's request, at the meeting of Oct. 21, for another meeting soon is entered in that meeting's line, which now ends with it.

## Ops on entries only another open patch adds (they wait in `inbox/deferred.yaml` until that patch merges)

- On patch -10-5:
  - `cal.1960-10-15.congo-19`: `primary`, `add-words`, `names`, `check` (Ndele).
  - `cal.1960-10-08.congo-3`: `primary` (the "stiff letter").
  - `cal.1960-10-15.congo-4`: `primary`.
  - `cal.1960-10-16.laos-10`: `primary` and `add-words`.
  - `cal.1960-10-17.south-asia`: `primary`.
  - The reader's three `primary` ops on `cal.1960-10-16.congo`, `cal.1960-10-17.congo-2` and `cal.1960-10-12.south-asia-2`.
- On patch -10-3: `cal.1960-10-11.congo-7`, a `primary` and a `check`.
- Ops on entries already in the tree, which patch-check tested: `cal.1960-09-29.congo-5` (`primary`, `check`) and `cal.1960-10-27.laos` (`check`).

## Duplicates

- Patch -10-4's audit struck its own Hassan–Penfield entry and adds to this patch's `cal.1960-10-12.africa-algeria-morocco` instead. I had begun to strike this one the other way. I restored it, rewrote it as the meeting with Penfield (with Hassan's words on Lumumba and Kasavubu), and kept its claim, so the -10-4 ops have their target. The merge must apply this patch before -10-4's ops on it. Patch -10-4 also leaves to the merger a `follows` from its `cal.1960-10-12.africa-algeria-morocco-3` to this entry.
- Patch -10-3's audit holds that its `cal.1960-10-05.africa` (the new posts) and this patch's `cal.1960-10-05.africa-3` (Henderson to see Tubman) are two parts of one meeting. I kept both, as that audit asks. The merger may make one the parent of the other.
- Patch -10-7's audit flags its `cal.1960-10-22.laos-5` (Souvanna announces the Pathet Lao accept civil control restored in Sam Neua) as possibly the same event as this patch's `cal.1960-10-20.laos-3` (an official report that the Pathet Lao agree to withdraw from Sam Neua). I agree they are probably one acceptance. Keep this patch's entry, which gives the earlier bound, and fold -10-7's in with `./bib combine` at the merge.
- Patch -10-4's `cal.1960-10-20.latin-america-3` (Argentina) is an item of the same 464th NSC meeting as this patch's `cal.1960-10-20.transition-and-staff-nsc`. The merger should make it a part (`part_of`).
- Every "a duplicate of" and "one event?" flag patch-check prints for this patch is distinct: `--take keep`. They are separate acts of one day: the many Congo acts of Oct. 15, 19, 20 and 21; the Laos and Vietnam acts of Oct. 18–20; the Kádár items; the four Nov. 7 China items; the Thai, Korean, Lebanese and Ivory Coast acts. None is a true duplicate. The tree entries they are flagged against were each read and differ: `cal.1960-10-19.laos` (NLHX's six points), `cal.1960-10-19.vietnam` (message 658), `cal.1960-10-20.africa` (the U.N. Africa resolution), `cal.1960-10-21.comecon` (Wharton), `cal.1960-10-24.south-asia` (the Bajaur despatch), `cal.1960-11-15.latin-america` (the ARA draft) and `cal.1960.vietnam` (Madame Nhu's account).

## What waits, and on what

- The deferred ops above wait for patches -10-5 and -10-3 to merge.
- The `combine` with -10-7's Sam Neua entry, the `part_of` for -10-4's Argentina item and the `follows` from -10-4's Pentagon meeting all wait for the merger.
- Not tagged, because the register has no full name and a bare surname would make a doubtful row: Ambassador-designate Chung (Korea), and Professor Higgins (Lebanon), who is named in the Gemayel line. The register rows `welbeck`, `nussbaumer` and `kandolo`, which the reader appended, are bare surnames. Patch -10-5 also uses `welbeck`, so I left them as they are.
- Line ids 10-19 sit on Oct. 18 for the reader's Saigon entries (`cal.1960-10-19.vietnam-2` to `-6`), and `cal.1960-10-19.soviet-union` is dated Oct. 21. They were claimed that way and are left unchanged.
- Run `tools/times/day_order.py` on Oct. 18–22 after the merge. The order was set by `follows` or times only where the record shows it.

## R0

Nothing in this audit's brief, in the reader's brief or in the reader's note narrows what is an entry. Nothing was disregarded under R0.
