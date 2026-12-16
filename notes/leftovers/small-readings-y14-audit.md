# Small readings, part Y14: the audit

Auditor: Claude (Opus), Dec. 10, 2026. Patch audited and corrected in place: `inbox/2026-12-10-small-readings-y14.yaml`. Reader's note: `notes/leftovers/small-readings-y14.md`. Source: the Hammarskjöld papers on Laos, Royal Library, Stockholm, box 554 (HS L 179:87), read at `weburn.kb.se/handskrifter/554/004351554,70000NN.pdf`. Rulings applied: 114 as amended Dec. 10, 121, 172.

## What I checked

- I read again, as page images, every page the patch cites: 554/42 pp. 14 to 16; 554/49 pp. 18, 19, 22 and 23; 554/12 pp. 28, 73 and 76; 554/37 pp. 2, 35, 45 and 49. I also read 554/42's covering letter (pp. 3 to 5, as text), 554/43 pp. 12, 13 and 18, 554/49 p. 11, and 554/34 pp. 3 and 4, which bear on the same entries. I checked the reader's "nothing in the span" for 554/4 and 554/8 by a search of their text, and read 554/8 p. 41 (a cable of rhetoric with no dated act).
- `./bib patch-check` on the corrected patch: 0 errors, 8 warnings. The warnings are the usual "one event?" and "duplicate" flags on busy Laos days and years; each entry is its own act.
- R25c: I asked of each day the patch touches what goes after what; none of its entries answers or comes after another entry of its day, so no `follows` is set. The day-order tool timed out on this tree; I compared the days by `./bib ledger find` and `./bib find` instead.

## Changes, entry by entry

