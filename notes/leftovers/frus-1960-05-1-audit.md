# FRUS May 1–4, 1960, list 1: the audit

Patch `inbox/2026-12-02-frus-1960-05-1.yaml`, audited in place by Opus, Dec. 2, 2026. Patch 3 was merged by another agent while this audit ran; the patch was checked again against the tree after that merge. `./bib patch-check` shows 0 errors and 49 warnings, all of two kinds: "one event?" notices and duplicate flags on new entries of a day that holds other entries of the same thread. Every one of them is a distinct act (below). Nothing was merged, built, committed or pushed.

## What was read

All 27 documents of `notes/frus-reading/1960-05-1.tsv`, from `sources/frus-text/1960-05.json.xz`: the text, the source note and every footnote. The long estimates (III, microfiche supp., docs. 251 and 252) and the IO paper (II, doc. 138) were checked figure by figure against the lines. The tree's entries of May 1–5, the ledger for those days and for every other day the patch touches (Apr. 12–30, May 10, 13, 14, 15, June 3, Dec. 21), and patch 3 (`inbox/2026-12-02-frus-1960-05-3.yaml`) were read for duplicates; patch 2 exists only as ledger claims, which were read. Patches 4 to 8 do not exist yet.

## Counts

- Ops in the reader's patch: 45. Held as written or nearly so: 12. Corrected: 31. Struck: 2 (the `add-words` and `names` ops on the dinner, folded into one edit). Added: 20 (18 new entries, 1 edit of a tree entry, 1 `follows`). The patch now has 63 ops.

## The three "set for" entries of May 1

