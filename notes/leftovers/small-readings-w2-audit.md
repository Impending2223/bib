# Small readings, part w2: the audit

The patch: `inbox/2026-12-10-small-readings-w2.yaml`. The reader's note: `notes/leftovers/small-readings-w2.md`. The audit ran on Opus, Dec. 10, 2026, under `notes/briefs/small-readings-audit.md`.

R0: nothing was disregarded. Every dated act on the pages read is an entry or a cite, or it waits for a Sonnet reader below.

## What I read again

- Keesing's Contemporary Archives, 17975–77 (the Stanford copy, its text layer). The Laos article runs from 17975 into 17980.
- Jackson, *Allen Welsh Dulles as DCI*, vol. 3, 125–62, with Appendix A notes 1–93 and Appendices B and C (the Internet Archive copy). The printed page number stands at the foot of each page; printed page = file page less 4.
- *Waging Peace* 527–31 (the Drive scan; printed page = file page less 70).
- *Department of State Bulletin*, vol. 42, 648–58 (the Internet Archive text).
- Pfeiffer, vol. III, 286 n.* (the Drive scan, read as an image).
- *Public Papers of the Presidents*, 1960–61, item 72, 252–56 (`sources/ppp-text`).

`./bib patch-check` on the reader's patch as it came: 0 errors, 124 warnings. On the patch as it stands now: 0 errors, 187 warnings. The warnings are the "duplicate?" and "one event?" flags on new entries (see "What the merger must do"), and one on an edit that sets only `n` (deliberate, below).

## The three questions

