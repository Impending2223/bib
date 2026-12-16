# Audit of run small-readings-y25 (Opus, Dec. 16, 2026)

Patch `inbox/2026-12-10-small-readings-y25.yaml` and held file `inbox/held/2026-12-10-small-readings-y25-held.yaml`, mended in place. `patch-check`: 0 errors on both. The main patch's warnings are "one event?" and "a duplicate of ...?" notices on same-day, same-thread entries; each new entry is a different act from those it names. The main patch now holds 193 new entries (the reader's 136 and 57 new; 2 of the reader's ids changed date: `cal.1960-05-20.laos-6` is now `cal.1960-05-23.laos-2`, and the reader's text of `cal.1960-08-13.laos-11` moved to `cal.1960-08-14.laos-9`), a `place-key` op (Santpoort), and the additive ops on tree entries. Every new id is claimed in the ledger by this patch, and only those.

Since the reader's run, Y9 has merged, so its ids now resolve; links to Y22 ids not yet in the tree were taken out of `cal.1960-08-30.laos-13` and `cal.1960-08-31.laos-13`.

## What was read

- Every assigned page, as a page image: the Royal Library's Hammarskjöld papers, box 559, file 5, pp. 16–57 and 63–67; file 4, pp. 69–149 and 163–211. None is left unread.
- The tree, the ledger and the Y9, Y17 and Y22 patches for each day and entry the patch touches.
- `rules/content.md`; `rules/briefs/auditor.md`; `notes/guide/reading-a-copy.md`; `tools/bib/dayorder.py` and `tools/bib/addops.py` for the fields and ops.

## Faults, by kind

### C2, misread or written from memory (21)

- `cal.1960-08-10.laos-6` (file 5 p. 20): "How true of Laos, he hopes he is right" misrenders the cable; now quoted: "How truly Laos --- I hope I am right."
- `cal.1960-08-10.laos-9` (p. 22): Bong Souvannavong leads the National Union party and Viravong is his son; "Prince Souk Bovavong(s), deputy" is a deputy, not "a deputy of"; Col. Oudone Sananikone is "on RLG liaison committee to the SC subcommittee".
- `cal.1960-08-11.laos-10` (p. 25): Ouane "was asked to make the journey" and accepted "to gain better understanding".
- add-words on `cal.1960-01-04.laos-6` (file 4 p. 146): the 10 a.m. word interrupted the four-power diplomats' meeting, not the audience. Rewritten.
- check on `cal.1960-01-04.laos-6`: restated from cable 20 (p. 142), the SEATO sentence put by the French Ambassador only.
- primary on `cal.1960-01-04.laos-17` (p. 147): UNGVA 3 is Tuomioja's, from Geneva, not Heurtematte's and Jakhelln's.
- `cal.1960-01-12.laos-6`: its Check named Nhouy Abhay from memory; now a Check pointing to `cal.1960-01-11.laos-4`.
- `cal.1960-06-07.laos` (p. 112): the cable is no. 223, not 225; the "two cables bear no. 225" sentence and the matching Check on `cal.1960-06-07.laos-2` are gone.
- `cal.1960-06-09.laos` (p. 110): the editorial's author is ".... Sananikone", the first name not deciphered; "Phoui" is not on the page.
- `cal.1960-06-11.laos-2` (p. 109): "mon collègue" is Zellweger's colleague, not the Secretary-General's.
- `cal.1960-08-18.laos-16` (p. 86): the cable reads "Further our 320", not 326; cables 284 and 287 are the Secretary-General's, not Zellweger's.
- `cal.1960-08-31.laos-13` (p. 72): Souvanna Phouma's return the next morning is Kong Le's word, not a fact.
- `cal.1960-08-14.laos-8` (p. 93): "Kong Le's brother" rests on garbled words ("talk capt brother of kivd"); now hedged, with a Check.
- `cal.1960-08-20.laos-7` (p. 83): the note verbale is the Foreign Ministry's, not the Minister's.
- `cal.1960-08-19.laos-10` (pp. 86–87): the communiqué is one that "will indicate", not one issued; the chief reason for choosing Zellweger (the military could least refuse him, being without bias) was missing, and is now in the note.
- `cal.1960-05-20.laos-5` (p. 119): the cable itself dates the audience "le 20 mai"; the note said it was dated by reference to a letter.
- `cal.1960-01-08.laos-22` (p. 207): Leuam Rajasombath, not "Leaum Rajosombat".
- check on `cal.1960-06-03.laos` (p. 116): two absent deputies also took no part in the vote.
- `cal.1960-05-10.united-nations-3` (p. 121): the cable's hour is 1110, not 1102.
- `cal.1960-06-17.laos` (p. 182): the cable spells the name "Duvernois"; noted.
- held primary on `cal.1960-09-11.laos-5` (p. 71): gave the hour received as 1111 (the page: 1119Z) and repeated the cite Y22 already gives. Struck.

