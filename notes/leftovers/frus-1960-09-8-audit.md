# FRUS Sept. 21–23, 1960, list 8: the audit

Patch: `inbox/2026-12-03-frus-1960-09-8.yaml`. The reader's patch had 106 ops (91 adds, 5 edits, 3 add-words, 3 primary, 2 names, 1 follows, 1 check). After the audit it has 138 ops (117 adds, 6 edits, 3 add-words, 7 primary, 2 check, 2 follows, 1 names). `./bib patch-check`: 0 errors. The ledger holds every new id under the patch's name; the five struck ids are released.

What was read: the 30 documents of `notes/frus-reading/1960-09-8.tsv`, whole, with their source notes and footnotes; the reader's patch, note and brief; the calendar's entries of each day the patch touches; the ledger; and the open patches `2026-12-03-frus-1960-09-6`, `-7`, `-9`, `-10`, `-11`, `after-merges`, `name-tags-4` and `name-tags-5`. Patch 11 merged while this audit ran; its entries were checked again in the tree.

## The two covering memoranda

- Randall's memorandum of Oct. 12 to the Council on Foreign Economic Policy (IV 134, source note): it attaches Brandt's paper of Sept. 21 and says Randall had asked for it. No entry, under R8a and R18: Brandt's paper is entered (`cal.1960-09-21.trade`) and the memorandum is cited in its note. Randall's request is already entered in patch 7 (`cal.1960-09-20.trade`).
- Lay's memorandum of Sept. 2 to the NSC (IV 350 n.4): the reader's note says it carried "the draft action"; it carried the Joint Chiefs' views of Aug. 15. No entry, under R8a and R18: the Joint Chiefs' memorandum is entered (`cal.1960-08-15.trade`) and cites the transmittal. The same test covers Lay's memoranda of July 12, June 28, Aug. 9, Aug. 29 and Sept. 19 and Department telegram 410 of Sept. 2 to Bonn: each line now gives what was sent (the recommendation, the report, the Treasury's views, the draft action, the Joint Chiefs' comments, the Moscow analyses), and the transmittal is cited in its note.

## Hoegh and the other name tags (ruling 130)

