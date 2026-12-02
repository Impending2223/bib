# FRUS July 16–21, 1960: the Opus audit of the R8a repair

Patches audited: `inbox/2026-12-01-frus-1960-07c-r8a-1.yaml` and `inbox/2026-12-01-frus-1960-07c-r8a-2.yaml`. Both now pass `./bib patch-check` with 0 errors. Each has 2 warnings, one flag each, for a new entry that shares a day and thread with others: at the merge, `./bib resolve cal.1960-07-19.soviet-union-3 --take keep` and `./bib resolve cal.1960-07-21.congo-8 --take keep`.

I read all 62 documents whole from `sources/frus-text/1960-07.json.xz`, with their source notes and footnotes, and every entry made from them, old and new. For each edit I asked three things. Is every fact borne out by the document? Does the line give what the document says that matters? Is the line free of the document's form, number and housekeeping, and written in the series' prose?

The readers' work was sound on the facts. I found three errors of fact, and I fixed each in place. Most of my changes cut lines to about 100 words, under ruling 104, keeping the considerations and the decision.

## Edits held, corrected, struck

- Patch 1: 43 edits. 25 held as written. 18 corrected in place, all of them to bring the line to about 100 words. None struck. Of its 2 new entries, 1 held and cut to 91 words (`cal.1960-07-19.soviet-union-3`), 1 struck (`cal.1960-07-19.berlin-and-vienna`, below).
- Patch 2: 42 edits. 22 held. 20 corrected in place: 17 to bring the line to about 100 words, 3 for errors of fact. None struck. Of its 2 new entries, 1 held and cut to 102 words (`cal.1960-07-21.congo-8`), 1 struck (`cal.1960-07-21.laos`, below), with the `follows` op that went with it. I added 2 edits for entries the readers left (below).
- I released both struck entries' claims in the ledger (`./bib ledger drop`).

The corrections of fact:

- `cal.1960-07-19.middle-east-2`: the line said the Soviet Chargé delivered "a note for Khrushchev", which reads as a note addressed to Khrushchev. The note was from the Chargé, on Khrushchev's behalf, to the Shah. It now says so.
- `cal.1960-07-13.middle-east`: "He speculates" had no person to refer to. The speculation is the Embassy's: "It speculates".
- `cal.1960-07-27.middle-east-4`: the line called Jones's note "an earlier note". FRUS says only that it was the first of two notes attached. The word "earlier" is out; the note's "Check: the day of Jones's note" stays.

I also held one correction a reader made. In `cal.1960-07-21.africa`, the old line had the Guinean Ambassador handing the Department the aide-mémoire. The text is the U.S. offer, so the Ambassador received it. The reader's correction is right.

Where a line no longer names a person, I took the name out of "Names:" and left the tags alone. This was done on 15 entries (for example, the Todorović meeting no longer lists the eight officials present).

## Entries rewritten that the readers left