- `cal.1960-05-01.berlin-and-vienna` (doc. 140): borne out. The schedule's 10 a.m. meeting of the four was held as a restricted session at 10 a.m. at the German Consulate General (doc. 140), then the larger meeting immediately after (doc. 141). The edit is kept as `kind: correct`; its settling sentence wrongly named "the Papers" and now names doc. 140. The line was cut from 128 words to about 110 and gains Herter's point that Summit subjects interlock.
- `cal.1960-05-01.testing` (doc. 142): borne out; Secto 48 says the Five met at 5 p.m. The settling sentence wrongly named "the Papers" and had a double period; fixed. The line was cut from 131 words to about 115 and gains Herter on Western disunity (France alone rejecting the Geneva delegation's paragraph) and Couve de Murville's concession on hidden ICBMs.
- `cal.1960-05-01.europe-and-the-alliance` (doc. 145): the reader left the "Set for 8 p.m." line and added "Held: ..." words and a note-only edit. That is now one edit, `kind: correct`, settling "Check: that it was held." The line says the dinner was held, names the three ministers and tags them, and keeps the Check on the place. A `follows` puts it after the Herter–Couve talk ("earlier that evening").

## The main corrections

- Doc. 145 held two separate acts: Herter's talk with Couve de Murville on May 1, and his telegram to Dillon of May 2, 9 p.m., with his judgment of French intransigence. Split (R8a, ruling 114): the telegram is the new `cal.1960-05-02.europe-and-the-alliance-france-2`. The May 1 talk's "Check: the day" is settled by doc. 142, which dates the meeting May 1, 5 p.m.
- Doc. 141, a meeting of several matters, is now a parent with one part: `cal.1960-05-01.europe-and-the-alliance-2` (the Summit as discussion, not negotiation; what goes to NATO; the press line; no comment on Turkey). The parent's line was cut from 125 words to about 108.
- Lloyd's report to the North Atlantic Council (`cal.1960-05-02.testing-2`) is now a part of the tree's Council session, `cal.1960-05-02.europe-and-the-alliance`.
- Dillon's letter to Fulbright (XIII, doc. 145) was released to the press the same day (n.1), so its "Made public:" sentence is struck.
- Doc. 359 was signed by Hart for Acting Secretary Henderson, not by Henderson; the line says "over Acting Secretary Henderson's name" and adds the risk of a stalemate driving the RPP underground.
- Stutesman's memorandum (PM–44): the time field was the reply's deadline, 3 p.m., not the act's; struck, the entry tagged `ok:fields-time`, its Check gone.
- Ngon Sananikone's suggestion of Apr. 29 was made to the Embassy, not to Smith by name; fixed, and he is tagged `name:ngon-sananikone` (the FRUS persons list holds him). The Embassy's report of Apr. 30, a separate act, is a new entry.
- Franklin Long is tagged `name:long-franklin-a` on the Minuteman conference and named in the line; the conference's unprinted discussion of seismic research is noted.
- The INR words added to the petition entry of Apr. 26 now follow the record: about half the signers sat in Bảo Đại's cabinets; three were Diệm's ministers "for short periods".
- Forward pointers struck: four entries dated before the document that reports them pointed forward ("See [[later]]"); the later entries point back instead.
- Document numbers taken out of lines (R8a): "telegram 1920" in Smith's letter, "Instruction A–99" in the December entry. The estimates keep their numbers, as the tree's NIE entries do.
- "Check: the day" struck on the Standard Oil call of Apr. 27: doc. 514 n.4 dates Rubottom's memorandum of that conversation Apr. 27. Gray untagged on Hill's briefing, which he only reported later.
- Lines over about 100 words cut: the IO paper (132 to about 110), Dillon to Fulbright, the May 2 Cuba meeting, Turkey, the Norstad conversation, SNIE 65–60, the NIE (which now gives the manned-satellite estimate and drops a dissent the text does not bear: the Army's footnote agrees with the planning date). A few rich lines stay at 105 to 115 words: the NIE, Secto 48, doc. 140, the OCB plan for Thailand; each record holds that much that matters.
- Lines left at about 100–110 words and held: Brussels on Nkrumah, the Chile balance sheet, Berckemeyer, Martin on oil, Luns and Herter, the draft telegram to Durbrow, the Laos telegram of May 2.

## Entries added from the documents and their notes

- `cal.1960-05-01.testing-2`: the luncheon of May 1 where the French idea of controlling delivery vehicles was set out (doc. 142, Lloyd's reference), with Check on who was there.
- `cal.1960-04-28.testing`: the Geneva delegations' report of Apr. 28 (doc. 142 n.1). `cal.1960-04-29.testing-2`: the U.S. delegation's draft paragraph on Summit tactics, which France alone did not accept (doc. 142 n.3).
- `cal.1960-04-12.congo`, `cal.1960-04-15.congo`, `cal.1960-04-23.congo`: Accra's telegrams 795 and 825 and Lumumba's visit to Accra, Apr. 15–19 (XIV, doc. 100 nn.3, 5).
- `cal.1960-04-25.laos-2` (Smith with Phoui, from telegram 2738), `cal.1960-04-30.laos` (telegram 2766), `cal.1960-04-30.laos-2` (telegram 2763, the evidence on Americans backing candidates).
- `cal.1960-04-25.latin-america-peru`: Rubottom's talks "last week" with the parties to the Cerro de Pasco suit, Apr. 25–29, Check: the day.
- `cal.1960-05-03.indonesia-4` (Luns with Lloyd on West New Guinea and the British parachutes, by May 3) and `cal.1960-05-03.congo` (Wigny's statement on the Congo, by May 3), both from Luns's account to Herter.
- `cal.1960-04-21.indonesia` (Parsons asks for the estimate) and `cal.1960-04-28.indonesia` (Djakarta telegram 3052), from SNIE 65–60's notes.
- `cal.1960-05-02.europe-and-the-alliance-france-3` and `-4`: de Gaulle's San Francisco statement on self-determination and his half day at Palo Alto, both "By May 2", from Dillon's memorandum.
- An edit of the tree's `cal.1960-04-26.europe-and-the-alliance-france-2` ("Set for Apr. 26 ... a statement by de Gaulle in New York"), `kind: correct`: VII, pt. 2, doc. 171 n.1 shows it made, at a luncheon at the Hotel Astor; the hour band and the Check settled.

## Duplicates

- Across open patches: none. Patch 3's entries of May 2, 3, 10 and 15 on the same threads (the oil cartel report, Djakarta telegram 3107, Mann with Falcón Briceño, the Grimsby strike) are other acts. Patch 2's ledger claims on May 3–5 (the CDNI's communiqués and new party, Dillon to Smith of May 5) are other acts.
- Against the tree: none is a true duplicate. Each duplicate flag patch-check prints is a distinct act and should be settled at the merge with `--take keep`: `cal.1960-04-25.laos-2`, `cal.1960-04-28.cuba-4`, `cal.1960-04-29.testing-2`, `cal.1960-04-30.laos-2`, `cal.1960-05-01.berlin-and-vienna-2`, `cal.1960-05-01.berlin-and-vienna-3`, `cal.1960-05-01.congo-2`, `cal.1960-05-01.europe-and-the-alliance-2`, `cal.1960-05-01.testing-2`, `cal.1960-05-02.europe-and-the-alliance-france`, `-france-3`, `-france-4`, `cal.1960-05-02.latin-america-panama-2`, `cal.1960-05-02.testing-2`, `cal.1960-05-03.defense-2`, `cal.1960-05-03.indonesia` and `cal.1960-05-03.indonesia-2` (against patch 3's Djakarta telegram, `-3`, now in the tree), `cal.1960-05-03.indonesia-4`, `cal.1960-05-03.vietnam-2`, `cal.1960-05-03.vietnam-3`, `cal.1960-05-04.latin-america-panama-2`, `cal.1960-05-10.oil-2` (against patch 3's `cal.1960-05-10.oil` and `-oil-3`, other acts).
- Ops on an entry that only another open patch adds: none. The merge order is free.

## What waits, and on what

- The records the notes name and FRUS does not print stand behind "To check:" (Secto 54; Deldi 146; the Geneva report of Apr. 28; Accra 795 and 825; circular 1439; telegrams 1920, 2738, 2763, 2766, 3052; Rubottom's memoranda of Apr. 27 and May 2; the OCB briefing outline; Parsons's memorandum of Apr. 21; Calhoun's memorandum of May 6; Brentano's letter). They are in the National Archives; telegrams 2763, 2766 and 3052 are in the FRUS microfiche supplements, not in the series' copies.
- Not entered, for a later pass: doc. 142 n.6 names Deldi 69 of Apr. 6 and Fidel 69 of Apr. 12 and is unsure which is meant; the tree's April entries were not searched for them. XIII, doc. 145 names the Secretary-General's report of Apr. 8 on Suez transit and an earlier House resolution like the Douglas amendment; the tree was not searched for either.
- The day's order (R25c) was read from the lines for May 1–3; `tools/times/day_order.py` was not run, because a full build was running in the checkout. The pairs left without a link have no order in their records: Brentano's letter against the 10 a.m. session; the Brussels and Washington telegrams of May 1 against the Istanbul meetings.
- Nothing in the brief narrowed what is an entry, and nothing was disregarded under R0.
