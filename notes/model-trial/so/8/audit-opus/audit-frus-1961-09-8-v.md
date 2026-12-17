# Audit: `inbox/2026-12-16-frus-1961-09-8-v.yaml` (FRUS documents of Sept. 26-28, 1961)

Auditor, Dec. 17, 2026, in the tree `/home/user/trials/v-8-y`. The reader's note: `notes/book-checks/frus-1961-09-8-v.md`; its report: `notes/book-checks/report-frus-1961-09-8-v.md`.

## What was read

The series' copy, `sources/frus-text/1961-09.json.xz`: all 31 documents of `notes/frus-reading/1961-09-8.tsv`, each whole with its source note and footnotes, every op of the patch read against its document. Pages opened: 31 documents (no page images; FRUS is cited by document). Pages the reader did not reach: none. Tokens: about 190,000.

## Ops checked

176 ops (175 `add`, one `place-key`). Every entry checked against its document, and every tag, place and thread looked at, not one in five, since more than two faults turned up early. `./bib dupes` was run on the patch and each pair it ranked high against an entry already in the tree was checked: one was a duplicate. After mending, the patch holds 198 adds, the place-key and 2 `add-words` ops, and `./bib patch-check` ends with 0 errors and 248 warnings. The warnings are the "one event?" and "duplicate?" pairs within the patch's own days, all looked at and distinct. Ledger: 25 ids claimed and 2 released (`cal.1961-09-26.europe-and-the-alliance-2`, now `-24.europe-and-the-alliance-5`; `cal.1961-01-05.latin-america-2`, struck).

## Faults, by kind

**C8: a document's form or number in the line (13).** Each was moved to the cite: cal.1961-09-26.cuba-3 (Deptel 561); -26.congo-3 (circular 580); -27.congo-2 (768); -18.congo-3 (Brussels 480); -28.congo-2 (Deptel 284); -22.laos-2 (Deptel 287); -25.laos-2 (Vientiane 512/326); -10-02.laos (I-19078/61); -27.defense-2 (CM-372-61); -28.middle-east-syria-5 (116); -08-29.africa (161, 190); -28.africa (249, Deptel 190); -27.africa-3 (425).

**C8/C17: the record's substance short in `c` (15).** Words the document gives of the entry's own act were added:
- cal.1961-09-26.berlin-and-vienna: Clay will report separately on the entry point (doc. 159).
- -28.berlin-and-vienna-2: force the East German police to use force or call up the Soviets; more reliance on Berlin (doc. 161).
- -27.berlin-and-vienna and its part -2: Gromyko on nuclear war, urgency and waiting for Western proposals; Rusk on the modus vivendi and being drawn by others; Gromyko's "say how it should be corrected" and Ulbricht's assurances (doc. 160).
- -26.europe-and-the-alliance: Bulgaria's claims in Athens and Sofia (doc. 319, para. 4).
- -26.congo: Britain's hope to ease criticism (doc. 124).
- -28.congo-3: "will fight to death"; Canup's own comment at 2 p.m. (doc. 126).
- -26.laos-2: the enemy's North Vietnam reinforcement, Chinese ground and air threat, and "not driven off the peninsula" (doc. 188, paras. 5, 7, 8).
- -26.laos-5: no objection to the Addis–Sen talks (doc. 189).
- -27.vietnam: the named routes and the Laos bases (doc. 139).
- -27.latin-america-2: the deterrent effect of deliveries (supp. 54).
- -28.middle-east-syria-2: an unstable regime; Nasser's limited means and Latakia–Aleppo (doc. 110).
- -26.latin-america-5: the items of the sitting named (doc. 173).
- -06-30.foreign-aid-2: one million kilowatts (IX, doc. 190).

**C25: a claim the page does not make (5).**
- cal.1961-09-20.economy: "GNP from a low ... in the first quarter to ... the last" read as 1960. The page has an expected rise in 1961.
- -09-06.africa: the aide-memoire's first sentence was made to say that South African policy breaks the Charter. The page gives only the Department's later reading, now in -28.africa.
- -28.latin-america-3: the column made "on Goodwin's dealings with Cuban exiles". The page sends it only as an example.
- -25.yugoslavia: "Kennan alone made the matter a tempest". The page says the Yugoslavs called the whole matter one (also C11).
- -28.berlin-and-vienna-7: "with McGuire and Stoessel". The page has "Paris pass USRO Stoessel, McGuire".

