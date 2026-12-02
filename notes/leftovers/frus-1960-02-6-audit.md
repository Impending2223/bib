# FRUS survey, Feb. 25–29, 1960 (list 6): the audit

Patch `inbox/2026-12-02-frus-1960-02-6.yaml`, audited Dec. 2, 2026 (Opus). `./bib patch-check` ends with 0 errors and 62 warnings. Every warning is a merge duplicate flag or a "the day also holds" notice. None of them is a true duplicate (see below).

## What was read

I read all 26 documents of `notes/frus-reading/1960-02-6.tsv` whole, with their source notes and footnotes, from `sources/frus-text/1960-02.json.xz`. I also read the records their notes name that the series holds or can reach:

- the Public Papers, 1960–61, pp. 210–12 (the civic reception at Brasília) and p. 223 (the toast at Rio), from `sources/ppp-text`;
- FRUS 1958–60, III, microfiche supplement, docs. 536–538 (538 is Goodpaster's full memorandum of Feb. 28, with the Panama passage that doc. 245 leaves out);
- the *Department of State Bulletin*, Mar. 21, 1960, pp. 459–60 (Dillon's letter of Feb. 29 and the start of the Mar. 4 summary), in the archive.org copy;
- the persons lists of FRUS 1958–60, vols. I–VI, IX, X pt. 2, XII–XV at history.state.gov, to check whom each name tag names.

I checked every line word by word against its page. I checked every hour against Python's zone data. I then printed each day with the tree's entries and the entries of lists 4 and 5, which merged while this audit ran, and checked the order of each day.

## Counts

- Ops read in: 54. That is 51 adds and 1 `place-key` in the patch, and 2 `follows` ops the reader held in `inbox/held/`.
- Held as written: none. Every add had at least the note's form wrong: there was no full stop between the first cite's parenthetical and "Made public:", "To check:", "See" or "Names:".
- Corrected: 51 adds. In 42 of them the line itself was rewritten. A line was rewritten for a misreading, for substance it lacked, to bring it to about 100 words, for a forward "See", or for a document's form in the line. In 9 only the note, the tags, the place or the date form changed.
- Struck: 1. The `place-key` for San Carlos de Bariloche: list 5 added it and it is now in the gazetteer. The two held `follows` ops are not struck. They are now in the patch itself, on their entries, and the held file is removed.
- Added: 10. These are 8 new entries (claimed in the ledger under this patch), 1 `check` op on list 5's `cal.1960-02-29.latin-america-trip-2`, and list 5's `check` on `cal.1960-02-24.cuba-6`. That `check` was moved from `inbox/deferred.yaml` into this entry's note, and its row in the deferred file was removed. It was the only row, so the file is gone, as `drop_deferred` leaves it.
- The longest lines are now 113–117 words: the Cabinet, the Department to USUN, the Karamanlis lunch, Diệm with White, CH–30 and the Bariloche Cuba talk. Each is a rich record whose decisions and figures would be lost if cut further. All the others are at or under about 110 words.

## The main corrections

- The Department to USUN, Feb. 25 (`cal.1960-02-25.middle-east-3`). The reader wrote that the Department "would send no communication" and "would back whatever he proposes by quiet diplomacy". The telegram says something different. It would rather see no communications or public comment that might provoke either side, but leaves the choice to Hammarskjöld. It doubts that anything beyond quiet diplomacy would help, and it offers to back his initiatives. I corrected the line. Cordier and Bunche were housekeeping, so they and their tags come out.
- Berger at Athens. He was tagged `berger-hans`, a West German diplomat of 1966. The volume's persons list makes him Samuel D. Berger, Counselor of Embassy in Greece, so the tag is now `berger-samuel-d`.
- Ambassador Mathews at Monrovia. He was tagged `mathews-charles`, a NASA official of 1971. The volume does not identify him further, so the tag is taken out (see the leads below).
- The Karamanlis lunch. It was one entry dated Feb. 25 that carried Briggs's comment of Feb. 26. It is now two entries: the lunch, with the bond issue and the minor cases that the separate telegrams covered, and Briggs's report with the Embassy's verdict, at 11 p.m. Athens time (R17, R25b).
- Castro's speech, Feb. 24. The place (Havana) was not on the record, so it is taken out. List 5's Check (Holguín) is in the note. "The audience applauds often" moved from the Embassy's report to the speech. Braddock was taken out of the speech's Names and tags.
- Grimes's approach to the Ambassador is now "By Feb. 12" (the telegram of that day reports it), with "Check: the day of the talk".
- The Feb. 3 Boland entry cited "n.3". The words are in the memorandum's own text, and the cite now says so.
- Herter and Eisenhower, Feb. 28. The line now has the Panama item from the supplement's doc. 538, and Potter's decision is an entry of its own. The place stays San Carlos de Bariloche. Its Check now cites the Public Papers, pp. 241 and 246.
- Lloyd's message. Herter's letter of Mar. 5 (supp. doc. 536) says it was "delivered to me in Argentina", and the line says so. The forward "See" was taken out.
- Dillon's Mansfield Amendment report, Feb. 29. "Made public:" came off, because the Bulletin printed the transmittal letter in March 1960. The letter is now cited first, and the line gives its substance. The Mar. 4 summary now cites the Bulletin, p. 460.
- The parent lines of the two Argentine meetings now say who met, where and when. They no longer list the agenda. The parts are ordered by their own words where the words show it ("next", "As the meeting breaks up"), and otherwise by "the printed order alone".
- Names were checked against the name index. Grimes and Taboada have no name entries, so they come out of "Names:". Dillon was in "Names:" on telegrams he only signed, and he comes out. These people are added and tagged where the line names them: White, Dương Văn Minh, Cabot, Howe, Muller, Potter, and the Feb. 15 leaders (McCormack, Hayden, Wiley, Bridges, Thomas Morgan, Cannon, Persons).
- Every forward "See" was taken out: Schmidt's first talk, the speech, Herzog, Lloyd's letter, Feb. 15 to Feb. 16, Feb. 29 to Mar. 4 and Mar. 5–6. Every "See" to an entry of lists 4 and 5 is now written: the Cabinet to `cal.1960-02-24.cuba-3` and `-5`; Hammarskjöld to `cal.1960-02-19.middle-east-2`; Harman to `cal.1960-02-16.middle-east-3`; the Karamanlis lunch to `cal.1960-02-19.europe-and-the-alliance` and `cal.1960-02-23.europe-and-the-alliance`; Diệm to `cal.1960-02-16.vietnam` and `cal.1960-02-18.vietnam`; CH–30 to `cal.1960-02-29.latin-america-trip-2`. One link is not written: Feb. 15 to list 4's `cal.1960-02-16.foreign-aid-3`, because it would point forward.

## New entries (8)

- Eisenhower's arrival at Brasília, about 1:45 p.m., and his remarks at the civic reception. Both are on Feb. 23, from the Public Papers, which FRUS V, doc. 286 n.2 names.
- Eisenhower's toast at Kubitschek's dinner at the Itamaraty, Feb. 24, evening, from the Public Papers, p. 223 (doc. 286 n.3).
- The briefing paper for Merchant's talk with Harman, "By Feb. 25" (XIII, doc. 128 n.4).
- Briggs's report of the Karamanlis lunch, with his comment, Feb. 26, 11 p.m.
- Two Iraqi acts that Jernegan's appraisal dates to the past month, each "By Feb. 26": the licensing of a Communist splinter group as the Communist Party, with the main party refused a license; and the dismissal of Ibrahim Kubba.
- Potter's decision to fly the two flags crossed in the Canal Zone from Mar. 1, "By Feb. 28" (III supp., doc. 538).

## Ops on entries of other patches

- `check` on list 5's `cal.1960-02-29.latin-america-trip-2`. Krieg's next memorandum, US/MC/26 (CH–30), records the same company and is dated Feb. 29. This supports that entry's date.
- CH–29 and CH–30. I linked them rather than joining them. CH–30 (`cal.1960-02-29.latin-america-trip-3`) follows CH–29: its memorandum closes "As the group prepared to break up", it is numbered next after CH–29, and it names the same company. Whether they were one sitting stays a Check. If they were, CH–30 lies inside CH–29's 4:30–5:30 p.m. Making a parent would mean an `edit` of a tree entry that the record does not settle.
- The day's order also links Schmidt's talk of Feb. 24 after the address to the Brazilian Congress (`cal.1960-02-24.latin-america-trip-3`), and his talk of Feb. 25 after the Lafer luncheon (`cal.1960-02-25.latin-america-trip-2`). The toast follows Schmidt's Feb. 24 talk ("before" the dinner). On Feb. 23 the order is the arrival, then the reception remarks, then Schmidt.

## Duplicates and the merge's flags

There are no true duplicates. No event in this patch is in the tree, in the ledger under another patch, or in lists 4 and 5 now merged. Settle every flag with `--take keep`. The flags fall into these groups:

- the two Argentine meetings and their parts;
- the Middle East acts of Feb. 24–26, each a different cable, talk or paper;
- Castro's speech against Raúl Castro's speech and the OCB acts of Feb. 24 (list 5);
- the Cabinet against Burke's paper of Feb. 26;
- Rice and the Braddock report against Kubitschek's advice to Cuba's Ambassador (list 5);
- the Brazil entries against the tree's Feb. 23–26 summary and list 5's entries of Feb. 24–25;
- Bariloche against Eisenhower's message to Kubitschek of Feb. 28;
- Lloyd's message against the Feb. 28 meeting;
- CH–30 against CH–29, which are linked, not duplicates;
- the Liberia cable of Feb. 16 against list 4's Tunisia entries.

## What waits

- Leads. Ambassador Mathews at Monrovia is most likely Elbert G. Mathews. A source must name him before he is tagged. The Bariloche participants Del Carril and Orfila, Chile's Vergara, and Pinheiro of Brasília have no name entries. The FRUS key `vergara-roberto` is Chile's Finance Minister, not the Foreign Minister, so Vergara is left untagged.
- These texts are not printed and stay behind "To check:": telegrams 797, 798, 2635, 3505, 2378, 2375, 513, 372, 528, 2005, 1937, 2069, 836, 4368 and 2075; airgram G–64; circular 1075; the Menshikov and Wilcox memoranda; the briefing paper and the memorandum of the Harman talk; US/MC/5; Durbrow's enclosed memorandum; Braddock's despatch with the text of the speech; and Lloyd's message.
- March list 2 holds III supp., docs. 536–538. Doc. 538 is entered here (`cal.1960-02-28.testing`, `cal.1960-02-28.latin-america-panama`), and doc. 536 is cited in `cal.1960-02-28.testing-2` for the delivery in Argentina. That list's audit should cite these entries and not add the Feb. 28 meeting again. Herter's letter of Mar. 5 itself, its own act, is left to that list.
- Nothing was disregarded under R0. The batch brief and the coordinator's messages narrow nothing.
