# Small readings, part Y7: the audit

Audited by Claude (Opus), Dec. 10, 2026. The patch is `inbox/2026-12-10-small-readings-y7.yaml`. The reader's note is `notes/leftovers/small-readings-y7.md`. The dating file is `notes/nyt/dating-2026-12-10-small-readings-y7.tsv`.

Disregarded under R0: the reader passed over the Feb. 17 monthly weather summary as "no event" and the end of the Constitution's printing in *Lao Presse* of Feb. 6 as "before the span". Neither is an R18 ground. The printing is dated Feb. 6, 1960, inside the span; only the text it prints is of 1957. I entered both. The reader also stopped some pages short "for the length of the run"; those pages are listed below as waiting, not passed over.

## What I checked

- Every op in the reader's patch, against the pages of the Royal Library's files HS L 179:88, 7000023 and 7000025 to 7000033, that the reader's note says were read. Where the text layer was poor I read the page image.
- Every author against the signature on the page, and every reading of the French.
- Dates, by report where the paper gives no day of its own (R15a); times; places.
- One act per entry (R17), and one timed act per entry (R25b).
- Duplicates against the tree, with parts Y5 and Y6 now merged, by day, in the Laos and United Nations threads, Jan. 1960 to Apr. 1960.
- The patch now passes `./bib patch-check` with 0 errors. The 276 warnings left are all the "one event?" and "a duplicate?" notices for crowded days. I read each pair; none is the same act (below).

## Changes across the whole patch

