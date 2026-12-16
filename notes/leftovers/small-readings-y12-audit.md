# Small readings, part Y12: the audit

Auditor: Claude (Opus), Dec. 10, 2026. Patch audited and corrected: `inbox/2026-12-10-small-readings-y12.yaml`. Reader's note: `notes/leftovers/small-readings-y12.md`. Source: the Hammarskjöld papers on Laos, Royal Library, Stockholm, box 553 (HS L 179:86) and box 554 (HS L 179:87), read at `weburn.kb.se/handskrifter/55N/00435155N,70000NN.pdf`, and box 555 file 7 for Tuomioja's letter of Jan. 8, 1960. Rulings applied: 114 as amended Dec. 10, 121, 172.

## What I checked

- I fetched all 49 files of box 554 (files 50 to 52 return "not found") and files 1, 10, 20, 30, 40, 50, 55 and 61 of box 553 (files 62 and 63 return "not found"). So box 553 has 61 files and box 554 has 49, as the reader says.
- I read again, as page images, every page the patch cites: 554/13 pp. 3, 4 and 18; 554/43 pp. 2 to 4; 555/7 p. 4. I read the pages behind each item the note sets aside: 554/34 pp. 3, 4 and 9; 554/36 pp. 3 to 7 and 9; 554/41 pp. 3 and 5; 554/44 p. 3; 554/45 p. 3; 554/47 p. 3. I also read 554/29 p. 3, 554/30 p. 3 and 554/38 p. 3, which foresee the same acts.
- `./bib patch-check` on the corrected patch: 0 errors, 5 warnings (the "one event?" and "duplicate" flags on Jan. 6 and on February; each entry is its own act).

## The reader's three ops

- `cal.1960-01-06.laos-14` (the Mekong Committee's seventh session). The page holds: file p. 18 is printed p. 14, paras. 24 and 25, and gives the session at Bangkok, "Wednesday 6 through Monday 11 January 1960". An act the record says was set is an entry (R15a; the FRUS audits' rule 1b), so the entry stands, with its Check that the session met as set. I made four changes. The covering letter is Schaaf's of Nov. 13, 1959 (file p. 3), not "Nov. 1959". The line now follows the page: the sixth session decided the dates, and agreed that the members seek one authorization for 1960 to attend three regular meetings and up to three emergency sessions. I cut the weekdays. I added `also: [united-nations]` (an ECAFE body). The `ok:fields-place` tag stays: Phnom Penh is named, but the act is at Bangkok.
- The `primary` on `cal.1960-01-04.laos-17`: struck. The letter of Dec. 24, 1959 in 554/43 is Heurtematte's, not Jakhelln's. It is signed "Roberto M. Heurtematte" (file p. 4), and the cover slip (file p. 2) names him. The "we" who plan to meet at Bangkok are Heurtematte and Tuomioja ("Sakari"). The letter is also no cite for the words it was put on: a plan of Dec. 24 does not bear out that Tuomioja cabled Cordier from Geneva on Jan. 4 (R32). As a `primary` it would have stood ahead of the cable that is the act's own record.
- The `check` on `cal.1960-01-06.laos-9`: struck. It repeats the wrong author and the wrong pair. And Tuomioja's letter of Jan. 8 (555/7, file p. 4, para. 1) does give the day he reached Vientiane: he resumed his duties there on Wednesday, Jan. 6. The planned meeting at Bangkok is an act of its own, so it is now a new entry, `cal.1960-01-06.laos-15`: Heurtematte and Tuomioja are to meet at Bangkok, by Heurtematte's letter, with "Check: that they met". A `follows` puts `cal.1960-01-06.laos-9` after it, on the route: Tuomioja reaches Bangkok that morning (`cal.1960-01-04.laos-17`) and is at Vientiane the same day.

## The four foreseen acts the reader did not enter

The reader's grounds ("a plan", "did not happen as set", "no act of Jan. 13 found") are not grounds under R18. Each act is an entry. While I worked, the Sonnet reader of part Y14 claimed and added three of them from other files of the boxes (554/42 and 554/49). So I did not add those three a second time (R49). I released my claims on `cal.1960-04-03.laos-2` and `cal.1960-02.laos-3`, and wrote additive ops from Y12's pages onto Y14's entries instead.