1. The "one event?" warnings. Many pairs are not distinct acts. Four new entries repeated an entry already in the tree, and I dropped them: the agreement with the Pathet Lao (`cal.1960-11-17.laos-5`, the tree's `cal.1960-11-18.laos`); the offensive on the Nam Ca Dinh (`cal.1960-11-29.laos-3`, the tree's `cal.1960-11-30.laos`, which Anthony dates Nov. 28 and Keesing's Nov. 29); the recognition of the Boun Oum Government (`cal.1960-12-14.laos-7`, the tree's `cal.1960-12.laos-2`); and the U.S. reply to the Chilean students (`cal.1960-04-08.latin-america-trip-2`, the tree's `cal.1960-04-08.latin-america-trip`). One more was misdated: `cal.1960-12-14.laos-8`, which Keesing's places on Dec. 13. Many other new entries held two or three acts, by different actors or on different days, and I split them (R17; R26a: another dated act a report gives is an entry of its own). The pairs left after this are distinct acts and take `--take keep` at the merge.
2. The Public Papers item. Eisenhower's words on the testimony of a friend of thirty years are on 255, not 254. They belong in the line of `cal.1960-02-29.latin-america-trip-4`: they are part of the same remarks, his argument that the students should be sure of their facts (R33a). The Papers are cited as the primary record with its link, not as a card. The `add-words` op cannot carry them, because the link is already in the note and `add-words` with `text:` would add no new pinpoint. So the patch carries an `edit` (base 290a79ac, `kind: expand`): the words go into `c`, the pinpoint becomes 253–55, and the Check now reads "who the friend was; the Papers (255) do not name him."
3. Keesing's 17978. The reader read part of it and entered nothing. It waits for a Sonnet reader, with 17979 and the Laos part of 17980 (below).

## Changes, with the pages

### Keesing's

- Pinpoints. The return of Somsanith's delegation (Dec. 1), the delegation's flight (Nov. 30), the demonstration of Dec. 2 and the start of the Soviet airlift (Dec. 3) are on 17975, not 17976. The formation of the Xieng Khouang Government (Jan. 31) is on 17977 alone.
- `cal.1960-11-18.laos`: Keesing's cited on the announcement of aid; the terms of the agreement added by `add-words` (cease-fire orders; aid "without strings" from Britain, France and the United States too; "good-neighbour" relations); a Check that Keesing's dates the announcement Nov. 17 (17975).
- `cal.1960-11-30.laos`: the barrage and the helicopters added by `add-words` (17976); the Check now says only that Keesing's dates the offensive Nov. 29. The reader's cite of the whole line is gone: Keesing's does not bear the three battalions or Ban Sot.
- `cal.1960-12.laos-2`: cited, with a Check that Keesing's dates the recognition Dec. 14. A new entry, "Dec., after the 14th", for Britain's and France's recognition and the others' continued recognition of Souvanna Phouma (17976).
- `cal.1960-12-08.laos`: three cites, each on its own part of the line (the coup; the flight to Phnom Penh; the howitzers), and a Check on the six Ministers, the powers left to Sounthone and the howitzers of Dec. 11.
- Splits. `cal.1960-12-03.laos-3` (the Note to Brown; the complaint to Zellweger a new entry); `cal.1960-12-08.laos-7` (now only the appointment of Kouprasith and the appeal, with a Check on the day; the paratroops near Vientiane a new entry; the fighting was the tree's coup); `cal.1960-12-11.laos` (the hand-over; Quinim's statement a new entry, Check on the day); `cal.1960-12-12.laos-4` (the aircraft; the radio's claim a new entry); `cal.1960-12-13.laos-4` (the call on Boun Oum; the King's mandate a new entry, with a Check against the King's act of `cal.1960-12-12.laos`); `cal.1960-12-15.laos-5` (the recapture; the shelling from the airport a new entry, Dec. 15–16; "driven out Dec. 16" struck, and Keesing's cited on "Phoumi's troops secure Vientiane." in `cal.1960-12-16.laos`); `cal.1961-01-01.laos-2` (the shelling; Bounleut's message a new entry); `cal.1961-01-03.laos-2` (the Government's claim; the "Voice of Laos" answer a new entry, "Jan., after the 3rd"); `cal.1961-01-10.laos` (the invitation; the refusal and the later statement new entries); `cal.1961-01-11.laos` (the military committee; the provincial Government and the French mission's confirmation new entries); `cal.1961-01-31.laos` (the formation; the radio's account a new entry); `cal.1961-02-02.laos` (the recapture; the Government's claim of a village a new entry; the lull for the rest of February struck, as it is no act).
- `cal.1960-12-14.laos-8` replaced by two Dec. 13 entries: the attack, reaching the centre in the afternoon (afternoon band), and the night counterattack (night band). Both Asia/Vientiane.
- Cites that recorded other acts became entries: Souvanna Phouma's petrol announcement of Nov. 23 (it was an `add-words` on `cal.1960-11-23.laos`); the deputies' flight to Savannakhet of Dec. 9 (a cite on `cal.1960-12-09.laos-9`); the State Department's public charge of Jan. 3 of 180 sorties (a cite on `cal.1961-01-03.laos`, which is the British embassy's private telegram); Lincoln White's statement of Dec. 28 (a cite on `cal.1960-12-29.laos-4`, which now has a Check instead); the seizure of Luang Prabang's announcement by its commander, Nov. 11 (17975), with a Check on whether he is the tree's Bountheng.
- New entries the reader did not make, all on pages read: the Pathet Lao round Luang Prabang and at Phiafay ("Dec., early", two entries); four Britons tend the wounded (Dec. 13–16); Pheng Phongsavan and Khamsouk Keola escaped to Rangoon ("By Jan. 3"); the telegraph and the road cut ("Jan., early", two entries); the triple offensive ("Jan., second half"); the second T-6 shot down (Feb. 18); the U.S. military aid suspended Nov. 30 at Souvanna Phouma's request, by the State Department's account of Dec. 20.
- Other cites. `cal.1960-11-11.laos`, on its first sentence, with a Check (Nov. 11; Boupheun Insisiengmay). `cal.1960-11-12.laos`: a Check that Keesing's gives the "under duress" words with the statement of Nov. 14. `cal.1960-11-14.laos`: the cite on Souvanna Phouma's sentence only. `cal.1960-11-16.laos`: "He announces his support for the Revolutionary Committee." added. `cal.1960-12-10.laos`: "Kong Le its second vice-president." added. `cal.1960-12-12.laos`: the cite on the vote only. `cal.1960-12-13.laos`: two cites by part, and the casualties reworded to the page (about 30 soldiers killed; some 150 civilians reported killed and 320 wounded; the buildings named). `cal.1960-12-13.laos-2`: the Soviet Note's charges went from a parenthetical into the line. `cal.1960-12-31.laos-2`: the cite on "The Plain of Jars lost.", and the eight-hour bombardment added. `cal.1961-01-17.laos`: the cite on its first sentence. `cal.1960-12-05.laos`: a Check only (17975, Dec. 3); Keesing's bears none of the line.
- Parentheticals now name only the words a source supports (R26a); the substance they held went into lines or new entries.
- Spellings: Kouprasith, Bounleut, Nong Het, Phou Khoun, Phouangpheth Phanareth, with Keesing's forms kept in the parenthetical where they differ.
- Tags and Names added: zellweger, kou-abhay, leuam-insisiengmay, ngon-sananikone, nhouy-abhay (the Cabinet of Dec. 25 and Jan. 27), bounleut, pheng-phongsavan, khamsouk-keola. Tags dropped where a split took the person out of the line.
- `cal.1960-12-06.laos-6`: `ok:fields-time` replaced by the night band. `cal.1961-01-10.laos-2`: its needless Check dropped. `cal.1961-01-23.laos-3`: the Check about Boyle's name entry dropped (bookkeeping, not a question of fact). `cal.1961-01-31.laos-2`: "Jan., end", as the page has it. Places set or tagged `ok:fields-place` on the 17 findings of `./bib fields`.

### Jackson

- Pinpoints. The *Essex* passage is on 126, not 125–26. Note 78 is on 153, not 152. Note 90 is on 153, not 154.
- Jackson's notes do not all match their markers. Note 78 reads "Analysis Part IV" but stands at Dulles's memorandum of Feb. 15; note 79 names Cabell's memorandum for the record of Nov. 28 but stands at his memorandum of Dec. 15; notes 82 and 83 read "Ibid." after the DDP Analysis but stand at Barnes's and Bissell's memoranda. Each of those entries now has a Check saying so. The words "in a memorandum for the record" in `cal.1961-11-28.cuba-bay-of-pigs` stay: note 79 bears them.
- `cal.1961-11-28.cuba-bay-of-pigs`: King and Esterline tagged and named.
- `cal.1962-02-19.cuba-bay-of-pigs`: McCone's decision to impound the copies split off ("Feb., after the 19th", 138).
- `cal.1961-06-14.cuba-bay-of-pigs`: Jackson's finding that no copy reached the Agency moved from a Check to the gloss (R19b).
- `cal.1961-11.cuba-bay-of-pigs-2`: a Check that Kirkpatrick's reply to Barnes (139) has the others given copies the day after Thanksgiving.
- `cal.1961-04-17.cuba-2`: the cite now 126, with the Check widened: Jackson has the request "after the Castro planes had done the damage" and by telephone.
- `cal.1962-01-18.cuba`: the cite now 130 (the analysis and its date); its argument on the air decisions added from 133.
- `cal.1961-04-22.cuba`: the cite on the Study Group's sentence only.
- `cal.1961-06-13.cuba-2`: Bissell's account that Taylor faulted Cabell in his oral report added (125). `cal.1961-06-13.cuba`: Gray's comments of September 1970 added as a gloss (144–45), by an `edit` (base b31bdf74).
- New entries: the President's Board asks whether there will be an inspection ("Apr., after the 19th", 139); Kirkpatrick's lunches with Bissell and Barnes (1961, 136 n.*); Dulles refuses to read Murphy's manuscript (1961, before September, 146); Barnes consults the Taylor Report in Bundy's office ("By Jan. 18", 143); Barnes's letter to Kirkpatrick on the distribution and Kirkpatrick's reply ("Jan., after the 19th", 139, n.86; the reply follows the letter); McCone's impounding ("Feb., after the 19th", 138); the CIA returns Dulles's *Harper's* drafts to Mrs. Dulles (1969, after his death, 145–46, n.89).
- Held on the pages: the October survey (128–29), Nov. 20 (128, 133, 139–40), "Nov., after the 20th" (128, 140), Dec. 9 (133), Dec. 15 (132), Jan. 19 Barnes (135–36) and McCone (138), Jan. 27 Bissell (137), Feb. 15 Dulles (130–31), Feb. 23 (137–38), June 14 (142–43), the *Harper's* drafts (145–46), Sept. 13 (146–47) and its `follows`, the Check on `cal.1961-09.cuba-bay-of-pigs` (147), Appendix C on `cal.1961-02-18.transition-and-staff` (162), Dulles in Puerto Rico (126–27). The tree held no other entry for Dulles in Puerto Rico.

### *Waging Peace*

- Pinpoints. The arrival, the motorcade and the bombs are on 527, not 528. Mar del Plata is 527–28. The invitation to Frondizi, the fishing and the flight to Chile are on 528.
- The arrival: the Check on the zone dropped. 10:45 at Buenos Aires in 1960 is 13:45Z (UTC−3, checked with zoneinfo). The Santiago times hold (UTC−4).
- The motorcade follows the arrival ("later that day", 527). Perón spelled with the accent; the book's "Peron" kept in the parenthetical.
- `cal.1960-02-27.latin-america-trip-5` split: Mar del Plata; the invitation to Frondizi a new entry, following it ("As we prepared to leave", 528).
- New entry: the formal dinner at Bariloche, Feb. 27, evening band (528).
- The fishing: the morning band, the `ok:fields-time` tag and the Check on the day dropped; Milton Eisenhower and Hagerty tagged.
- The flight to Chile: Frondizi and Alessandri tagged and named.

### The Bulletin

- `cal.1960-04-08.latin-america-trip`: an `edit` (base e3a712a2, `kind: expand`) adds the reply's substance to the line and cites the Bulletin (648–56, press release 180). It settles that entry's Check on whether the reply was made public.
- `cal.1960-03-01.latin-america-trip-4`: an `edit` (base 9308946a, `kind: correct`). The Papers' pinpoint becomes 254–55, since the letter's account runs onto 255. The Bulletin is cited (656–58) and leaves "To check". A Check notes that the Papers' note points to 648, where the reply begins. patch-check warns that this edit sets only `n`; it also changes a pinpoint and removes a "To check", which additive ops cannot do.
- `cal.1960-02-24.latin-america-trip-6` (the letter): the Check on the first page dropped (656 is right); "Made public:" press release 180 of Apr. 8; Patricio Fernández and Eisenhower tagged and named; the forward "See" removed.
- New entry: Eisenhower acknowledges the letter and promises a reply ("Mar., after the 1st", 648–56), with Checks on the day and on whether it is his answer at Santiago.

### Pfeiffer

The reader's "nothing to add" holds. AMHINT of Jan. 14, the Miami order and the notes of Feb. 27–28 are in the tree.

## The ledger

Released (`./bib ledger drop`): `cal.1960-11-17.laos-5`, `cal.1960-11-29.laos-3`, `cal.1960-12-14.laos-7`, `cal.1960-12-14.laos-8`, `cal.1960-04-08.latin-america-trip-2`, and `cal.1960-04-08.latin-america-trip-3` (claimed first for the acknowledgment, then re-claimed as `cal.1960-03.latin-america-trip`). Claimed: 43 new ids, each under this patch. The patch now adds 115 entries, and the ledger holds 115 lines for it.

## What the merger must do

- Merge as usual. The `follows` ops on new ids wait in the deferred list until their entries land.
- Every "duplicate?" and "one event?" flag on a new entry is a distinct act after this audit: `./bib resolve ID --take keep` for each. No `combine` is needed. The flags to look at with most care, all distinct: the Dec. 13 attack, night counterattack and Britons (`cal.1960-12-13.laos-6`, `-7`, `-8`) inside the tree's span entry `cal.1960-12-13.laos` (one entry a day, R16); the shelling from the airport (`cal.1960-12-15.laos-6`); the State Department's public charge (`cal.1961-01-03.laos-4`) beside the private telegram (`cal.1961-01-03.laos`); the King's mandate (`cal.1960-12-13.laos-5`) beside the King's act of `cal.1960-12-12.laos` (a Check asks whether they are one).
- The four edits carry their bases: e3a712a2, 9308946a, 290a79ac, and b31bdf74 for the gloss.

## Rows for the people register (not edited here)

No name entry was found for: Boupheun Insisiengmay, Touby Lyfoung, Khamsing Gonvorarth, Andrew Boyle, Eduardo Zúñiga, Walter Tkach, Charles J. V. Murphy, and Chapin, McCone's Executive Assistant (not `chapin-dwight-l`, the Nixon aide; not `murphy-charles-s`). The reader's list also named Nhouy Abhay, Leuam Insisiengmay, Ngon Sananikone, Kou Abhay, Zellweger, Boun Leuth (Bounleut), Walter Howe, Patricio Fernández and Coyne: each has a name entry, and the patch now tags them.

## What waits for a Sonnet reader, then an Opus audit

- Keesing's 17978 (the reader read it only in part and entered nothing), 17979, and the Laos part of 17980.
- *Waging Peace* 526–27 before the arrival at Buenos Aires (the days in Brazil) and 530–31 after the Plaza (Montevideo): the pages run past the 528–30 the reader was given.
- Witness rows (R35) for Jackson's notes 68–93.
- From part w, still waiting: the Guatemala "Made public", Ambrose's *Ike's Spies*, the *Playa Girón* volumes and LANIC, Halperin 89, the first printing of *Six Crises*, and the CIA files Pfeiffer cites.

## Leads

- Gray's comments on the staff report of the Senate Subcommittee on National Policy Machinery (Jackson, Appendix B, 155–60), printed with no day: the item waits for a Sonnet reader of the staff report, whose date would place it, and is a lead (R4) till then.
- The pressure on Dulles from Eisenhower's board of consultants for a chief of staff (Jackson, 141) stands in the gloss of `cal.1961-11-20.cuba-bay-of-pigs`. Jackson sends the reader to his Volume IV, ch. 4, for it; that volume waits for a Sonnet reader.

## R59, gone through

1. Every dated act on the pages is an entry or a cite, or it waits above. 2. The pages not reached are named above. 3. Each day's and month's tree entries were searched before adding (the duplicates dropped above came from that search). 4. Several acts in one entry: split throughout (above). 5. Words not on the page: "in a memorandum for the record" kept on note 79's ground; the casualty figures and the Britons' line follow the page; the garbled count of French doctors left to a Check. 6. Names searched in the tree's tags before a person was called unkeyed. 7. Names and tags checked against each line after the splits. 8. Duplicates: four dropped. 9. Pinpoints corrected (Keesing's, Jackson, *Waging Peace*, the Papers). 10. Places set from the record; `ok:fields-place` where the act's place is not given. 11. "Made public:" only on the Chilean letter (press release 180, Apr. 8, 1960) and on the Jackson entries, as the reader had them. 12. Every new entry falls within 1960–1974.
