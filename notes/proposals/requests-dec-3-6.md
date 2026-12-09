# The requests of Dec. 3–6: what was done

This note covers items 9, 10, 11, 13, 14, 15, 17, 32 and 33 of the hand-off queue (`notes/handoff.md`, section D). Each item has its own patch in `inbox/`. All but item 9 are merged (Dec. 8–9); item 9 is held, below. Each patch passes `./bib patch-check` with no errors. A trial merge of all of them, in a copy of the tree, left `./bib check` at 0 errors. The defaults taken are rulings 147 to 153 in `notes/owner-rulings.md`.

## Item 9. The Wu Lengxi entry and its "Follows:"

- The Standing Committee meeting at Mao's house (`cal.1960-04.china-leadership-6`) now follows the two Secretariat meetings (`cal.1960-04.china-leadership-5`). Wu Lengxi says it met "later".
- Your question: yes, a "follows" between two entries of the same month fits. Both stand on the same day of the calendar (April, "before Apr. 1"), and the build already orders such entries by their links. Ruling 147.
- The patch is held in `inbox/held/2026-12-08-requests-09.yaml`. `./bib check` refuses it today, because its day-order rule treats an entry without a full date as one of another day. The rule needs one change in `tools/bib/dayorder.py`: accept a link where both entries have the same `date` and the same `at`. I did not make it, because another agent is at work in `tools/bib/`. Once it is made, the patch can merge.

## Item 10. What a source says about the record moves from the line to the note

- Patch: `inbox/2026-12-08-requests-10.yaml`, 251 entries.
- The rule: a source's statement about its own record goes in the note, in the parenthesis after that source's cite. That covers "not found", "not printed", "not declassified", "withheld", "the heading only", "the record gives no more", "the subject only", and a name withheld or illegible in the print. Ruling 148.
- The line keeps the event. Examples: "FRUS has not found it" leaves `cal.1960-04-01.congo-5`; an NSC item printed as a heading only becomes "A further matter of the meeting."; "a source whose name is withheld" becomes "a source".
- In 171 of the 251 entries the note gains the words. In the other 80 the note already said it, and only the line changed.
- Left alone: events that were themselves withheld or not printed at the time (aid withheld, a statement not released); a quotation printed as the source prints it; a statement of whose account it is.
- This amends ruling 124. That ruling said the line "says the text is withheld". The line now gives the act, and the note says the text is withheld.
- Found and found again by script, and every one read: 338 lines held a likely phrase, and 14 more turned up in a second search. 251 were changed.
- One left for you: `cal.1960-07-22.european-community` gives FRUS's misspelling of Kristensen ("Kirstensen") in the line. None of the entry's cites is the document that spells it so, so I could not place it in the note. It may belong in a variant.
- One left as it is: `cal.1965-08-04.vietnam-congress` says the House subcommittee's hearing of Aug. 5 is "unprinted". That is a second hearing on another day. It needs its own entry before the word can move.

## Item 11. A semicolon between two cites

- Patch: `inbox/2026-12-08-requests-11.yaml`, 715 entries.
- The guides set no form. The notes mostly use a semicolon between two cards, and are split between the two forms between two linked records.
- The rule taken: within a run of cites, a semicolon. A period ends the run, before "Made public:", "To check:", "See", "Names:", "Check:", or a sentence of the note's own. Ruling 149.
- The change was made only where a linked record, with its pinpoint and its parenthesis, stood alone in its sentence and the next sentence opened with another linked record. A sentence that opens with a label ("Votes:", "The Senate sat ...:") is left as it is, because its label covers only the items in it.
- 867 periods became semicolons, in 740 entries. 25 of those entries are also edited by items 10, 14 and 33, so those patches make the change there; item 11's patch holds the other 715. The example you gave, `cal.1960-04-01.europe-and-the-alliance-4`, is among them.

## Item 13. Bob Moses and Robert Moses

- Patch: `inbox/2026-12-08-requests-13.yaml`.
- They were already two people: two name entries, two tags (`name:moses-robert-p` on 65 entries, `name:moses-robert` on 6, each checked), and a row in `sources/people-apart.yaml` that keeps the rules from joining them.
- One line naming Bob Moses had no tag: `cal.1964-07-16.mississippi-4`, "Moses's call to Mississippi". It now has one, and its "Names:" line names him.
- Bob Moses's role line now opens "Bob Moses" and gives his COFO posts: voter registration director from 1962, and director of the 1964 Summer Project. Both come from the calendar's own entries.
- The Names pages need no new form. Ruling 150.

## Item 14. The NSC meetings: no item numbers, no repeated meeting number

