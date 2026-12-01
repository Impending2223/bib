# Audit of the FRUS reading of July 16–21, 1960 (patch `inbox/2026-11-29-frus-1960-07c.yaml`)

Auditor: Claude (Opus), Nov. 30, 2026. Brief: `notes/briefs/frus-1960-07c-audit.md`. The owner's words, Nov. 29, 2026: "Do a reading run on uncited FRUS documents for the second half of July 1960." `./bib patch-check` on the audited patch: 0 errors, 215 warnings (possible-duplicate notices and two notices on n-only edits). Nothing merged, built, committed or pushed.

## What was read

All 62 documents of `notes/frus-reading/1960-07c.tsv`, whole, with their source notes and footnotes, from `sources/frus-text/1960-07.json.xz`. This includes NSC 6011 (XII, doc. 89) read through to its end; the reader had read only its opening. The statute 74 Stat. 776 was read at govinfo for one new entry; the Public Papers' statement of July 21 (1960–61 Pub. Papers 583) was read in `sources/ppp-text/`. The calendar's entries of every day the patch touches were compared in the tree, the ledger and the other open patch, `inbox/2026-11-29-frus-1960-07d.yaml`.

## Counts

- The patch held 149 ops before the audit (122 adds). It now holds 238 (204 adds, 5 edits).
- Ops checked: all 149.
- Ops changed: about 75 of the reader's adds and ops were corrected in place (words, names, tags, places, times, follows, notes).
- Ops struck: 5. Three adds were duplicates of tree entries or misfiled, and two ops were folded into an edit (below).
- Ops added: 85 new entries, 3 edits, and 7 additive ops (primary, add-words, names, follows).

## Struck or turned into ops on existing entries

