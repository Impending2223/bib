# FRUS editorial notes, list 2 (37 notes, Mar. 14 to Apr. 23, 1960): the audit

The patch audited is `inbox/2026-12-03-frus-1960-ednotes-2.yaml`, corrected in place. I read again, whole, the 37 notes of `notes/frus-reading/1960-ednotes-2.tsv` with their source notes, and the records they name where I could reach them: the Public Papers for May 2, 1960 (`sources/ppp-text/`), and FRUS 1958–60, V, microfiche supp., doc. ETA–42 at history.state.gov, for the July 27 meeting with the Latin American ambassadors. I compared every add with the tree's entries of its day, the ledger, and the open patches: the June patches 2 and 5, September lists 1, 4 and 5, and editorial notes 1, 3 and 4. September lists 2 and 3 did not exist while I worked. June list 3 and June list 4 were merged into the tree while I worked.

## Counts

- Ops the reader wrote: 180 (127 adds, 46 `primary`, 4 `add-words`, 2 `check`, 1 `follows`).
- Unchanged: 108.
- Corrected: 61 (lines, notes, names, tags, places, times, order and parts, below).
- Struck or turned into ops on the tree's entry of the same event: 7 adds (below), 1 `primary` struck, 1 `primary` moved to another entry, 2 `primary` turned into `add-words`.
- Added: 5 new entries, each claimed in the ledger under `2026-12-03-frus-1960-ednotes-2.yaml`, and 38 ops on entries already in the tree (8 `edit`, 11 `add-words`, 6 `primary`, 4 `also`, 3 `follows`, 2 `to-check`, 2 `names`, 1 `check`, 1 `primary` moved).
- The patch now holds 212 ops: 125 adds, 49 `primary`, 15 `add-words`, 8 `edit`, 4 `also`, 4 `follows`, 3 `check`, 2 `to-check`, 2 `names`.
- `./bib patch-check`: 0 errors, 184 warnings: 85 duplicate flags, 94 notices that a day and thread hold other entries, and 5 notices that an edit sets only `n` (each edit strikes a Check its new sources answer, which no additive op can do).

## Duplicates turned into ops on the tree's entries

Each of these adds was the same event as an entry already in the tree. The add is struck, its claim released in the ledger, and its words and source go onto the tree's entry.

- Herter before the House Foreign Affairs Committee, Feb. 17: the tree has it as `cal.1960-02-17.cuba-3` (the sugar answer, dated "By Feb. 17" from the *Times*). FRUS IX, doc. 101 dates the testimony Feb. 17: an `edit` sets `when` to Feb. 17 and settles "Check: the day."; a `primary`; `add-words` for Germany, Berlin, the summit and the high-altitude flights; the hearings volume under "To check:" (not read); `also` for the Berlin, foreign aid and Congress threads.
- Herter before the Senate Foreign Relations Committee, Mar. 22: the tree has it as `cal.1960-03-22.latin-america-2`. A `primary`, `add-words`, the hearings volume under "To check:", and `also`.
- Dillon's AFL–CIO speech, Apr. 20: the tree has it as `cal.1960-04-20.soviet-union`, with "Check: the place." An `edit` sets the place, New York, drops the tag `ok:fields-place` and settles the Check; a `primary` on the place; `add-words`; `also` for labor.
- The El Salvador elections, Apr. 24: the tree has them as `cal.1960-04-24.latin-america` ("set for Apr. 24", with a Check whether they were held and what they were). An `edit` settles the Check; `add-words` carry the reader's results; a `names` op adds Kalijarvi. The two later entries now point back to that id. The election form does not apply: the guide excepts other countries' parliamentary elections.
- Castiella to New York, Mar. 25–27: the tree has the plan as `cal.1960-03-25.europe-and-the-alliance-4`, with "Check: the journey as made." An `edit` settles it; `add-words` give the journey. The Florida and departure entries stay, and now point back to it.
- Herter and Dillon with Couve de Murville on summit procedures, Apr. 25: the tree has `cal.1960-04-25.europe-and-the-alliance-france-4`, the meeting set for after lunch on the communiqué, with "Check: that they met." The `edit` replaces it with a narrower Check: whether the meeting on summit procedures that FRUS records is the one set for the communiqué. `add-words`, `names` (Dillon) and `also` go with it.
- Hare and Van Roijen, May 17: the tree's `cal.1960-05-17.indonesia` is the same talk, from the same telegram 1674. The add becomes `add-words` on it: Hare also outlines the U.S. position on Ambon.

## Corrections