- Hoegh: the Council's oil action names "the Director, Office of Civil and Defense Mobilization": his letter went with the June 28 report, and the Oct. 5 action is referred to his office. Both lines now name him and tag `name:hoegh-leo-a`, which a source already holds, so no row was needed.
- Tags added where a line names a person: Anderson (Sept. 21 economic defense; and, with Dillon, as the Secretary of the Treasury and the Under Secretary of State in Brandt's Oct. 12 letter), Gray and Dulles (Sept. 21), Gates (the Joint Chiefs' memorandum of Aug. 15), Carter (Mallory's memorandum), Irwin and Hirsch (the Special Group), Halm (Nkrumah's call), Hakim, Dimechkie and Amoun (Salaam's call), Kennedy (Hanes's telegram and Herter's Sept. 24 letter), Ouane (Brown's audience), Hollis and Fromer, Popović (the Yugoslav Foreign Minister, by title), King Mahendra and Queen Ratna (Price's mission and the Oct. 6 visit), Kohler (Sept. 22 talks), Karl Brandt (the two European Community lines).
- Tags taken off: `savang-vatthana` from the two Nepal entries (the King there is Nepal's, Mahendra), Gray from the June 28 oil entry (his briefing was on Sept. 21), Merchant from the Sept. 18 Home entry and the Sept. 23 Soviet tactics part, Kohler and Hoyer-Millar from the Sept. 23 Berlin part, Jacobsson from the Mincev meeting, Houphouët-Boigny from Nkrumah's call (he goes to the new entry of Nkrumah's steps), Koirala from the Oct. 6 entry, Herter from the Soviet Congo item.
- Register rows added at the end of `sources/people.yaml`: `schwarz` (the German Minister of Agriculture, kept apart from `schwarz-fred`), `comdt-hirsch` (the Belgian adviser to Katanga, kept apart from `hirsch-etienne` of Euratom), `hollis`, `amoun`, `stephen-p-kennedy`, `ratna-rajya-lakshmi-devi-shah`.
- Defaults taken, for the session to overrule: "Kennedy, of the police" in Hanes's telegram and "the Police Commissioner" of Herter's letter are Stephen P. Kennedy, the Commissioner (each line carries a Check); "Irwin" of the Special Group is John N. Irwin II, the Defense member; "the Queen" of Nepal is Queen Ratna; the Turkish Minister of Finance and Minister of Justice are left untagged behind "Check: who".

## Ops changed

- Lines brought to about 100 words (R8a, ruling 114): Brandt (Sept. 21), economic defense (Sept. 21), Dulles and Dillon on Laos, Brown's audience with the King, the Congo seating telegram, Nkrumah's call, Salaam's call, Koirala's call, the Sept. 23 dinner's Soviet tactics and Berlin parts, Bohlen, Mincev, Sarper, Musolf, Mallory, and the edits of the Sept. 21 Berlin and Africa talks.
- Document forms and numbers taken out of lines and put in the cite: CFEP 554/2 (Sept. 14 and Sept. 22), NSC Actions 2302 and 2304 and 2080 (Oct. 5, and the add-words on `cal.1960-09-21.middle-east`), NSC 5704/3, "Niact" (Timberlake), "Tosec 16" (Hanes), resolution 1474 (Hammarskjöld's letter).
- "Made public" taken off acts public at the time or published soon after: Wadsworth's appointment, Salaam's premiership, the Cuba shooting, Hammarskjöld's letter (Herter read it out on Sept. 23), the IMF visit and mission to Yugoslavia, and the two Khrushchev–Gürsel letters (Turkey published them in August).
- Corrections against the page: the third Berlin draft went to New York at 8:39 p.m. on Sept. 22, not Sept. 23 (new id `cal.1960-09-22.berlin-and-vienna-4`, following the day's talks); the Hollis and Fromer entry is placed at Vientiane, not Bangkok; the Sept. 24 letter loses a place the record does not give; the Paksane engagement takes a night range and points back to the offensive's start; the $100 million is Hammarskjöld's estimate, not Herter's; Herter's vote-of-confidence question comes before the letter, as he told it; the Cuba shooting is Sept. 21–22, the girl dying the next morning; the Soviet Congo item is dated "By Sept. 22" and Herter's opposition stays in Nkrumah's call; the Sept. 21 Koirala luncheon no longer carries Price's mission, which is its own entry.
- R22: the two `correct` edits (Sept. 21 Berlin, Sept. 21 Africa) now say in the note that the memorandum the earlier line called unprinted is printed (IX 215, XIV 224), with one "Made public". The Sept. 22 Berlin edit is now `kind: correct` and carries the new words itself (the hour, Kohler's revised resolution); the separate add-words and names ops on it are folded in.
- Forward "See" pointers removed (calendar notes point back): Sept. 19 and Sept. 21 Africa, Sept. 21 Nepal, Sept. 20 and 21 Yugoslav talks, Berding, the Yugoslav complaint, the Cuba shooting.
- The Ramsbotham paper of Sept. 22 is made a part of the tree's tripartite meeting of that day (`cal.1960-09-22.europe-and-the-alliance`), 10:30 a.m., since the paper is attached to that meeting's memorandum.
- The 460th NSC parent now has `also` for each matter and cites the three volumes that print it.

## Ops struck

- `cal.1960-09-17.latin-america-panama-4`: Farland's report of Sept. 17 is already entered in patch 6 (`cal.1960-09-17.latin-america-panama-8`); a `primary` on that entry replaces it.
- `cal.1960-09-23.europe-and-the-alliance-2`: Herter's meeting with Luns is already entered in patch 9 (`cal.1960-09-23.indonesia-3`); a `primary` on that entry replaces it.
- `cal.1960-09-23.berlin-and-vienna`: wrong day; replaced by `cal.1960-09-22.berlin-and-vienna-4`.
- `cal.1960-09-21.europe-and-the-alliance-turkey-2`: the publication of the letters, dated by Sarper "about a month" after July 8; replaced by `cal.1960-08.europe-and-the-alliance-turkey` (Aug., early).
- `cal.1960-09-21.laos-8`, the Paksane engagement of the night of Sept. 21–22: patch 11, now merged, entered the same engagement as `cal.1960-09-28.laos-4` ("By Sept. 28", from Dillon's report of Sept. 29). The add is turned into an `edit` (`kind: correct`) of that entry, which gives it the night of Sept. 21–22 from XVI 403 n.2, the range, and both cites.
- The add-words and names ops on `cal.1960-09-22.berlin-and-vienna` (folded into the edit), and the check on `cal.1960-09-18.congo` (patch 6's edit already moves that entry to Sept. 20).

## Entries added (31) and edits added (1)

- Trade and economic defense (IV 350, IV 134): the Council's approval of the advisory committee's recommendation, split from it (By July 12); Randall's talk with Burgess on COCOM (By Sept. 21); Mueller's ban on jeeps and crop-dusters for Cuba (By Sept. 21); COCOM's second annual review, due about a week later (Sept., late); Schwarz defeating Mansholt's moderation, and de Gaulle giving in to the farm organizations (By Sept. 21, Brandt's account).
- Oil (XII 91): Mueller's visit to Libya and its oil experts, Randall's talk with oil experts at the Embassy in Libya, Libya's rule on releasing acreage (all By Sept. 21).
- Laos (XVI 403, 404): Department telegram 323 of Sept. 20; the firing across the Mekong into Vientiane and Sarit's pressure to back Phoumi (By Sept. 21); Phoumi's capture of Paksane (Aug., about the 21st); Brown's talk with Kou Abhay after the audience (Sept. 22).
- Congo and Africa (XXIII 26, XIV 301): Comdt. Hirsch's request to the Air Attaché (By Sept. 22); Nkrumah's steps on Mali and Senegal (By Sept. 22).
- Nepal (XV 287): Price's mission to Kathmandu (By Sept. 22); Hagerty's press statement after Koirala's call (Sept. 22).
- Yugoslavia (II 181, X pt. 2 171): the U.S. Mission's action on the demonstrations (By Sept. 22), split from the complaint; Yugoslavia's approaches to Western Europe and the Basle meeting at which Blessing was asked to Belgrade (By Sept. 23).
- Turkey (X pt. 2 377): Sarper's advice to Gürsel on the date of elections (By Aug. 8); the publication of the letters (Aug., early); the advisory body of two members a province, Sarper's talk with the Minister of Justice on the trials, and the Tunisians' talk of a Maghreb federation (By Sept. 21).
- Others: the Asians' suggestions of an Eisenhower–Khrushchev meeting (By Sept. 23, Bohlen); Musolf's general report to the Coordinator and the request that he report Thơ's views (Sept. 23); Dillon's oral request to Mallory, the morning of Sept. 23.

## Ops added on tree entries

- `cal.1960-05-28.europe-and-the-alliance-turkey`: add-words (Gürsel spoke of elections within three months) and a check on the day.
- `cal.1960-08-08.europe-and-the-alliance-turkey`: primary (Sarper's account) and `follows` the new By Aug. 8 entry.
- `cal.1960-07-25.europe-and-the-alliance-turkey-3`: primary (X pt. 2 377 n.3, Warren's telegram 126 of July 20) and a check whether it is the same talk.

## Ops on another open patch's entries (patch-check cannot test them; merge those patches first)

- `primary` on `cal.1960-09-17.latin-america-panama-8` (patch 6): PM–60, Tab A. That entry holds Farland's report and the Department's same-day reply; under R17 the reply is this patch's `cal.1960-09-17.latin-america-panama-5`, and the merge should cut the reply's sentence from patch 6's line.
- `primary` on `cal.1960-09-23.indonesia-3` (patch 9): II 184 n.2.

## Events also entered in other open patches

- Patch 11, now merged, already cites X pt. 2 377 in the Committee of National Union's decision (`cal.1960-09.europe-and-the-alliance-turkey`, Sept., early) and in the postponement of the elections (`cal.1960-09-21.europe-and-the-alliance-turkey-4`), so no op is needed on them. The tree's `cal.1960-09.laos-2` (the offensive's failure, late September) is broader than the Paksane engagement and distinct.
- Patch 9's `cal.1960-09-23.laos` (embassy officers at Savannakhet, the morning) is the trip Hollis and Fromer put off on Sept. 22; no entry added for it here.
- Patch 9's `cal.1960-09-23.laos-3` (the three Foreign Ministers on Laos) is probably a part of this patch's dinner, `cal.1960-09-23.europe-and-the-alliance`; the merger should set `part_of` if the memorandum bears it out.
- Patch 7's `cal.1960-09-21.vietnam-2` and patch 6's `cal.1960-09-21.congo` are matters of the 460th NSC meeting; the merger should make them parts of `cal.1960-09-21.defense-3`.
- Patch 7 puts a `primary` (IV 28) on `cal.1960-09-21.trade`, and a primary, add-words and names on `cal.1960-09-21.congo-lumumba`; they agree with this patch's ops.

## Duplicate flags

Every "duplicate" and "one event?" flag patch-check prints is distinct: `--take keep`. They are same-day entries of one thread that record separate acts (the parts of the 460th NSC meeting, the Laos entries of Sept. 21 and 22, the Sept. 21 Turkey entries, the Yugoslav entries of Sept. 23, the Nepal and Panama entries), or tree entries of the same day on other matters (Newbegin's appointment of Aug. 27, the Esso price cut of Aug. 9, the continental-defense action of Sept. 21, Tito's call of Sept. 22, the Sino-Soviet talks of Sept. 22, the Soviet statements on Laos). The new Sept. 21 Turkey entries and Sarper's call are distinct from the merged postponement, `cal.1960-09-21.europe-and-the-alliance-turkey-4`. The one true duplicate, the Paksane engagement, is settled in the patch by the edit above.

## What waits

- Records cited but not read, behind "To check": telegrams 579 (Sept. 21) and 323 (Sept. 20) in the microfiche supplement of XVI, telegram 595 of Sept. 23, telegram 479 of Sept. 22, SecDel/MC/4, 48, 49, 61 and 26, the RIIA texts of the Khrushchev–Gürsel letters, and FRUS 1958–60, I, 585–586. Each waits for a Sonnet reader.
- Every document on the list has its entry or its cite.

## Disregarded under R0

Nothing in the audit brief narrowed what is an entry. The reader's note gave "only transmits" (R18) for the covering memoranda; tested above, it holds for each, as R8a and R18 allow. The reader's own framing of the run as "30 documents" did not limit the entries the notes date.
