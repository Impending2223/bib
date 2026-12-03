# Audit of the reader's patch for FRUS documents dated Dec. 24–29, 1960 (list 7)

The patch is `inbox/2026-12-03-frus-1960-12-7.yaml`. I read every one of the 32 documents whole, with its notes, and held every op to its page. The reader's patch had 265 ops: 69 adds, 190 `primary` cites, 3 `add-words`, 2 `names` and 1 `edit`. It now has 178 ops: 69 adds, 91 `primary`, 3 `add-words`, 2 `names`, 1 `edit` and 12 `follows`. `./bib patch-check` ends with 0 errors and 78 warnings.

## What I checked and changed

- Every add's `c` was held to ruling 114 and R8a. Lines of 125 to 165 words were cut to about 100: Nasser's speech, the Philippine and Thai reviews, the SEATO review, Herter's Secto 6, Parsons's message to the King, Durbrow's telegram of Dec. 29, the Brazilian talk, Lechín's call, the Congo talk with Hammarskjöld, Jones on the Soviet offers, Douglas to Gray, both NSC items of Dec. 29, and Parsons to Rusk.
- Document numbers came out of every `c` ("circular 879", "telegram 1200", "681", "1191", "1132", "644", "938", "789", "1699", "1874", "359", "Tosec 8"). They stay in the note.
- Notes: a period was missing after the first source's parenthesis in about 50 notes; added. Every forward `See` link was taken out (an earlier entry pointing to a later one, the same day included). Later entries now point back instead: the Dec. 27 Congo talk to Dec. 22, 23 and 24; telegram 359 to Colombo to the Ceylon entries of Dec. 19 to 26; Jones's telegram of Dec. 27 to Nov. 23, Dec. 12 and Dec. 15; the Dec. 23 Nasser speech to the Hart–Kamel talk of Dec. 16.
- Name tags: Wadsworth was tagged as George Wadsworth II; it is James J. Wadsworth. Phelan was tagged as Harry M. Phelan; the record names George R. Phelan (a register row added). Lechín and Rashish were put on the existing keys, `lechin-oquendo-juan` and `rashish-meyer`; the reader's register rows `juan-lechin-oquendo` and `myer-rashish` are now unused duplicates and can go. Added: Hart (`hart-parker-t`), Ilangaratne, C. P. de Silva, Rufus Burton (a register row added), Sarit on the Dec. 27 Laos entry.
- d266: the Dec. 16 entry said what the Embassy made of Nasser's speech a week later; that reading moved to the Dec. 23 entry, and the Dec. 16 line now holds only Hart's talk with Kamel. Its garbled Check was rewritten.
- d489: the Dec. 12 entry lost its `place` (the record names none). The Dec. 15 entry keeps its Dec. 15 date and Check; Tosec 8 of Dec. 14 (doc. 486), which it answers, is added to the Check's grounds. The Dec. 16 entry for telegram 644, a summary of Secto 6 sent on to Vientiane, was struck (R8a: a transmittal); its claim was released in the ledger and telegram 644 is named in the Dec. 15 cite.
- d495: the `edit` on cal.1960-12-27.laos (base 863e8bd6, still current) is kept as `kind: correct`, with changes. "Brown agrees" came out of the Dec. 27 line, since the Embassy's concurrence is telegram 1191 of Dec. 28, which is its own entry (cal.1960-12-28.laos-3) and now carries Anthony, 35, and the "To check" for 1191. The line gets the telegram's hour (9:21 p.m., 02:21Z) in place of the workday range; its old claim map, made against the old line, is unset; the note keeps Anthony, 35, with a parenthesis for the part he bears out. The Dec. 27 meeting entry lost Weiss, who was not at it. The Dec. 28 Weiss approval is now "By Dec. 28", with a Check on the day.
- d272: the `add-words` on cal.1960-12-23.vietnam was cut from about 120 to about 80 words, and now keeps apart what the memorandum asks (in writing) from the helicopters (Durbrow's oral remark). The `primary` now cites [[w.def-u-s-viet-rels]] as a card. The `add-words` on cal.1960-12-19.vietnam now cites only d575's note 2; d456's note gives no due date.
- d273: the reader's one line held three acts. Now: cal.1960-12-29.vietnam-3 (By Dec. 29, Durbrow explains to McGarr that replacing Diệm depends on the deterioration going on), cal.1960-12-29.vietnam-4 (By Dec. 29, McGarr to CINCPAC, CHMAAG 1607, with Durbrow's concurrence), and cal.1960-12-29.vietnam-2 (Durbrow's own answer of 7 p.m.), which follows -4 by the telegram's reference. The Dec. 21 entry lost its forward link.
- d301: cut, and the "third force" plan Marzagão says was already put to Quadros is its own entry, cal.1960-12-27.latin-america-3 (By Dec. 27).
- d198: Caltex's position is its own entry, cal.1960-12-27.south-asia-3 (By Dec. 27); telegram 359 follows both company entries.
- d290: the *New York Times* story gets the early-morning range of a newspaper and a "To check" link to the day's issue. The `follows` links the reader wrote into the adds became `follows` ops with their grounds: the parts of the talk in the printed order alone (paragraphs 3 to 8), the cables after the approaches, Kasavubu's reply after Hammarskjöld's message, the talk after the reply and the story.
- d295: Jones's telegram follows telegram 938 because it answers it; the Check now asks how a telegram dated Dec. 27 in Washington was answered at 4 p.m. Djakarta (3:30 a.m. in Washington) the same day. The month entry for the Indonesian team now says the team "is to leave"; the record gives only that the departure was imminent.
- d134, d135, d284: Douglas's memorandum follows the Chiefs' report it forwards; item 4 of the NSC meeting follows item 1 in the printed order alone. The item 1 line keeps Eisenhower on moving the fleet over Laos (its `also: laos`); its tags now name only the people in the line.
- d311: the `add-words` was cut to about 95 words. FRUS prints the report as of Dec. 27, which bears on the entry's Check on the date; I did not settle that Check, which compares two of Gavin's notes.
- Time zones were checked with `zoneinfo` for 1960: Saigon UTC+8, Djakarta UTC+7:30, Manila +8, Bangkok +7, Cairo +2, Paris +1. All the reader's times stand.

## The editorial notes, d302 to d310 (volume V)

The reader cited the nine narrative summaries on 183 entries by matching the supplement document numbers in their notes. I read each sentence against each entry. 76 of those cites hold, each now with a parenthesis that says which part of the summary bears on the entry. 107 were struck: on those the summary sentence is about something else, another day, or a different act, or only names the supplement document the entry already cites. Two `primary` cites I had first marked to strike (cal.1960-03-01.cuba and -cuba-2) hold, since the summary's sentence on Cuba is the Union Club meeting with Herter. One `primary` (the Dec. 7 guarantors' statement) was moved to cal.1960-12-07.latin-america-4 in patch 12-3, because patch 12-5 no longer adds cal.1960-12-07.latin-america-3.

