# Small readings, part Y22: the audit

Audited by Claude (Opus), Dec. 10, 2026. The reader's patch is `inbox/2026-12-10-small-readings-y22.yaml`, its held ops `inbox/held/2026-12-10-small-readings-y22-held.yaml`, its note `notes/leftovers/small-readings-y22.md`. The source is the Hammarskjöld papers, box 559, file 5, pp. 58–62 and 68–133, and the file 4 pages the reader cited (pp. 71, 165–168). Every op was checked against its page, read as an image. Pages 63–67 of file 5 were looked at only where the reader's ops cite them (cable 364's head, p. 63; cable 386's first page, p. 67); they are Y25's to read.

## What was checked

- The count of adds. The ledger holds 53 claims for this patch and the patch held 53 adds. The note's 53 is right; the report's 49 was wrong.
- Each add and each op on a tree entry: its words against the cable, its date, time and place, its addressee and cite, one act to an entry, its names and tags.
- The Checks the reader left, settled where the cables decide them.
- The order of each day with several entries (R25c), done here because the reader did not do it.
- The held ops.
- The four rows the reader added at the end of `sources/people.yaml`.
- Duplicates against the open patches named in the brief.

## What I changed, and why

### The Aug. 30–31 investiture (cables 349, 352, 356; pp. 58–62)

