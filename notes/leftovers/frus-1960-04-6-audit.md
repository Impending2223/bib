# FRUS April 19–22, 1960 (list 6): the audit

Patch: `inbox/2026-12-02-frus-1960-04-6.yaml`, corrected in place. `./bib patch-check`: 0 errors, 115 warnings, every one a duplicate flag or a "one event?" note on a day's thread; none is a true duplicate, and the merge should settle each with `--take keep`. The reader's original is not kept in the repository.

## What was read

- All 28 documents of `notes/frus-reading/1960-04-6.tsv`, whole, with their source notes and footnotes, from `sources/frus-text/1960-04.json.xz`.
- The tree's entries of every day the patch touches (`./bib ledger find`, `./bib show`), and the open patches 7 and 8. Patch 5 was merged into the tree while this audit ran; its entries were read there.
- The name register (`lives.everyone`) for every person the documents name.

## The counts

- Ops read in: 55 (54 adds, 1 `primary`).
- Held as written: 14.
- Corrected: 40 (the `primary` and 39 adds).
- Struck: 1, `cal.1960-04-22.united-nations-3` ("the Department is about to telegraph Dean" on Geneva 1720). The instruction itself is FRUS II, doc. 426, which patch 7 adds as `cal.1960-04-22.united-nations-6`; Hager's words in the morning call stay in `cal.1960-04-22.united-nations-2`.
- Added: 32 (31 new entries, claimed in the ledger, and 1 op on another patch's entry).

## The op on another patch's entry

- `follows` on `cal.1960-04-22.united-nations-6`, which only patch 7 adds: it comes after the McKernan–Hager call of that morning (`cal.1960-04-22.united-nations-2`), Hager having said the Department "was about to telegraph" Dean. Merge patch 7 before this patch, or the op waits in `inbox/deferred.yaml`.

## The main corrections

- The hours and ranges. Saigon was eight hours ahead of UTC in 1960, not seven: Durbrow's 1 p.m. is 05:00Z. Every part-of-day range was redrawn from `band_range` (Geneva morning; Ankara evening and afternoon; Washington morning; Seoul morning, from 21:30Z the day before). Queen Frederika's luncheon now takes the midday band, not a guessed hour.
- Lines held to about 100 words (ruling 114): the Law of the Sea telegrams and the Apr. 21 meeting and call, Caccia's message, the NIE, Norstad's letter, the summit paper, the OCB briefing, the Rhee meeting. A few rich records still run to 105–112 words.
- Errors of fact. Telegram 952 was sent to Oslo and Copenhagen, not to Oslo with Copenhagen informed. "New Delhi's telegram 93" was the reader's misreading of "telegram 9" and its footnote mark 3; the number is out of the line. The memorandum for the President was prepared at the President's request and drafted by Askew, not drafted at Askew's request. Telegram 2426 was repeated to Manila, not sent there. The Assembly's committee was also to recommend legislation.
- Document numbers out of the lines (R8a): "position paper no. 4", "NIE 36.6–60", "telegram 7843" now stand in the notes only.
- Acts the reader joined that were really separate (R17, R25b), now split: the Radio Gazette broadcast and the Prime Minister's office's call to the Embassy (Apr. 15); İnönü's meeting with the retired officers and Radio Gazette's charge about it (Apr. 17); the committee's ban and the confiscation of *Ulus* (Apr. 19).
- Links. The Apr. 22 entry on "Our Summit Purposes" now links the Apr. 14 meeting, `cal.1960-04-14.europe-and-the-alliance`, now in the tree. The Norstad entries pointed to `cal.1960-04-11.europe-and-the-alliance-3` (Spaak on the Four's authority) and, forward, to the de Gaulle visit; they now point back to Norstad's talk with Eisenhower of Mar. 11, `cal.1960-03-11.europe-and-the-alliance`.
- "Made public:" taken off the `primary` op's text on the tree's Apr. 19 Korea entry: the Department announced the Herter–Yang meeting that day. It is added to the private acts that lacked it (the Prime Minister's secretary's press translations, Apr. 18).
- Telegrams signed for Herter by others now say "over Herter's name", so that his tag answers to the line.
- The Checks. The day Norstad's views left Paris is settled by the enclosure's note (Polto 4800, Apr. 15) and the Check is gone. "Mr. Foster" and "Smith" cannot be settled from the records: the Foster record gives no first name, and the Smith note gives the surname alone; the Checks stay, Smith's now naming Gerard C. Smith of S/P as a planner of the summit in FRUS IX, doc. 196. Kubitschek's speech: the despatch's text gives Mar. 28, its note 3 (from the despatch that sent the speech) Mar. 24, and the editors take the two for one speech; the new entry is dated Mar. 24 with a Check giving Mar. 28. Herter's letter to Lloyd: Caccia calls it the letter of Apr. 17; the Check now says so. The days of İnönü's meeting with the officers and of the committee's ban stay open.
- Name tags. The reader's note said 21 people had no name entry; most have one, from the FRUS lists of persons. Tagged now, with each in `Names:`: Pelly, Arneson, Pender, Van Heuven, McKernan, Dwinell, Gruenther, Bane, Calhoun, McElhiney, Herrington, Suomela, Askew, Saccio, Daud, Silvercruys, Frederika, Karamanlis (the series' spelling, for "Caramanlis"), and, in lines that now name them, Dillon, Gates, McCone and Kistiakowsky. Goodpaster's tag came off the Apr. 18 Vietnam entry and Jones's off the OCB entry, neither being in the line. İnönü is written as his name entry has it.
- Left untagged, identity not settled from the records: Admiral Ward and Captain Neese (Defense), Wright (Interior), Blow (a "Blow, Stuart" is registered; the record gives no first name), the acting Foreign Minister Choi (two Chois are registered), Lien, Levidis, Riedmatten, Quiroga, Tariki.

## New entries (31)

- Law of the Sea: Dean's telegram 1709 with the TAB–FAO resolution (Apr. 19); the Conference's adoption of it (Apr. 26, `-6`, since patch 8 holds `-2` to `-5` of that day); Geneva 1664 and 1675 on the Philippine waters (Apr. 14).
- The General Assembly: the instruction of Apr. 18 to Oslo and Copenhagen on Boland and Nosek; Willis's talk with the Norwegian Foreign Minister (by Apr. 20); on Chinese representation, the U.N. Mission's telegrams of Apr. 6, Apr. 13 and May 11, and Herter's letter to Venezuela's Foreign Minister of June 20.
- The summit and disarmament: Macmillan and Lloyd on the procedure draft, and Lloyd's message to Caccia (by Apr. 19); Eisenhower's authorization of an expanded disarmament office in State (by Apr. 21; the tree's `cal.1960-04-22.testing` has Herter's report to Eisenhower on Apr. 22, and the Check says so).
- France and NATO, from Norstad's letter: the air defense agreement sent to the French Government (Mar. 5); Debré's two approaches to de Gaulle (Apr. 4 and 8); Debré's word on the Mediterranean Fleet (March, late); the Mission to NATO on Bizerte (Apr. 9).
- Greece: Briggs's question to a congressional delegate on the tobacco in American cigarettes (Apr. 19).
- Turkey: the call to the Embassy (Apr. 15), Radio Gazette's charge (Apr. 17), *Ulus* confiscated (Apr. 19), the Embassy's two airgrams on the Assembly (Apr. 22).
- Korea, from Yang's account to Herter: his message to the Korean press (Apr. 18); by Apr. 19, the Democratic Party's petition to the Supreme Court, the replacement of the Home Minister, the police chief, the information director and the mayor of Seoul, and Pyongyang's broadcast.
- Iran, from Herter's memorandum's notes: Eisenhower's letter to the Shah (Mar. 12), the Shah's reception of it (by Mar. 14), the Shah's letter (Mar. 30).
- Brazil: Kubitschek's speech to the American Chamber of Commerce (Mar. 24).

## Duplicates across patches

- `cal.1960-04-22.united-nations-3` (this patch) and patch 7's `cal.1960-04-22.united-nations-6` are one act: this patch's is struck, patch 7's kept.
- The OCB meeting of Apr. 20 is in two patches: this patch's `cal.1960-04-20.south-asia` (the Byroade–Rountree briefing) and patch 8's `cal.1960-04-20.europe-and-the-alliance` (the Finland plan approved). They are two matters of one sitting; under the rule for a meeting of several matters they want a parent with the two as parts. That needs an edit to patch 8's entry, which this audit does not make; the merger, or a pass after both merge, should add the parent.
- No other add duplicates an entry in the tree, the ledger or patches 7 and 8. Patch 7's Dillon replies to Pelly and Magnuson (Apr. 25) answer this patch's letter of Apr. 19 and are distinct.
- The tree's `cal.1960-04-19.japan-and-korea-rhee` holds both the Seoul rising and "Herter hands the Korean Ambassador an aide-mémoire"; the meeting has its own entry here (`-5`), and the `primary` op cites FRUS XVIII, doc. 303 on that clause. A later pass might split the clause out (R17).

## The day's order (R25c)

Links checked or written: the Radio Gazette broadcast after the communiqué, and the call after the broadcast (Apr. 15); Caccia's message after Macmillan and Lloyd's message to him, and Eisenhower's note after Caccia's message (Apr. 19); the confiscation of *Ulus* after the committee's ban, and Warren's report after both (Apr. 19); the Department's statement after the Herter–Yang meeting (Apr. 19); the Working Group's copy after Merchant's letter, and the consultants' meeting after the President's authorization (Apr. 21); the McKernan–Hager call after the telegram on 1709 (Apr. 22). Pairs left without a link: the Apr. 19 Law of the Sea telegrams among themselves (the records give no order beyond their hours) and the "by Apr. 19" Korean acts against the Herter–Yang meeting, which reports them (the records do not show the days).

## What waits

- From FRUS II, doc. 424, n.2: the delegation's telegrams 1704 (Chile's proposal), 1714 (Ecuador's) and 1727 (Ambassador Correa's), dated together "April 19–21". Not yet entered: an item still to read, not a lead.
- From FRUS VII, pt. 1, doc. 254: the French proposal on the Mediterranean Fleet "about two months ago" (late February), and McCone's talk with de Gaulle (no record found, no date). Not yet entered.
- From FRUS I, doc. 145, n.2: Lansdale's private talk with Thuận during Thuận's visit to Washington (no record found); the visit's dates are in the tree's February entries. Not yet entered.
- From FRUS XVIII, docs. 303–304: the leaflets calling for the withdrawal of U.S. and U.N. troops (by Apr. 19); the press release Choi protests is the tree's `cal.1960-04-19.japan-and-korea-rhee-7`. The leaflets are not yet entered.
- The Nordic Foreign Ministers' meeting of Apr. 25, which FRUS II, doc. 136, n.3 gives as planned: for the reader of Apr. 25.
- The day of every "by" date above, and the Checks named in "The main corrections".

Nothing was passed over under R0: the brief narrowed nothing, and no item was set aside as minor, out of scope or a lead.
