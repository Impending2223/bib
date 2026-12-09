# Small readings, part L: the audit (Dec. 9, 2026, Opus)

The patch is `inbox/2026-12-09-small-readings-l.yaml`, corrected in place. `./bib patch-check`: 0 errors, 8 warnings. All 8 are "one event?" and duplicate flags on entries that are distinct (below). R0: I disregarded nothing in my brief. I went through R59 against the patch.

## What I read

- Pfeiffer, *Official History of the Bay of Pigs Operation*, vol. III, the Drive's PDF (408 pages, text layer). The printed page is the PDF page less 9 in the text (pp. 6–7, 46–53, 56, 77–79), and the PDF page less 19 in Part I's and Part II's source notes (pp. 348, 353, 354, 356). I checked the folios on each page.
- I read notes 12 (p. 348), 18 (p. 353) and 24–25 (p. 354) on the page images, not only the text layer. The copy is deleted.

## The session's points

1. **Each line against its note.** Each line now says only what the note and its page say. The days are the records' days. Note 18 does print "26 Jun 60" for King's memorandum (the image shows it), and June 26, 1960 was a Sunday. The Quesada entry stays "By Mar. 9", on the reader's reasoning, with its Check. "Made public: ... III (released 1998, under the JFK Act)" is right on all seven: every act was private, and no earlier printing is cited.
2. **Part H has not merged** (`./bib show cal.1960-02-18.cuba-bay-of-pigs`: no such entry). So I could add no "See" to H's entries; patch-check refuses a link to an entry not in the tree. My rulings on the pairs:
   - Scott, Feb. 3, 9:00–10:15 a.m.: its own event. Pfeiffer cites the memorandum for WH/4's direct dealings with Defense representatives "In addition to the Special Group" (47 n.*). So it is not H's Special Group meeting of Feb. 3. No "See" to H's entry is wanted.
   - Cheever, Feb. 4: its own event, a request to the DDS. No "See" to H's Feb. 3 entry is wanted. It keeps its "See" to the Scott entry, which carries the same note.
   - Esterline and King, Feb. 18, 11 a.m.: its own event. It is Esterline's talk with King. H's three entries of the day are King's own dealings with Perkins, Pawley and Holland, which the memorandum of the talk reports. The talk and those dealings share one bibliography, so after H lands the Esterline–King entry should point back to H's first entry of the day (below).
3. **The Gray entry and H's gloss on `cal.1960-03-17.cuba`.** H's gloss is the one that is wrong. Gray's beginning to keep memoranda after Mar. 17 is an act of its own, dated loosely by Gray's own account. Under R5, R7 and R15 that makes it an entry, with the account named (R24). R19b puts in the gloss what a source says later about an event. Gray's other sentences (he sought no copy of the Mar. 17 paper and took no notes at the meeting) are that kind of later recollection of the Mar. 17 meeting, so they stay in the gloss. His last sentence tells a different, later act, so it comes out of the gloss and stands as L's entry. The merger's edit is below.
4. **Doubles with I, J, K and M.** None. I searched I, J and K for Scott, Cheever, CINCLANT, Quesada, Gray's memoranda, the June 26 memorandum and the Jan. 27, 1961 memorandum. Part I has Quesada on Mar. 31, at a WH/4 meeting, which is a different act. M has no patch or ledger claim yet. The day's and month's entries in the tree and the ledger (`./bib ledger find`) hold none of these acts.

## What I changed in the patch