- `cal.1960-04-03.laos` (the elections due). The note had two slips. The *Lao Presse* is of Dec. 16, 1959, not Dec. 15 (the page head, and Tuomioja's letter, para. 6). The enclosure is no. 4 to Tuomioja's letter of Dec. 18, 1959, not to a letter of Jakhelln's of Dec. 16 (554/42 p. 5, signed Sakari Tuomioja). The third sentence ("the Government and the Assembly have agreed") had no source among the reader's cites; Tuomioja's letter of Dec. 18 shows Phoui and Pheng still disagreeing on Dec. 14 to 17. The *Lao Presse* of Dec. 22 (554/43 pp. 12 and 13) gives the act: on Dec. 18 the Assembly voted 29 to 10, 8 abstaining, that the deputies sit until the April elections, as the Government held. The line now says so, with that page cited. The 1965 term is the CDIN's reading, and the line now says whose. The forward link to Apr. 24 became words ("the calendar has them on Apr. 24"), since a note points back.
- `cal.1960-01-13.laos-4` (the special powers). Cable 252 is Jakhelln's, and the day of Jan. 13 comes from the Prime Minister's office's correction of Dec. 7 to Phoui's statement of Dec. 5, not from a "communiqué" of Phoui's. The line now says that. "Voted in January 1959" had no source; Phoui's address of Dec. 17 (554/43 p. 18) gives it, and is cited for it. Added a Check: Tuomioja's cable 258 of Dec. 14 (554/49 p. 11) has Phoui hold that the powers lapse "ipso facto" when the Assembly meets on Dec. 17, and Phoui tells the Assembly that day that he has agreed to cut them short. So the powers may not have run to Jan. 13.
- `cal.1960-02.laos-2` (the trial of Souphanouvong). The pinpoint was wrong: file p. 23 is cable 238; UNAFE 803 is file p. 22. The line now gives what the cable says: Khamphan Panya told Engers on Nov. 25, at a farewell luncheon, that the trial would be put off until February in view of Hammarskjöld's representations, and Tuomioja was told the same. As the Y12 audit advised, `when` is now "Feb., first week" with `at: before 1960-02-01` and `date` quoted. The week is from Tuomioja's letter of Dec. 4, para. 1 (554/34 p. 4), which I read and cite for it. Engers, Hammarskjöld and Tuomioja are named and tagged.
- `cal.1960.laos` (the census). The reader's entry held three acts: the census, the expert and the engineer. I split it (R17). `cal.1960.laos` keeps the sample agricultural census (para. 170, printed p. 46). The report is Tuomioja's, as the file's slip and the covering letter show; the cites now say so, with the printed pages.
- `cal.1960.laos-2`, new, claimed in the ledger: the U.N. technical assistance for 1960. Para. 99 (printed p. 32) has the programme provide an expert for the Commissariat du Plan; para. 147 (printed p. 42) has the Government ask the U.N. for a road engineer. The reader's line said the programme "is to bring" the engineer; the page says only that he was asked for. I kept the two posts in one entry, since the report treats them as one programme for one year.
- `cal.1961.laos-2` (the demographic census). `when` is now "1961, late" with `at: before 1961-09`, from "probably late in 1961" (para. 170).
- The `primary` on `cal.1960-01.south-asia` (Voroshilov). The item is the *Lao Presse* of Nov. 14, 1959, at F-2, not AFP: the page names no agency. It says Moscow has not confirmed New Delhi's reports of a visit about Jan. 26. The quotation is now the page's French, not an English rendering in quotation marks. The parenthetical limits the cite to the visit: the page gives neither "fifteen days" nor PTI. A `check` op adds the day.
- The `primary` on `cal.1960-01-19.europe-and-the-alliance-federal-republic` (Adenauer). The item is the *Lao Presse* of Nov. 14, at F-4, not AFP. The parenthetical limits it to the visit in January.
- `cal.1960-01.steel`: struck, and its ledger claim released. It recorded the Taylor board's report due by the start of January. The tree already has the report, on Jan. 6 (`cal.1960-01-06.steel`). The event is in the tree, so the page is cited there and its words added there (R17, R29, R43; the Y12 audit did the same with Tuomioja's return). So the page's words go into that entry by `add-words` (the board, its chair, Eisenhower's reconvening in November 1959 under ruling 121, Finnegan, and what it was to report on). The line said "strikers"; the page says the steelworkers, who were back at work under the Taft-Hartley order. Taylor (`taylor-george-w`) and Finnegan (`finnegan-joseph-f`, the hearings' Director of the Federal Mediation and Conciliation Service) are tagged by `names`. A `check` asks whether the "fact-finding committee" of the line is this board, and whether "W. Taylor" is George W. Taylor.

## Ops on entries of other open patches

- Y12's patch adds to three of Y14's ids. I kept all three ids.
- On `cal.1960-04-03.laos`, Y12's second `add-words` ("The Assembly votes on Dec. 18 to extend its mandate until these elections, Engers reports") repeats the sentence this audit put in the line from the *Lao Presse*. The merger should drop that one op from Y12's patch, or turn its record (Engers's memorandum of Dec. 22, 554/47 p. 3) into a `primary` with `on:` that sentence. Y12's other ops on the three ids do not repeat Y14's words.
- On `cal.1960-02.laos-2`, Y12's `add-words` cites Tuomioja's letter of Dec. 4 again for the Dec. 3 sentence. The note will show that letter twice, once for the week and once for those words. That is correct; nothing to do.

## For the merger

- Merge Y14 before Y12, so Y12's ops on Y14's ids apply without deferring.
- The duplicate flags on `cal.1960-01-13.laos-4`, `cal.1960.laos-2` and `cal.1961.laos-2` are distinct acts: `./bib resolve ID --take keep`.
- No combine is proposed.

## The items the reader passed over, judged under R18 and R50

- The NLRB vote (554/12 p. 28, *Lao Presse* Nov. 12, 1959): after the 60-day period, the Board has 15 days to hold a vote of the steelworkers on the companies' final offer. The page dates it, loosely, to January 1960. An entry, not a lead (R15, R50). Waiting for a Sonnet reader.
- Khrushchev's trip to France (554/12 p. 26): the item reports talks of Nov. 1959 on its preparation, and that Mme Khrushchev will go with him. The trip is in the tree (`cal.1960-03-23.europe-and-the-alliance-france`), so the item is a cite there, not a new entry (R43). Waiting for a Sonnet reader to cite it.
- Sihanouk's trip to Yugoslavia (554/12 p. 74, *Lao Presse* Nov. 14, 1959): "prochainement", with no date. Dated by its report it falls in late 1959, before the span (R1, R15a); a lead (R50) for its date in another source, since the tree does not hold the visit (R1).
- The Geneva talks (554/12 p. 24): experts' talks to open soon and last three or four weeks, from Nov. 1959. Dated by the report they fall in 1959 (R1).
- The U.S. Army officers of cable 238 (554/49 p. 23, Nov. 25, 1959): about 40 to be sent "very shortly". Dated by the report, 1959 (R1, R15a). A lead (R50) for their arrival, if it fell in 1960.
- ECAFE para. 143 (554/37 p. 45, printed p. 42): it is doubtful that the Nam Cadhin–Nam Hin Boun road section can be finished before the end of the 1960–61 dry season. A loosely dated act in the span: an entry. Waiting for a Sonnet reader.
- ECAFE para. 179 (554/37 p. 52): Tuomioja recommends that Hammarskjöld appoint a high-level personal representative. The recommendation is of Dec. 11, 1959 (R1). Under ruling 121 it should be named in the entry that recounts the appointment (Y12's `cal.1960-02.laos-4`, or Y7's `cal.1960-02-18.united-nations`). Waiting for a Sonnet reader to add it there.
- Ruling 121, the reader's last item: Katay's death of Dec. 29, Phoui's resignation offer of Dec. 30, and the flight of Heurtematte and Jakhelln to Pakse (cables 275, 281, 285 and 286 of 554/49). These are 1959 acts. They should be named in the January entries that recount them. The reader did not read those cables for that; waiting for a Sonnet reader.
- Also seen on a page the reader read: in UNAFE 803 (554/49 p. 22), Khamphan's word that the Assembly's term would be let expire and the Government would announce in early December elections in five or six months. A 1959 statement that bears on `cal.1960-04-03.laos` as a variant of the day. Waiting for a Sonnet reader to add it there.

## Waiting for a Sonnet reader (pages the reader left unread)

- 554/49 from file p. 31 to the end (cables of Nov. 16, 1959 and earlier). Its text shows trial items at file pp. 49, 50 and 67 ("once more postponed"), which bear on `cal.1960-02.laos-2`.
- 554/49, cables 275, 281, 285 and 286 (Dec. 28 to 31), read for ruling 121 against the entries of Jan. 1 to 3, 1960.
- 554/48 (the Security Council's *Official Records* supplement for Oct. to Dec. 1959), from p. 1. The Y12 audit found its printer's line dated December 1960, inside the span.
- 553/44 (292 pp.), from p. 1.

## For the session

- 554/4 (an account of Laos, its text searched) says the Assembly granted the special powers on Jan. 14, 1959. Y12's `primary` on `cal.1960-01-13.laos-4` says Jan. 12. Neither date is in Y14's line, which says only January.
- No register rows were added (ruling 172). I first added one for Joseph Finnegan; `patch-check` showed the key `finnegan-joseph-f` already held by the committee hearings, so I took the row out and used that key.
- Ruling 114: the patch's entries record no sitting with speeches. The Assembly's sitting of Dec. 17 to 23, 1959, with Phoui's address, is before the span.

## Disregarded under R0

- The reader's grounds "a lead" for the NLRB vote and ECAFE para. 143, and "no date" for Khrushchev's trip. R18 gives none of them.
- Nothing in my brief narrowed the work.
