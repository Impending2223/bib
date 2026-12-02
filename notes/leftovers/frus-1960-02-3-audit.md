# FRUS, Feb. 10–16, 1960, list 3: the audit (patch inbox/2026-12-02-frus-1960-02-3.yaml)

Opus audit of the Sonnet reader's patch, corrected in place. The reader's patch had 57 ops (a place key, 50 entries, an `add-words`, a `names`, a `primary`, a `check` and two `follows`). The audited patch has 94: 79 entries (50 of the reader's, 29 new), the same two ops on list 1's entry, a `primary` and a `check` on the tree's entry, and 10 `follows`. `./bib patch-check`: 0 errors, 70 warnings, all of them the merge's "one event?" and duplicate flags (below).

## What was read

- All 28 documents of `notes/frus-reading/1960-02-3.tsv`, whole, with their source notes and footnotes, from `sources/frus-text/1960-02.json.xz`; DR–13 also at history.state.gov, to check its date.
- The documents the reader drew on: FRUS 1958–60, III, doc. 90 and microfiche supp., doc. 530; XVI, doc. 327; V, microfiche supp., doc. DR–12; XIII, doc. 418 (list 4's, for the Jan. 25 speech).
- De Gaulle's address of Jan. 29, 1960, in the one-volume Plon edition of the *Mémoires d'espoir* with the *Discours et messages* (the owner's Drive). A card was made for it, `w.gaulle-memoires-de-guerre-et`; the copy was deleted after reading.
- The Daily Digest rows for the Joint Committee on Atomic Energy, Feb. 16 and 17 (`daybook/committees/1960-02.yaml`).
- McElhiney's memorandum of Jan. 29 (Eisenhower Library, Staff Secretary Records) was not found online. The Eisenhower Library's site search has nothing on it. Its line keeps its Check.
- The tree's entries of every day the patch touches, the ledger, and the open patches 1, 2, 4 and 5. There was no patch 6 when I finished.

## Corrections to the reader's entries

- `cal.1960-02-11.laos`: the reader read "February 2" and the footnote number after it as "Feb. 25". Johnson's letter is of Feb. 2 (doc. 327). The parenthetical and the Check on the day are gone.
- `cal.1960-02-10.latin-america-dominican-republic-2` and `cal.1960-02-11.latin-america-dominican-republic`: the link went to `ddr_d13`, which does not exist (404). It now goes to `dr_d13`.
- Floberg's hearing: the reader dated it "Feb. 16–17" with a Check. The Daily Digest settles it. McCone opened the hearings on Feb. 16 (D70) and Floberg testified on Feb. 17 (D76). `cal.1960-02-16.congress` now records the opening, with its ledger words changed. Floberg is a new entry, `cal.1960-02-17.congress`.
- `cal.1960-02-10.south-asia`: Bartlett proposed a revision. The notes do not say it was made.
- `cal.1960-02-14.testing`: the line gave the arrangements of the Feb. 13 calls, and its "See" went to the French atomic test. It now records the meeting at Herter's house, and the calls of Feb. 13 have entries of their own.
- `cal.1960-02-15.vietnam`: the time is set from the cable's date-time group (152221Z, 12:21 p.m. at Pearl Harbor). A Check records that the heading prints 2:21 p.m.
- `cal.1960-02-15.latin-america-dominican-republic`: the conference no longer carries Pawley's two sittings with Eisenhower. They are now entries of their own (below). The two parts take the conference's hours.
- `cal.1960-01-25.africa` and `cal.1960-02-08.africa`: these lines held State's reading of Feb. 10. That reading now goes in the Feb. 10 line, with a Check that the editors give the de Gaulle address only as "presumably" the action meant.
- `cal.1960-01-29.africa-algeria-morocco`: the line rested on State's reading and on the editors' presumption. It is now written from the address itself, which is the primary record, with its place (Paris).
- `cal.1960-01-29.africa`: Eisenhower, who read the memorandum, is now named and tagged.
- "Made public:" is struck from five acts that were public at the time: Bourguiba's declaration of Jan. 25, his speech of Feb. 8, the Seattle meeting, Trujillo's press conference, and de Gaulle's address.
- Lines over about 105 words were cut to about 100, under ruling 114. Twelve of them went from 107–118 words down to 95–110. The longest left is `cal.1960-02-12.defense-4`, at 110 words, which holds three Chiefs' views and the JCS's recommendations.
- Acts the reader had put into one line, now split (R17, R25b):
  - The Department's instruction to Brussels and Léopoldville, the timed act of telegram 941, is now `cal.1960-02-12.congo-2`.
  - Hirsch's reply and the AEC's sending of both letters to the Joint Committee are now their own entries, taken out of Farley's memorandum.
  - Kistiakowsky's report to Herter and Loper's briefing are now their own entries, taken out of the lunch of Feb. 11.
- `cal.1960-02-11.testing-2`: Herter's and Douglas's doubt about the growth in tactical weapons is added.
- `cal.1960-02-12.defense-3`: the sentence on the President's approval is out. The approval is the tree's `cal.1960-02.defense` (below), and "no memorandum found" now goes in the note.
- Covering files a FRUS note names now stand behind "To check: ... (cited by FRUS ..., doc. N n.M)" (ruling 111), not in the primary's parenthetical.
- The reader's `primary` on `cal.1960-02.defense` kept its "not ..." words in the parenthetical. Those words are gone, and the parenthetical now says what the Record of Action bears out. The `check` is rewritten. The day stays open: the Record is of the meeting of Feb. 12, but Eisenhower approved the draft on Feb. 17 (list 4's FRUS III supp., doc. 241). I first redated the entry to Feb. 12 by an `edit`, then took the edit back, because the record does not settle the day beyond doubt.
- `add-words` on `cal.1960-01-27.laos-3` (list 1's entry): cut from 110 words to about 75. What the Deputy Prime Minister and another minister told Smith "last night" is now two entries of Jan. 26.

None of the reader's entries is struck.

## Entries the audit adds (29)

Each is from a document on the list, or from one its notes or the reader's entries rest on.

- Congo, from doc. 95 n.3: the Round Table opens at Brussels (Jan. 20), agrees on independence for June 30 (Jan. 27), and closes (Feb. 20). The tree had none of these.
- Laos, from doc. 329 and its n.4:
  - Phoumi assures the Deputy Prime Minister that no officers will stand (Jan. 26).
  - The Deputy Prime Minister and another minister tell Smith of Phoumi's affluence (Jan. 26).
  - The Embassy's telegram 2101 reports their concern (Jan. 28).
  - A Check asks whether the Deputy Prime Minister is Nhouy.
- Disarmament, from doc. 529: State's draft policy sent to Defense (Feb. 4); the ISA memorandum on it (Feb. 4); the JCS memorandum to Gates of Feb. 8.
- From doc. 530, the reader's own source: Eaton's, Gates's and Farley's calls with Herter (Feb. 13, 9:50, 9:55 and 10:20 a.m.), and Eaton's memorandum, set for the morning of Feb. 14.
- From doc. 528: Kistiakowsky's report to Herter, and Loper's briefing, both dated "By Feb. 11".
- From doc. 130 n.2: the Mission's telegram 723 on the Security Council seat (Feb. 8).
- From doc. 452 n.3: the memorandum "Revised Program for Cuba" (Feb. 10).
- From DR–13: a trial at Ciudad Trujillo. The record prints it as "February 13", two days after the telegram, so it is dated "By Feb. 11", with a Check.
- From doc. 102: Lansdale's suggestions to Bonesteel ("By Feb. 12").
- From doc. 77: Straneo briefs the U.S. Embassy at Rome (Feb. 13).
- From doc. 453 n.2: Eisenhower sees Pawley, 9:45–10:05 a.m. and 11:39 a.m.–12:15 p.m. (Feb. 15).
- From doc. 104:
  - Hirsch's reply ("By Feb. 15").
  - The AEC sends both letters to the Joint Committee (Feb. 15).
  - Floberg's testimony (Feb. 17).
  - Farley's letter to Butterworth (Feb. 18).
- From doc. 417's editorial note: Bizerte raised at the NATO Political Advisers' meeting in Paris (Mar. 15).
- From doc. 103 n.3: the CINCPAC study "Counter-Insurgency Operations in Vietnam and Laos" (Apr. 24).
- The Department's instruction to Brussels and Léopoldville (Feb. 12, 8:54 p.m.), split from Scheyven's talk.

The day's order: 10 `follows` links, each shown by the lines' own words ("this morning", "had reported", "I have given", "just come from", "today", "in answer"), or by the editors' "apparently" for Twining's talk with Eisenhower. The pairs that have clock times or ranges take no link.

## Duplicates and the merge

- In the tree: Eisenhower's approval of the "optimum mix" is the tree's `cal.1960-02.defense`, dated "Feb.", from Poole. The patch adds no second entry for it. The special meeting of Feb. 12 (`cal.1960-02-12.defense-3`) records Hickey's presentation, and its note points to the approval.
- Settle as distinct (`./bib resolve ID --take keep`): every pair `patch-check` flags. These are:
  - `cal.1960-01-26.laos-2`, `cal.1960-01-28.laos-2`, `cal.1960-02-04.testing-2`, `cal.1960-02-08.testing-3`, `cal.1960-02-10.cuba-2`
  - `cal.1960-02-10.latin-america-dominican-republic-2`, `cal.1960-02-10.south-asia-2`, `cal.1960-02-11.berlin-and-vienna-2`, `cal.1960-02-11.latin-america-dominican-republic`
  - `cal.1960-02-11.testing-2`, `cal.1960-02-11.testing-3`, `cal.1960-02-11.united-nations-2`, `cal.1960-02-12.congo-2`
  - `cal.1960-02-12.defense-2` to `-5`, `cal.1960-02-12.vietnam`, `cal.1960-02-13.testing-2` to `-4`, `cal.1960-02-14.testing`
  - `cal.1960-02-15.european-community`, `cal.1960-02-15.european-community-3`, `cal.1960-02-15.latin-america-2`, `cal.1960-02-15.testing`, `cal.1960-02-16.foreign-aid-2`
  - Each pair is a different act from its neighbor. Most neighbors are in this patch. Three are in the tree: the Geneva proposal of Feb. 11, the Special Group of Feb. 10, and the mutual security message of Feb. 16.
- With list 4 (`inbox/2026-12-02-frus-1960-02-4.yaml`):
  - Its `cal.1960-02-16.foreign-aid-3` (Mutual Security) and this patch's `cal.1960-02-16.foreign-aid-2` (the International Development Association) are two matters of one legislative leaders' meeting, not one event. Both are kept. List 4's audit or the merger should give them a parent entry, or make one a part of the other.
  - Its `cal.1960-01-25.africa-2` (Bourguiba's speech to the All Africa Peoples Conference) falls on the same day as this patch's `cal.1960-01-25.africa` (the Bizerte declaration). Doc. 417 does not say whether the declaration was made in that speech. Keep both, unless a source shows they are one.
  - Its `primary` (doc. 241) on this patch's `cal.1960-02-12.defense-3` cites the approval of the Record of Action, which is no longer in that line. It belongs on `cal.1960-02.defense`, where list 4 already puts it, and its audit should drop it.
  - Its `cal.1960-02-17.defense-6` (Eisenhower approves the draft Record of Actions) is the approval the tree dates "Feb." in `cal.1960-02.defense`. That is for list 4's audit to settle.
- Between lists 4 and 5 (not this patch's): both add the special NSC meeting of Feb. 18 on the cut-off (`cal.1960-02-18.testing` and `cal.1960-02-18.testing-5`).
- Ops on list 1's entry: the `add-words` and the `names` (Nhouy) on `cal.1960-01-27.laos-3`. List 1 was merged while this audit ran, so the entry is now in the tree and `patch-check` tested both ops. `after: end` holds if its line changes.
- Links this patch cannot write until the others land. List 1 has landed, and `cal.1960-02-11.laos` now points back to its `cal.1960-02-02.laos-2`. The rest are:
  - `cal.1960-02-11.europe-and-the-alliance` should point back to list 2's `cal.1960-02-08.europe-and-the-alliance`.
  - The Dominican Republic entries should point back to list 2's `cal.1960-02-09.latin-america-dominican-republic` and its `-3` and `-5`.
  - `cal.1960-01-25.africa` should point to list 4's `-2`.

## What waits

- McElhiney to Goodpaster, Jan. 29: not online. The line keeps its Check.
- Not read, and left behind "To check:":
  - [[w.kistiakowsky-scientist-at-the-white]], 253–54, on the special meeting.
  - The telegrams and files the notes name: 1729, 1043, 723, 2101, 3090, 184; the Record of Action; Goodpaster's memorandum of Feb. 18; the CINCPAC study.
- Under CLAUDE.md's rule of Nov. 28, an audit never makes the first reading of anything. The two records this audit read first should go to a Sonnet reader and then an Opus audit, or the session should accept them as read. They are de Gaulle's address and the Daily Digest rows. The brief asked for the address.

Nothing in the brief narrowed what is an entry, so nothing was disregarded under R0.
