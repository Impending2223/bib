# Audit of the FRUS reading of July 1–8, 1960

Patch audited and corrected in place: `inbox/2026-11-29-frus-1960-07a.yaml`. `./bib patch-check`: 0 errors, 218 warnings (Nov. 30, 2026). Not merged. Auditor: Claude (Opus), from `notes/briefs/frus-1960-07a-audit.md`.

## What was read

- All 52 documents of `notes/frus-reading/1960-07a.tsv`, whole, with their source notes and footnotes, from `sources/frus-text/1960-07.json.xz`.
- Records their notes name, where the series holds them: FRUS XII, doc. 291 (the NSC's 449th meeting, June 30), FRUS V, doc. 338 (López Mateos's letter, June 25), FRUS IV, doc. 201 (the NAC Deputies' report), FRUS XIV, doc. 109, n.2 (the State–JCS meeting of July 8), all from `sources/frus-text/1960-06.json.xz` and `1960-07.json.xz`.
- The Public Papers, `sources/ppp-text/PPP-1960-book1.json.xz`: the news conference of July 6 (item 222, pp. 552–62) and of Sept. 7 (item 284, pp. 677–78).
- The calendar's entries of every day the patch touches (`./bib find`, `./bib show`), the ledger, and the second reader's patch for July 9–15.

## Ops checked, changed, struck

- Checked: all 98 adds, the edit and add-words on `cal.1960-07-06.defense`, and the primary and Check on `cal.1960-09-07.south-asia`, each against its page.
- Held as written (or with small fixes of names, tags or places only): most of the reader's lines. The times and zones were right on every entry (Seoul +9, Caracas −4:30, Jakarta +7:30, as zoneinfo gives them).
- Changed in the line (the page bore out a different or fuller reading): the NAC meeting (field trips and repayment are case by case, not sent to the joint committee); Eisenhower and Carrillo Flores (the farewell meeting is Eisenhower's; the pay-raise veto, the decorations and the trip remarks added); Unger's letter (the three earlier figures named); Hare and Nkrumah (the night reception split out); the principals' meeting of July 6 (Dillon proposed the two-step plan; nothing was "agreed" on a date; the Persons call and the decision not to approach the Joint Committee added); Eisenhower's conference of July 7 (the Yucatán canal and Dillon on Cuba at the U.N. added); the NSC of July 7 (Eisenhower, not Nixon, proposed breaking with both countries at once); the State–JCS meeting of July 8 (the "Senate Majority Leader" is Mexico's, Sánchez Piedra; Smith's F.B.I. report added; `also: congo`); Ahmed and Jones (Black's words were Black's to Mueenuddin, two days before); Sparks and Betancourt (Deptel 1114's message added); Kennan and Tito (the call was Tito's initiative); Lukens (Dufour added; the Léopoldville events split out); the NSC of June 30 (rebuilt from doc. 291, the memorandum itself).
- Split (R17, R25b): Bell's memorandum and the staff paper's Part A of July 1; Ramsey's evening with Mann and his memorandum of July 6; the Matthews protest and the press notice; Khrushchev's July 6 warning and his July 4 and July 8 words; Italy's June 30 entry (the permission, the riots and outbreaks, the Christian Democrats' decision); Fanfani's government, the confidence vote and Zellerbach's telegram; Dillon's July 18 and July 19 in Yugoslavia, into the meeting, lunch, Pančevo, dinner, the drive to Zagreb and the flight to Paris; the McCone account of June 27 (Hickenlooper's warning and NUSUP 919 are entries of their own).
- Dates and threads: the Yemen entries moved to `middle-east-yemen`; the two Taiz reports dated "By July 3" and "By July 4". Italy's entries filed under the new `italy` thread and Yugoslavia's under `yugoslavia` (the owner, Nov. 29, 2026: "Do create threads for Yugoslavia and Italy."), with `europe-and-the-alliance` kept in `also:` for the Embassy reports and Dillon's tour.
- Forward pointers taken out ("See" a later entry) and replaced by pointers back; one `follows` struck (Vienna telegrams 58 and 61: the numbers alone give no order).
- The July 6 news conference: the reader's stub (`cal.1960-07-06.soviet-union-4`) rebuilt from the Papers as a subentry of a new parent, `cal.1960-07-06.press-and-broadcasting-2`, with subentries on Cuba and on testing.
- Struck: `cal.1960-07-09.testing` (the July 9 letter to Macmillan is the second reader's `cal.1960-07-09.testing-2`, from the letter itself; the drafting is added there by `add-words` and `names`); the `primary` and the Check on `cal.1960-09-07.south-asia` (the Papers, read, print the statement at 677–78, as the entry has it; the editorial note's 679–80 is the note's error, and the note only quotes the Papers).
- Added to entries already in: FRUS IX, doc. 327 as the record of Khrushchev's July 4 words (`cal.1960-07-04.soviet-union`); Dillon's account of Castro's speech of July 6 on the second reader's `cal.1960-07-06.cuba-3`, with a Check that it is the same speech; a `place-key` for Murree.
- The defense edit: base refreshed (6f9b4fba, unchanged); the add-words corrected ("might be told", "all be replaced", the 1947 remark).

## Added

97 new entries (98 claimed; one released). The chief: the June 30 NSC rebuilt; the news conference of July 6 and two subentries; the June 1–8 Foreign Ministers' report and the MRBM cables (June 1, 2, 3, 4, 8, 28, 30, July 1); the Byroade–Naim talks of May 24 and 28 and telegram 991; the Persons, Hood, Herter–Caccia, AEC, Wright and Hickenlooper items behind the July 6 meeting; Black and Mueenuddin, July 5, and the Indus talks' spring proposal; the Hungary despatches and events of March–June 1960 from Ackerson's notes; Dillon in Vienna, July 14–17, his speech and talks of July 15, and Raab's statement of July 13; Dillon in Yugoslavia, July 17–20; despatch 161 from Djakarta, Aug. 26; the State–Defense items of Spencer's enclosure; the Cyprus press of July 6 and 7.

## Duplicates

- With the second reader (July 9–15): the July 8 Vienna press conference is kept here (`cal.1960-07-08.berlin-and-vienna`) and struck there; the State–JCS meeting of July 8 is kept here (`cal.1960-07-08.cuba`), the second reader's `cal.1960-07-08.congo-2` struck there and its helicopter request added here by its own ops; the July 9 letter to Macmillan is kept there (`cal.1960-07-09.testing-2`) and struck here.
- No add duplicates an entry already in the tree: the Indus treaty, Italy's crisis after July 2, Dillon in Yugoslavia, the Iranian delegation, the NSC of June 30, the Joint Committee, the OCB appraisal, despatch 165 and Austria after July 8 have no entry in the tree. The tree's July 2 entry on the Genoa congress is pointed to, not repeated.
- The merge's duplicate flags (218 warnings) are all same-day entries of one thread; every one is a distinct event: settle each with `--take keep`. None is a true duplicate.

## Thailand

Not refiled, the Thailand thread not yet on main: `cal.1960-07-01.foreign-aid-3` (Unger to Sarit) and `cal.1960-07-08.foreign-aid` (Sarit's reply). Refile both under Thailand when it lands.

## What waits, and on what

- Cards: Robert Murphy, *Diplomat Among Warriors*, 409, and Mayrzedt and Hummer, eds., *20 Jahre*, are named in notes as text: neither has a card, and FRUS does not give the full title or the year, so no card was made from memory. Make both and change the two notes.
- Name entries: no name entry was found for G. Lewis Jones, Wailes, Matthews, Raab, Rountree, Hart, Reinhardt, Iliff, Mueenuddin, Gulhati, Hoegh, Waugh or Zellerbach; they are named in the lines and untagged where no key exists (`jones-g-lewis` is tagged on several entries, as the second reader also tags it; check that the key resolves).
- Records named and not read here: the Taiz, Tel Aviv, Bonn and Vienna telegrams the notes cite; NUSUP 919; the Bulletin's text of Dillon's Vienna speech (Aug. 8, 1960, 215–19); the memoranda of the Dillon–Kreisky and Dillon–Tito talks (FRUS X, pt. 2, docs. 163–168, for a later reader); the *New York Times* editorial on Cyprus of July 6.
- Leads (R50): the Department's release of Eisenhower's letter to Kubitschek (no day given); the OAS Council's vote of July 8 on Venezuela's request (the record says only that it was to be taken that afternoon).
- The day's order: links set where the lines or the pages show it (the reception after the talk, the cables in answer, the visits of July 18); the rest of each day's pairs have nothing on the pages read to order them.

## Disregarded under R0

The reader had passed over the Committee of Nine (June 6–24) as "a span too long", and Menshikov–Fulbright and other undated items as "undated": each is entered, dated by its report (R15a). Nothing in this audit's brief narrowed what is an entry.
