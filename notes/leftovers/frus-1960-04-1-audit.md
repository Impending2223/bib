# FRUS April 1–5, 1960, list 1: the audit

The patch is `inbox/2026-12-02-frus-1960-04-1.yaml`. `./bib patch-check` shows 0 errors and 98 warnings (the duplicate flags below, and one note that the edit of `cal.1960-02-20.latin-america-2` sets only `n`, which it must, since it takes out a "To check:"). Nothing was merged, built or committed.

## What was read

- All 28 documents of `notes/frus-reading/1960-04-1.tsv`, whole, with their source notes and footnotes, from `sources/frus-text/1960-04.json.xz`.
- To settle "Wednesday" in doc. 408: FRUS 1958–60, II, docs. 410 and 414.
- The tree's calendar entries of every day the patch touches, the ledger, and the open patches of April lists 2 and 3 (lists 4 and 5 had no patch yet).
- Every name tag against the Names register (the keys `everyone()` in `tools/bib/lives.py` gives, written out for the purpose).

## Counts

- The reader's ops: 74. That is 71 new entries, the `kind: expand` edit of `cal.1960-04-01.defense`, and two `primary` ops (on that entry and on `cal.1960-03-25.defense-2`).
- Held: all 71 new entries; none struck. 46 of them were corrected (the line, the note, the tags or the fields); 25 hold as the reader wrote them. The expanded Minuteman line was rewritten; both `primary` ops hold.
- Added by the audit: 15 new entries, a `names` op (Gray) and a `follows` op on `cal.1960-04-01.defense`, and the settling edit of `cal.1960-02-20.latin-america-2`. The patch now has 92 ops, 86 of them new entries. The 15 new ids are claimed in the ledger under `2026-12-02-frus-1960-04-1`, the name the reader's 71 claims use.

## The main corrections

- "Wednesday" in doc. 408 is Apr. 13. The delegation's telegram of Apr. 8 (doc. 410) has the committee vote "now fixed for April 13–14", and Hager's memorandum of Apr. 13 (doc. 414) reports the voting begun that day. The line now says "Wednesday, Apr. 13", the note gives the two documents, and the reader's Check is gone.
- Name tags. `name:belcher-page-h` is Page Belcher, the Oklahoma Representative; the Consul General at Nicosia is Taylor G. Belcher, `belcher-taylor-g` (two entries). `ferguson-c-vaughn-jr` is not in the register; the register's key is `ferguson-c-vaughan-jr` (two entries). Amery's tag is now `amery-harold-julian`, the register's entry that carries his 1958–60 office; `amery-julian` is a second entry for the same man (used once, Jan. 1962) and wants a row in `sources/frus-joins.yaml`. The FRUS keys for Foot, Bock, Platzer, Correa, Fitzmaurice, Drew, Cadieux, Lampert, Flesch, Roseman and Núñez Jiménez are all register entries and hold. Kutchuk keeps the tree's key and spelling (`kutchuk-fazil`, "Kutchuk"), not FRUS's "Kuchuk".
- Tags and names added for people in the lines: Hager and Henderson (Horace E., of IO) at Herter's meeting on the human rights statute; Swing; Quadros; Krebs; Peterson (two entries); Hutchinson; Gardiner and Anspacher (the Country Team of Apr. 2); Thacher; Vallon; Roderick and Stewart (C. Allen); Arey; Hare (John, of the British delegation); White (Thomas D., the dissenting Chief); Rhee; Gates; Gray on the Minuteman entry. Tags taken off people no line names: Lay (Apr. 23), Herter (June 27), Trần Văn Chương (the Peterson meeting), Makarios (Kutchuk's appeal), Dulles (the Bavarian elections).
- Numbers out of the lines (R8a): Deptel 724, telegrams 783 and 784, 970 and 971, CA–10924, NAC Action 60–75 and the CIA paper's 67 pages are now in the notes only.
- Lines held to about 100 words (ruling 114). Nine ran to 110–124 and were cut; a few rich records stay at 105–113 (Dean of Apr. 1, the McConaughy cable, the Diệm–Williams talk of three hours), each the record's points without the asides. Lines that missed the record's substance were filled: the Minuteman line now has Douglas's force figures (Atlas, Titan, Polaris) and Gray's briefing; the NATO conclusions the German memorandum, Bonn's report and Gates's paper; the Cuba part the "no rallying point"; the Near East talk Smith's two years; Bonsal's cable the "further US aggressions" point; the Rubottom–Eastland call Swing and the trip proviso.
- Errors of fact: the Bavarian elections entry gave Dulles's remark of Apr. 1 as part of the Mar. 27 act (taken out); the Apr. 1 line on West Germany joined two separate findings of the estimate (now apart); Couve's briefing was placed "at the Embassy", which the cable does not say (taken out); the Dillon–Bock line tied Dillon's year-end hope to the Vienna Memorandum claims, which the record ties to the counterpart settlement (rewritten); the Panama call had Stewart and Roderick untagged.
- "Made public:" taken off acts public at the time (ruling: only acts not then public): Makarios's speech of Apr. 1, Kutchuk's appeal of Apr. 2, the Bavarian elections, Bock's trip, the breakdown of May 6.
- Fields. The NATO conclusions carried the telegram's hour (8 p.m.) as the act's: the time is taken out and the note says the hour is the telegram's (`ok:fields-time`). Places the record does not give are taken out (Makarios's speech, Kutchuk's appeal, the breakdown of May 6, the unsigned memorandum of June 16). The first Rubottom–Eastland call takes the morning: the second came "later in the morning".
- Order (R25c): the Cuba part now follows Anderson's (item 2 runs on into the later items), Minuteman follows the Cuba part (Action 2206 before 2207), Dean's cable of Apr. 1 follows García Robles's refusal it reports, the Tweedy meeting follows the Dhanis and Satterthwaite exchanges it recounts, the Apr. 3 Cyprus meeting follows Foot's call on Makarios, Cushing's memorandum follows his Havana visit. No other pairs on these days show an order in the lines or the documents.
- The settling edit: `cal.1960-02-20.latin-america-2` (Irwin's letter) loses "To check: the Department's reply" and gains "Reply: [[cal.1960-04-06.latin-america-6]]", with GT–27 n.5 and the Apr. 4 recommendation named (`settles:` lists the sentence).

## Entries the audit added (R5, R17)

- Mar. 31: a newspaperman asks State about defectors "pressured" to testify; that night a colleague of Rubottom's calls Swing (doc. 496).
- By Apr. 1: García Robles refuses Cuba's Amador any bilateral assurance (doc. 407); Dhanis asks Ferguson whether the CIA could help in the Congo elections; Satterthwaite tells his callers he will inquire; the CIA Africa Division's outgoing cable, not found (FRUS 1964–68, XXIII, doc. 3).
- Apr. 2–3: Makarios calls Kutchuk's 100 square miles "unacceptable", split from Kutchuk's appeal (a statement and its answer). By Apr. 3: Foot sees Makarios and gets his approval for the ministers' meeting (doc. 351).
- Apr. 3: Bonsal's despatch with a suggested reply to a Cuban note (doc. 498).
- By Apr. 4: Washington approves the $4.6 million added counterpart for Vietnam's military budget and tells the field (doc. 129).
- Apr. 5–8: de Gaulle's State visit to Britain (IX, doc. 109 n.1); the tree had his London talks but not the visit.
- By Apr. 5: Cushing's five days in Havana. March: Marinello tells Berrellez of AP the PSP has 130,000 members (doc. 497).
- Apr. 6: Dean's plan to brief the Western European group and pool the liaison officers' work, taken out of the Apr. 5 meeting's line, where the reader had it as agreed (doc. 408).
- June 16: the unsigned memorandum attached to the CIA paper's cover sheet (doc. 513 n.1; ruling 124's reading).

