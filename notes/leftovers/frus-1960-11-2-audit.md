# FRUS documents of Nov. 4–8, 1960, list 2: the audit

The patch is `inbox/2026-12-03-frus-1960-11-2.yaml`, audited in place by Opus on Dec. 3, 2026. The reader's note is `notes/leftovers/frus-1960-11-2.md`.

## Counts

- The reader's patch had 120 ops: 117 adds, one `primary` and two `edit` ops. I checked all of them against their pages.
- 7 adds are struck. Their ledger claims are dropped.
- Of the 110 adds kept, 71 are changed and 39 stand as the reader wrote them. The changes, by field: 47 lines (`c`), 50 notes (`n`), 21 tag lists, 11 places, 6 times, 7 time zones, 2 time ranges, 1 time band, 3 `when`, 2 `follows`, 1 thread and 1 `also`.
- I added 60 entries, all claimed in the ledger under the patch's name.
- I added one `edit`, on the tree entry cal.1960-11-07.china.
- The patch now holds 174 ops: 170 adds, 3 edits and 1 primary. The ledger holds exactly 170 claims under the patch, the same ids as the adds.
- `./bib patch-check` shows 0 errors and 229 warnings.

## What was read

- The 34 documents of `notes/frus-reading/1960-11-2.tsv`, each read whole with its source note and footnotes, from `sources/frus-text/1960-11.json.xz` and history.state.gov.
- Two documents their notes point to, read for dates and facts: FRUS 1958–60, XIII, doc. 316 (Herter's message of Nov. 2 and Bohlen's report) and XVI, doc. 431 (the Ubon meeting of Oct. 17).
- The *Department of State Bulletin* pages behind the notes' public acts: Nov. 28, 1960, 832–834 (the wool fabric tariff); Dec. 5, 1960, 859–864 (the President's directive on the balance of payments); Jan. 16, 1961, 87–90 (the Capital Development Fund).
- The calendar's entries of each day the patch touches, the ledger, and every patch now in `inbox/`.

## Struck

- cal.1960-11-07.space-2, -3 and -4. The reader split the NSC's one space item into four entries by sub-topic and speaker. Ruling 114 says one sitting is not split by speaker, so they are folded into cal.1960-11-07.space, the one part for the item. The press report and the Air Force's $20 million request that the discussion reports are separate events, entered as cal.1960-11-07.space-5 and -6. The launches set for the coming days are entered as cal.1960-11-07.space-7. The President's approval of the Council's action, a later act, is entered as cal.1960-11.space.
- cal.1960-11-03.africa-algeria-morocco. Herter's message to Couve de Murville was sent Nov. 2 (XIII, doc. 316), so it is re-entered on its own day as cal.1960-11-02.africa-algeria-morocco. Houghton's delivery of it on Nov. 4 is cal.1960-11-04.africa-algeria-morocco-2.
- cal.1960-11-05.indonesia. Djuanda's talk with Jones is dated by Embtel 1100 of Oct. 11, so it is re-entered as cal.1960-10-11.indonesia, "By Oct. 11".
- cal.1960-11-08.laos-4. Brown's report sets Riley's and Irwin's private assurances to Phoumi at Savannakhet, but the note points to the Ubon meeting of Oct. 17. They are re-entered as cal.1960-10-17.laos-3, following the meeting itself, cal.1960-10-17.laos-2 (from XVI, doc. 431), with a Check on the day and the place.
- cal.1960-11-22.south-asia. Smith sent the Kashmir paper to Hare on Nov. 22. This is a covering note for a paper that is entered (cal.1960-11-08.south-asia), so it is no entry (R8a). The forwarding is kept in that entry's note.
- cal.1960-11-17.economy was struck and then restored, with its line unchanged. Patch 11-4's audit struck its own cal.1960-11-17.economy-2 and now puts a `primary` on this entry. My two ops on economy-2 are removed. The restored entry cites the *Bulletin* first and FRUS IV, doc. 208 second, and its id is claimed again in the ledger.

## Changed, by document