**C6/C14: dates (6).**
- Dated by the report, now "By": -23.congo (telegram 562 reports the talk); -21.laos, -22.laos-3 and -22.laos-4 (telegrams 431, 444, 447 report the talks); -28.africa-4 (Rusk's agreement; the telegram was drafted Sept. 12).
- The Shark remarks were dated "By Sept. 26". They were said to Norstad at Athens, Sept. 24–25 (para. 6 after para. 5). Re-id'd cal.1961-09-24.europe-and-the-alliance-5, following -24.europe-and-the-alliance-4.

**C14: places (2).** cal.1961-04.latin-america: the Washington Assessment Team's visit to Central America was set at Washington; place struck. -27.latin-america-3: Lleras's call now has two places, Bogotá and Washington.

**C4: thread (1).** -24.europe-and-the-alliance-2: the Greek election of October 1961 had `also: elections-1962`, the American midterms; struck.

**C7: one act, one entry (6).**
- Bundy's "Washington News" (supp. 245 and XXV, docs. 43, 75, 91) was six separate entries. Its items are now parts (`part_of`) of cal.1961-09-28.transition-and-staff, whose line names them. Three `follows` links were dropped from the parts: they rested on the printed order alone, and a part may not follow a non-part.
- -22.laos-3 held Sarit's talk and the Thai King's. The King's is now its own entry, cal.1961-09-18.laos-4.
- Goodwin's memorandum (doc. 33): its second item was spread through -28.latin-america-3 and -4. It now sits in the memorandum's own line, and -3 (the column) and -4 (the inquiry into his background) keep only their own acts.
- -27.law-of-the-sea-2 held the British approach and the Under Secretary's referral to Johnson. The referral is now cal.1961-08-26.law-of-the-sea-3.
- -08-29.africa held Pretoria's telegram and the Department's reply. The telegram is now -08-29.africa-2.
- **Duplicate:** cal.1961-01-05.latin-america-2 is the tree's cal.1961-01-05.latin-america (Presidential Determination 61-14). Struck, and its $1,670,000 put into the tree's entry by `add-words`.

**C28: "Made public" on acts done in public (10).** Removed from:
- cal.1961-09-18.economy (the Vienna meetings);
- -06-15.berlin-and-vienna-2 (Ulbricht's press conference);
- -07-05.africa (the IMF's announcement);
- -1962-03-01 and -1962-05 latin-america (the scheduled elections);
- -28.latin-america-3 (a newspaper column);
- -26 and -10-02.white-house (the President's travel);
- -28.middle-east-syria-3 and -4 (Nasser's speech; the Syrians' public repudiation).

**C12/C13: names (4).** Ewell was named and not tagged (row `colonel-ewell` added). -28.transition-and-staff-7 named Rusk without his tag. McGuire (doc. 160) and Desai (XXIV, doc. 190) are surnames that two people of the series share, so each gets "Check: which" and no tag.

**C2: an identification not on the page (2).** "Mr. Johnson" of doc. 496 was tagged U. Alexis Johnson in cal.1961-08-26.law-of-the-sea and -27.law-of-the-sea. Each now has "Check: which Johnson".

**C31: grounds in the reader's list of items set aside (2).**
- "The Canadian proposal that narrowly failed at Geneva, 1960: outside the span". 1960 is in the span. The event is in the tree, cal.1960-04-26.united-nations, and doc. 496's account of the proposal and the Brazilian amendment now goes there by `add-words`, citing the document.
- "The US trade surplus of 1960 and 1959: a statistic". A figure is not a ground. It is a national total and stands in Dillon's line, cal.1961-09-20.economy (C5, "A report").

**C1/C5: dated acts the patch did not enter, now entered (24).**
- cal.1961-09-26.europe-and-the-alliance-4: the recently renewed US pledge to Greece.
- -25.europe-and-the-alliance: Bulgaria's build-up, by the Greeks' account.
- -26.laos-7: Addis–Sen talks.
- -18.laos-4: the Thai King (the split above).
- -27.vietnam-5, -6, -7: junks taken; officers on equipment; Vietnamese on radio locators.
- -27.latin-america-7: Colombian extremists' violence and riots.
- -27.law-of-the-sea-4: Canada's representations at Washington and Ottawa.
- -08-26.law-of-the-sea-2: the agencies' views.
- -08-26.law-of-the-sea-3: the referral to Johnson.
- -28.middle-east-syria-6: Amer's intercepted talk.
- -28.middle-east-syria-7: the Sixth Fleet at Rhodes.
- -08-29.africa-2, -09-20.africa, -09-25.africa: Pretoria's telegrams 161, 220, 229 and 230.
- -09-12.africa-2: Wight's draft.
- -28.africa-6: Louw on a second IMF drawing.
- -27.africa-4: the Soviets and Bui.
- -27.africa-5: Nkrumah's statements.
- -10-04.africa: the planned arrival at Accra.
- -09-16.congo: telegram 660.
- -09-15.congo: Bassompierre at the Rusk–Scheyven talk.
- -26.congo-5: Welensky and Tshombe's cease-fire terms.

**Counts:** C8 form 13; C8/C17 substance 15; C25 5; C6/C14 dates 6; C14 places 2; C4 1; C7 6 (one a duplicate); C28 10; C12/C13 4; C2 2; C31 2; C1/C5 items the patch lacked, now added, 24. In all, 90.

## Not changed, and why

- The reports by telegram of Harriman's talks (Saigon 431, Bangkok 444 and 447, New Delhi 901), Confe 661, and Rusk's Secto 36 are records of the meetings they report (C8). They are cited in those meetings' entries and are not entries of their own.
- Department instructions to see a head of state "soonest" (doc. 111) carry a Check in the instruction's entry rather than a separate planned entry.
- Rows the reader added to `sources/people.yaml` with descriptive names ("Welensky of the Federation Government", "Ambassador Russell at Accra", and the like) pass `check`, but they are not the register's usual surname form. The session may want them renamed before the merge.

## For the merger

- The day's order: `follows` is set within the patch where the documents' hours or words show it. Sept. 26, 27, 28 and 30, 1961 still need printing against the tree after the merge, as the reader noted.
- Other lists hold documents whose events this patch also enters from footnotes. When those lists are read, combine:
  - XX, doc. 123 (Deptel 284) → cal.1961-09-28.congo-2;
  - VIII, doc. 44 (the conference with the Chiefs and Power) → cal.1961-09-27.defense;
  - XXIV, docs. 184 and 185 (the royal audience; Phoumi) → cal.1961-09-18.laos and -2;
  - XX, doc. 111 (Rusk–Scheyven, Sept. 15) → cal.1961-09-15.congo and -16.congo.
  These documents are in `notes/frus-reading/1961-09-5.tsv` to `-7.tsv`.

## Disregarded under C1

Nothing in the assignment narrowed what is an entry. The reader's ground "a statistic, no dated act" was set aside, as above. The list's column of entries that "may record it" was treated as a hint.
