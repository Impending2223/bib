# FRUS survey, Mar. 12–15, 1960 (list 3): the audit

Patch `inbox/2026-12-02-frus-1960-03-3.yaml`, audited Dec. 2, 2026 (Opus). `./bib patch-check` ends with 0 errors and 93 warnings. All the warnings are the merge's duplicate flags and its "one event?" notices, taken up below.

## What was read

I read all 28 documents of `notes/frus-reading/1960-03-3.tsv` whole, with their source notes and footnotes, from `sources/frus-text/1960-03.json.xz`. I also read FRUS 1958–60, I, doc. 108 (Durbrow's despatch on White's talk with Diệm), IX, docs. 90, 91 and 255 (the headings of the other Mar. 15 talks), and the tree's entries of every day the patch touches, the ledger, and the open patches of lists 1, 2 and 4. I checked every line against its page, word by word, and every hour against Python's zone data.

## Counts

- Ops read in: 67 (61 adds, 2 add-words, 1 edit, 1 place, 1 names, 1 place-key).
- Held as written: 13.
- Corrected: 52. Most lines were rewritten to about 100 words (the reader's ran to 105–135), with substance the record gives put in and asides cut. Others had a misreading fixed, a field set, a wrong name taken out, "Made public:" taken off a public act, or a "Check:" settled.
- Struck: 2 adds, both events already in the tree (below).
- Added: 27 ops. 23 new entries, each claimed in the ledger under `2026-12-02-frus-1960-03-3.yaml`; three ops on the tree's `cal.1960-02-22.vietnam`; and one `follows` op on list 4's `cal.1960-03-15.cuba-4`.

## The main corrections

- Burke's memorandum of Mar. 14 (III supp., doc. 244). The reader made Gates the one who drew conclusions from the missile briefings. The record is Burke speaking to his own staff after the meeting: he names Op–06 and Op–92 and says "I don't care what you do so long as you follow this." The entry is now two: the meeting of Gates and the Joint Chiefs (what Gates is weighing and the study he wants), and Burke's instructions to his staff (his reading of the briefings, his rule of lasting gains over expedients). This settles the reader's "Check: to whom Burke speaks."
- Braddock and Amoedo (VI, doc. 478). The reader put what Amoedo said on the night of Mar. 13 into the entry for Braddock's telegram of Mar. 14. Amoedo's views and Braddock's replies are now in the talk's entry. The telegram's entry keeps its own acts: the report, the request for the Department's thinking, and the point about Bonsal's return. It now has its 5 p.m. hour. The Mar. 8 meeting Roa called is a new entry.
- Felt's telegram of Mar. 14 (I, doc. 115). The added words called Felt "CINCPAC" in his own entry and left out Williams. Both are fixed. Diệm's directive of Feb. 24 is now said to be his, which settles the reader's "Check: whose instructions." Williams is named in the entries of Feb. 20 and Mar. 4. Felt's message 140630Z, on equipment for the South Vietnamese army, is a new entry. FRUS dates that message Mar. 15. Its date-time group puts it at 6:30 a.m. GMT on Mar. 14, which was the evening of Mar. 13 at Pearl Harbor, and the telegram of Mar. 14 continues it. So I dated it Mar. 13, with a "Check:".
- The Japan part of Mar. 15 (IX, doc. 251). The reader had the Japanese Ambassador saying the U.S. must strengthen Japan. That was Adenauer's own conclusion. The Ambassador's talk with Adenauer before he left Bonn is now an entry of its own.
- The Greek telegrams (X, pt. 2, docs. 286–288). Briggs's comments, written that night, are now one entry of their own at 9 p.m. Athens time, apart from the morning talk (ruling 114). Despatch 743 was the Embassy's report, not Briggs's. Averoff's decision to recall Gazis (by Mar. 3) is now split from Briggs's report of it. The delivery of Dillon's letter (by Mar. 5) is split from the Department's telegram of Mar. 5. Briggs's return on Apr. 6 is split from his departure on Mar. 14.
- Shoaib's visit (XV, doc. 383). The reader's one entry ran from Feb. 24 to Mar. 8 and held the talks and the Department's summing up. It is now five entries: Karachi's telegrams of Feb. 23 and Feb. 26; the visit, with the undated talks in its line; the talk with Dillon of Mar. 3 (the one talk FRUS dates, with a "Check:" because the telegram does not say which talk was which); and the Department's telegram of Mar. 14 at 7:25 p.m.
- Lodge's lunch with Adenauer has its midday band. Lodge's call to Herter at 3:55 p.m. is a new entry that follows it. The luncheon at Nixon's house has its midday band.
- Ruling 124 and "Made public:". I took "Made public:" off ten acts that were public at the time: Adenauer's visit, his address, his degree, his wreath, the Bundestag debate, Briggs's departure, Page's arrival and credentials, the Department's announcement, and Macmillan's visit to Paris.

## The Checks the brief named

- The hour of Mar. 15. The legislative leaders' meeting ran from 8:30 to 10:50 a.m. with the President present (IV, doc. 305). The private talk with Adenauer is headed 10:30 a.m. (IX, doc. 248). Neither record says whether he left the leaders early or the talk began after 10:30. Both hours stand, and the note of doc. 248's entry says so. I could not settle it.
- The telegram dated "noon" (IX, doc. 290). Noon is the hour the Soviet office asked for the meeting. The telegram reports the 6 p.m. meeting and the passes given back after it, so it was sent that evening. The noon request is now an entry of its own at its hour. The meeting keeps 6 p.m. Three new entries come from the same document: the ADN radio report that followed the meeting, the Soviet chief's word to the British reported from Bonn on Mar. 11, and the exchange of passes set for 9 a.m. on Mar. 15.
- The days of doc. 248's events. The address in New York and the degree at Princeton are "the day before", that is Mar. 14, so their "Check: the day" is gone. Adenauer's wreath came just before the talk ("had just come from"), so that part of the Check is gone too; the place stays to check. The Bundestag debate ("three weeks ago") keeps "Feb., late" and its Check.

## Duplicates

- In the tree. The January address in Berlin (`cal.1960-01.berlin-and-vienna-2`) is the tree's `cal.1960-01-11.europe-and-the-alliance-federal-republic-2`, so it is struck. White's audience of Feb. 23 (`cal.1960-02-23.vietnam`) is the tree's `cal.1960-02-22.vietnam`. Durbrow, who was there, dates it Feb. 22; Felt dates it Feb. 23. That add is struck too. Its substance goes onto the Feb. 22 entry by `add-words`, with a `check` on the day and a `to-check` for the memorandum. Both claims are released. The reader's other February acts (Feb. 2, 20 and 24) are not in the merged February entries and stay.
- Across patches. None of this patch's adds repeats an entry of lists 1, 2 or 4. Things the merger should know:
  - List 4's `cal.1960-03-15.berlin-and-vienna-5` is FRUS IX, doc. 255, a third memorandum of the 4 p.m. Herter–Brentano meeting. It belongs under this patch's parent `cal.1960-03-15.europe-and-the-alliance-federal-republic-3` as a part.
  - List 4's `cal.1960-03-15.cuba-3` (telegram 1359) is the partial answer to Braddock's telegram `cal.1960-03-14.cuba-2`.
  - List 4's `cal.1960-03-15.latin-america-dominican-republic` answers Dreier's memorandum `cal.1960-03-14.latin-america-dominican-republic`.
  - List 2's commando entries of Mar. 8–10 come after the directive of Feb. 24.
- The one op on another patch's entry: `follows` on list 4's `cal.1960-03-15.cuba-4`. The sugar bill went to Congress after the leaders' meeting, `cal.1960-03-15.congress`. The op waits until list 4 merges, so list 4 should merge first.

## The merge's duplicate flags

None is a true duplicate. Settle every flag with `--take keep`. The flags fall into three groups. First, the parts of one sitting: Mar. 12 at Athens, Mar. 14 at the White House, Merchant with Grewe, and the morning and 4 p.m. talks of Mar. 15. Second, separate acts of one day under one thread: the Potsdam request, the meeting and the ADN report; Gates's meeting and Burke's staff talk; the two Law of the Sea papers; the Harkort and Brentano entries; the two Greek entries of Mar. 3 and of Mar. 5. Third, flags against unrelated tree entries: `cal.1960-02-02.south-asia`, `cal.1960-03-08.cuba`, `cal.1960-03-14.comecon` and `-2`, `cal.1960-03-15.cuba`, and the tree's parent `cal.1960-03-15.berlin-and-vienna`.

## New entries (23)

Averoff's decision (by Mar. 3). The Department to Athens (Mar. 5). Briggs's comment telegrams (Mar. 12). Briggs's return (Apr. 6). Felt's message 140630Z (Mar. 13). Burke to his staff (Mar. 14). Lodge's call to Herter. The Soviet request at noon, and the ADN report. The Soviet chief's word to the British (by Mar. 11). The exchange of passes set for Mar. 15. The Japanese Ambassador with Adenauer (by Mar. 12). The Bundestag's questions on the vested assets (by Mar. 12). Harkort's visit, Brentano's meeting with him in New York, and Brentano's meeting with Erhard and Lindrath (each by Mar. 15). The House's passage of the claims bill (Mar. 1, "two weeks ago"). Eisenhower's reply to Macmillan (Mar. 19, quoted in a FRUS note). Karachi's telegrams of Feb. 23 and 26. Shoaib with Dillon (Mar. 3). The Department's summing up of the visit (Mar. 14). Roa's summons of Braddock (Mar. 8).

## Not entered, and why

- Wilcox's memorandum to Herter of Mar. 16, which covers the position papers. It is a covering note, and the paper it covers is entered (R8a, R18).
- Acts before the span: Eisenhower's Bonn visit of 1959, the December talks, Dulles's Bonn trip of 1959, and the 1957 assets statement.

## What waits

- The texts that are not printed stay behind "To check:": telegrams 2417, 2534 and 2571 and despatches 743 and 779 from Athens; G–298 and Bonn's 1751 and 1771; 7084 to London; Karachi's 1964 and 1999; the Spielman memorandum; the Williams Papers memoranda; and the rest of the Djakarta despatch.
- Fields left unset: no hour in the record for doc. 87, Merchant with Grewe, or the meeting of Gates and the Joint Chiefs. No place for the wreath, the ADN report, the Soviet word to the British, or Brentano's meeting with Erhard.
- The reader's day lists of other patches' ids (the NAC, Herter to Magnuson, Burke's letter of Mar. 12, the letters of Feb. 19 and Mar. 11) stay as plain ids. The merger may link them once lists 1 and 2 are in.

Nothing was disregarded under R0. Neither brief nor the orchestrator's message narrowed what is an entry.