- Cable 349 is dated Aug. 31, sent 1000Z, not Aug. 30. Its cites now say so (p. 58 for the cabinet, p. 59 for Kong Le's telegram).
- Cable 352 (p. 60) says the declaration Souvanna Phouma read on Aug. 30 is the same in all its substance as his declaration of Aug. 16. It corrects cable 349, which had said there was no foreign-policy programme. The reader's add-words on `cal.1960-08-30.laos-7`, which repeated cable 349's error, is gone.
- The cables settle the days. Souvanna Phouma presented the cabinet to the Assembly at 1800 on Aug. 30 (cable 349). The Assembly voted at 1700 on Aug. 31 (cable 352). So `cal.1960-08-30.laos-7` is now an edit (`kind: correct`, base f450e583): the presentation at 6 p.m., with the full cabinet list from cable 349, and the time. Its Check on the days is settled (`settles:`). The reader's `check` op on it is dropped.
- FRUS doc. 386 and its telegram 444 moved from that entry to the vote, `cal.1960-08-31.laos-3`, where they belong. FRUS doc. 385 was dropped: it was sent from Washington before the vote and speaks of the investiture only as something to come, so it bears out neither the presentation nor the vote. The tags for the ministers named are added by a `tag` op.
- Ruling 114 (amended): the Aug. 31 sitting is now a parent entry, `cal.1960-08-31.laos-9` (new). The vote (laos-3), Phoumi's address (laos-4), the amnesty bill (laos-5) and Somsanith's election (laos-6) are its parts. The line about Souvanna holding his position through the afternoon moved from laos-3 to the parent.
- Phoumi's appeal: the cable says he appealed to the coup d'état committee, that is, Kong Le's, not to his own committee as the reader had it. It also says "subsequently", so the appeal is a separate act from his address. It is now its own entry, `cal.1960-08-31.laos-12` (new).
- Cable 352 (Quinto) says Souvanna flew to Vientiane during the amnesty debate, with Nhouy Abhay, Quinim Pholsena, Boun Om, Tiao Sisoumang and Mak Vilaysane. The reader did not enter it. It is now `cal.1960-08-31.laos-10` (new). "Boun Om" is the Secretary of State for the Interior in cable 349's list, not Boun Oum na Champassak, so he is not tagged as Boun Oum.
- Kong Le's telegram was sent at noon on Aug. 31 (cable 349). It is now its own entry, `cal.1960-08-31.laos-11` (new), timed 05:00Z. The reader had put it into the tree's `cal.1960-08-31.laos`, which is the radio broadcast. That entry now gets only the broadcast text (an add-words), cable 349 as its primary record, Inpeng's name, and `follows` the telegram.
- Souvanna's radio report (laos-7): its day is settled (the evening of the 31st). The line now has "the nearest administrative authorities will give them every facility". It follows his flight to Vientiane.
- The King's installation (laos-8): the Check is now exact. Cable 356 puts the flight to Luang Prabang on the afternoon of Aug. 31 "when Kong Le accepted". Cable 352 has Souvanna leave Luang Prabang for Vientiane during that day's sitting, and Kong Le hand over his powers only at 1630 on Sept. 1. The cables cannot both be right; the date is left as the reader gave it.
- Cable 356 also says Kong Le issued "another reassuring statement" on Sept. 1. I did not enter it: it may be the 1630 communiqué already entered (laos-12). The claim I took for it (`cal.1960-09-01.laos-13`) is released.
- Sarit's statement of Sept. 2 (`cal.1960-09-02.thailand-4`): `place: bangkok` removed. The cable does not give a place.

### Sept. 11–12 (file 4, pp. 71, 165–168)

- Cable 363 (p. 71) holds two acts: Souvanna's summons of Zellweger, and Zellweger's own report at 0800Z. The reader put both in `cal.1960-09-11.laos-2` with the cable's time. The summons stays in laos-2, untimed. The report is now `cal.1960-09-11.laos-5` (new), at 0800Z, following laos-2.
- The cable gives the Government's denial as one that "appeared today" and is sent in clear. The reader called it a denial "of Sarit's account", which the page does not say. Y25 enters the denial itself from cable 364, as `cal.1960-09-10.laos-9`. I first entered it here and then dropped it as a duplicate (the claim, `cal.1960-09-11.laos-6`, is released). A held `check` op tells the Y25 entry that cable 363 has the denial appear on Sept. 11.
- Sarit's remark that recognition was still under study "several days after" the swearing-in is now `cal.1960-09-11.thailand-2` (new), "By Sept. 11", with a Check on the day and place.
- Cable 319 (p. 167): added the condition that the U.S. proposal come through and London and Paris agree, and that State had not raised it with Hammarskjöld. A held `follows` op puts it after Y17's `cal.1960-09-11.laos-3` (cable 366, which it answers).
- Cable 815 (p. 168): added the offer of the U.N.'s Bangkok services to carry Thanat's answer.
- Engers's cable of Sept. 12 (p. 165): the line now gives the three points in full and the handwritten line ("US was informed of SecGen's instruction to you of yesterday which stands"). The reader's cite to file 5 p. 67 was wrong (that page is cable 386); cable 321 is file 4 p. 166.

### Sept. 15–20 (cables 386, 394, 400; pp. 67–74)

- Cable 386 runs from p. 67 to p. 71, not pp. 68–70. Souvanna's part is pp. 67–69 and Sarit's pp. 69–71. The cites are fixed. "Laos 386 is in French" is removed. `place: bangkok` is removed from Sarit's press conference (`cal.1960-09-15.thailand-2`): the cable does not give the place.
- Cable 394 (p. 72): its two Radio Savannakhet broadcasts of Sept. 19 are now two entries. `cal.1960-09-19.laos-11` is the attack announcement and the list of strongholds. `cal.1960-09-19.laos-15` (new) is the broadcast urging the military and police to fight Souvanna and Quinim. The reader's note said *Lao Presse* was cited for the first broadcast; it is not.
- Cable 400 (pp. 73–74):
  - Its Sexto is one Radio Savannakhet broadcast of Sept. 19: Boun Oum's visit to the King, the denial that Phoumi's forces caused the incidents of Sept. 16–18, and Boun Oum's order to attack. The broadcast is now `cal.1960-09-19.laos-16` (new). The visit stays `cal.1960-09-19.laos-12`. The reader had put the denial and the order into laos-11.
  - The *Lao Presse* report of the cancelled trip is dated "29 Sept" in the text; the cable's collation line reads "20". `cal.1960-09-19.laos-13` now says so, with a Check on the day.
  - Shell's decision "yesterday" not to press its request is now `cal.1960-09-19.laos-17` (new). The Thai police general's announcement that the Thai Cabinet would examine Shell's request is now `cal.1960-09-20.thailand-4` (new), "By Sept. 20".
  - `cal.1960-09-20.laos-7` is now the *Lao Presse* article alone, with its conciliatory close, and Zellweger's comment on supplies.
  - The Savannakhet broadcast of Sept. 20, "essentially similar" to that of the 19th, is now `cal.1960-09-20.laos-10` (new).
  - The Government's call for calm, and its word that all measures are taken to repel an attack, is now `cal.1960-09-20.laos-11` (new), after the *Lao Presse* report (laos-9). Laos-9 now says the 1,000 men were of undetermined nationality, "either Thai or Lao".

### Sept. 27–29 (cables 358, 430; pp. 75–78)

- Thanat's address (`cal.1960-09-27.united-nations-2`): he did not ask for an inquiry. He said it might be of interest to envisage reviving one, by impartial authorities such as the United Nations (p. 76). The line is fixed. Zellweger's name and tag are removed; he is not in the line.
- Cable 430 names the three generals for Vientiane: Ouane, Amkha and Sing. The add-words on `cal.1960-09-28.laos-2` now say so. Amkha and Sing have no name entries, so they are not tagged.
- Souvanna's statement that a military accord might be followed by wider political talks is a separate act. It is now `cal.1960-09-29.laos-8` (new), "By Sept. 29".

### Oct. 18–22 (pp. 79–87)

- Cable 400 of Oct. 20 says Sisouk spoke "at same meeting" as the Secretary-General, so Oct. 18 is settled. The Check is removed. Sisouk's line now gives what he asked of the Soviet Union, and his point on aid in a form not open to cold-war propaganda.
- The Soviet statement (united-nations-3) now has its point that the mission was to coordinate U.S. interference, and the rest of its argument. It stays "By Oct. 18" with a Check: cable 399 puts it at the meeting before.
- Ruling 114: the Fifth Committee's sitting of Oct. 18 is now a parent, `cal.1960-10-18.united-nations-5` (new). The Secretary-General's statement (united-nations-2) and Sisouk's (united-nations-4) are its parts. The parent follows the Soviet statement; the parts no longer do (patch-check allows a part to follow only another part of the same sitting).
- The King's cable of Oct. 22 and the reply are right. The reply is timed 1800 EDT. The King's "22 0925" is a filing time that may be local, so I left it untimed.

### Dec. 13–18 (pp. 88–133)

- Cable 568 (p. 88): the attack began at 0615Z, which is 1:15 p.m. at Vientiane. So the meeting "at noon" was before the attack, and noon is Vientiane's (the cable went at 1000Z). The Check on `cal.1960-12-13.laos-10` is settled, and its forward pointer is removed.
- The tree's `cal.1960-12-13.laos-6` (Keesing's, a range over the afternoon) is split under R25b by an edit (base c1453a6b, `kind: correct`). The opening of the attack keeps the id, with time 06:15Z, the landing from boats, and cable 568 first in the note. The advance to the city centre in the afternoon is now `cal.1960-12-13.laos-11` (new), with Keesing's and the afternoon range. The reader's three ops on laos-6 are replaced by this.
- Cable 569 (p. 89): the six shells bracketed the mission office; stray bullets had hit it earlier. The reader had it hit by six shells. The request is to send in clear "or" let ECAFE decode at Bangkok.
- The cables of Dec. 14 (pp. 90–95): the drafts are dated Dec. 14; the copies sent show 0543Z on Dec. 15 (just after midnight in New York). The date stays Dec. 14, and each cite now says "the draft; sent 0543Z, Dec. 15".
  - The "reason to believe" sentence is Hammarskjöld's in his cable to Boissier, so it moved from the Ambassador's call (laos-8) to that cable (laos-9).
  - Cable 350 to Candau asks him to get in touch with Boissier at once and take concerted steps. That is added.
  - Cable 479 says Hammarskjöld also asked U Nyun to help a Red Cross team reach Vientiane. That request is now `cal.1960-12-14.laos-12` (new).
  - Laos-11 (cable 479) follows Zellweger's cable 569, the Candau cable and the U Nyun request, since it reports all of them.