### C24, a cite that does not support what it is cited for (4)

- held primary on `cal.1960-09-15.laos-6`: "The first page of cable 386 is file p. 67" adds nothing to Y22's cite of pp. 67–69. Struck.
- `cal.1960-08-11.laos-14`: cited p. 97 (cable 301) for cable 299; the passage is on p. 98.
- `cal.1960-08-10.laos-10`: cited pp. 96–98; p. 98 is cable 299. Now pp. 96–97.
- `cal.1960-08-15.united-nations`: cited pp. 175–176 for one cable; p. 176 is a second cable, now its own entry.

### C7, more than one act in an entry (19 entries split)

- `cal.1960-08-12.laos-11`: the 1500 broadcast from Luang Prabang is `cal.1960-08-12.laos-14`.
- `cal.1960-08-18.laos-11`: the morning leaflets are `cal.1960-08-18.laos-18`; Kong Le's release of political prisoners, before the Cabinet list, `cal.1960-08-16.laos-14`; his 80 arrests, `cal.1960-08-18.laos-19`.
- `cal.1960-08-16.congo-4` (file 5 pp. 42–46): Bunche's protest, his talk with Kamitatu and the afternoon briefing are `cal.1960-08-16.congo-5`, `-6`, `-7`.
- `cal.1960-01-07.laos-17`: Cordier's own comment in cable 51 (p. 203) is `cal.1960-01-11.laos-6`.
- `cal.1960-01-09.laos-4`: Cordier's cable 14 to Tuomioja (p. 205) is `cal.1960-01-09.laos-6`.
- `cal.1960-08-09.laos-19`: the five ministers' flight to Thailand is `cal.1960-08-09.laos-21`.
- `cal.1960-08-11.laos-13`: Kong Le's offer to Souvanna Phouma and his appeal to the deputies on Aug. 9 are `cal.1960-08-09.laos-22`, `-23`.
- `cal.1960-08-11.laos-14`: two cables and three acts. It keeps the British Ambassador's telegram; the French Ambassador's is `cal.1960-08-11.laos-17`, the SEATO news (cable 295, Aug. 10) `cal.1960-08-10.laos-12`.
- `cal.1960-08-11.laos-15`: Zellweger's reading of the Executive Committee, written Aug. 10, is `cal.1960-08-10.laos-13`; the id keeps Souvanna Phouma's leaflet of the morning of Aug. 11.
- `cal.1960-08-13.laos-11`: Souvanna Phouma's talk with the U.S. Ambassador "this a.m." of Aug. 14 is `cal.1960-08-14.laos-9`, the Ambassador's report of what the Government asks `cal.1960-08-14.laos-10`; the id now holds the British Ambassador's word of the 13th (p. 92).
- `cal.1960-08-15.united-nations`: the per diem cable is `cal.1960-08-15.united-nations-2`.
- `cal.1960-08-16.laos-13`: the 4 a.m. reply to Phoumi is `cal.1960-08-17.laos-27`; the troops leaving Luang Prabang, `cal.1960-08-17.laos-28`.
- `cal.1960-08-18.laos-13`: Kong Le's assent on Boun Pone is `cal.1960-08-18.laos-20`; Somsanith's letter, `cal.1960-08-18.laos-21`.
- `cal.1960-08-18.laos-16`: Falaize's 1800 call on Souvanna Phouma is `cal.1960-08-18.laos-22`.
- `cal.1960-08-19.laos-10`: the 1400 departure and the Thai withdrawal are `cal.1960-08-19.laos-14`; the U.S. First Secretary's wire, `cal.1960-08-19.laos-15`.
- `cal.1960-08-19.laos-13`: Souvanna Phouma's telegram of the morning of Aug. 20 is `cal.1960-08-20.laos-9`.
- `cal.1960-08-29.laos-4`: the evening offer of Aug. 28 is `cal.1960-08-28.laos-7`; Sisouk's telegram, `cal.1960-08-28.laos-8`.
- `cal.1960-09-05.laos-5`: Phoumi's word on Vientiane is `cal.1960-09-02.laos-6`; Zellweger's summary is no longer in `c`.
- held add-words on `cal.1960-09-14.laos-9`: the Secretary-General's cable of Sept. 13 (p. 163) went into another day's entry; it is `cal.1960-09-13.laos-6` in the main patch.

