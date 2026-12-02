# FRUS March 22–24, 1960, list 6: the audit

The audit read all 28 documents of `notes/frus-reading/1960-03-6.tsv` again, whole, from `sources/frus-text/1960-03.json.xz`, with their notes, and also III, doc. 247 and III supp., doc. 547, which the patch's testing entries rest on, and IX, doc. 99, for the hour of the Herter–Caccia meeting of Mar. 20. It checked every op against its page, the tree's entries of each day, the ledger, and the other open patches (list 5 merged during the audit; lists 7 and 8). The Daily Digest row for Mar. 24 (`daybook/committees/1960-03.yaml`) was read for the immigration hearings.

## The count

- Ops read in: 85 (77 new entries, 8 other ops).
- Held as written: 39.
- Corrected: 45.
- Struck: 1, `cal.1960-03-14.testing-3`, the Ling group's study of Mar. 14. It is the same paper as list 5's `cal.1960-03-14.testing` (Kistiakowsky's report, III supp., doc. 544), now in the tree. Its ledger claim is released; doc. 249's note goes onto the tree's entry as a `primary`, with an `add-words` ("An ad hoc group under Ling drew it up.") and a `names` op for Ling.
- Added: 39 ops, of which 33 are new entries and 6 are ops on entries in the tree.
- `./bib patch-check`: 0 errors at the end. Its warnings are the merge's duplicate flags; all are distinct acts (below).

## The main corrections

- The Lemnitzer edit on `cal.1960-03-24.vietnam` holds. The tree's second sentence ("The Joint Chiefs agree and so advise CINCPAC") put on Mar. 24 acts that FRUS I, doc. 122 n.6 dates Mar. 29 (the Chiefs' approval) and Mar. 30 (the message). The `kind: correct` edit names the settling record in the note, as R22 asks. The added words were rewritten, with Diệm in his diacritics and in `Names:` as Ngô Đình Diệm. The approval of Mar. 29 is now its own entry, `cal.1960-03-29.vietnam-2`. The tree's `cal.1960-03-30.vietnam` takes a second Check: its "33 men" against FRUS's three teams of ten, three intelligence officers and three psychological-warfare experts, agreed in April (`cal.1960-04.vietnam`).
- `cal.1960-03-18.united-nations-3` misread FRUS's note: the mission asked to take the initiative on the General Committee and on the Latin Americans' stand on Chinese representation; it did not "also report" the latter.
- `cal.1960-03-22.united-nations-5`: the tag for Armour was the elder Norman Armour, the ambassador; FRUS names Norman Armour Jr. of the delegation, who has no name entry, so the tag is off. The tag for Correa named a person FRUS does not identify; it is off, with a Check.
- `cal.1960-03-22.testing-2` and `-3` had "By Mar. 22" in `c`; R15a keeps it in `when`. Eaton's view of the British, which was in `-2`, moved to the letter, `-5`.
- `cal.1960-03-22.testing-4` held two acts: the handshake in the morning and the word sent to Zorin after the meeting. The second is now `cal.1960-03-22.testing-7`, and the letter follows it.
- `cal.1960-03-21.united-nations-2`: the link after the first meeting of Mar. 21 rested on nothing on the page (the meeting's hour is not given); it is out. Tunkin's explanation of the revised Soviet text moved to his speech of Mar. 22.
- `cal.1960-03-18.middle-east-3` held the British withdrawal of Caccia's proposal; that is its own entry now, `cal.1960-03-22.middle-east-2`.
- `cal.1960-07-05.united-nations` ran a month (July 5–Aug. 3) and carried Dillon's travel plans of Mar. 22. It is now the session's scheduled opening; Dillon's plan stays in the Mar. 22 line, which now points to the visit, `cal.1960-07-17.yugoslavia`.
- `cal.1960-04-07.european-community` carried the report's publication of Apr. 20; that is its own entry now.
- Lines cut to about 100 words, the form and number of the document taken out of `c` (SNIE 85–60, NSC Action No. 2198, "Five memoranda record", "repeated to nine posts"): the Lodge, Tunkin, Correa, Eaton, Lloyd, SNIE, Yugoslav, CENTO, Castiella, NSC and Eisenhower lines.
- `cal.1960-02-19.china` said that Wang "later cites" the speech; that is a later act, and it is out.
- `cal.1960-03-18.china` said Walsh was "an American held there", which FRUS does not say; that is out.
- `cal.1960-03-24.immigration`: the Daily Digest for Mar. 24 shows a House subcommittee concluding hearings on refugee resettlement (H.J. Res. 397), not on the President's bill. That is in the Check.
- `cal.1960-03-24.testing` cited doc. 248 without saying the words are in its source note; the cite is now "n.0".
- `cal.1960-03-24.testing-3` pointed back to the NSC item; it now points to the principals' meeting of Mar. 23.
- `cal.1960-03-23.testing-2`: the reason for the order was weak. It now rests on the draft's footnote, which repeats the one-year and two-year terms Eisenhower gave at 8:45 a.m.
- `cal.1960-03-22.cuba` now names Raúl Castro and Guevara, whom the estimate names as successors.

## The coordinator's two points

- `cal.1960-03-23.testing-2` (III, doc. 248, Mar. 23) is not list 5's principals' meeting of Mar. 22 (III supp., doc. 547). Doc. 547 ends with Dillon proposing "another meeting of the Principals for the next day, March 23", and the two have different participants and drafts. They are two meetings; `testing-2` now points back to `cal.1960-03-22.testing`.
- The Sunday meeting of Mar. 20 is now one parent, `cal.1960-03-20.europe-and-the-alliance-britain`, at 4 p.m. (IX, doc. 99). Its parts are this patch's `cal.1960-03-20.testing` (`part_of` set in the add) and list 5's `cal.1960-03-20.berlin-and-vienna` (`part_of` set by an `edit`, base 35191d45). The parent keeps list 5's Check that FRUS finds no record of the meeting.

## Entries added from the documents

Each of these is an act a document reports, entered under R5 and R15a; the "By" dates have "Check: the day".

- Doc. 545: Eaton's instructions on the morning of Mar. 15 (`cal.1960-03-15.testing-2`; the tree's opening entry follows it by an op), and the Wilcox–Dillon agreement before he left Washington (`cal.1960-03.testing-2`, "Mar., before the 15th").
- Docs. 547 and 247: the Legal Adviser's finding (`cal.1960-03-22.testing-8`); Castiella's arrival, Herter leaving the principals to greet him (`cal.1960-03-22.europe-and-the-alliance`); Herter's talk with Senator Gore (`cal.1960-03-23.soviet-union-2`).
- Doc. 401: the new Mexican proposal (`cal.1960-03-22.united-nations-8`). It is not list 5's Mexican amendments of Mar. 18, which were to the rules.
- Doc. 80: Britain's withdrawal of the CENTO proposal (`cal.1960-03-22.middle-east-2`).
- Doc. 153: the World Bank's mission and Black's terms; Jacobsson's IMF mission; Yugoslavia's decision on its tariff and exchange rates (`cal.1960-03-22.yugoslavia-2` to `-4`).
- Doc. 322: Morocco's request to Spain; Spain's word to the French Ambassador and the French reply; France's word on its training bases (`cal.1960-03-23.africa-algeria-morocco-2` to `-5`).
- Doc. 324: Spaak's speech; the Belgian Foreign Minister in Madrid (`cal.1960-03-23.europe-and-the-alliance-10`, `-11`).
- Doc. 326: Edwards's charge; Lloyd in Parliament (one entry for his two statements, their days unknown, with a Check); Lloyd's invitation (`cal.1960-03-23.europe-and-the-alliance-britain-2` to `-4`).
- Doc. 327: Castiella's journey to New York on Friday (`cal.1960-03-25.europe-and-the-alliance-4`).
- Doc. 330: the Spanish Embassy's suggestion and the Department's talk with Walter (`cal.1960-03-23.immigration-2`, `-3`).
- Doc. 331: Wigny to Mathias on the Congo (`cal.1960-03-23.congo`); the French Foreign Minister to Castiella on the French leaving Morocco (`cal.1960-03-23.africa-algeria-morocco-6`).
- Doc. 332: Aldrich on loans; the ICA mission; the Export-Import Bank's two loans; the USOM's Section 402 proposal; the Commerce Minister's words to Lodge (`cal.1960-03-23.foreign-aid-3` to `-7`).
- Doc. 122: the Chiefs' approval (`cal.1960-03-29.vietnam-2`). Doc. 324: the report made public (`cal.1960-04-20.european-community`).