- Scott, Feb. 3 (`cal.1960-02-03.cuba-bay-of-pigs-2`): added to the line that Pfeiffer cites the memorandum for WH/4's direct dealings with Defense other than the Special Group (R33b; 47 n.*), and cited 47 n.* for it. I replaced the Check on "whether the hours are those of the Special Group's meeting" with a sentence saying the page sets these dealings apart from the Special Group.
- Cheever, Feb. 4: "(47 *)" now reads "(47 n.*)". Nothing else changed.
- Esterline and King, Feb. 18 (`-4`): the pinpoint "51 nn.24–25" is now "51 n.24, 52 n.25". The marker for note 25 is on p. 52. Note 24 reads "1100 hours" on the image, so the time stands (16:00Z).
- Quesada, by Mar. 9: the "See" pointed to `cal.1960-02-26.cuba`, which is Burke to Merchant. It now points to `cal.1960-02-26.cuba-2`, the Cabinet that put the FAA Administrator in charge, which is the entry the Check names. "56 *" is now "56 n.*".
- Gray, March after the 17th (`cal.1960-03.cuba-bay-of-pigs-4`): the line said "every meeting on the plan of Mar. 17". Gray's letter says "every meeting on that particular subject", after naming the Mar. 17 paper, so the line now says "on the subject of the paper of Mar. 17". It now says the account is Gray's own and later (R24). It adds what the letter says of Eisenhower's instruction to keep the Special Group's activities in the DCI's files only, and gives Gray's post (77 n.*).
- King, by June 26: the line now gives the meeting, with the memorandum's date, so that it agrees with "By June 26". It gains a "See" to the Scott entry, which carries the same note, and a Check on the month: note 18 prints "Jun", but beside records of Feb. 3 and 4, in the account of February (46–47).
- The memorandum of Jan. 27, 1961: the pinpoint "348 n.12" is now "7 n.12". The series cites a note by the page its marker is on, as H's audit did for every Pfeiffer note, and the marker is on p. 7; the note is printed on p. 348. I dropped the "See [[cal.1961-01-26.cuba]]". That entry is the CIA's paper on the invasion plan, a different event, and this memorandum is on WH Division's reporting of 1958. The Check now names the note's other two items, McLean and Hugh Thomas. It also names Wiecha, because the page gives the finding as his.
- The ledger claims are all used, with the same ids. I made no claims and dropped none.

## What the merger must do

- Merge the patch. Resolve the three duplicate flags with `--take keep`: `cal.1960-03-09.cuba-bay-of-pigs-2` (against `cal.1960-03-09.cuba`, King to the task force), `cal.1960-03.cuba-bay-of-pigs-4` (against the Lansdale entry), `cal.1961-01-27.cuba-bay-of-pigs` (against the Joint Chiefs' JCSM-44-61). The five "one event?" warnings are distinct acts too.
- After both H and L have landed:
  - On `cal.1960-02-18.cuba-bay-of-pigs-4` (Esterline and King), an `edit` of `n` (base from `./bib show`, kind: reword) putting "See [[cal.1960-02-18.cuba-bay-of-pigs]]." before "Names:".
  - On `cal.1960-03-17.cuba`, an `edit` of `gloss` (base from `./bib show`) that drops the last sentence of Gray's paragraph, "After it he began to make a memorandum of every meeting on the subject.", and leaves the rest of the paragraph and the gloss as they are. The act is now `cal.1960-03.cuba-bay-of-pigs-4`. A gloss on Mar. 17 does not point forward to it.
- The day's order (R25c): Esterline's talk at 11 a.m. and H's three dealings of King's on Feb. 18 are left with no `follows`. The pages give no order beyond the one memorandum that records them all; they may have been told during the talk. Scott's meeting (9:00–10:15) and H's Special Group of Feb. 3 (no hour) are left too, because p. 47 and note 18 give no order between them.

## For the session

- H's Feb. 2 entry (`cal.1960-02-02.cuba-bay-of-pigs`) gives Esterline's memorandum as "Meeting with the OCI" and has a Check on whether it is the DCI. On the image of p. 353, note 17 reads "Meeting with the DCI". The Check can be settled, and the To check can read "DCI", once H lands. I did not touch H's patch.
- Persons named with no name entry: Bruce Cheever; E. Scott (unidentified; not Joseph Scott of State, as far as the note shows); Robert D. Wiecha, in a Check only. R20 asks for a row in `sources/people.yaml` and a tag for each. My brief allows no edit outside the patch and the notes, so I added none. Cheever's tag (and Scott's, once identified) waits for the session or a reader.
- Works with no card: McLean, *Western Hemisphere Division 1946–65* (already listed by H's audit); Hugh Thomas, *Cuba: The Pursuit of Freedom* (1971), cited in note 12 for 1958. A search of the works catalogue for Thomas's card is owed before one is made. I made no card.
- Witnesses: none registered for Pfeiffer III's source notes (as H's audit says).

## What waits for a Sonnet reader

- III, 79 n.*: Gray's letter to Eisenhower itself, undated, written as Eisenhower prepared his own account (*Waging Peace*, 1965; 78–79 n.52). The page dates it loosely, between 1961 and 1965. With it goes Eisenhower's calling on his own memory, Goodpaster's and Gray's for the Mar. 17 passage (79 n.*). Each may be an entry under R5 and R15 (a year or a stretch is a date). Neither was read as an item by L's reader, so neither is entered here. Gray's letter to Colby of Dec. 3, 1974 is outside the span (R1).
- III, 6–7: the events of 1958 on these pages (the agents in the PSP, the officer with Castro's forces in March 1958, Wiecha's captivity in June 1958) are before Jan. 6, 1960, and so outside the span (R1). Nothing waits there.