### C14, fields and the day's order (33, and 25 links of another day)

- Place: `cal.1960-08-10.laos-5` (Santpoort, a new gazetteer key; time 09:25Z from the filing hour); `cal.1960-01-05.laos-16` (Washington, with a Check); `cal.1960-08-28.laos-6` (`samneua`, and "By Aug. 28").
- Placeholder or loose times for exact hours: `cal.1960-08-17.laos-21`, `-22` (11:05Z and 11:10Z, now the 1800 broadcast, 11:00Z); `cal.1960-01-09.laos-3` (01:00Z approx, now a morning range); `cal.1960-08-15.laos-19` ("at 1700" is exact).
- Hours or parts of the day left unset: `cal.1960-01-04.laos-22` (luncheon), `-23` (dinner), `cal.1960-01-10.laos-4`, `cal.1960-01-12.laos-6` (afternoon), `cal.1960-05-05.laos-3`, `cal.1960-06-07.laos` (morning), `cal.1960-09-08.thailand` (evening), `cal.1960-08-14.laos-8` (1100), `cal.1960-08-17.laos-25` (lunch), `cal.1960-08-17.laos-26` (1600), `cal.1960-08-18.laos-11`, `-13` (morning), `cal.1960-08-18.laos-16` (1700), `cal.1960-08-19.laos-10` (1000), `cal.1960-08-20.laos-7` (evening), `cal.1960-08-11.laos-15` (morning).
- Dates: `cal.1960-08-11.laos-14` and `cal.1960-08-29.laos-4` (a span against a single date, patch-check errors); `cal.1960-08-13.laos-11` (the talk was Aug. 14); `cal.1960-08-11.laos-15` (the radio announcement was Aug. 10); `cal.1960-05-20.laos-6` (now "By May 23", `cal.1960-05-23.laos-2`); "By" dates for reports: `cal.1960-09-10.laos-9`, `cal.1960-08-12.laos-13`, `cal.1960-08-18.laos-14`, `cal.1960-08-30.laos-13`, `cal.1960-08-31.laos-13`; `cal.1960-08-19.laos-13` (Aug. 19 only).
- Order: Aug. 15 put by cable 310 as Souvanna Phouma's announcement (`cal.1960-08-15.laos-17`), Oun's report (`-16`), Oun's election (`-18`).
- Links to an entry of another day (a day-order error each), taken out, the "See" kept: `cal.1960-01-09.laos-4`, `cal.1960-01-11.laos-5`, `cal.1960-01-18.laos-6`, `cal.1960-02-02.laos-9`, `cal.1960-02-03.laos-2`, `cal.1960-02-29.united-nations-3`, `cal.1960-04-11.united-nations-6`, `cal.1960-05-07.laos`, `cal.1960-05-10.united-nations-3`, `cal.1960-05-25.united-nations`, `cal.1960-06-09.laos`, `cal.1960-06-10.laos-2`, `cal.1960-06-29.laos`, `cal.1960-08-11.laos-13`, `cal.1960-08-13.laos-7`, `cal.1960-08-14.laos-7` (now after `cal.1960-08-14.laos-9`), `cal.1960-08-14.united-nations`, `cal.1960-08-15.united-nations`, `cal.1960-08-16.congo-4`, `cal.1960-08-17.laos-23`, `cal.1960-08-17.laos-25` (now after `cal.1960-08-17.laos-27`), `cal.1960-08-18.laos-13`, `cal.1960-08-18.laos-15`, `cal.1960-08-26.laos-5`, `cal.1960-09-10.laos-9`.
- New links within a day: `cal.1960-08-19.laos-11` after `-14` (the flight after the departure); `cal.1960-08-18.laos-22` after `-16`; `cal.1960-08-19.laos-14` after `-10`.

### C5, acts the reader did not enter (28 entries: 27 new ids, and `cal.1960-08-13.laos-11` given new matter; C9 gives no ground for any)

