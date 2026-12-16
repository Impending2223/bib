# Small readings, part w3: the audit (Dec. 10, 2026; Opus)

Patch `inbox/2026-12-10-small-readings-w3.yaml`, corrected in place. `./bib patch-check` gives 0 errors. The warnings left are the merge's duplicate flags on new entries of busy days (all distinct: take `keep`), the "one event?" notes for the same days, and the edit's "sets only n" (it must stay an edit, as below). The patch now holds 91 adds, each claimed in the ledger.

## R0

I worked under R0 whole. One rule of the owner's limited what I wrote myself: an item the Sonnet reader missed goes to a Sonnet reader first (CLAUDE.md, the owner, Nov. 28, 2026). So the dated items the reader passed over on its pages are listed below as waiting, not entered by me. What I split or moved came from words the reader had already put in a line or a Check. Nothing else was disregarded.

## What I read again

- *Keesing's*, 17978–80, the Stanford copy, as page images and text. The copy is OCR text drawn in fonts; the clipped margins cannot be recovered from it.
- Hansard, HL Deb 19 Dec 1960, vol. 227, cols. 692–95, whole.
- *Waging Peace*, 526, 527 and 530, the Drive copy (file page less 70).
- The Senate staff report, the Internet Archive's CIA copy: the foreword, 7–9, and the last page.
- Jackson, vol. 3, 36–37 and Appendix B, 155–60; notes 66–93 (152–54). Vol. 4, ch. 4, 77–90 and notes 46–52. Both from the Internet Archive's text of the scans.
- FRUS 1961–63, X–XII, microfiche supplement, docs. 265 and 278D.

## The points the brief named

1. **The Laos entries, against the tree and the other patches.** No y7, y9, y11 or x4 entry falls from Dec. 1960 to Mar. 1961, and there is no y10 patch. Three adds were the tree's events and are folded (the add dropped, its ledger claim released, *Keesing's* cited on the tree's entry):
   - Eisenhower's last press conference on the Commission (Jan. 18) is the tree's `cal.1961-01-18.transition-and-staff-3`, which already has the sentence. A `cite` with `on:` that sentence.
   - Sihanouk's 14-State proposal (Jan. 2) is the tree's `cal.1961-01-01.vietnam-diplomacy` (Guan, 174). A `cite`, an `add-words` giving the 14 States, and a Check: *Keesing's* dates it Jan. 2, and its list names 13 (it leaves out China). The British reply, the *Times* report and the favorable replies now point to that entry.
   - Pou Khoun abandoned (Mar. 9) is the tree's `cal.1961-03-07.laos-3` ("Xala Phukhun", Mar. 7). A `cite` and a Check on the day.
2. **The favorable replies** (`cal.1961-01.laos-10`) were six acts in one line. Three are the tree's: Hồ Chí Minh (`cal.1961-01-06.vietnam-diplomacy`), Khrushchev (`cal.1961-01-07.laos-4`), Zhou Enlai (`cal.1961-01-14.china-leadership-2`); each takes a cite. laos-10 is now France alone; Poland (`cal.1961-01.laos-12`) and Burma (`-13`) have their own entries.
3. **One act to an entry (R17), and ruling 114 as amended Dec. 10.**
   - Home in the Lords (Dec. 19): the sitting is now the parent, `cal.1960-12-19.laos-7` (2:47 p.m., Hansard's time; Alexander of Hillsborough's question). Home's statement (`laos-5`, rewritten from Hansard: the Army has taken Vientiane, the parliament's vote against Souvanna, the King's designation of Boun Oum) and each speech after it are subentries, `part_of` the parent, in order by `follows`: Alexander (`-8`), Rea at 2:51 (`-9`), Home (`-10`), Shepherd (`-11`), Home (`-12`), Ogmore (`-13`), Home (`-14`), Alexander and Home on a Private Notice Question (`-15`). Hansard, cols. 692–95.
   - The Phnom Penh talks: `cal.1961-03-09.laos-3` is now the arrival and the talks, Mar. 9. The joint statement of Mar. 10 is its own entry, `cal.1961-03-10.laos-3` (a subentry cannot take another day). The State Department's welcome now points to it.
   - Feb. 25–26: the line said Souvanna was "back from" his tour; *Keesing's* (17980) has the talks during it. Now three: the tour (`cal.1961-02.laos-5`, "Feb., the last week"), the talks (`cal.1961-02-25.laos`, the parent) and the joint statement (`cal.1961-02-25.laos-2`, a subentry, with "Check: the day").
   - James (Jan. 7): India's position and the proposal to accredit the Commission to the King are a new entry, `cal.1961-01.laos-14` ("Jan., after the 7th"). The Government that proposed it is cut at the margin; the line says "India's by the sense" and a Check says so.
   - Mar. 15: Souvanna's statement stays; his departure "later the same day" is `cal.1961-03-15.laos-2`, following it; Souphanouvong's message, reported as its cause, is `cal.1961-03-15.laos-3` ("By Mar. 15"), not a Check.
   - Kennedy's first press conference (Jan. 25): the Laos answer is now `part_of` the tree's `cal.1961-01-25.press-and-broadcasting`, which lacks Laos.