- Cable 571 (pp. 99, 102): the Thai Ambassador's call was "just now", before the cable at 1200Z (7 p.m. at Vientiane), not "in the morning". Fixed.
- Cables 574, 575 and 578 (pp. 104, 108, 111) are addressed to Thampi at ECAFE (Laos 419, 420, 422), with copies to the Secretary-General and others. The cites and lines are fixed. Cable 575 was sent at 0250Z (9:50 a.m. at Vientiane), so the reader's Check about "the small hours" is wrong and is removed. In cable 578, noon is Vientiane's (the cable went at 0740Z); that Check is settled.
- Cable 1100 (p. 107): the rate is TAB's, not "the UN" rate. Nothing calls McCaw "of the Field Service". The copy is clear, so the faint-copy Check is gone; "Check: who McCaw is" stays. The line now has the rates for dependents left without the expert, the ten days, the reviews and the request for recommendations.
- Cable 576 (p. 110): the Ambassador's words to Gaillard are a separate act. They are now `cal.1960-12-16.laos-22` (new), tagged Brown (Winthrop G. Brown, the American Ambassador), with a Check since the cable says only "Ambassador". The hospital entry (laos-21) no longer says the report was "to the UN mission"; its Zellweger and Gaillard tags and its forward pointer are removed.
- ECALO 425 (p. 113): six people arrived (Hegi, his wife and Frans by train; Hogarth, Begley and Arunveja by plane from Udorn), and Mrs. Martin is safe at Udorn. The reader had "three" and "a nurse". Fixed. The "Banham" Check stays.
- ECLAO 432 and 435 (pp. 123, 130) are signed by Thampi. The counts in 432 are clear, so its Check is gone.
- Cable 580 (p. 126): "109" is the word count, not a "Laos" number. Removed, with the doubled received time and the Check on the count (six remain is clear).
- Cable 582 (p. 132): "Laos 203" is also a word count. Removed. The cable went to the Secretary-General and to all the agencies.
- The copy pages the reader left uncited (pp. 87, 98, 101–103, 109, 112, 114–118, 121, 124, 125, 127, 129, 133) are copies or drafts of cables already entered. Where one helps, it is now cited as "also".
- Follows: `follows` links are removed where clock times already set the order (Dec. 15 laos-13 after laos-12; Dec. 17 laos-11 after laos-10).