- Patch: `inbox/2026-12-08-requests-14.yaml`, 44 entries. Four more NSC items are in item 10's patch and one is in item 33's, because those patches edit the same entries. Item 10's patch also takes the item numbers out of the Secretary's staff meeting of Sept. 26, 1960, and out of two State–Joint Chiefs meetings, since it rewrites those lines anyway.
- An item of a meeting now opens with its subject or speaker. Examples: "The NSC, 439th meeting, item 4, Minuteman. Gray briefs." becomes "Minuteman. Gray briefs."; "Item 7, policy toward Iran (NSC 5821/1)." becomes "Policy toward Iran (NSC 5821/1)."
- The head of each meeting keeps its number and drops its item numbers: "a monitored limit on ballistic missile testing, item 2; West Africa, item 3" becomes "a monitored limit on ballistic missile testing; West Africa".
- An entry that stands alone, with no head ("NSC, 456th meeting, on Laos."), keeps its number.
- Left for you: 86 items that open "NSC, on Laos." or "NSC, Dulles on Cuba:", with no number. The same rule can take "NSC," off them too. Ruling 151.
- `patch-check` counts a number that leaves the line as a changed fact, so these edits are marked "expand", the line rewritten from the record its note cites first.

## Item 15. The thread of the meetings of Apr. 2–4, 1960

- Patch: `inbox/2026-12-08-requests-15.yaml`.
- `cal.1960-04-02.china-leadership-2` moves from Zhou Enlai's thread to Finance and economy, the thread of the Secretariat's other meetings on the plan that spring. Agriculture and Zhou Enlai become its other threads. Ruling 153.
- The split into one entry for each meeting, by Yang Shangkun's diary, is a reading. It is left for one.

## Item 17. Mali, and the new African states' tags

- Patch: `inbox/2026-12-08-requests-17.yaml`, 1,161 tags on 916 entries.
- `cal.1960-04-02.africa` now has Mali and Senegal. In April 1960 Mali was the Federation of Mali, which joined Senegal and the Soudan.
- The rule: an entry takes a state's tag when its line names the state or its people, on or after the day of its independence, or before it when the line speaks of independence. An entry whose thread already gives the state is left alone. Ruling 152.
- The most tags went to Guinea (200), Ghana (188), the Congo (117) and Mali (88).
- Senegal goes with Mali where a line names Mali between April 1959 and August 1960. Those tags carry `ok:polity-tag`, since the line names only Mali. So do three lines that name the Soudan.
- Not done: eleven states have no polity in `sources/polities.yaml`, so none of their entries can take a tag yet. They are Madagascar, Dahomey, Upper Volta, Rwanda, Malawi, Gambia, Botswana, Lesotho, Mauritius, Swaziland and Equatorial Guinea. Together they are named in about 90 lines.

## Item 32. The seed script for the polities

- `tools/vis/seed.py` now keeps what is kept by hand. A rerun keeps the file's header and the notes before each block. It keeps every row already in the file exactly as written, with its comments and its dated rows. It keeps the rows in the file's order, and it only adds new keys.
- Before the fix the script stopped on the dated rows (Aidit, Souphanouvong). Run on copies of the two files, it now changes no existing line in either. It adds 2,216 lines to `sources/polities.yaml` and 1,567 to `sources/provenance.yaml`, for people, threads and works tagged since the last run. A second run changes nothing more.
- I did not run it on the real files. That run is yours to call.
- The test is `tests/unit/test_vis_seed.py`.

## Item 33. The five follow-ups of Dec. 2

- Patch: `inbox/2026-12-08-requests-33.yaml`, 6 entries; and one row in `sources/frus-joins.yaml`.
- The Amery row: missing, now added. It joins `amery-julian` to `amery-harold-julian`, filed as "Amery, Julian".
- Watson's claim rows on `cal.1960-04-01.defense`: they still covered the whole line. They now cover only the parts the line held when Watson was its source: Minuteman, the Air Force's plan, Eisenhower's "go completely crazy", and his approval. FRUS's document covers the whole line. The same edit carries item 14's change to this line.
- The answered Check on `cal.1960-03-23.latin-america`: the answered part is removed, marked as settled. The open part stays: "whether this is the luncheon meeting of the same day".
- "To check: the memoranda." on `cal.1960-04-11.transition-and-staff-nsc`: removed, marked as settled.
- The See links: Macmillan's reply of Apr. 8 and de Gaulle's of Apr. 9 now point back to `cal.1960-04-05.soviet-union-2`. NSC 6005/1 (`cal.1960-04-09.africa`) now points back to `cal.1960-04-07.africa-2`.

## For the session

- Merge order: 10, 14, 33, 11, 13, 15, 17. No two patches edit the same entry. A trial merge in this order, in a copy of the tree, ended with `./bib check` at 0 errors.
- Item 9's patch waits on the one change to `tools/bib/dayorder.py`.