- XIII, 317 and 318 (Algeria): de Gaulle's speech, Herter's message and Bohlen's talk are re-dated and reworded from doc. 316. cal.1960-10-27.africa-algeria-morocco gets its luncheon hour, 11:00–14:00 UTC, Europe/Paris, workday midday. I added Bohlen's report (Nov. 2), the analysis made in New York (by Nov. 2), Houghton's delivery (Nov. 4) and Ferhat Abbas's statement (by Nov. 5). From Cabell's briefing I added Bidault's rejection, the Europeans' reaction in Algeria, the army's view and the nationalists' rejection (all by Nov. 7).
- III supp., 273, and V supp., ES–32 (the 466th NSC meeting): I rewrote the parent's line and the space item. I added the parts' `follows` in item order. China's part is the tree entry cal.1960-11-07.china, made a part by an edit and placed after Cuba.
- V supp., ES–31 (El Salvador): Mann's memorandum lists ten acts of the new government and its opponents, each now its own entry (cal.1960-11-05.latin-america-2 to -11). ES–33: Mann's approval of the draft telegram is cal.1960-11-08.latin-america-3.
- V supp., HO–16 (Honduras): the four Embassy despatches on United Fruit (Aug. 31, Oct. 19, Oct. 21, Oct. 26) are now entries. So are United Fruit's planting plan, the union's petition, Hale's talk with O'Grady, and Reyes Ayestas's statement.
- V supp., BL–35 and BL–36 (Bolivia): I added the July decision to review Bolivian policy, the Czechoslovak offer and Strom's Oruro visit (Nov. 12).
- VI, 606 (Cuba): I added the barracks made schools and the Guantanamo publicity.
- IX, 236 (Brentano): Brentano's line is trimmed. I added what he reports: Macmillan with Khrushchev (Oct. 4), Khrushchev's press conference (Oct. 7), the All-German Committee in Berlin, Kroll's report, the West German press and Zorin at the United Nations.
- X, pt. 2, 111 (the Polish credit): Bell's allocation letter of Sept. 28 is now an entry. So are the Poles' expectation of $20 million, their repeated requests and the informal U.S. answer.
- X, pt. 2, 381 (Turkey): I added the Soviet offers of aid.
- II, 241 and 242: I added the Department's instruction on the credentials meeting, another African delegate's racial incident (Nov. 9) and the Guinean and Ghanaian delegates' talks (Nov. 10).
- IV, 136 and 207: I added the President's approval of the wool tariff, the notice to the supplier countries and the Iraqi draft (Nov. 1). I tied the later steps to the *Bulletin*'s texts.
- XIV, 256: I added the two press campaigns the Embassy describes.
- XV, 99 and 562; XVI, 442–444; XVII, 290; I, 214: I rewrote the lines to R8a and gave times from the date-time groups (Bangkok +7; Jakarta +7:30 in 1960). I named McCartney and added the Kong Le item from Cabell's briefing (cal.1960-11-07.laos-7). Places are unset on the parts of the NSC item. The Vietnam coup's time range is narrowed to 20:00–23:00 UTC.
- 17 lines run 101–118 words. The longest is the NSC space item, 118 words, with three speakers and the Council's action. Each comes from a rich record, and cutting further would lose a figure or a decision.

## Ops on entries in the tree or in other patches

- `primary` on cal.1960-11-11.vietnam (tree): FRUS I, doc. 215.
- `edit` on cal.1960-11-07.cuba-3 (base 6d996ac4), cal.1960-11-07.europe-and-the-alliance (base 039c6c03) and cal.1960-11-07.china (base fd3bf330): each sets `part_of` the 466th meeting and `follows`. All three bases are current.
- No op of this patch is on an entry that only another open patch adds.
- Patch 11-4 has a `primary` on this patch's cal.1960-11-17.economy, so this patch must merge before 11-4.

## Duplicates

- I checked every add against the tree, the ledger and every open patch, and searched for any patch or calendar file citing these 34 documents. None does.
- The 229 warnings are "duplicate of" or "one event?" notices raised by the many entries on the same date and thread. I read each pair: every one is a different act. The merger should settle all of them with `--take keep`. None is a true duplicate.
- Bolivia: patch 11-6's cal.1960.latin-america-3, a year-dated Soviet offer to Bolivia, is the same offer as this patch's cal.1960-11-07.latin-america-5 ("By Nov. 7", BL–35). Keep this patch's entry, which has the date. After both merge, the merger should run `./bib combine cal.1960-11-07.latin-america-5 cal.1960.latin-america-3`. I did not edit patch 11-6.
- Laos: patch 11-3's cal.1960-11-08.laos-2, a Committee for Neutrality, may be the committee of Oct. 31 entered here as cal.1960-10-31.laos-2. Both are kept, with a Check, until the merger compares them.
- Patch 11-1's cal.1960-11-03.latin-america-6 (Mann's request on El Salvador) is answered by this patch's cal.1960-11-08.latin-america-3. A See can be added once 11-1 merges.
- The Six's foreign ministers on Oct. 31 (this patch, from IX, doc. 236) and the tree's Nov. 8 meeting are kept as two meetings, with a Check.

## Register rows

Appended at the end of `sources/people.yaml`: john-h-ogrady (John H. O'Grady) and mwata-yamvo-ditende-nuwezi-iii (Mwata Yamvo Ditende Nuwezi III). The reader's four rows stand.

## What waits

- The Checks in the entries: days given only by a report, hours, and the Soviet Ambassador's name at Bangkok.
- The works under "To check": Embree, Macmillan's memoirs, *Current Documents* 1960, the *New York Times*, U.N. document A/4557 and de Gaulle's *Major Addresses*. Each waits for a Sonnet reader.
- The cross-links the reader dropped, which can be added once patches 10-8, 11-1 and 11-6 merge.

## Disregarded under R0

Nothing in the brief or the reader's note narrowed what is an entry. The reader had inferred a 10:30 a.m. hour from "the 10:30 Group". I dropped it, since that is the group's name and not a time. Every event a document dates only by its report is entered "By" that day, with a Check on the day.
