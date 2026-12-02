# FRUS survey, Feb. 19–25, 1960 (list 5): the audit

Patch `inbox/2026-12-02-frus-1960-02-5.yaml`, audited Dec. 2, 2026 (Opus). `./bib patch-check` ends with 0 errors and 117 warnings, all of them the merge's duplicate flags and "the day also holds" notices, taken up below.

## What was read

All 28 documents of `notes/frus-reading/1960-02-5.tsv`, whole, with their source notes and footnotes, from `sources/frus-text/1960-02.json.xz`. Also FRUS 1958–60, I, doc. 105 (Durbrow's telegram that doc. 106 answers), VI, doc. 463 (Castro's speech of Feb. 24), XV, doc. 543 (the highway loan telegram), and the Public Papers of Feb. 21 to Mar. 2, 1960 (`sources/ppp-text`), for the trip's hours and places. I checked every line against its page, word by word, and every time against Python's zone data.

## Counts

- Ops read in: 103 (98 adds, 3 primaries, 1 add-words, 1 place-key).
- Held as written: 5.
- Corrected: 94. In 53 the line itself was rewritten (a misreading, a document's number or form taken out, a line brought to about 100 words, or substance put in from the record); in the rest the note was fixed (a full stop before "Made public:", stray double parentheses, "See" links to the entries of lists 1–3 now in the tree, Names and tags). "Made public:" was taken off 18 entries whose acts were public at the time (a speech, a departure, a crash, a newspaper story, a state visit, an announcement).
- Struck: 4. Three adds that duplicate other patches' entries, and the `primary` on `cal.1960-03-03.philippines`, which said the opposite of the line; it is now a `check`.
- Added: 21. Seventeen new entries the reader missed, three ops on list 4's and list 6's entries, and one `check` on a tree entry.

## The main corrections

- Guatemala's B–26s (`cal.1960-02-20.latin-america-2`): the reader wrote that Britain and Italy were still seeking arms sales to Cuba and the Dominican Republic. Irwin's letter says the U.S. had stopped British and Italian jet sales to those two countries, and that Cuba's and the Dominican Republic's search for arms would go on. Corrected.
- Thailand (`cal.1960-02-18.thailand`): it was Thanat who was back from Djakarta, not Johnson.
- Djakarta's clock: Jones's telegram of 10 p.m. is 14:30 UTC (Djakarta was 7½ hours ahead in 1960), not 15:00.
- The 96th Beam–Wang meeting (`cal.1960-02-23.china`) carried the hour of Beam's report (7 p.m.) as the meeting's hour; taken out, with "Check: the hour". "Eisenhower" was in its Names but not in its line; Zhou Enlai, Chen Yi and Matsumura are named and tagged. The instruction of Feb. 18 had "Chou En-lai"; it is now Zhou Enlai, by R19a.
- Jani's talk with the Army attaché is "By Feb. 19" (the telegram says "recently"). Djuanda's meeting with the military ministers now has its morning range. Castro's restrained speech has its night, the bombing of the sugar mill its early morning, the OCB luncheon and the two Rio luncheons their midday ranges.
- The press stories of Feb. 24 (`cal.1960-02-24.berlin-and-vienna`) were joined to Grewe's and Kohler's comments on them; the comments now sit in the conversation's entry, and the stories stand alone. The Working Group's meeting of Feb. 23 had the confusion over the NATO guarantee the wrong way round: the meeting cleared it up.
- Korea: the reader had "By Feb. 17" inside the line and two acts in one entry. Cho Pyong-ok's death is now an entry of its own (`cal.1960-02-17.japan-and-korea-rhee-2`), and McConaughy's condolence call follows it.
- Philippines: the Department's proposal of Feb. 19 and the Philippine agreement to it were one line; the agreement has no date in the record, so the line keeps the proposal, and the agreement is a `check` on the tree's `cal.1960-03-03.philippines`, which says the agreement ended Mar. 3. The `primary` ops on Apr. 26 and June 2 now say they stand for the date alone (`on: date`).
- Feb. 21 meeting at Herter's house: the telegram to Paris that the meeting decided on was taken out of the part on the French and made an entry of its own; Moch's warning to Eaton, which the meeting reports, is an entry too. The parent line no longer lists the agenda.
- Herter's report on European economic problems: the parent line is now the act; the hand-carrying to Eisenhower on Feb. 27 is its own entry.
- The Alessandri talk (`cal.1960-02-29.latin-america-trip-2`). FRUS prints Feb. 19. The reader dated it Feb. 29. I checked this. Eisenhower was in Washington on Feb. 19, and in the talk he speaks of his meetings with Kubitschek and Frondizi, which took place Feb. 23–28. The source text puts the talk at 4:30–5:30 p.m. The Public Papers place the President at La Moneda at 4:07 p.m. and at the Embassy residence at 6:05 p.m. on Feb. 29 (pp. 248, 250). On Mar. 1 the afternoon is not accounted for, so that day is not ruled out. Feb. 29 stands, because a misprint of "29" as "19" is the simplest reading and the hours fit. The note keeps "Check: the day" and gives the evidence.

## Duplicates across patches

- List 4 claimed first and keeps Durbrow's telegram of Feb. 18 (`cal.1960-02-18.vietnam`) and the special NSC meeting on the cut-off (`cal.1960-02-18.testing`). This patch's `cal.1960-02-18.vietnam-2` and `cal.1960-02-18.testing-5` are struck and their ledger claims released. The Vietnam add held nothing that list 4's line lacks. The NSC add held Farley's statement of the decision and an hour. These now go on list 4's entry by two ops in this patch, for the merger: `add-words` on `cal.1960-02-18.testing` (Farley's account of the decision, cited to III supp., doc. 533) and `check` on `cal.1960-02-18.testing` (Herter's call of Feb. 15 set the meeting for 9 a.m., before the 10 a.m. NSC; the reader had said 10 a.m.). Farley's own memorandum (`cal.1960-02-19.testing-2`) now states the decision in his words. List 4 merges first, so both ops apply when this patch merges.
- List 6 has claimed `cal.1960-02-24.cuba-6`, Castro's televised economic speech of Feb. 24 (doc. 463). FRUS points from Rubottom's mention of a speech "scheduled ... in Holguin" to that document. So the reader's one-clause entry, `cal.1960-02-24.cuba-2`, is the same event. It is struck and its claim released. What it held goes on list 6's entry by a `check` op in this patch (Rubottom expected the speech at Holguín). That op waits in the deferred file until list 6 merges.
- The tree's `cal.1960-02-23.latin-america` (Feb. 23–26) and `cal.1960-02-29.latin-america-trip` (Feb. 29–Mar. 1) put several events in one entry each. The address to the Brazilian Congress (`cal.1960-02-24.latin-america-trip-3`) and the Alessandri talk are kept as entries of their own, with "See" to those entries. Those two entries should later be split.

- List 6 (now written) enters FRUS V supp., doc. CH–30 as `cal.1960-02-29.latin-america-trip-3`, Alessandri and Eisenhower on economic problems. Krieg drafted it as US/MC/26, next after CH–29 (US/MC/25), which this patch enters as `cal.1960-02-29.latin-america-trip-2`, so the two are most likely one sitting. That is for list 6's auditor or the merger: make the two parts of one sitting, or link them with `follows`. Neither entry is struck. List 6's `cal.1960-02-25.latin-america-trip-5` (Schmidt with Herter "just after the luncheon with Lafer") should follow this patch's `cal.1960-02-25.latin-america-trip-2`. Both patches add the same `place-key` for San Carlos de Bariloche; the second one merged needs no key of its own.

## The merge's duplicate flags

None is a true duplicate. Settle every flag with `--take keep`. The flags fall into four groups. The Feb. 21 meeting and its parts (`cal.1960-02-21.testing` through `-9`). The European parts of Feb. 21. The Bot meetings and the Indonesia cables of Feb. 19. And acts of one day that differ from the tree's entries of that day: `cal.1960-02-15.testing-3`, `cal.1960-02-18.cuba-6`, `cal.1960-02-18.cuba-7`, `cal.1960-02-18.indonesia-2`, `cal.1960-02-19.berlin-and-vienna-2`, `cal.1960-02-19.berlin-and-vienna-3`, `cal.1960-02-20.berlin-and-vienna-2` and `cal.1960-02-29.latin-america-trip-2`.

## New entries the audit added (17)

The noon briefing of Feb. 24 on the plebiscite story. Mein's briefing papers for Bot (Feb. 17). Bot's arrival (Feb. 19). The U.S. refusal of KLM's West Coast landing rights, and the Dutch press campaign over it (both "By Feb. 21"). Hill's draft "Cuba, Castro, and Communism" (Feb. 23). The five-power principals leaving Washington (Feb. 20–21). The telegram to Paris after the Feb. 21 meeting. Moch's warning to Eaton ("By Feb. 21"). Herter carrying his economic report to Eisenhower (Feb. 27). The Shah pulling his troops back from the Shatt al-Arab ("By Feb. 20"). Cho Pyong-ok's death ("By Feb. 17"). Ramsey's notation of Feb. 29, split from Morgan's undated one, which is now "By Feb. 29". Kubitschek's advice to Cuba's Ambassador ("By Feb. 25"). López Mateos's talks in Brazil on Operation Pan America ("By Feb. 25"). The Navy's public word that the U.S. will keep Guantanamo ("By Feb. 20"). Wormser's remark on the new organization's aid role ("By Feb. 20"). All are claimed in the ledger under this patch.

## The day's order

Links added where the records show the order. The reports follow the acts they report (Burgess after Wormser's remark; Irwin's letter after the Shah's withdrawal; Herter's meeting after Moch's warning; Herter to Jones after the Dutch press campaign). The Columbine III talk follows the air crash, which it discusses, and Kubitschek's talk with the Cuban Ambassador. Lafer's meeting follows López Mateos's visit. The OCB luncheon follows Mallory's memorandum, which calls it "today's". The press stories, the noon briefing and Grewe's call with Kohler on Feb. 24 run in that order. The Columbine III talk no longer follows the Rio luncheon: both have their own times.

## What waits

- Lansdale's memorandum (`cal.1960-02-19.vietnam`) answers list 4's `cal.1960-02-18.vietnam`. A link to it fails `patch-check` until list 4 merges, so the note points to the tree's `cal.1960-02-15.vietnam` for now. After list 4 merges, the merger may change the link to `See [[cal.1960-02-18.vietnam]]`.
- These have no name entry and are left untagged: Moch, Bot, Jani, Sukendro, Fales, Barbosa da Silva, García Bárcena, Vergara, Krieg, Wormser, Hightower, Middleton, Morgan, and John C. Hill of ARA, who is not Robert C. Hill.
- The texts of the telegrams the notes cite are not printed (Bonn 1579 and 1578, Karachi 1942, Djakarta 2199, 2266, 2279, 2281, 2290, The Hague 1111, Tousi 113, Warsaw 1314, G–145, 975, Manila 2473, 2582, 2789, Seoul 584, 626) and stay behind "To check:". So do the German disarmament paper, Wallner's memorandum on Bot, Chadbourn's letter, the Feb. 23 Working Group record, O'Connor's notes and despatch 1256.
- Nothing was disregarded under R0. Neither the batch brief nor the orchestrator's message narrowed what is an entry.