## Duplicates and the other patches

- The one true duplicate: `cal.1960-03-14.testing-3` against list 5's `cal.1960-03-14.testing`. List 5's entry is kept and this patch's is struck.
- Every duplicate flag `patch-check` prints is on distinct acts: different documents, speakers, hours, or the parts of one meeting. The merger should settle each with `./bib resolve ID --take keep`.
- List 7: `cal.1960-03-24.testing-2` is item 2 of the 438th NSC meeting. It reads as a part ("National Security Council, 438th meeting, item 2: ..."). Once list 7's parent `cal.1960-03-24.transition-and-staff-nsc` is in the tree, the merger sets `part_of: cal.1960-03-24.transition-and-staff-nsc` on it by an `edit`, may drop the words "National Security Council, 438th meeting," from its line, and adds `testing` to the parent's `also` (patch-check refuses a `part_of` to an id that is not yet in the tree). The 10:57 a.m. conference (`cal.1960-03-24.testing-3`) is a separate meeting held after the NSC, not a part.
- List 8: its `cal.1960-03-24.united-nations` (Canada introduces its proposal, Mar. 24) is distinct from `cal.1960-03-23.united-nations-2` (the U.S. proposal introduced Mar. 23).
- No op of this patch touches an entry that only another open patch adds. List 5's entries named above are now in the tree.

## What waits

- List 5's `cal.1960-03-22.testing` gives only the participants of doc. 547 and leaves "the discussion" to check: McCone, Douglas, Kistiakowsky, Merchant, Gray and Dillon's arguments are on the page and are not in its line. That is for list 5's entry, not this patch.
- The content of Parsons's Milwaukee address (*Department of State Bulletin*, Mar. 14, 1960, 404–10) was not read; its entry keeps its Check.
- The U.N. records (A/CONF.19/8) for the hours and texts at the Law of the Sea Conference, and Beam's telegram 1468 and the other documents in the volumes' supplements, were not read; they stand behind "To check:".