- Lines cut to about 100 words: the Karachi report on Pushtunistan (121 words to 104), the canal report of Apr. 12 (123 to 105), and Eisenhower's dinner address of May 2 (131 to 100, read against the Public Papers). The Cabell report on Iraq (102) and Dillon's call of June 1 (108) keep their length: each holds the decision and the figures.
- No document's form or number in a line (R8a): NSC Action No. 2214, NSC Action No. 2219–b–(3), Intelligence Report 8248 and Cabinet Paper 60–108 moved from the line to the note.
- The canal report of Apr. 12 was sent by Robert K. Gray, Secretary to the Cabinet, not Gordon Gray: his name and tag `name:gray-gordon` came off, and the entry carries `ok:name-untagged` (no name entry for him).
- Names and tags added: Gomułka on the Polish report; Qasim (`name:qassim-abdul-karim`; FRUS prints "Kassem") on Cabell's report on Iraq; Castro on Free's paper; Nehru, the Shah, Mohamed V and Haile Selassie on the Law of the Sea messages; Herter and Eisenhower on the opening of the Istanbul meeting. Daud's tag changed to `name:daud-mohammed`, the form the 1960 entries use.
- House style: no State after Miami Beach, Gettysburg or Atlantic City.
- "No record has been found" moved from the line to the note in three Istanbul entries (Eaton at noon, Burgess at 3 p.m., the Working Group on Germany at 5 p.m.).
- The Apr. 26 entry of de Gaulle's trip bundled two acts. It now gives the morning departure from Washington (the morning, `time_range`), placed after the goodbye call to Eisenhower; his departure from New Orleans for French Guiana on Apr. 29 is a new entry. The place New Orleans came off the Couve de Murville–Dillon talk of Apr. 29: FRUS gives only the day.
- The Castiella flight of Apr. 1 lost its place, Florida: FRUS says only that he flew back to Spain. The reception of Mar. 23 lost a Check the order already answers.
- Kohler's appearances of Mar. 16 and 24: the hearings volumes, which the reader did not read, moved under "To check:". The same for the conference report of May 6.
- The El Salvador demonstration is now "By May 2", with "Check: the day": FRUS gives it only by the telegram of May 2.
- Times from the record's words, as bands: Lloyd's dinner at Istanbul, Apr. 30, and Herter's message of May 3 (the evening); the State dinner of Apr. 22 and the Nixon dinner of Apr. 23 (the evening); Bonsal's luncheon at Havana and the Herter luncheon of Apr. 25 (midday). Eisenhower's dinner address of May 2 takes the Public Papers' hour, 10:30 p.m. at the Statler Hilton, and the order note now rests on the Chamber remarks' "tonight".
- `cal.1960-04-08.latin-america-4` takes `ok:fields-place`: Lleras Camargo's travels are "parts of the United States".
- The Istanbul meeting, May 2–4: the tree's `cal.1960-05-02.europe-and-the-alliance` is the parent, and the tree's `cal.1960-05-02.testing-2` already a part of it. The May 2 sittings (the opening, Germany and Berlin, East–West relations) are now parts of it too, and `testing-2` follows the opening. The May 3 and May 4 sittings cannot be parts of a parent dated May 2 (patch-check's subentry rule) and stand as entries of their own. Follows links that ran from an entry to a part, or across days, came off where the hours already give the order (Merchant and Green at 11:30 a.m., Zorlu's dinner, the May 3 session, Berding's backgrounder, Herter's message). The yacht talk with Zorlu, already in the tree, now follows the communiqué sitting ("following adjournment"); the departure for Athens follows the yacht talk; and the tree's Karamanlis dinner at Athens follows the departure.
- The link to `cal.1960-05-02.europe-and-the-alliance-2` (Spaak's suggestion on prices), which the reader dropped because only June list 3 added it, is restored on the East–West entry: June list 3 is now merged and the entry is in the tree.

## Primaries struck, moved or narrowed

- Struck: doc. 218 on `cal.1960-04-07.middle-east`, the Presidium's aide-mémoire for Mikoyan: the note does not bear it.
- Moved: doc. 255's Herter–Couve de Murville talk on delivery vehicles goes from `cal.1960-05-01.testing-2` (the luncheon) to `cal.1960-05-01.europe-and-the-alliance-france` (the talk at the end of the 5 p.m. meeting).
- Turned into `add-words`: doc. 321 on `cal.1960-03-24.europe-and-the-alliance` does not bear the Georgetown speech; it bears that Castiella "attended various functions in Washington", and says so. Doc. 115 on `cal.1960-07-27.latin-america` records a speech to the Inter-American Economic and Social Council, not the meeting with the ambassadors; it is added as words of its own, and the reader's Check whether the two are one occasion stays.
- Narrowed: each of the 13 primaries of doc. 116 names its own meeting and hour; doc. 365 on Eisenhower's letter of Mar. 30 names the reference to communications facilities; doc. 255 on `cal.1960-05-02.testing-2` names Lloyd's review for the five.
- Added: doc. 116 on the Herter–Spaak meeting of Apr. 11; doc. 165 on the Herter–Dillon talk with Couve de Murville of Apr. 24; doc. 255 on the Five's report of Apr. 28; a Check on `cal.1960-04-12.berlin-and-vienna` that FRUS gives the meetings as Apr. 11–14; an `edit` setting the hour, 1 p.m., of Merchant's lunch with the Canadians on Apr. 13, with `add-words` on the Metropolitan Club and the subject.
- Lleras Camargo's visit (`cal.1960-04-05.latin-america`): doc. CO–27 settles "Check: that the visit took place, and its days"; an `edit` strikes it and the note's "To check:" of CO–27, and `add-words` give the visit as made.
- The OEEC meeting of May 21–25 (`cal.1960-05-21.european-community`): doc. 115 settles "Check: that the meeting was held as scheduled"; an `edit` strikes it, and the reader's `add-words` now say the 20 nations met. The Check on `cal.1960-04-20.european-community` (where and by whom) stays: doc. 115 names the Group of Four but no place. FRUS prints the OECD's Secretary General as "Kirstensen"; the words say so.

## Entries added

- May 1, Istanbul: Kohler's talks with his British and French counterparts on summit procedures, the briefing of the Germans, and tactics with the Germans (doc. 255, memoranda US/MC/1 and US/MC/4), with a Check on the day and on whether the two memoranda record one talk or two.
- March, late: a mob stops Conte Agüero from broadcasting, as Lloyd A. Free saw it (doc. 503). The reader had it as a clause of Free's visit; it is an act of its own.
- Apr. 29: de Gaulle leaves New Orleans for French Guiana (doc. 165), split from the Apr. 26 entry.
- By Apr. 6: Peru asks the United States to raise its sugar quota to 250,000 tons (doc. PE–41). The reply of Apr. 6 now follows it.
- Apr. 2: Rubottom to Herter on the Inter-American Peace Committee's special report (doc. 105), with a Check on what it recommends. Herter's authorization of Apr. 6 points back to it.

## The leave-out line of the reader's note

The reader's note gave two items no entry, on the ground that the notes cite them only as sources: the Rubottom memorandum of Apr. 2, and documents of Mar. 23–24 it tied to the note of Apr. 6. That is no ground (R5, R15a, R18). The Rubottom memorandum is entered (above). The note of Apr. 6 (doc. PE–41) names no document of Mar. 23 or 24; the act it reports besides the reply is Peru's request, now entered. The only other dated acts in these notes the patch had not entered are Herter's invitation to Castiella of Nov. 5, 1959, Castiella's acceptance of Nov. 21, 1959, and the informal invitation of Aug. 31, 1959 (doc. 321): all before Jan. 6, 1960, outside the calendar's span (R1).

## Duplicate flags at the merge

All 85 flags patch-check prints are distinct acts of one day and thread, to settle with `./bib resolve ID --take keep`. The true duplicates are turned into ops above. Two I weighed and kept: Mein's talk with Australian officials of May 16 on Ambon (doc. 249, memorandum filed 798.56311/5–1660) beside the tree's `cal.1960-05-16.indonesia-2`, his talks with the British and Australians on the Karel Doorman (memoranda filed 790.5856/5–1660), separate memoranda on separate matters; and the withheld lines of the 453d NSC meeting beside the tree's other July 25 entries.

## Other open patches

No op of this patch acts on an entry that only another open patch adds: every id the patch names is in the tree or added by the patch itself. No add repeats an entry of editorial notes 1, 3 or 4, June lists 2 and 5, or September lists 1, 4 and 5.

## What waits

- The hearings volumes of the House and Senate committees (Mutual Security Act of 1960), the *Executive Sessions* of Apr. 21, the House conferees' hearings of May 6, the Bulletin texts of the de Gaulle visit and the Istanbul statements, and the Conference Files memoranda: all under "To check:", unread.
- The Checks that stay until those records are read: whether the Apr. 25 meeting on summit procedures is the one set for the communiqué; whether the July 27 speech and the meeting with the ambassadors are one occasion; the day of Kohler's talks of May 1, and of Conte Agüero's broadcast; the day of Peru's request; what Rubottom recommended.

Nothing in the brief narrowed what is an entry; nothing was disregarded under R0.
