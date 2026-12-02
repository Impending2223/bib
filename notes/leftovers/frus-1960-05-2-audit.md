# Audit of FRUS May 4–9, 1960, list 2 (Opus)

The patch is `inbox/2026-12-02-frus-1960-05-2.yaml`. It passes `./bib patch-check` with 0 errors and 97 warnings; every warning is a duplicate flag or a "one event?" flag on entries that are distinct acts. Nothing was merged, built, committed or pushed, and `./bib names` was not run.

## Counts

- Read in: 70 ops (60 adds, 2 edits, 2 `primary`, 2 `names`, 1 `follows`, 1 `place-key`, and the reader's ledger claims).
- Held as they were, or with small fixes: 59 adds, the 2 `primary` ops, the 2 `names` ops, the `follows` op and the `place-key`.
- Corrected: about 30 ops (the lines cut to about 100 words, several with corrections of fact; 2 edits cut and corrected; name keys and tags on 8 entries; one `when`).
- Struck and moved: 1 (cal.1960-05-07.laos becomes cal.1960-05-06.laos-3; its ledger claim was dropped and the new one claimed).
- Added: 13 entries, each claimed in the ledger under this patch.
- The patch now holds 72 adds, 2 edits, 2 `primary`, 2 `names`, 1 `follows`, 1 `place-key`.

## Main corrections

- The NATO edit (cal.1960-05-02.europe-and-the-alliance) said the Council opposed extensive credits to the Soviets. The telegram gives that warning to the Secretary General, not the Council. That clause is gone, and the line is cut from 148 words to about 110.
- The Geneva test group meeting (cal.1960-05-05.testing) named Gordon Gray. The record lists a "Dr. Gray" among the White House staff, which may not be Gordon Gray. His name and tag are taken off, and a Check is added.
- Scoville, at the NSC meeting and the test group meeting, and Tsarapkin, named by McCone, now carry their tags (`scoville-herbert-jr`, `tsarapkin-semen-k`). Northrup's AFTAC estimate of three years for the Berkner Panel's aims is added to cal.1960-05-05.testing-3.
- Ouane carried the key `ouane-ratrikoun`. The tree uses `ouane-rattikone` 17 times, and the register holds that key, so the patch now uses it, with "Ouane Rattikone" in `Names:`.
- cal.1960-05-05.japan-and-korea-rhee-4 (McConaughy's two talks with Huh): the telegram of May 5 reports the talks but gives no day for them. It is now "By May 5", with a Check.
- Souvanna's new party: the French ambassador saw him "yesterday" by the telegram of May 7. Under R15a the entry is dated May 6 (cal.1960-05-06.laos-3), not May 7.
- cal.1960-05-09.vietnam-4 held two acts: Ladejinsky's two talks with Diệm the week before, and his call on Durbrow on May 9. Under R17 these are now separate entries. Durbrow's line now keeps the call: what Thơ and Đông told Ladejinsky, Ladejinsky's proposal, and Durbrow's answer.
- In cal.1960-05-04.europe-and-the-alliance (the Karamanlis dinner), the aside on the debt is cut and made its own entry. The note now cites telegram 3059 for the talk at dinner.
- In cal.1960-05-03.japan-and-korea-rhee, "The McConaughy Embassy reads..." now reads "By the Embassy's report of May 7...".
- In cal.1960-05-05.cuba, Dillon's report on Shergalis and the prisoners' wives is kept in short form, and those two events are entries of their own.
- The Panama edit is cut to about 90 words.

## Entries added (events the reader missed)

- cal.1960-05-01.europe-and-the-alliance-turkey-2: Zorlu tells the press at Istanbul on Sunday that they may see İnönü (doc. 361, ¶3).
- cal.1960-05-02.europe-and-the-alliance-turkey: Warren leaves the NATO conference and returns to Ankara (doc. 361, ¶8).
- cal.1960-05-02.cambodia: the Cambodian army's operation of May 2 that drives a rebel band into South Vietnam (doc. 158).
- cal.1960-05-02.vietnam: Ladejinsky's two talks with Diệm, Võ Văn Hải present, in the week before May 9 (doc. 158, ¶1; Check: the days).
- cal.1960-05-03.japan-and-korea-rhee-3: McConaughy's telegram 1051 of May 3 (doc. 315, n.1).
- cal.1960-05-04.europe-and-the-alliance-2: Herter and Averoff on the defaulted debt, earlier on the day of the dinner (doc. 292, ¶6). The reader left this out because no record of the talk was found, but the memorandum dates the talk. The dinner entry now follows it.
- cal.1960-05-04.japan-and-korea-rhee-3: Jenkins's memorandum to Parsons of May 4. State's telegram 949 follows its text closely (doc. 316, source note).
- cal.1960-05-05.europe-and-the-alliance-turkey-2: Zorlu's lunch for the visiting NATO group, which Warren attended before the 4:45 talk (doc. 361, ¶1). The talk now follows the lunch.
- cal.1960-05-05.cuba-4: a federal grand jury indicts Shergalis, by May 5 (doc. 515).
- cal.1960-05-05.cuba-5: the wives of political prisoners appear before the OAS Peace Committee, by May 5 (doc. 515).
- cal.1960-05-06.laos-3: Falaize sees Souvanna, and Souvanna decides to form a party (this replaces the reader's May 7 entry).
- cal.1960-05-07.vietnam and cal.1960-05-07.vietnam-2: Williams's letter to Lansdale about Lansdale's trip, and Lansdale's reply that same day (doc. 155 of vol. I, n.3). The reply follows the letter.

## Duplicates

- No add records an event already in the tree, in the ledger, or in another open patch. Every duplicate flag is a distinct act, to be settled with `--take keep` at the merge.
- cal.1960-05-10.laos-2 (Smith passes State's points to the generals, telegram 2863) and the tree's cal.1960-05-10.laos (the Embassy suggests telling Kou Abhay and Khamphan Panya, telegram 2862) are two telegrams and two acts.
- List 3 (`2026-12-02-frus-1960-05-3`) was merged before this audit began (`inbox/merged/`, 5:38 a.m. Pacific), so its entries are tree entries now. Its cal.1960-05-10.testing is the meeting that this patch's May 5 meeting set. Its cal.1960-05-07.japan-and-korea-rhee comes from telegram 1089 and this patch's from telegrams 958 and 1086. Its Turkish entries on Kırca (May 4, May 7) are not the acts entered here. None of these is a duplicate.
- List 1 is still open. It shares no event with this patch. Its cal.1960-05-04.latin-america-panama-2 (Dillon to Eisenhower on the canal report) is a different act from the letter to Brucker edited here.
- No op in this patch is on an entry that only another open patch adds.

## What was read

- Read whole: docs. 256, PM–46, 292, 258, 341, 315, 316, 317, 253 (III mSupp), 14, 515, 107, 101, 146, 147, 563, 361, 134, 155 (X pt. 2), 155 (I), 157, 158, 344, and the body of 345.
- Checked against the lines' figures and claims, not word by word: docs. 342 and 343 (the 10 to 15 deputies, 44 of 53, the "ganging up" point, Khamphan Panya, Steeves on Souvanna, the notes on Zellweger and on the oral deliveries).
- Not read again: doc. 516, Bonsal on the Senate hearings. Its line was cut but not checked word by word.

## What waits

- Nine lines are still 110 to 113 words: testing-2, testing-3, the Hertz talk, the May 5 Turkey talk, laos May 6-2, May 7-2 and May 8, Thailand, and Williams's letter. Each is a rich record whose figures and decisions would be lost by cutting further.
- Doc. 516 should be checked word by word against cal.1960-05-05.cuba-3.
- The day-order pass (`tools/times/day_order.py`) was not run over May 1–10. The `follows` links added here rest on the records' own words ("earlier in the day", the lunch before the 4:45 talk, a reply after its letter).
- People still without a name key, and so without a tag: Zellweger, Northrup, Erdelhun, Gülek, Prapas, Tiao Souk, Ugalde Carrillo, Tabernilla, Díaz Balart, Shergalis. Stump is named only in the note, so his key (`stump-felix-b`) is not used.
- The "Made public" sentence on the two edited tree entries still waits on a way to add it; no additive op writes it.

## Disregarded under R0

Nothing in the audit brief narrowed what is an entry. The reader's note left out the Herter–Averoff talk because "no record was found". That is no ground under R18, and the talk is entered.