- The reader's text had lost its apostrophes ("the days ceremonies", "Ngon Sananikones account"). I put them back everywhere.
- The tag `name:gaillard-felix` was on 19 entries. That key is Félix Gaillard, the French politician. The man in these papers is John P. Gaillard of the U.N. mission, who signs 7000031 p. 11 and 7000030 p. 19. I took the tag off and took Gaillard out of the Names sentences. He needs a name row of his own (below). De Beauvais and Chabert came out of the Names sentences for the same reason: they have no row yet.
- The *Lao Presse* cites now follow the form part Y6 used: the paper, the day and the page, linked; then the enclosure and the letter; then the file page. The time words went to the dating file (R26a).
- Six entries moved to a new day, so they took new ids. The ledger claims of the old ids are dropped: cal.1960-02-06.laos-7 is now cal.1960-03-11.laos-11 (the King's veto, by Zellweger's letter of Mar. 11); cal.1960-03-11.united-nations is now cal.1960-03-17.united-nations-8 (the office plan, in the Mar. 17 letter); cal.1960-03-17.laos-3 is now cal.1960-03-15.laos-2 (the definitive list, Mar. 15 by Bong's notes); cal.1960-03-20.laos is now cal.1960-03-23.laos (Army Day); cal.1960-04-07.laos is now cal.1960-04-08.laos-14 (Bong's list of candidates, by Apr. 8); cal.1960-04-20.laos-2 is now cal.1960-04-21.laos-3 (Chabert's killing, about 2 a.m. on Apr. 21).
- I added five place keys for places in Laos with none yet: pakse (Paksé), thakhek, sayaboury, muong-pek, phou-khao-khouay. Each has the zone Asia/Vientiane and is in `la`.

## The changes, file by file

### 7000023 (*Lao Presse*, Feb. 6 and 8)

- cal.1960-02-05.laos-5: the name is Kèo; the speakers spoke on the civil servants' situation (p. 7).
- cal.1960-02-06.laos-3: Nhouy Abhay leaves "ce matin, 7 h. 30": the time is set, the place is Vientiane, and the `ok:fields-place` tag is gone. The generals' names are given in full (p. 10).
- cal.1960-02-04.laos-5: the USOM officer is Miss Dorothy Heieie (p. 11).
- cal.1960-02-06.laos-4: the paper gives two acts. Australia announced the gift "à la fin du mois de janvier"; the plane was due on Feb. 6 at noon. The announcement is a new month entry, cal.1960-01.laos.
- New: cal.1960-02-06.laos-9, the paper ends its printing of the Constitution of the Kingdom (p. 7, A-3). The text is the one certified by Pheng Phongsavan on Aug. 30, 1957.

### 7000025 (Tuomioja's letter of Feb. 19)

- cal.1960-02-19.laos-5 is now Smith's reply itself. The figure "one dollar in seven" is on p. 20; the $8.25 to $10.88 figures hold. Holt's handing over of the text is part Y6's cal.1960-02-19.laos-2, so I took it out here. The entry points back to Lucas's first article.

### 7000026 (the Feb. 19 enclosures and the Feb. 26 letter)

- Enclosure 3 of the Feb. 19 letter (Khamphan's interview) is bound here, pp. 18 to 21, marked "Encl. No. 3". The reader filed it right.
- Pinpoints: cal.1960-02-17.laos-3 is at A-5 to A-6, file pp. 18–19; cal.1960-02-17.laos-2 is file pp. 19–21.
- cal.1960-02-08.laos-2: the names hold, so the Check is gone. New: cal.1960-02-09.laos-3, Oudong Souvannavong back at Vientiane "le lendemain".
- cal.1960-02-24.laos-2 (Pheng Phongsavan): added the 50 percent turnout, his own district, and Souvanna Phouma's return.
- cal.1960-02-24.laos-3 (Quinim Pholsena): rewritten from the notes, pp. 7–9. New: cal.1960-02-24.laos-7, Nhouy Abhay telling Quinim of the radio talk to come. Quinim's call follows it.
- cal.1960-02-24.laos-4 is now the Thakhek incidents only. New entries for the Sayaboury incidents, the twenty militiamen disarmed, and the lieutenant shot.
- cal.1960-02-25.laos-2 stays the Radio Hanoi broadcast. New: cal.1960-02-25.laos-4, the Pathet Lao appeal to the International Control Commission, by Feb. 25. The broadcast follows it.
- cal.1960-02-25.laos-3 stays Nhouy Abhay's telling at the reception. New: cal.1960-02-25.laos-5, his calling in Mme Nang Khampheng Boupha. The telling follows it.
- cal.1960-02-26.laos is now the USIS meeting. New: the Australian Chargé telling Gaillard, in the morning.
- cal.1960-02-26.laos-2 is now Leuam only. New entries for the French Plan adviser, Tuomioja's last letter (Feb. 26), the Paksé transit item (Feb. 6–8), and Radio Hanoi on a military alliance.
- cal.1960-02-01.laos (Townsend's report): Tuomioja's name and tag came out; he did not write it. Townsend's given names are on this report, Harold H.; part Y6's cal.1960-02-19.laos-11 asks for them in a Check.

### 7000027 and 7000028

- The cable entry now names Maheu and Dey.
- New: cal.1960-03-04.laos-4, the VNA broadcast of the NLHX statement of Feb. 28.
- Hoffman's visit was one entry. It is now five: the arrival, talks and requests (Mar. 3, afternoon; the day by inference, with a Check); the overflight and the aid directors (Mar. 4); Ban Sok Noi (Mar. 4, afternoon); agreement in principle (Mar. 5, morning); the joint communiqué (Mar. 7). The arrival points back to the tree's cal.1960-01-25.laos-3, where Tuomioja told Khamphan of the visit.

### 7000029 (Hammarskjöld to Kou Abhay, Mar. 10)

- The letter now links to the tree's cal.1960-02-04.laos (the letter it answers) and cal.1960-03-08.laos-2 (the Herter talk it reports). The Check is gone.
- A `primary` op puts the letter on cal.1960-03-08.laos-2, for Herter's promise only.

### 7000030 (Zellweger's letters of Mar. 11, 17 and 25)

- cal.1960-03-01.united-nations-2: Zellweger's arrival only. "Tuomioja leaves Mar. 4" is its own entry. The "para. preamble" pinpoints are fixed.
- cal.1960-03-10.laos-3: the British Counsellor is Kemp. The talk is in the evening, set as a range.
- New, by Mar. 11 unless dated: the Finance Minister's forecast; the NLHX decision to run; Nouphat and the Finance Minister on "Front" candidates; the U.S. First Secretary to Gaillard; Nouphat and Phoui to the Indian Ambassador; the Thai Ambassador on the King; Zellweger's letter of Mar. 11; Smith and Falaize; Falaize leaves (Mar. 11); Zellweger's first ten days; Gaillard's letter to Engers (Mar. 4).
- cal.1960-03-11.laos-4 now carries the quarrels over the single list.
- The Mar. 17 letter: new entries for the advocates' letter of Feb. 1, the families' request of Feb. 29, and the second letter of Mar. 1. On cal.1960-03-03.laos-2 and -3 the roles and dates are corrected: Pha Vongsay chairs the Enquiry Committee (letter no. 447), and the Jury's letter no. 12-CO is of Nov. 18, 1959.
- New: the forwarding of copies on Mar. 7; Ngon's "tactical device" (by Mar. 11); Ratnam's translations (by Mar. 17). cal.1960-03-17.laos-5 is now Ratnam's talk on the Commission.
- cal.1960-03-16.laos: the decision to extend the filing date, in the morning, set as a range. New: the British Ambassador's luncheon, which follows it; the American Counsellor (Mar. 17, morning); Bong's "couleur rouge" telling.
- `primary` ops put the Mar. 17 letter on the tree's cal.1960-03-08.laos, cal.1960-03.laos and cal.1960-03.laos-2. The letter bears out the request, the refusal and the promise to pass on a letter in full. On Souphanouvong's reply it bears out only his leave to file, so that op names its clause.
- The Mar. 25 letter: cal.1960-03-25.laos is split. New entries for the single-list committee and Radio Hanoi's recent weeks. cal.1960-03-25.laos-2 is now Phoumi only.
- Army Day: the Apr. 8 letter gives "23 March" and Phoumi as the speaker; the Mar. 25 letter gives Mar. 20 and Ouane. The entry is now Mar. 23, with a Check on the speaker. The reader's Check op on the old id is gone.

### 7000031 (Zellweger's letters of Apr. 1 and 8)

- cal.1960-03-18.laos-2: the Phoumi tag came out; he is not in the line.
- Bong's interview moved to by Apr. 8, with corrected details. New: cal.1960-03-29.laos, Hom Daravong at Muong Pek.
- cal.1960-04-08.laos-2: I read the British estimate from the image. The corrected average is RPL 19.5, CDIN 14, non-inscrit 9, Union Nationale 4, Santiphap 6, NLHX 4, unknown 2.5.
- cal.1960-04-08.laos-3 is now Chafanel only.
- New: the British Ambassador; Somsanith; Zellweger's letter of Apr. 8; the U.S. Ambassador on a coup (March); the Foreign Ministry's Political Director (by Apr. 1); Khamphan on a regime like South Vietnam's; the Military Attaché on leaflets; the Canadian survey team.
- cal.1960-04-04.laos is now by Apr. 4, tagged for Gromyko and Lloyd. New: the like letter to Nehru.

### 7000032, p. 3 (the cover note to Lodge)

- The reader passed it over. It records two acts: Hammarskjöld told Lodge on Apr. 13 that he would send excerpts, and sent them on Apr. 14. I entered both (cal.1960-04-13.united-nations-5, cal.1960-04-14.united-nations-9). I took the note as an act of sending, not "a covering note or a transmittal" under R18, because it records a promise and its keeping between two named men. This is a default; it is in the list for the owner below.

### 7000033 (Zellweger's letters of Apr. 14, 22 and 29)

- cal.1960-04-10.laos: added Souvanna Phouma's view on the infiltrations.
- New: Phoumi dismisses neutrality (by Apr. 14); Radio Hanoi on a division's defection (February, about the middle; place Hanoi).
- cal.1960-04-14.laos: the audience is in the morning, set as a range. A Check notes that the letter calls it "to-morrow", so it may have been written on Apr. 13.
- cal.1960-04-14.laos-2 is split. New: the Indian Ambassador on Quinim.
- cal.1960-03-24.laos-2: new entries for the broadcast of Apr. 9 and the denial of Apr. 13.
- cal.1960-04-06.laos: the full list of candidates, and a Check on Bong.
- New: the Indian Ambassador's translations; the U.S. Embassy's stronger text; the Second Secretary to Gaillard; Bong on "trucages"; the U.S. for a Souvanna–Phoui Cabinet; *L'Indépendant* of Apr. 15; the observers put to Phoumi (Apr. 20).
- Chabert's killing is now Apr. 21, about 2 a.m., at Phou Khao Khouay. New, Apr. 21: the Foreign Ministry meeting before noon; Ravet's telegram; Zellweger's telegram; the inquiry, 3 to 6 p.m.; the body and the autopsy at 6:30 p.m. Also Ravet's report (Apr. 22) and the requiem mass (Apr. 23, 9 a.m.).
- cal.1960-04-28.laos-3 is split: the family's departure; the pagoda service; the baci; the Foreign Ministry's letter of condolence; the Military Attaché (Apr. 28); the Foreign Ministry's approval of U.N. plates; the topographer's trip (Apr. 28).
- cal.1960-04-27.laos: added Khamphan's answers; the press conference is in the afternoon ("hier après-midi"). New: Kaysone's letter (by Apr. 27).
- cal.1960-04-29.laos-2 is now the returns (by Apr. 29), with the figures. New: Souvanna's "très gênant" (Apr. 28), Zellweger's letter of Apr. 29, and the Catholic priest.

## The tests the session set

- **The DRV note, Mar. 3 or Mar. 5.** Zellweger's letter of Mar. 11 (7000030, file p. 6) and a hand note give Mar. 3 for the Hanoi broadcast. Guan gives Mar. 5. The papers do not settle it. I kept the tree's date and reworded the add-words and the Check on cal.1960-03-05.vietnam-diplomacy to say what each source gives.
- **The single list, 69 or 61.** The letter's own figures are 15, 26 and 20. They add to 61, not 69. I read the image; the figures are as typed. The Check stays.
- **Enclosure 3.** Filed right: 7000026 pp. 18–21.
- **The weather.** There are two items. p. 18, "Le temps au Laos", is the National Meteorological Service's summary of January, a monthly report on four stations. It is not a daily report, so the Dec. 10 default does not reach it. I entered it, by Feb. 17 (cal.1960-02-17.laos-4). p. 21, "La Météo", is the forecast for Feb. 17. That is a daily report, "a remark on the weather" under the Dec. 10 default (R18), and stays out.
- **The 17 place warnings.** I read each. Where the act was done at a named place I set `place:` (Hanoi for the broadcasts; New York for Heurtematte's memoranda; Vientiane for the King's veto). Where the named place is only what the act is about, the entry is tagged `ok:fields-place`. My new entries added more of both kinds; all are settled the same way.
- **The five `ok:fields-time` tags.** Two stand: cal.1960-02-25.laos-3 and cal.1960-03-15.laos, where the hour belongs to another act. Three came off because the entries now carry their own times: Hoffman's visit (split, with ranges), the decision of Mar. 16 (a morning range), and Chabert's killing (about 2 a.m.). Two new entries took the tag: the January weather summary ("morning fogs") and Nhouy Abhay's telling of Feb. 24 ("that night" is the radio talk's time, not the telling's).
- **The "possible duplicate" warnings.** All are crowded days. I compared every new entry with the tree's entries for its day, parts Y5 and Y6 included. None is the same act. The nearest pairs: the Paksé transit item (cal.1960-02-06.laos-8) is a telling during Tuomioja's trip, not the trip (cal.1960-02-06.laos-2); Townsend's written report of Feb. 1 is not his telling of Feb. 19 (cal.1960-02-19.laos-11); Nhouy Abhay's departure for Khong (cal.1960-02-06.laos-3) comes before the dedication (cal.1960-02-06.laos-6), and a `follows` says so.

## Part Y6, merged

Part Y6 merged while I worked. I then added the ops held for it: the add-words on cal.1960-02-19.laos-2 (Smith's report on the 1959 agreements); the add-words and Checks on cal.1960-02-05.laos-4 (the law's articles) and cal.1960-02-07.laos (the envelope); an add-words and Check on cal.1960-02-18.laos-2 (de Beauvais on the liaison agreement); and a `follows` on cal.1960-02-06.laos-6. I also added the links the reader held back: the Smith reply to Lucas's articles; Zellweger's arrival to cal.1960-02-17.united-nations and to his appointment; Hoffman's arrival to cal.1960-01-25.laos-3; the talk with Mme Boupha of Mar. 2 to Nhouy Abhay's call of Feb. 25; the wives' letter of Mar. 5 to the talk of Mar. 2. The patch has no `edit` op, so no base is needed.

## Part Y9: the same pages, read again

Part Y9 is reading at the same time. Its ledger claims show that it reads the clippings of 7000026, the excerpts sent to Lodge (7000032), and pages of 7000031 and 7000033. The excerpts repeat Zellweger's report of Apr. 8. So several of Y9's claims are the same acts as entries here, which come from the letters themselves. Y9's patch is not yet in `inbox/`, so I could compare only the ledger's short words. Y9's audit, or the merger, should compare these pairs and fold Y9's into the Y7 entry, keeping Y9's cite of the excerpts as a second source:

- Y9 cal.1960-03.laos-4 (Smith on another coup) and Y7 cal.1960-03.laos-5.
- Y9 cal.1960-04-08.laos-8 (the Political Director) and Y7 cal.1960-04-01.laos-2. The letter says "last week", so the act is by Apr. 1, not Apr. 8.
- Y9 cal.1960-04-08.laos-12 (the leaflets) and Y7 cal.1960-04-08.laos-18.
- Y9 cal.1960-04-08.laos-13 (the British Ambassador) and Y7 cal.1960-04-08.laos-15.
- Y9 cal.1960-04-08.laos-9 and -10 (the constitutional amendment; the Army budget) may match parts of Y7 cal.1960-04-08.laos-3 and cal.1960-04-08.united-nations-5.
- Y9 cal.1960-04-13.united-nations-4 and -04-14.united-nations-8 (Lodge) and Y7 cal.1960-04-13.united-nations-5 and cal.1960-04-14.united-nations-9.
- Y9 cal.1960-04-15.laos-3 (*L'Indépendant*) and Y7 cal.1960-04-15.laos-4.
- Y9 cal.1960-04-22.laos (the U.S. for a Souvanna–Phoui Cabinet) and Y7 cal.1960-04-22.laos-8.
- Y9 cal.1960-04-22.laos-2 (the Foreign Ministry's condolence) and Y7 cal.1960-04-29.laos-7 (by Apr. 29). The day needs settling from the letter itself.
- Y9 cal.1960-03-24.laos-3 (Kaysone's letter on stopping the fighting) and Y7 cal.1960-03-24.laos-2 (the vice-chairman's letter of Mar. 24).

Twenty-one of my new ids had to be claimed afresh, because Y9 had claimed the first ones I chose. Every add in the patch now has its claim under this patch, and no Y9 claim is used.

## Waiting for a Sonnet reader

These pages were seen or left by the reader and are not entered. Y9's claims suggest that it has taken up some of them; its note will say which.

- 7000026 p. 15: the Sam Sary "Blitz" letter affair at Phnom Penh.
- 7000026 p. 16: the Algiers arrests (Perachini) and Lautier's questioning.
- 7000026 p. 17: *Bangkok World*, Feb. 8: Sihanouk's apology and Herter's denial.
- 7000031 p. 7, paras. 11 to 13, to be read as an image; the text layer is poor.
- 7000032 pp. 4 to 8: the excerpts sent to Lodge.
- 7000033 pp. 7 to 10, 16 to 18, 22, 28 and 30 to 34: the *Lao Presse* and USIS summaries of April, Dommen's UPI story, the Democratic Lawyers' statement, the Foreign Ministry's condolence, Bong's protest of Apr. 25, the *Vientiane World* issues.
- 7000034 to 7000053, boxes 552 to 554 and 559, and the 7000005 clippings of Jan. 3 and 4, 1960, as the reader's note lists them.

## Cards owed

None of these has a card yet. Each is in the Hammarskjöld papers, HS L 179:88, Royal Library, Stockholm.

- Sakari Tuomioja to Dag Hammarskjöld, letter, Vientiane, Feb. 12, 1960, enclosure 1 (*Lao Presse*, Feb. 6 and 8, 1960) (7000023).
- Sakari Tuomioja to Dag Hammarskjöld, letter, Vientiane, Feb. 19, 1960, with Smith's reply to the Lucas articles (7000025); its enclosure 3 is bound in 7000026.
- Sakari Tuomioja to Dag Hammarskjöld, letter, Vientiane, Feb. 26, 1960, with enclosures (notes on the talks with Pheng Phongsavan and Quinim Pholsena, Feb. 24; Townsend's report of Feb. 1; clippings) (7000026).
- The cables and papers of 7000027 and 7000028 (Hoffman's visit, Mar. 3 to 7, 1960).
- Dag Hammarskjöld to Kou Abhay, New York, Mar. 10, 1960, in French (7000029).
- Heinrich Zellweger to Dag Hammarskjöld, letters, Vientiane, Mar. 11, 17 and 25, 1960, with enclosures (7000030).
- Heinrich Zellweger to Dag Hammarskjöld, letters, Vientiane, Apr. 1 and 8, 1960, with enclosures 1 to 4 (7000031).
- Dag Hammarskjöld to Henry Cabot Lodge, New York, Apr. 14, 1960, with excerpts of Zellweger's report (7000032).
- Heinrich Zellweger to Dag Hammarskjöld, letters, Vientiane, Apr. 14, 22 and 29, 1960, with enclosures (Ravet's report on Chabert's death; *Lao Presse*, Apr. 28) (7000033).

## Name entries, for the session

No key yet: John P. Gaillard (not gaillard-felix); J. F. Engers; Tiao Chantharangsi; Kèo Viphakone; Houmphanh Saignasith; Khampiou Luanglat; Leuam Rajasombath; Pha Vongsay; Thao Thiao; Loth Sadakhom; Toulia Lyfung; Harold H. Townsend; de Beauvais; Kemp; Cool; Ravet; Adiseshiah; Maheu (René Maheu); B. R. Sen; Dey; Frans; Holt; Ratnam; Paul Chabert; Phak Savann; Ou Ounkèo Anourak; Tai Keoluangkhot; Hom Daravong; Dorothy Heieie.

## Defaults for the owner (for the session to record in `notes/minor-rulings.md`)

- A monthly weather summary from a national weather service is entered; a daily forecast is not (the Dec. 10 default). Applied to 7000026 pp. 18 and 21.
- A cover note that records a promise to send papers and their sending, between two named men, is entered as two acts, not passed over as a transmittal (R18). Applied to 7000032 p. 3.
- A newspaper's printing of a constitution in force is entered on the day of the printing, though the text is older than the span. Applied to 7000023 p. 7.

## Merge

- Part Y6 is merged. Y7 can merge now, alone.
- Y9 should merge after Y7, so that its audit can fold its entries into the pairs listed above.
- The patch has no `edit` op and needs no base.

## R59 pass

I went through the twelve points. (1) Nothing is passed over except the daily forecast, under the Dec. 10 default. (2) Pages not entered are listed above, page by page. (3) I compared each day's entries with the tree. (4) I split the entries that held several acts (Hoffman's visit, the Chabert entries, the Feb. 24 and Feb. 25 tellings, and others above). (5) I read the French again and the images where the text was poor. (6) I searched the names before listing them as owed. (7) The Names sentences and tags match the lines; the Gaillard tag is gone. (8) Duplicates are as above. (9) Pinpoints are the file pages and the paper's pages. (10) Places are set only where the act was done there. (11) There is no "Made public" here. (12) Every entry is inside the span.