New `primary` cites from the summaries: cal.1960-11-10.latin-america-3 (Mann to Echandi, patch 11-3), cal.1960-11-16.latin-america-6 (Herter on surveillance, patch 11-5), cal.1960-12-03.latin-america-2 (patch 12-1), cal.1960-12-08.latin-america-3 and cal.1960-12-09.latin-america-5 (patch 12-3). From d135 and d284: cal.1960-11-29.defense and cal.1960-11-08.foreign-aid (patch 11-8), cal.1960-12-30.defense-4 (patch 12-8).

## Duplicates

- cal.1960-12-03.latin-america (Kalijarvi delivers the recognition note) was the same act as cal.1960-12-03.latin-america-2 in patch 12-1. Struck; d307 is cited on 12-1's entry.
- cal.1960-12.latin-america (the Swan Islands reference) was the same act as cal.1960-12-09.latin-america-5 in patch 12-3. Struck; d310 is cited on it and on cal.1960-12-08.latin-america-3.
- cal.1960-11-08.defense (Executive Order 10893) was cal.1960-11-08.foreign-aid in patch 11-8, which already has the order's title. Struck.
- cal.1960-11-29.defense-3 (NSC 6019 circulated) was cal.1960-11-29.defense in patch 11-8. Struck.
- cal.1960-12-30.defense-5 (NSC 6027 circulated) was cal.1960-12-30.defense-4 in patch 12-8. Struck.
- All five claims were released in the ledger.
- cal.1960-12-29.transition-and-staff-nsc-2 (our parent for the 472d NSC meeting) is a true duplicate of cal.1960-12-29.transition-and-staff-nsc in patch 12-8, which now cites d284 as well. I kept ours only because patch-check refuses a `part_of` that names an entry not yet in the tree. At the merge: `./bib combine cal.1960-12-29.transition-and-staff-nsc cal.1960-12-29.transition-and-staff-nsc-2`, after which our parts (cal.1960-12-29.defense, -defense-2, cal.1960-12-29.congo-3) point to 12-8's parent.
- cal.1960-12-29.congo-3 stays: patch 12-8's audit has struck its own cal.1960-12-29.congo and now adds Merchant's remark to our entry.
- Every duplicate flag patch-check prints (28 of them) is between entries of this patch, or between an entry of this patch and a different event of the same day in the tree or another patch. All are distinct: `--take keep` for each.