- `cal.1960-07-21.europe-and-the-alliance` (Spaak's memorandum, VII pt. 2 doc. 189): the line said how the memorandum reached the Department ("Polto 206 from Paris, July 27"). That is its transmission, which R8a puts in the cite, and the cite's "To check:" already holds it. The line now says only what is known: Spaak wrote a two-page memorandum, filed with the Congo papers, not declassified.
- `cal.1960-07-11.transition-and-staff-nsc` (Lay sends the Planning Board's changes to NSC 5809): the line said a paper was sent and nothing of what it held. XVI doc. 64 n.9 gives one of the changes, the draft paragraph 44 on "modest" military aid to Cambodia. It is now in the line, with n.9 in the cite.

The other entries the readers left as they were pass the three questions, or their record gives no more.

## The long lines

The readers named seven lines of 130 to 165 words. Each is now about 100 words:

- NSC 6011, `cal.1960-07-19.middle-east-3`: 143 to 103 words. The country paragraphs are out. The premise on Arab nationalism, the objectives and the guidance on force stay.
- The Gutt meeting, `cal.1960-07-19.congo`: 146 to 106 words.
- The Newport Congo report, `cal.1960-07-19.congo-5`: 149 to 102 words.
- The Ben-Gurion call, `cal.1960-07-15.middle-east-4`: 142 to 106 words.
- The Todorović meeting, `cal.1960-07-18.europe-and-the-alliance-2`: 157 to 113 words. Its two cut marks are kept in place.
- The Peru telegram, `cal.1960-07-19.latin-america-peru`: 158 to 99 words.
- The Southeast Asia line, `cal.1960-07-21.vietnam`: 154 to 109 words. NSC 6012's Vietnam paragraphs are out of it. Those are the text of the paper the President approved on July 25, and `cal.1960-07-25.transition-and-staff-nsc` already gives the paper. The cite to I doc. 181 stays.

I brought 24 other lines of more than 110 words to between 93 and 111 words: the Elisabethville instruction, Timberlake's death-throes cable, Durbrow's July 18 telegram, the Hammarskjöld points, the freezing of Cuban assets, the cultural despatch, the Newport defense proposal, the draft NSC action, Henderson's brief, Kubitschek's letter, Dillon and Tito on Cuba, the Turkey estimate, Burden, Alphand, the South Africa estimate, the Science Advisory Committee, the Iran coup despatch, the Department to Lodge, Mann on air transport, Parsons on the offshore islands, Herter to Bowles, the Eisenhower–Herter call, the Katanga circular and the Korea telegram. In the same way I cut the NSC lines on the Caribbean, Cuba and Lumumba, and the Guinea aide-mémoire.

Three lines stay at 109 to 113 words. Durbrow's July 18 telegram has a list of results that is its argument. The Southeast Asia line holds both the briefing and the debate on one question. The Todorović meeting gives both sides' positions and their figures.

In the Turkey estimate, "SNIE 33–60" and the title moved from the line to the cite, as the South Africa estimate's number already had.

## The splits

- The Newport conference, July 19 (patch 1). FRUS III doc. 108 records three questions that were disposed of separately:
  - The defense response: more money, and a meeting set. Held, in `cal.1960-07-19.soviet-union-2`.
  - The public line: Herter to speak that day, a mention at the convention, a speech in two weeks. Held, in `cal.1960-07-19.soviet-union-3`.
  - The Berlin dependents. Struck. Eisenhower asked whether to take the U.S. dependents out of Berlin as one more answer to the Soviet line. Kohler objected, and nothing was decided. The exchange is back in `soviet-union-2`, and that entry's `also: berlin-and-vienna`, which the reader had dropped, stays.
- The 452d NSC meeting, July 21 (patch 2). Two splits were proposed:
  - Dulles's Southeast Asia briefing, `cal.1960-07-21.laos`: struck. XVI doc. 64 gives the briefing "as background for Council consideration" of item 1. The Council's Action No. 2267 discussed the changes "in the light of ... an oral briefing by the Director of Central Intelligence." It is one question, decided once. Splitting it would split the sitting by speaker. The briefing's points are folded back into `cal.1960-07-21.vietnam`.
  - The Congo operation, `cal.1960-07-21.congo-8`: held. Dulles's remarks on Lumumba belong to his intelligence briefing. The UN force, the airlift, the funding and the Joint Chiefs' paper on Soviet troops are agenda item 4, decided by Action No. 2270. These are two questions, each disposed of on its own. The Gates–Dulles exchange on whether the revolt was Communist-inspired stays with Lumumba.

## The proposed combines (the session runs `./bib combine`)

- `cal.1960-07-20.testing` into `cal.1960-07-12.testing`: **combine**. Herter's letter to McCone only sends the Science Advisory Committee's paper, at the President's request. A covering letter is no entry where what it covers is entered (R8a, R18).
- `cal.1960-09-21.latin-america` into `cal.1960-09-16.latin-america`: **combine**. Bromley Smith's memorandum to Lay only reports the Board Assistants' meeting of Sept. 16, and that meeting is entered.
- `cal.1960-07-11.transition-and-staff-nsc` and `cal.1960-07-18.transition-and-staff-nsc` into `cal.1960-07-21.vietnam`: **keep both**. The first carries the Planning Board's draft changes, a planning paper (R8), and its line now says what one change was. The second records the Joint Chiefs' approval, an act of its own. A combine would also move both events to July 21.
- `cal.1960-07-20.latin-america` and `cal.1960-07-19.latin-america`: **keep both**. The July 20 memorandum is Herter's instruction to Rubottom and Mann, an act separate from his talk with the President.
- `cal.1960-09-01.korea` into `cal.1960-07-29.korea`: **keep both**. Bane's memorandum is a staff paper of its own date (R8), and it alone gives the Democrats' split, 83, 79 and 15.

## Five pairs, before and after

1. The 452d NSC meeting (`cal.1960-07-21.transition-and-staff-nsc`).
   - Before: "NSC, 452d meeting, 9 a.m. Herter presides; Eisenhower, on vacation at Newport, absent. Dulles's briefing, Southeast Asia policy (NSC 5809), the Caribbean and Cuba, the Congo."
   - After: "NSC, 452d meeting, 9 a.m. Herter presides; Eisenhower, on vacation at Newport, absent. The Council adopts the Planning Board's changes to the Southeast Asia policy, NSC 5809, with jets for Cambodia or Vietnam to come back to it; hears Dulles on the Caribbean and Cuba; and on the Congo takes up Lumumba, the UN force and its funding, and the contingency of Soviet troops."
2. The Iran coup despatch (`cal.1960-07-20.middle-east-3`).
   - Before: "Tehran. Despatch 28, for the Ambassador, signed by Rockwell, Minister-Counselor: no real threat to the Shah's regime on the immediate horizon, but a coup could be led by the military ... Twenty pages of biographical details on possible leaders follow."
   - After: "Rockwell, for the Ambassador, on possible leaders of a coup in Iran: no real threat to the Shah on the immediate horizon, but a coup, likely military-led in Tehran, would remove him, and the Communists would try to join. Senior conservative officers would act only to save the status quo, and soon fall. Officers from major general to captain are likelier: a bloody coup, a purge of the command and of corruption, a reforming government with civilians, fewer U.S. activities. Mosadeqists would be neutralist. U.S. aims are best served by senior officers or rightist civilians, pressed to reform."
3. The Guinea aide-mémoire (`cal.1960-07-21.africa`).
   - Before: "Washington. The Guinean Ambassador, Diallo, hands the Department a revised aide-mémoire on the Konkouré Dam ... It points to the IBRD. The Department will issue a press release if Guinea agrees, simultaneously in both capitals, probably the next week."
   - After: "Washington. The Department hands the Guinean Ambassador, Diallo, a revised aide-mémoire on the Konkouré Dam: the United States would study the hydroelectric project at its own expense, then consider helping finance construction, with other sources, if it proves feasible and private financing for the aluminum smelters is assured. It sets the dam among Africa's power-aluminum complexes (Volta, Kouilou, Inga), and points to the World Bank. A joint press release is to follow if Guinea agrees. Guinea did not accept; none was issued."
4. Burden from Brussels (`cal.1960-07-19.congo-2`).
   - Before: "Brussels, 8 p.m. Burden, telegram 258: Lumumba has put himself in opposition to the West ... Posts around the Congo to gather information from evacuees; an American representative to Usumbura." (131 words)
   - After: "Brussels, 8 p.m. Burden, from talks with Belgians: Lumumba has set himself against the West and the UN and leans on the Soviet Union, Kashamura and Gizenga. The aim should be to "destroy Lumumba government as now constituted" and back another man, acceptable in Africa. Means: a picture of him as the Soviets' instrument, with little direct U.S. hand; his repudiation by Parliament, where Ileo works on the Senate; provincial governments as de facto authority; a private word to African leaders. Katanga: no legal independence, but no discouraging Tshombe's ties to other provinces. Kasavubu, with constitutional tenure, is the best bet."
5. The Newport conference (`cal.1960-07-19.soviet-union`).
   - Before: "Newport, R.I., the Naval Base, 3:15 p.m. Eisenhower confers with Herter, Bohlen, Kohler, Wilcox, Hagerty and Goodpaster: the UN, Cuba, the Congo, the RB–47 incident, the Soviet line and a defense response, Berlin, nuclear testing, Taiwan and Latin America. Goodpaster writes the memorandum, July 21."
   - After: "Newport, R.I., the Naval Base, 3:15 p.m. Eisenhower, on a working vacation, confers with Herter, Bohlen, Kohler, Wilcox, Hagerty and Goodpaster. Herter reports on the Congo and Cuba; on the Soviet line, the conference moves toward asking Congress for added defense money, up to 100 more ICBMs or $500 million, and Herter is to say that the United States is taking a serious look at it. Other subjects: the UN, the RB–47, Berlin, nuclear testing, Taiwan, Latin America."

## Left for later

- `cal.1960-07-01.china` has "Check: ... Herter's reply of July 20 calls it the letter of July 11". The text of XIX doc. 342 says "your thoughtful letter of July 1". The Check can be settled by an edit with `settles:`. I left it, since the entry was not part of either patch.
- X pt. 2 doc. 169 reports Tito's part in the nonaligned leaders' effort of Sept. 29. The calendar has the event as `cal.1960-09-29.soviet-union`, but that entry does not cite doc. 169. A `cite` op would add it.
- Some entries the readers left list people in "Names:" whom the line does not name, for example Smirnovsky in `cal.1960-07-21.congo` and Hammarskjöld in `cal.1960-07-20.congo-3`. I did not edit them.
- Nothing in the brief narrowed what is an entry, so nothing was disregarded under R0.
