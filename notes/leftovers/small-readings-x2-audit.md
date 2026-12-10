# Small readings, part x2: the audit (Dec. 10, 2026; Opus)

Patch `inbox/2026-12-10-small-readings-x2.yaml`, corrected in place: `./bib patch-check` gives 0 errors and 15 warnings. The warnings are "one event?" and duplicate flags on days that hold other entries of the same thread, and the three edits that set only `n`. I compared each flagged pair: none is a duplicate. No new id; no ledger claim added.

## R0

I worked under R0 whole. Nothing in the audit brief narrowed what I checked. Two things wait for a Sonnet reader because the reader did not read them; I did not enter them from my own reading (see the last section).

## What I read again

A/PV.995; A/C.1/SR.1137–39 and SR.1141–44; SR.1155, pp. 79–81; A/C.1/L.271 and L.271/Rev.1; A/4515 and Add.1; A/4585, pp. 1–4; A/4701, 4708, 4710 (pp. 1–3), 4716 and 4725; SR.1150, 59, and SR.1154, 77; S/4407, S/4412, S/4565 (p. 1), A/4581 (p. 1), A/4631 (p. 1); S/4611, S/4613 (p. 16), S/4618, S/4620 and S/4624 in the Council's Official Records; the *Yearbook of the United Nations 1960*, pp. 154–64 (U.N. Digital Library, record 860235; the printed page is the PDF page less 12). For the witnesses: Drea's notes 74 and 90 (archive.org, DTIC_ADA552481); Miller's notes 34 and 43 (the Drive copy); Pfeiffer, vol. III, the source notes of Parts V and VI and the pages 207, 221, 228, 244 and 249 (the Drive copy).

## The points the brief named

1. The vote on the third preambular paragraph stands. A/PV.995, 495, para. 346: adopted by roll-call, 55 to 15, with 25. The x audit's strike was wrong and x2 is right. Separate votes were asked only on that paragraph and on operative paragraph 1 (495, para. 344), so the reader's new Check on "the other preambular paragraphs" is settled and taken out.
2. The Africa debate did begin Mar. 23 (SR.1137, 3, para. 1, 10.55 a.m.). Every new Africa entry holds on its record. Corrections are listed below.
3. The Yearbook entries. I searched each day and the names. None is the same act as an entry in the tree. The July 18 notice is not the OAS Council's meeting of that day (`cal.1960-07-18.cuba-2`); the Aug. 29 transmission is not the San José vote (`cal.1960-08-28.cuba`); the Nov. 1 vote is not in the tree. The one duplicate in the patch is elsewhere: the refinery attack of Mar. 13 (below).
4. The Mar. 24 flight. The Check on `cal.1961-04-17.cuba-bay-of-pigs-13` stands. A/4701, 4708, 4710 and 4716 were all written before Mar. 24, so they could not report it. A/4725 is the U.S. pamphlet *Cuba*, circulated Apr. 6 (Kiselev, SR.1155, 80, para. 10; Roa, SR.1150, 57). Roa names no dates for his three flights (SR.1150, 59, paras. 11–12). I reworded x2's added Check to say this. The place still to look is Roa's other speeches, at the 1149th to 1153rd meetings.
5. The card. See "The card" below.
6. The witnesses. See "The witnesses" below.

## Changes made to the patch