- `cal.1960-09-29.yugoslavia` (Tito and the nonaligned leaders' effort, Sept. 29) duplicated the tree's `cal.1960-09-29.soviet-union`. It is now a `primary` (doc. X/169) and an `add-words` on that entry. Its ledger claim is released.
- `cal.1960-07-13.latin-america-peru` (Lavalle's note asking for a Foreign Ministers' meeting) duplicated the tree's `cal.1960-07-13.cuba-4`. It is now a `primary` (doc. V/PE–47 n.10), an `add-words` and a `names` op on that entry. Its ledger claim is released.
- `cal.1960-12-09.europe-and-the-alliance` (the U.S.–Romanian exchange notes) was filed under the wrong thread. It is re-added as `cal.1960-12-09.comecon`, and the old claim is released.
- On the Aug. 19 Chang Myon entry, the reader's `primary` and `add-words` are replaced by one `edit` (base f4610858, `kind: correct`). The editorial note of doc. XVIII/327 dates the confirmation Aug. 19, by the House of Representatives, 117 to 107 (telegram 215 of Aug. 19). The reader said this settles the date, and it does. The edit removes "Check the date." from the line (`settles`), reads "House of Representatives" for "Assembly", gives the vote, and says in the note what settles it.

## The two Dillon entries

- `cal.1960-07-18.europe-and-the-alliance-2`: a new edit (base f0bceddd) takes out "To check: doc. 163", since doc. 163 is now cited as the primary record. It keeps the summary telegrams and briefing papers of Lot 64 D 559, CF 1724 behind "To check:". It also settles "Check: the place" (the memorandum is dated Belgrade) and says so in the note. "Belgrade." and the Yugoslav participants were added to the reader's `add-words`, and the names op now also names Vladimir Popović, Primožić and O'Shaughnessy.
- `cal.1960-07-19.europe-and-the-alliance-2`: a new edit (base 98ba7478) takes out "To check: docs. 164–168", since all five memoranda are now read and cited. A `follows` op puts the meeting after Dillon's private talk with Koča Popović (doc. 164: "Prior to the meeting").

## Corrections to the reader's entries (the chief ones)

- Vietnam: the July 11 entry now includes Vũ Văn Thái's possible resignation, the government's coolness toward the Brookings–Ford project, and Diệm's word "treachery". A "Check" that only restated Durbrow's covering letter is gone. On July 13 the "Check: the day" is dropped, since "two days later" settles it. On July 18 Dr. Tuyến is named in full and tagged.
- Congo, July 16: Hammarskjöld's talk no longer says "on a Saturday". It now names Sékou Touré and Kettani, and Lodge is no longer named or tagged.
- Congo, July 17: Timberlake's figures (100,000 Europeans may fall to 10,000) are added. Timberlake's talk with Bomboko and Kanza is split from the airport scene into its own entry dated "By July 18".
- Congo, July 18: Lodge's 8 p.m. telegram is split from Slim's afternoon talk (R25b), and the new entry follows the talk.
- Congo, July 20: in the Security Council entry, two acts belonging to other entries (Slim's request of July 18, the Wigny call) are taken out, and the entry now follows the Wigny call. The Wigny call now follows telegram 92, because Lodge saw Wigny "after receipt Deptel 92". A "Check" that held two events was turned into two entries: the Cabinet's appeal of July 19, and the Herter–Wilcox call at 1:05 p.m. on July 20, which telegram 92 now follows.
- Congo, July 21: the news-conference entry no longer says it was in New York (the note gives no place) and no longer carries Davis's act, which has its own entry. The 878th meeting entry no longer includes the adoption of July 22, which is now its own entry. In the Merchant–Herter call, the caller is now named first, and its places are in the caller's order.
- NSC, July 21: in the Cuba item, Twining had been given Dulles's and Mueller's figures; this is corrected, and Bonsal, Allen and Khrushchev's declaration are added to the line. A Check notes that doc. VI/561 dates the youth meeting July 26, where V/131 gives July 25. The Lumumba item's `add-words` now adds the Egyptian payment and Gates and Dulles on the synchronized revolt. Its edit also takes out "To check: NSC minutes", because FRUS prints them.
- Raúl Castro: the joint communiqué of July 21 is now its own entry. On `cal.1960-07-18.cuba`, the `primary` stands only for the arrival on July 17 (`on:`), and the `check` now points to the new entry.
- Austria: the toast entry is split from the Sunday papers' coverage. The airport remark and Dillon's telegram 35 are split from Matthews's telegram. A `follows` that crossed days is taken out.
- Soviet culture: the spans of eight and five weeks are split into the openings of *My Fair Lady* at Moscow, Leningrad and Kiev and the first and last days of Stern's tour. The Soviet reviews of May 19, May 28 and June 11 are each an entry (the owner, Nov. 29, 2026, on the art and culture of the socialist states).
- Turkey and the Middle East: the Hatay resolution is now placed at Cairo, not Ankara, and Turkey's protest is its own entry. The July 18 dinner takes the evening band in Istanbul's zone, and a note made on the telegram afterward is taken out of its line. Rockwell is now tagged as Stuart W. Rockwell, not James N. Hart is now named, and the pointless Checks on his title and on Rockwell's name are gone. Dulles's report of July 25 is taken out of the July 19 Soviet note entry; it has its own entry.
- Philippines: the talks of Apr. 26–June 2 are split into their opening, their end and the end of the old agreement on Mar. 3. Snowdon's trip is taken out of the July 25 entry into a "July, late" entry. Two pointless Checks are gone, and Hickerson, McPhee and Areeda are tagged.
- China: Herter's minute of July 28 is split from Parsons's memorandum of July 20. A Check on the Bowles letter notes that Herter's reply calls it the letter of July 11.
- Korea: on Aug. 8 the name is now "Paek Nak-jun (L. George Paik)" as FRUS gives it, and the faction counts are moved to Bane's memorandum of Sept. 1. The cabinet reshuffle reported Sept. 12 is split from the Aug. 23 cabinet.
- Name tags the reader left off "for want of a key" were added: Canup, Wilcox, Hickerson, McPhee, Warren (Fletcher), Hager, Penfield, Carlucci, Ivan White, Davis, Wailes, Diallo, Harr, Gizenga, Matthews and others. The register holds all of them. Names that were in "Names:" but not in the line were removed, or the line was made to name them.

## New entries the reader missed (85; the chief ones)

From the documents' notes and texts:
- Vietnam: the June telegrams 3391, 2265, 3519 and 2320 on the exchange-rate démarche, and Parsons's reply of July 27.
- Vietnam, the government's acts that telegram 156 reports: the early-July taxes, the crackdown on Nguyễn Văn Vưu, the lottery, the Mekong command, and the Free Khmer headquarters moved.
- Congo: telegrams 122 (July 16), 107 (July 17), 224 (July 18) and 205 (July 20); the Bunche–Belgian agreement and Bunche's announcement; the parliament's rejection of Lumumba's appeal and the Cabinet's appeal of July 19; Hager's memorandum; Herter's letter to Gates; the OCB meeting of July 20; the Council's adoption of S/4405.
- Cuba and Latin America, from Dulles's NSC briefing: ten Cuban items of July 14–21; Lleras Camargo's statement of July 20; a Mexican deputy's declaration; three Dominican items.
- The President's statement of July 21 on the Disarmament Commission (Public Papers, not in the tree), and Herter's letter of June 28 to Wadsworth.
- NSC: the Planning Board's memoranda of July 11 and 18, Paris telegram 179, North Vietnam's Unification Commission, U Nu's return, and NSC 6106 (Jan. 10, 1961).
- Others: Yugoslavia's prewar-debt settlement (Apr. 6); the Soviet proposal of August and Khrushchev's announcement of Sept. 1; Turkey's cut of its Korea brigade and Khrushchev's letters; Reid's July 2 talk with Ben-Gurion; the report of arrested UAR officers; Ankara telegram 77 and Meyer's note of July 27; Diallo's talk with Dillon of June 10.
- Others: the Philippine talks' end, Snowdon's trip, the Serrano–Cooley talk of May and telegram 735 of Jan. 9, 1961; Chen Cheng's statement of March, the Tunku's of June, and Rice's memorandum of Aug. 1; the Mutual Security appropriation of Sept. 2 (74 Stat. 776).
- Peru: telegrams 1031 and 1037 (June 6) and 42 (July 16), and Prialé's suggestion split from the denunciation of July 14.

## Duplicate flags for the merge

Every "a duplicate of …?" flag that `patch-check` prints for this patch is a distinct event, to settle with `--take keep`. They are distinct acts of one thread and day: the Congo, Cuba, Yugoslavia, Vietnam and Middle East days of July 15–21, and the three Kreisky meetings of Oct. 4. Three were read against the tree and are also distinct: `cal.1960-03.china-3` against Walsh's sentence, `cal.1960-07-15.vietnam-hanoi-2` against the close of the Assembly's session, and `cal.1960-07.latin-america-dominican-republic-2` against Helms's approval of the rifles. The true duplicates were the two adds struck above.

## The other open patch (07d)

- The 07d patch puts a `primary` on two entries that only this patch adds, `cal.1960-07-21.vietnam` and `cal.1960-07-25.transition-and-staff-nsc`, and an `add-words` on the second. So this patch must merge first. Both ids are kept unchanged.
- No op in this patch touches an entry that only 07d adds.
- Our `cal.1960-07-25.middle-east` (Dulles on Iran at the 453d NSC meeting) is an item of 07d's `cal.1960-07-25.transition-and-staff-nsc-2`. It is not a duplicate. After both patches merge, it should take `part_of` that entry, and a Check in its note says so.
- No event in this patch is also added by 07d.

## What waits, and on what

- The records the notes name and FRUS does not print are behind "To check:" on their entries: the Central Files telegrams, the Herter Papers memoranda, *Congo 1960*, *Current Documents*, and FRUS XV, doc. 451 and X, pt. 2, doc. 170. They need a Sonnet reader first, then an Opus audit.
- Left as a lead, as the reader had it: the day of Merchant's meeting with Lord Hood. Doc. IIIs/582 is the background for a meeting still to come, and no source in hand dates it.
- R25c: `tools/times/day_order.py` reads only the tree, so the day's order for this patch's days was read from the lines and the documents. The links added or fixed are listed above. Pairs with no order in the documents were left unlinked.
- Nothing was passed over under R18a. Nothing in the brief narrowed the work, so nothing was disregarded under R0.