## Added

- Six entries: cal.1960-12-29.vietnam-3, cal.1960-12-29.vietnam-4, cal.1960-12-27.latin-america-3, cal.1960-12-27.south-asia-3, cal.1960-11-16.latin-america-3 (By Nov. 16, loyal forces put down the Guatemalan rebellion, d308) and cal.1960-10.latin-america-4 (Newbegin arrives at Port-au-Prince in October, d309). All are claimed in the ledger.
- Eight `primary` cites and twelve `follows` ops, as above.
- Two register rows at the end of `sources/people.yaml`: george-r-phelan, rufus-burton.

## Ops on entries that only another open patch adds

patch-check cannot test these; the merger should check each target still exists.

- 11-1: `primary` on cal.1960-11-01.latin-america-2, cal.1960-11-02.latin-america, cal.1960-11-13.latin-america-2, cal.1960-11-13.latin-america-4.
- 11-2: `primary` on cal.1960-11-07.latin-america-2.
- 11-3: `primary` on cal.1960-11-10.latin-america-3, -4, -5.
- 11-4: `primary` on cal.1960-11-10.latin-america-10, cal.1960-11-11.latin-america-3, -4, cal.1960-11-13.latin-america-6.
- 11-5: `primary` on cal.1960-11-14.latin-america-2, cal.1960-11-16.latin-america-4, -6.
- 11-6: `primary` on cal.1960-11-09.latin-america-2, -4, cal.1960-11-11.latin-america-2, cal.1960-11-18.latin-america.
- 11-7: `primary` on cal.1960-11-20.latin-america-4, cal.1960-11-22.latin-america-dominican-republic, cal.1960-11-23.latin-america-3, cal.1960-11-26.latin-america, cal.1960-12-01.latin-america-3.
- 11-8: `primary` on cal.1960-11-08.foreign-aid, cal.1960-11-29.defense.
- 12-1: `primary` on cal.1960-12-03.latin-america-2.
- 12-3: `primary` on cal.1960-12-07.latin-america-4, cal.1960-12-08.latin-america-3, cal.1960-12-09.latin-america-5.
- 12-5: `primary` on cal.1960-12-09.latin-america-2, -3, cal.1960-12-16.latin-america-4.
- 12-6: `add-words` on cal.1960-12-19.vietnam.
- 12-8: `primary` on cal.1960-12-30.defense-4.

## Links not written

These `See` links would point to entries only other open patches add, which patch-check cannot resolve; the merger may add them: from cal.1960-12-27.indonesia-2 to cal.1960-12-14.indonesia (12-6); from the Dec. 29 Vietnam entries to cal.1960-12-24.vietnam (12-6, Durbrow's telegram of Dec. 24); from cal.1960-12-29.latin-america-4 to cal.1960-12-22.latin-america (12-5, Chiriboga to come to Washington); from cal.1960-12-26.thailand-2 and the Thai and Philippine reviews to cal.1960-12-19.vietnam (12-6, the circular asking for them).

## What waits

- d367 reports the NSC meeting of Mar. 26, 1959 on Tibet. The meeting is outside the calendar's span (R1): it has no entry before 1960. Nothing in the note falls in the span.
- The Check on cal.1960-12-27.economy's date: FRUS dates the report Dec. 27; a later reader can settle it against Gavin.
- The reader's people rows `juan-lechin-oquendo` and `myer-rashish` duplicate existing keys and are no longer used by this patch.

## Under R0

The brief asked for a sample of the editorial-note cites; I checked all of them, since a cite left unread is a cite not audited. Nothing else was disregarded.