- Mar. 13. x2's `cal.1961-03-13.cuba` told the attack on the Punta Gorda refinery. The tree already has that attack: `cal.1961-03-13.cuba-bay-of-pigs`, Teacup's raid on the Santiago refinery (Pfeiffer, III, 335–36). Ship, refinery, the 57 mm guns and the .50 caliber guns all match. So x2's entry is now Roa's letter only, with `follows:` the raid. It has no place and no time (the old range and band were the attack's), tagged `ok:fields-time` and `ok:fields-place`. The ledger's words for that id still describe the attack. The raid entry takes an `add-words` with Cuba's account (A/4708, 1) and a Check: Roa puts the attack at dawn on Mar. 13, and the tree has the night of Mar. 13–14.
- Apr. 21 (`cal.1961-04-21.cuba-bay-of-pigs-8`). Brucan: the sponsors voted against Mexico's draft "all but Chile" (para. 324). Alejos also read a report from Guatemala of a rising expected Apr. 26 to May 1 and unknown aircraft landing (para. 321). Tags for Santiso Gálvez, Brucan, Alejos, Sosa Rodríguez and Amadeo; their Check taken out. The base `9eb285f0` is current.
- Mar. 23. "Put forward by the United States" is not in SR.1137; it now cites A/4515, 1. Corea tagged (`corea-claude-stanley`). Hasan stays a Check.
- Mar. 24. Belaúnde tagged; Check taken out.
- Mar. 30. Gebre-Egzy did not simply reserve his position: he said the ten-Power draft (A/C.1/L.254), which Ethiopia sponsored, was not a disarmament proposal as such, and reserved his position in that respect; Adeel made the same reservation (SR.1141). Line reworded. Nesbitt, Adeel and Bérard tagged.
- Apr. 5. Sosa Rodríguez tagged. Herrarte stays a Check.
- Apr. 10. Fekini tagged on the Cuba entry. On the Korea entry, Thailand added to the supporters of the U.S. draft (SR.1143, 22, para. 42); Schürmann and Rossides tagged. Liu (China) left untagged: `f-t-liu` is another man.
- Apr. 11, Africa. Only Peal speaks of twenty-four African States (SR.1144, 25, para. 3); Wachuku does not. The line no longer says Wachuku spoke for twenty-four. "With no conditions" is now L.271's "no conditions prejudicial to political and economic sovereignty". Peal tagged. "Names:" moved ahead of "Check:".
- Apr. 11, Korea. Diallo Telli, Jha, Pazhwak, Rossides, Ben Aboud and Belaúnde tagged. Crowe left untagged: his name entry is for 1970–73.
- Apr. 12 (L.271/Rev.1). Draft A is unchanged. In draft B, paragraph 5 changes who convenes the Addis Ababa conference: UNESCO "in collaboration with" the Commission and the agencies, where L.271 had UNESCO and the Commission. Line reworded. The added sponsors are Guinea, Somalia and Togo; that part of the Check is settled.
- Nov. 22, 1960 (A/4585). Added the Economic Commission for Africa's mission to five Governments (p. 4).
- Mar. 17 (A/4710). Pages 1–3 give only "Chairman of the delegation of Guatemala". Alejos is named from A/4716, 2, where he signs as Chairman, and the note says so. Alejos and Unda Murillo tagged.
- Mar. 21 (A/4716). "O.A.S." is now "OAS". Guatemala expelled the Cuban exiles "who broke the rules of asylum", not exiles in general. Alejos named and tagged.
- The Yearbook pinpoints. July 18 and Aug. 29 are on p. 156, not 155–56. Oct. 25, Oct. 31 and Nov. 1 are on p. 159, not 158. The Aug. 29 entry adds the Declaration's other points (156). The cite on Oct. 25 is now an `add-words` with the Committee's vote, 12 to 3, with 5, which was not in the line.
- Roa, Correa, Herrera Báez and Ydígoras Fuentes tagged where the lines name them (July 22, July 27, Nov. 26, Dec. 6, Jan. 4–9). S/4611's pinpoint is now 15–16 (the signature is on 16). S/4618's broken pinpoint ("20–as printed there, 22") is now "as printed there, 20–22".

## The card

`w.nations-yearbook-of-the-united` is not in the house form. The id generator reads "United Nations" as a surname, so the id and the short form both come out as "Nations". The card's year, 1961, is right (© 1961, sales no. 61.I.1). The card is in local commit 8331a941, not yet pushed, and nothing in the tree cites it. I could not change `works/`. What it should be, on the model of the *Current Documents* cards: id `w.un-yearbook-1960`; no author; title 'Yearbook of the United Nations, 1960'; year '1961'; short '*Yearbook of the United Nations, 1960*'; aliases `[w.nations-yearbook-of-the-united]`, so this patch's links resolve. The session renames it before the merge.

## The witnesses (the merger's work; I could not change the witness file)

- Drea. The reader is right. The registry's edges `446 n.74b` and `450 n.90c` point to `x.1965-12-25.wheeler-bnk-1876-to-mcnamara-dec`, which neither note cites; the merger replaces both. Notes 74 and 90 read as the reader gives them. One fix to a new row: the editorial note at FRUS 1964–68, XIX, 1061–62 is doc. 541, on the vote of Nov. 22, 1967 (1062–63 runs into doc. 542, the resolution). The row `x.1967-11.frus-editorial-note-xix-1062-63` should be dated '1967-11-22'.
- Miller. Notes 43 and 34 read as the reader gives them; the edges hold.
- Pfeiffer, vol. III. The notes and their pages hold: 207 n.4, 221 n.22, 228 n.31 and 31a, 244 n.3, 249 n.7. One problem: page 221 also carries Pfeiffer's own notes 22a and 22b (378: the RAND cables of Jan. 7 and 10, 1961; the dispatch of Mar. 20, 1961). The reader's anchors `221 n.22a` and `n.22b` for the first two items of note 22 would read as those notes. The merger should anchor the five items of note 22 another way, for example `III, 221 n.22(a)` to `n.22(e)`, and keep `n.22a` and `n.22b` for Pfeiffer's own notes. 31a is Pfeiffer's own note, so `228 n.31a` is right as it stands. Part VI has no own note 3a or 7a, so 244 n.3a–c and 249 n.7a–b are right.

## For the merger

- The patch's edits carry current bases: `9eb285f0` (`cal.1961-04-21.cuba-bay-of-pigs-8`), `1cff8463` (`cal.1961-04-12.africa`), `8c0f84e1` (`cal.1961-04-13.africa`). No other patch in `inbox/` touches them.
- At the merge, settle each duplicate flag with `--take keep`: each pair is distinct.
- Rename the card first (above), or merge as it is and rename after; the alias keeps the links working either way.

## What waits for a Sonnet reader (not read by the reader; I made no first reading)

- S/4613, Official Records p. 17: the rest of Peru's letter of Jan. 4, its signer, and the enclosed communiqué. That page bears on `cal.1960-12-31.latin-america-peru-2` ("By Dec. 31", Check on the day), and on the Check on `cal.1961-01-04.united-nations`.
- A/4585, pp. 5–21; A/4710, pp. 4–7, with its signature; A/4581, pp. 2–4; A/4631, pp. 2–3; S/4565, pp. 2–7.
- A/C.1/L.271/Add.1 (one page, served in English).
- The LBJ call tel-00492, as the possible recording of Dec. 14, 1963 (`cal.1963-12-14.baker-2`).
- Roa's speeches at the 1149th to 1153rd meetings, for the flight of Mar. 24.
- A/C.1/SR.1157 (not found by the reader); the press items in the reader's note.
- Part g's Pfeiffer pages from the x audit: `cal.1960-03-08.cuba-bay-of-pigs-2`, `cal.1960-03-14.cuba-bay-of-pigs-2`, `cal.1960-03-15.cuba-bay-of-pigs-3`.