4. **Loose dates.** "Mar., early" (`cal.1961-03.laos-9`) takes `at: before 1961-03-01`, the rule's (it had the 9th), and its See to the dropped entry is gone. "Mar., first half" keeps the reader's `at`: a month's first half is the reader's to place (loose.py). The Montevideo newspapers had an invented "Mar. 2–3"; now "Mar., after the 2nd".
5. **The two scan limits.** The station of the Mar. 14 broadcast is cut in the copy and cannot be settled; the Check stays. In the Mar. 17 statement the cut word is the one after "unfriendly"; the line avoids it, so nothing needed settling. Two other clipped words now carry Checks: "free" before "nations" in the White Paper (the line now says "other nations") and the word after "too" in Fulbright's. *Keesing's* prints "Nong Et", not "Nong Het" as the reader's note says; the line keeps the series' Nong Het.
6. ***Waging Peace* 530, the Chile items.** The San Gregorio housing visit and the evening at the Plaza de la Moneda are already in the tree, `cal.1960-03-01.latin-america-trip-5` and `-6`, citing 529–30. "Outside my list" is no ground under R18. They wait for a Sonnet reader to hold the cites up against the page.
7. **The edit on `cal.1961-06-01.cuba-bay-of-pigs`.** Base 981c9822 is the tree's rev now. Doc. 265 is Dulles to Taylor, June 1, 1961, and gives "March 16, 1960"; the Check holds. `kind: correct` is right: it puts the record first, moves it out of "To check", and changes whose the date is. There is no additive op that removes a "To check", so it stays an edit.
8. **The witness rows.** Every vol. 3 edge matches its note, with two changes. Note 71 cites two items, so its edges are `152 n.71a` (the Survey) and `152 n.71b` (Bissell's Analysis). Note 86 gives Kirkpatrick to Barnes no date, so the row is now `x.undated.kirkpatrick-to-barnes-bound-with-the-survey`, `date: null`. The note-72 edge by number alone is right: the anchor is the note's page and number. Bissell's Analysis is FRUS doc. 278D, as the row says (the page title reads so). Note 88's Feb. 15, 1962 is borne out by the text. The vol. 4 edges match notes 46–52.
9. **The Senate staff report.** The foreword is signed Dec. 12, 1960; pp. 7–9 bear out the line. Gray's comments (155–60) bear out the line; I added Jackson's 36, where Gray, chairman of the Board, wrote them "at the time".
10. **The cards.** `w.jackson-allen-welsh-dulles-as-1973` (vol. 4) and `w.machinery-organizing-for-national-security` have no duplicate in `works/`. The vol. 4 id is odd (vol. 3 is 1973 too) but ids are permanent. The Senate card is in author-and-title form; the series' congressional reports (`w.sen-church-…`) are `kind: report` with the cite in `c:` and a link. I may not change `works/`; whoever keeps the cards may want to put it in that form.
11. **The people rows.** No needed row was lost. The reader was right that Doolittle and Balmer are held: `doolittle-james-h` by the APP name files, `balmer-jesmond-d` by the FRUS lists; a register row for either is refused as a second form. The four rows the reader added stand. Under ruling 172 I added four: `alexander-of-hillsborough`, `lord-rea`, `lord-shepherd`, `lord-ogmore`.
12. **The open items of part w.** A Drive title search found none of *Ike's Spies*, *Playa Girón*, Halperin or Ydígoras's book, and the inventories of Nov. 25 and Dec. 1 have none; *Six Crises* is there only in later printings. The Pfeiffer CIA files are closed. Each stays unreachable, as the reader said.

## Other changes

- *Waging Peace*: São Paulo's three entries take `place: sao-paulo`, with a `place-key` for it. The Montevideo motorcade follows the tear gas too ("the remaining traces"). The hospital is "in hospital at Rio" in the line; the note gives the book's "Miguel Conto" and a Check. The cite on `cal.1960-03-02.latin-america-trip` stays, its parenthetical saying what the page does not bear.
- Kubitschek's associates' later doubts (526–27) are not "not an entry": with Eisenhower's own view they are a Commentary gloss on `cal.1960-02-23.latin-america-trip-11`.
- Sandys (Jan. 11): the line gains "recognition" applying only to a regime, the King's name, and "a broader-based Government" (17979); the King is tagged.
- `cal.1961-01-01.laos-5` and `cal.1961-01-02.laos-6` pointed to the J-5 entry; now to the communiqué, `cal.1960-12-30.laos-4`.
- *New York Times* and *Pravda* in italics; Souvanna's remark is "frivolous and of no value".
- July 1, 1961: the line had Taylor wrong. Taylor had talked to all the Intelligence Board's members but the AEC and the FBI, and most favored moving the coordinator out (85). The meeting is now the parent; Dulles's answer (`cal.1961-07-01.intelligence-2`) and Taylor's statement (`-3`) are subentries.
- Gray's comments cite Jackson's 36 as well.

## What the merger must do

- Merge as it stands. Take `keep` on every duplicate flag of this patch: each was checked against its day.
- Append the commented edges in `inbox/witnesses/2026-12-10-small-readings-w3.yaml` to new files `sources/witnesses/by-work/jackson-allen-welsh-dulles-as.yaml` and `…-1973.yaml`, and the rows to their years.
- No combine or resolve is left from the reader.

## Waiting for a Sonnet reader

- Items on pages the reader read but did not enter:
  - *Keesing's* 17979: Phoumi's forces seize an aircraft linking the Seno base with the French mission at Vientiane, November 1960.
  - *Keesing's* 17980: Laotian and American intelligence sources say Soviet aircraft still supply munitions in the Plain of Jars, first half of March.
  - The Senate report's last page: a CIA routing slip to the Director says the study "is due for release 20 December". That answers the Dec. 12 entry's Check on the day the print was issued.
  - Jackson vol. 4, 84–85: the PBCFIA members resign with the change of administration (Jan. 20, 1961); Kirkpatrick's memorandum to Dulles on the PFIAB meeting of June 30–July 2 (n.50); the cite of 84 on `cal.1961-05-04.intelligence`, where Jackson names Taylor chairman and the line names Killian; Kennedy's decision "during the summer" to replace Dulles (85).
  - Jackson vol. 4, 78: McCone's announcement that the Deputy Director will run the Agency, and his request to Kirkpatrick, Carter, Schuyler and Coyne for reorganization suggestions ("shortly after" Nov. 29, 1961; Jackson calls Carter "the new DDCI").
- *Waging Peace* 529–30: the cites of `cal.1960-03-01.latin-america-trip-5` and `-6` against the page.
- Hansard: the Private Notice Question proposed for Wednesday, Dec. 21, 1960.
- The Public Papers texts of Eisenhower's Jan. 18 and Kennedy's Jan. 25, 1961 news conferences (behind "To check").
- FRUS X, doc. 108, for Jackson's note 76.
- `cal.1960-03-02.latin-america-trip` bundles several acts of Mar. 2–3 in one line; it needs splitting.