- File 5 p. 32, cable 306: the AFP dispatches `cal.1960-08-11.laos-16`, `cal.1960-08-12.laos-15`, `-17`, and Ouane's message of the morning of Aug. 12, `cal.1960-08-12.laos-16`. A held Check on Y9's `cal.1960-08-13.laos-4`: the second dispatch is the retaking of Vientiane, not Soviet assistance.
- File 4, Jan.–July: Gassouin's departure and the new dean (p. 146), `cal.1960-01-09.laos-7`; cable 23's other paragraphs (p. 140), `cal.1960-01-06.united-nations-3` to `-6`; Jakhelln's cable 25 (p. 138), `cal.1960-01-09.laos-5`; Cordier's talk with the Under-Secretary (p. 201), `cal.1960-01-16.united-nations-2`; Hogarth (pp. 132, 200), `cal.1960-01-28.united-nations-3`, `-4`; the RPL leaders (p. 122), `cal.1960-05-07.laos-7`; the neutrality editorial (p. 110), `cal.1960-06-09.laos-2`; the planned Geneva talk with Khoman (p. 178), `cal.1960-07-16.cambodia`; Lemieux's leave (p. 114), `cal.1960-06-08.united-nations`; Granger's notice (p. 117), `cal.1960-06-01.united-nations-2`; Engers to Gaillard (p. 180), `cal.1960-06-20.united-nations-7`.
- File 4, Aug.–Sept.: Ouane's eight battalions (p. 101), `cal.1960-08-10.laos-11`; p. 92, `cal.1960-08-13.laos-11`, `cal.1960-08-14.laos-11` to `-14`; the U.S. evacuation for the flood (p. 87), `cal.1960-08-19.laos-16`; Zellweger's pouch report of Sept. 9 (p. 69), `cal.1960-09-09.laos-8`.

### C8 and C17, the record's substance and the cite's matter in `c` (15)

- C17: `cal.1960-08-09.laos-17` (p. 103, the continuation of cable 292, unread by the reader; its Check said the end was not received); add-words on `cal.1960-01-08.laos-7` (cable 23, the King's audience), `cal.1960-01-10.laos-2` (cable 32, Kou Abhay's address), `cal.1960-06-03.laos-2` (cable 222, the declaration, in place of a bare primary), `cal.1960-08-16.laos-2` (Khamsing's ministry is Public Works as well; programme points; cable 318's identifications; a `names` op); `on:` for the primaries on `cal.1960-01-04.laos-10` and `cal.1960-01-06.laos-12`.
- C8: `cal.1960-08-16.laos-10` (the unit commanders' collaboration), `cal.1960-08-16.laos-11` (Ounheuan's record), `cal.1960-08-20.laos-6` (the Palace Secretary-General's personal views; cable 332's "ce matin"), `cal.1960-01-16.laos-5` (whose idea the tour was; de Seynes), `cal.1960-08-13.united-nations` ("should trouble occur"), `cal.1960-08-14.laos-7` (Souvanna Phouma's answer), `cal.1960-08-09.laos-19` (the delegation's mission and its head), `cal.1960-08-10.laos-10` (whose account; Ouane's return announced).

### Names

Seventeen name tags the warnings showed missing, added with the name to "Names:".

## The reader's "Passed over" rows (C1, C9)

- Entered, the ground not one C9 gives: "staff matters" (Jakhelln, Hogarth, Granger, Lemieux, Engers to Gaillard); "only the Laos paragraph is entered" (cable 23); the transmittal on p. 163 (an instruction to U Nyun, not a covering note). Disregarded under C1.
- Wrong rows: p. 132 is Gaillard's Jan. 28 cable on Hogarth, not a Jakhelln cable of Jan. 25; the rows for pp. 129, 133 and 127 pass over what `cal.1960-02-29.united-nations-3`, `cal.1960-01-18.laos-6` and `cal.1960-04-11.united-nations-6` enter.
- Kept: pp. 165–168, which Y22 cites at these pages; the second copies of cables entered; p. 164 forwards Khoman's reply (a held Check on Y17's `cal.1960-09-13.thailand`: the forwarding cable is dated Sept. 12, "Have today received").
- `python3 tools/daybook/leaveouts.py` on the reader's note and on this one: 0 lines.

## For the merger

- The held file waits for Y17 and Y22, whose entries it cites.
- Leads left as the reader gave them: the Secretary-General's cables 284 and 287 and Zellweger's 326 and 349 are referred to and are not in these pages.