- The elections of Apr. 3, 1960: Y14's `cal.1960-04-03.laos`. My ops add, each as words of their own with their source: the Government's decision of Dec. 4, 1959 to prepare the elections for the first Sunday of April, save force majeure (the Presidency's communiqué, *Lao Presse*, Dec. 4, 1959, at A-1, 554/34 file p. 9; Tuomioja's letter of Dec. 4, para. 2, file p. 4); and the Assembly's vote of Dec. 18 to extend its mandate until these elections, "scheduled for 3 April" (Engers's memorandum of Dec. 22, para. 1, 554/47 file p. 3). Engers is named and tagged.
- The trial of Souphanouvong: Y14's `cal.1960-02.laos-2`. My op adds Khamphan Panya's word to Tuomioja and Jakhelln on Dec. 3 that the trial is set for the first week of February, though a caretaker government could change that, and Phoui's word of Dec. 4 that he agrees fully with Hammarskjöld's recommendations on the trial (Tuomioja's letter of Dec. 4, paras. 1 and 2, 554/34 file pp. 3 and 4). The four persons are named and tagged. For Y14's auditor: on this page the entry's `when` should be "Feb., first week", `at: before 1960-02-01`, an `edit` I cannot write on an entry not yet in the tree; and its `date: 1960-02` should be quoted.
- The special powers' end on Jan. 13, 1960: Y14's `cal.1960-01-13.laos-4`. My `primary` is the Presidency of the Council's correction of Dec. 7, 1959 (*Lao Presse*, Dec. 7, at A-1, enclosure no. 2 to Jakhelln's letter of Dec. 11, 554/36 file p. 9): the powers granted on Jan. 12, 1959 end "ipso facto" on Jan. 13, 1960. It bears out the whole of Y14's line. My add-words ops add: Phoui's word to the press that the Government might call the Assembly in extraordinary session about Jan. 13 to account for its acts of the twelve months (*Lao Presse*, Dec. 5, at A-2, file p. 5); Engers's report of Dec. 22 that Phoui will ask the Assembly to extend the powers (554/47 file p. 3); and Phoui's report to the Assembly on the Government's acts under the powers, at the extraordinary session closed Dec. 23 (Heurtematte's letter of Dec. 24, para. 2, 554/43 file p. 3). The Assembly's meeting about Jan. 13 is in this entry, not one of its own: the record gives it only as "not excluded", never set, and the accounting it was for was given in the December session. The *Lao Presse* of Dec. 5 also has Phoui say the powers were extended to the elections; the correction of Dec. 7 says he did not say so. Y14's line calls the correction "Phoui's communiqué"; it is the Presidency's.
- Zellweger's appointment as Special Consultant: in the tree's pending work already. Y7's open patch adds `cal.1960-02-18.united-nations` (the U.N. announces the appointment Feb. 18, effective Feb. 20). Hammarskjöld's letter to Herter of Dec. 17, 1959 (554/41 file p. 3; the copy is marked "Draft", and Herter's reply of Dec. 31, 554/45 file p. 3, shows it was sent) does not name Zellweger. Zellweger's cable to Cordier of Dec. 29 (554/44 file p. 3) gives his dates. Neither names the Lao Government or its agrément, so neither bears out a word of `cal.1960-02-05.laos-3` or `cal.1960-02-12.laos-7`, and I cited neither there (R32). What they foresee for 1960 (the teams early in February, the co-ordinator and his title, Zellweger's dates) is now its own entry, below.

## Foreseen acts the reader read and did not list: entered

- `cal.1960-02.laos-4` (Feb., early): the U.N. operation in Laos is to start, by Hammarskjöld's plan, with a co-ordinator at Vientiane from early February for at least half a year, probably styled Special Consultant, relieving Tuomioja about mid-February; Zellweger's cable gives his earliest date as Feb. 15 and his departure not before Feb. 27. Sources: Hammarskjöld to Tuomioja, Nov. 30 (554/29 p. 3); to Sahlin, Dec. 1 (554/30 p. 3) and Dec. 12 (554/38 p. 3); to Herter, Dec. 17 (554/41 p. 3); Zellweger's cable, Dec. 29 (554/44 p. 3). Y7's appointment entry could point back to it ("See"); there is no additive op for that, so it is left to the merger.
- `cal.1960-01-01.united-nations`: Hammarskjöld and Lodge are likely to wish each other a happy New Year in the Cameroons, by Hammarskjöld's letter to Lodge of Dec. 17 (554/41 p. 5, marked "Draft"). The tree has Lodge back from Cameroon on Jan. 11 (`cal.1960-01-11.africa-2`).
- `cal.1960-01.united-nations` (Jan., end): Hammarskjöld is to be back from Africa, away from the end of the week after Dec. 12 until the end of January (to Sahlin, Dec. 12, 554/38 p. 3; "my return from Africa", to Tuomioja, Nov. 30, 554/29 p. 3).
- `cal.1960-01-06.laos-15`: above.

## Items on the pages read that take no entry, and why

- Tuomioja's plan, in his letter of Dec. 18 (554/42, para. 9), to be back "one of the first days of January": the act is in the tree, `cal.1960-01-06.laos-9`; the plan is of 1959 (R1, ruling 121).
- Herter's reply of Dec. 31: a meeting with Dillon and others "at an appropriate stage". No date, even a loose one (R15): a lead (R50), to be looked for in the tree's meetings of 1960 (`cal.1960-03-08.laos-2` may be it).
- Hammarskjöld to Sahlin, Dec. 12: the Swiss ex-minister to Belgrade "should be going to Guinea" first. No date, and the man is not named: a lead (R50).
- 554/34: a conference's budget for 1960 and 1961, approved in 1959 (the act of 1959: R1).
- Heurtematte's arrival at Vientiane on Dec. 18 or 19, and the Mekong unit's opening on Nov. 19: 1959 (R1). The reader's ground holds.
- 554/46: a postcard of season's greetings, signed Souvannavong, "Vientiane décembre 1959" (R1).

## The dating, from the files' own pages

- Box 554, all 49 files: I searched the text of every file for its typed dates, and read as images the cover slips of 3, 6, 14, 25, 29, 30, 32, 33, 38, 39, 40 and 46. Each file is of Nov. 8 to Dec. 31, 1959, as the reader says, with one slip in the note: 554/29, Hammarskjöld to Tuomioja, is of Nov. 30, not "early Dec.".
- Box 553, files 1 (cable of Oct. 1, 1959), 10 (Oct. 9), 20 (Oct. 15), 30 (Oct. 21), 40 (Nov. 2 to 9), 50 (Nov. 7), 55 (Nov. 7) and 61. File 61, Phoui's letter, is dated Nov. 7, 1959 on its own page and on its slip, not Nov. 9.
- "No file is dated in the span" misses one date. 554/48, the Security Council's *Official Records* supplement for Oct. to Dec. 1959, was printed in December 1960 (the printer's line on its last page). This is the question the Y11 audit raised for box 552, file 86. 554/48 is Y14's to read; the question waits there.

## Ops on entries of other open patches (patch-check cannot test them)

- On Y14's `cal.1960-04-03.laos`: two `add-words` (after the end) and one `names`.
- On Y14's `cal.1960-01-13.laos-4`: one `primary`, three `add-words` (after the end) and one `names`.
- On Y14's `cal.1960-02.laos-2`: one `add-words` (after the end) and one `names`.
- They wait in `inbox/deferred.yaml` until Y14's entries land. If Y14's audit drops or renames any of the three ids, these ops must move with it.

## For the merger

- Merge Y14 before Y12, or let the ops on Y14's ids defer.
- The duplicate flags on `cal.1960-01-06.laos-14` and `cal.1960-01-06.laos-15` are distinct acts: `./bib resolve ID --take keep`.
- No combine is proposed.

## For the session

- Heurtematte has two keys: `mr-heurtematte` (the register row "Mr. Heurtematte", on the Laos entries) and `huertematte-roberto-m` (misspelled, in `sources/polities.yaml`, on `cal.1960-03-08.laos-2`). They are one person. The signature on 554/43 p. 4 gives his name as Roberto M. Heurtematte. That also settles the Check "Heurtematte's given name" on `cal.1960-01-02.laos-12`. I tagged the new entry `mr-heurtematte`, as the Laos entries are tagged. No register rows were needed (ruling 172).
- Ruling 114: none of these entries records a sitting with speeches. The Assembly's session of Dec. 17 to 23, 1959 is before the span.

## Waiting for a Sonnet reader

- Y14 is reading the files the reader did not finish (554/4, 8, 12, 37, 42 from line 330, 43 from line 450, 48, 49, and 553/44). I did not read them.
- Not on Y14's list, and not read by the reader, though the text search finds 1960 in them: 554/13 pp. 6, 13, 44, 47 and 49 (the Mekong Committee's summary: work to be done by the end of 1960 or by spring 1960, payments due Jan. 1, Feb. 15 and June 1, 1960), and the rest of that 54-page file; 554/9 pp. 3 and 5 and 554/19 p. 3 (the trust territories, the Cameroons, Togoland and Somaliland, to be independent in 1960). The reader's note lists none of these hits.

## Disregarded under R0

- The reader's grounds "a plan", "did not happen as set" and "no act of that day appears" (R18 gives none of them).
- Nothing in my brief narrowed the work. The only limit applied is the span's (R1, with ruling 121).