## Duplicate flags for the merger

Every "a duplicate of ...?" flag patch-check prints for this patch is a distinct event: settle each with `--take keep`. They are same-thread, same-day pairs (the NSC parts against the Minuteman entry; the Trombay, Crowflight, Polaris and Parsons-memorandum entries of the tree against this patch's different acts; the Jan. 1960 Guatemala strike against Ydígoras's remark; the March and June Cuba entries against Alekseyev, the CIA schemes, Khrushchev's letter, Raúl Castro in Prague and the Swan Islands note). None is a true duplicate.

Across patches: no event of this patch is in list 2 or list 3. List 2's `cal.1960-04-04.vietnam-7`, `cal.1960-04-06.vietnam` (Durbrow tells Diệm of the $4.6 million) and `cal.1960-04-06.vietnam-3` (Diệm's map for Durbrow) are other acts of the same days as this patch's Thuận and Diệm–Williams entries; list 2's `cal.1960-04-01.congo-6` (Burden back from the Congo) is not this patch's Congo matter.

## For the merger

- List 2's `cal.1960-04-01.europe-and-the-alliance-2` (the Council on NSC 6006, Scandinavia) is item 1 of the 439th meeting: set `part_of: cal.1960-04-01.transition-and-staff-nsc` on it, and `follows: [cal.1960-04-01.europe-and-the-alliance-2]` on this patch's `cal.1960-04-01.europe-and-the-alliance-federal-republic` (item 1 before item 2). The parent's `also` now holds `europe-and-the-alliance`. List 2's `cal.1960-04-06.europe-and-the-alliance-3` (the President's approval of NSC 6006/1, Apr. 6) is a separate act on another day, like this patch's `cal.1960-04-06.defense-6`: not a part.
- This patch has no op on an entry only another patch adds. List 3 has ops (`primary`, `add-words`) on this patch's `cal.1960-04-11.transition-and-staff-nsc` (Twining's memoranda), so this patch merges before list 3.
- The expanded line of `cal.1960-04-01.defense` keeps the tree's claim map, whose rows give Watson, 370–71, and the via row "all" of the line. Watson was cited for the old line (Douglas's recommendation, the quotation, the approval); the figures now added rest on FRUS III, doc. 94, which the `primary` op puts first. The map's rows want narrowing to the old words after the merge.

## What waits

- Records the documents name and FRUS does not print, behind "To check:" or Check: Embtel 742 and Deptel 724 (Seoul), the Department's telegrams 783 and 784 (FRUS XVIII's Supplement), NAC Document 60–54, Lodge's telegrams 970 and 971, Bonsal's despatch 13, the CIA's Congo cable, the unsigned memorandum of June 16. Twining's two memoranda of Apr. 11 are read by list 3 from the III microfiche supplement.
- Not entered, the record giving no date at all: Bock's word that Austria's Article 26 legislation was in draft before Parliament; the Swiss transmitter and the Baracoa television plan in Cushing's memorandum; the plans for the University of Havana; the Vietnamese delegation to Phnom Penh. Lay's memorandum of Apr. 27 reporting the President's approval of Apr. 23 is a transmittal (R18). Durbrow's $130 million ceiling of the start of fiscal 1960 falls in 1959 (R1).
- Nothing waits on the Drive.

## Disregarded under R0

Nothing in the brief narrowed what is an entry. The brief's "possibly cal.1960-04-06.europe-and-the-alliance-3" as a part was weighed and not followed, for the reason above, not under R0.