### Names

- `sources/people.yaml`: `boissier-of-the-icrc` is now `leopold-boissier: {name: Léopold Boissier}` (president of the ICRC). `candau-of-the-who` is now `marcolino-candau: {name: Marcolino Candau}` (Director-General of WHO). Neither key was held. The patch's tags now use them.
- `andre-durand` is left as it is: the cable gives his full name.
- `dr-brown` ("Dr. Brown") is left as it is, the name as the cable gives it. The entry carries a Check on whether he is WHO's Brown at Saigon.
- Names lines and tags were brought into line with the people named in each line.

### The held ops

- The reader's `primary` for cable 364 on Y17's `cal.1960-09-10.laos-8` was wrong. Cable 364 is the text of Boun Oum's declaration, not the Government's proclamation. Y25 already cites cable 364 on the tree's `cal.1960-09-10.laos`. The op is dropped.
- The `check` on Y9's oath entry (`cal.1960-09-02.laos-2`) stands. Added: an add-words from cable 356 with Souvanna's statement that the Government's first concern is to restore order in the administration.
- The `primary` for cable 400 on Y20's `cal.1960-09-19.thailand-3` now cites p. 73 alone.
- WHO's T 152 (p. 131) is marked "19/12" at its foot. A `check` op on Y10's `cal.1960-12-20.laos-6` now says the cable is of Dec. 19.
- New: the `follows` on cable 319 and the `check` on Y25's denial entry, described above.

## What the merger must do

- Merge the held ops once Y9, Y10, Y17, Y20 and Y25 are merged.
- Y21's `cal.1960-09-12.laos-9` (Zellweger notified at 6:30 p.m. of Thacher's two points) and this patch's `cal.1960-09-12.united-nations-3` (Engers's cable of the same day giving those points) are very likely one act: the cable is how he was told. Combine them, keeping one id, unless the two sources show two messages. Y9's `cal.1960-09-12.laos-4` is Thacher's call itself, a separate act.
- Y25 reads file 5 p. 67, the first page of cable 386. Its held `primary` on `cal.1960-09-15.laos-6` repeats the p. 67 cite this patch now gives; one of them can go.
- Y20's `cal.1960-09-19.laos-14` cites cable 394 as "file pp. 71–73"; the cable is p. 72 alone.
- Y18 tags the ICRC's Durand of 1961 `name:durand`, a key a CUHK merge made. If that is André Durand, Y18's tags should become `name:andre-durand`.
- Y10's `cal.1960-12-16.laos-9` names "Brown of WHO" at Saigon, untagged. If he is this patch's Dr. Brown, tag him `name:dr-brown`.
- The many "duplicate of" warnings from patch-check are the usual ones for a busy day. None is a true duplicate apart from the one named above.

## What is left

- The day of the King's installation and of the ministers' oath (cables 352 and 356 disagree; Y9's letter of Sept. 9 has the oath on Sept. 2).
- The Assembly's vote of Aug. 17 (38 or 39) is not in these pages. Cable 318 and its neighbours are on file 5 pp. 16–57, which Y25 reads.
- Checks left open: "Schelton" (cable 568); the hour of cable 573; McCaw; "Banham"; the Second Battalion in Souvanna's radio report; the noon of Sept. 2; the day of Thanat's speech; Dr. Brown; the Laotian and Thai Ambassadors' names.
- The cable on p. 95 headed "YN29 NY 121 14 2227Z LTF TECABOA" is cut off; its text is not in these pages.
