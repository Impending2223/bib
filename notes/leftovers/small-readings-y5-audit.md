# Small readings, part Y5: the audit

Audited by Claude (Opus), Dec. 10, 2026. The patch is `inbox/2026-12-10-small-readings-y5.yaml`. The reader's note is `notes/leftovers/small-readings-y5.md`.

Disregarded under R0: the reader left some *Lao Presse* items out "by my own choice". That is no ground. I tested each against R18 and entered every one it does not take out (below).

## What I checked

- Every op in the reader's patch, against the page images of the Royal Library's files HS L 179:88, 7000010 to 7000021, at the pages the reader's note says were read. Where the type was faint I read the page enlarged.
- Every author against the signature on the page.
- The reader's readings of the French.
- Dates, times and places.
- One act per entry (R17), and one timed act per entry (R25b).
- Duplicates: the tree, and part Y4 (now merged), by day and by name, Jan. 4 to Feb. 5, 1960, in the Laos, Cambodia and United Nations threads. I also compared part Y6's new entries.
- The patch now passes `./bib patch-check` with 0 errors. The warnings left are the usual "one event?" and "a duplicate?" notices for a crowded day, and two edits that only take out a Check.

## Signatures

- 7000011, 7000013 and 7000018 are signed by Sakari Tuomioja. 7000011's covering letter and its memorandum to Carey Seward are Jakhelln's.
- 7000015 is Heurtematte's, signed and named on its title page.
- 7000017 is signed "Foss Shanahan". The reader left the New Zealand Permanent Representative unnamed. He is now named and tagged (`name:shanahan`) in cal.1960-01-27.laos-2 and cal.1960-01-29.laos-3.
- 7000021 is Kou Abhay's, no. 92/PC.

## Entries struck as duplicates or wrong

The ledger claims for all four are released. Part Y6 has no op on any of them.

- cal.1960-01-15.laos-5 (Engers's memorandum of Jan. 15). It repeats cal.1960-01-15.laos and cal.1960-01-15.laos-2, which part Y4 entered from the same page.
- cal.1960-01-13.laos-4 (Max Beer in the *Neue Zürcher Zeitung*). It repeats cal.1960-01-13.united-nations-3, from part Y4.
- cal.1960-01-04.laos-22 (Lincoln White's briefing). It repeats the tree's cal.1960-01-04.laos-5. The *Washington Post* account now goes onto laos-5 as add-words, White is named and tagged there, and its Check on the spokesman's words is settled by an edit of the note.
- cal.1960-01-21.laos-5 (Chafanel). The reader dated his arrival "By Jan. 21" and could not read the day. The *Lao Presse* of Jan. 21, at A-9, says the Ministry announced "hier" his arrival on Jan. 13. It is now two entries: the arrival, cal.1960-01-13.laos-5, and the Ministry's announcement, cal.1960-01-20.laos-8.

## The changes, entry by entry

- cal.1960-01-06.laos-12 (Hammarskjöld's cable to the King). It now follows cal.1960-01-06.laos-11: the cable arrived while the spokesman held his press conference.
- cal.1960-01-07.laos-16 (Kou presents the government to the King, 5 p.m.). The address is at A-3 and A-4 of the *Lao Presse* of Jan. 11, file pp. 11–12, not A-1. The French says the members have the King's confidence and form the provisional government "wished for" by the High Command and the whole nation; the reader had them holding the confidence of all three. Corrected. The tree's cal.1960-01-07.laos holds the same audience as one part of a longer line; this entry is its timed split under R25b.
- cal.1960-01-12.laos-3 (Heurtematte at Bangkok). The French text is at A-2 of the *Lao Presse* of Jan. 16, file p. 8. Page added.
- cal.1960-01-14.laos-2 (the Australian team at Pa Mong). Split under R17: the visit; the final meeting of Jan. 20 (new, cal.1960-01-20.laos-7); the departure for Sambor (new, cal.1960-01-21.laos-7). The experts' names and posts are now in the line. Schaaf's note puts the site 30 km above Vientiane, the *Lao Presse* about 40 km; a Check says so.
- cal.1960-01-15.laos-4 (Katay's funeral procession). The record gives hours, "vers 15h00" and "vers 17h00", so the entry takes `time` 3 p.m., approximate, not a range of the afternoon.
- cal.1960-01-16.laos-2 (the cremation). Split under R25b. The morning alms and prayers are a new entry, cal.1960-01-16.laos-4. The cremation rites at 3 p.m. stay here and follow it.
- cal.1960-01-16.laos-3 (the wreath). The photographs were taken before Tuomioja left for the funeral; the wreath was laid at the funeral. The captions name the liaison officer: Khamfone Boutsavath, the tree's spelling. The Check on his name is gone. The entry follows the cremation.
- cal.1960-01-17.laos (Falaize leaves Paris). Falaize is tagged (`name:falaize-pierre-louis`).
- cal.1960-01-18.laos-2 and -3 (the Malayan delegation). The *Lao Presse* gives the three names legibly, so the Checks are gone. Laos-2 is now the morning audience alone. Laos-3 is the dinner, at 8 p.m. by the paper ("à 20 heures"), so it takes `time`, not a range. The reader made Olivier Kemp the Prefect of Vientiane; the paper names Kemp and Colonel De Cent of the British Embassy, then the Prefect. Corrected. Taib's toast is in the line. Both take `also: malaya`.
- cal.1960-01-18.laos-4 (the governors' conference). The page is A-4; the Check on it is gone.
- cal.1960-01-19.laos-2 (*U.S. News*). The sentence on the issue's date was the reader's own reasoning, not the record's. It is now a Check.
- cal.1960-01-19.laos-3 (the French denial). The issue of *Le Monde* dated Jan. 20 came out on Tuesday, Jan. 19. Its "aujourd'hui mardi" belongs to the AFP item on Phoumi that follows the denial, not to the denial. So the entry is "By Jan. 19".
- cal.1960-01-19.laos-4 (Somsanith at the conference). Split: his morning report stays here; his statement to the press at the end of the conference is new, cal.1960-01-19.laos-8. The Check on the day is gone: the paper says "à l'issue de cette conférence", which ended Tuesday, Jan. 19.
- cal.1960-01-19.laos-5 (Nouphat at the conference). Split the same way: his afternoon talk stays here; his statement to the press, which followed Somsanith's, is new, cal.1960-01-19.laos-9 (the salt, Kèo Viphakone's programme, the new rule for Rural Affairs agents).
- cal.1960-01-20.laos-2 (the dinner where Khamphan spoke). The letter says only "at a dinner", so the evening rests on the kind of event: `range_basis: kind`.
- cal.1960-01-20.laos-5 (the Asia Foundation cheque). The page is A-6 of the *Lao Presse* of Jan. 22, file p. 25. The names are legible: Gordon M. Messegee and Commandant Arya Phimmasone. The cheque pays for the weaving technician's demonstrations to the disabled veterans of Chinaimo. Yan Wei Kuang and three others came from Formosa for the That Luang fair and had just given courses at the Lao Women's Association and the Chao Anou school group. Reworded; the Checks are gone.
- cal.1960-01-21.laos (Engers's memorandum of Jan. 21). Its paragraph 4 is now in the line: what Engers had read of Nhouy. Sisouk is tagged. Engers's last paragraph, a passage of Eden's memoirs printed in the *Times*, is a new entry, cal.1960-01-21.laos-8.
- cal.1960-01-21.laos-2 (Sihanouk's article). Holds. It now takes `also: cambodia`.
- cal.1960-01-22.laos-5, -6, -7 (the *Lao Presse* of Jan. 22). The page is A-5 (laos-7, A-5 and A-6). The two Finance officials are legible: Theung Phimphrachanh and André Matard; the paper says they "sont partis". The Checks on names and pages are gone.
- cal.1960-01-23.laos (UNESCO). The report's page is file p. 11, not 12. The Director-General, Veronese, was absent; that is in the line.
- cal.1960-01-23.laos-5 (Heurtematte's report). The reader's line stopped mid-sentence. It now ends with the covering letter's charge that WHO and FAO are "merely rendering lip-service". The reader placed the report at New York; nothing in it says where it was written, and the letter says a fuller one is to come in New York. The place is gone, with a Check.
- cal.1960-01-23.laos-8 (the Information staff meeting). The Minister is legible: Nouphat Chounramany, Minister of Information, Tourism and Social Affairs. The Director is Thip Thammavong. The page is A-2. Nouphat is tagged; the Check is gone.
- cal.1960-01-25.laos (Hammarskjöld's reply to Kou). The agreements were made "with His Majesty, with you and with others", not "in the King's presence". Corrected. The place is Mogadishu. The note pointed to the struck cal.1960-01-13.laos-4; it now points to Kou's telegram, cal.1960-01-13.laos-3. That entry now cites the *Lao Presse* of Jan. 25, which printed the exchange.
- cal.1960-01-25.laos-3 (Khamphan on the detainees). Hoffman is tagged.
- cal.1960-01-25.laos-4 (Somsanith to the AFP). The *Lao Presse* of Jan. 26 says "hier", so the Check on the day is gone.
- cal.1960-01-26.laos-3 (Smith to Tuomioja). Smith's long session with Somsanith at the Embassy that morning is a new entry, cal.1960-01-26.laos-6; laos-3 follows it. "Pathet Lao members may run" is now "it was implied", as the notes say. The meeting with the King, expected in Vientiane Jan. 27, and the election committees are added. The notes spell "Keo Viprakone"; the line uses Kèo Viphakone.
- cal.1960-01-27.laos-4 (Engers's Note). The reader had the CDIN as the core of the "American party". The Note makes the army officers the core, with the CDIN's young politicians, and the 1958 elections a shock to the army and to the United States. Corrected. Paragraph 54 begins on file p. 14, so the cite now ends there.
- cal.1960-01-28.laos-4 (Addis named to Laos). "By Jan. 28": the *Times* reports the appointment. Addis and Lincoln are tagged.
- cal.1960-01-28.laos-5 (Guillien's report). His departure on Jan. 29 is a separate act. It is now cal.1960-01-29.laos-6.
- cal.1960-01-29.laos-2 (Nash's message). Nash is sending the Mission a message "today" to discuss the forms of New Zealand's contribution. "A further message is to follow" was Shanahan's words, not Nash's, and is gone from this line.
- cal.1960-02-02.laos-4 (Engers on the IDA). Split under R17. The General Counsel's press conference of Friday, Jan. 29, is new, cal.1960-01-29.laos-7. Engers's talk with him afterward is new, cal.1960-01-29.laos-8, and follows it. The memorandum of Feb. 2 stays here.
- cal.1960-02-04.laos (Kou's letter). The reader had "no Lao politician means to act against the great current of U.N. moral authority". The French says no one thinks he can act against the great currents of the time, and all must lean on the U.N.'s moral authority, whose good effects were seen in the Pathet Lao attack of 1959. Corrected. The line adds that the Government knows the criticism Hammarskjöld risked, and that "except adventurers" no one thinks of destroying that advantage. Tuomioja is tagged. His handing over of the message is a new entry, cal.1960-02-04.laos-4.

## Changes to entries in the tree

- cal.1960-01-04.laos-5: White's briefing, as above (edit of the note, base f7290984; a names op; add-words).
- cal.1960-01-12.laos (Khammao told to assure London). The *Lao Presse* of Jan. 9, at A-2, already prints it. An edit, `kind: correct`, base f9dc0edb, makes it "By Jan. 9" and settles its Check on the day. It also cites the FBIS item of Jan. 12 in 7000010.
- cal.1960-01-08.laos-15 (the song contest). The final was held on Jan. 9. An edit of the note, base 106b8323, settles its Check "that the contest was held". The final is a new entry, cal.1960-01-09.laos-2.
- cal.1960-01-10.laos-2 (Kou's broadcast): the French text in the *Lao Presse* of Jan. 11, as primary record.
- cal.1960-01-13.laos-3 (Kou's telegram): the *Lao Presse* of Jan. 25, as above.
- cal.1960-01-19.laos (Phoumi to the AFP). Besides the reader's add-words, it now cites *Le Monde* of Jan. 20 and adds, from the FBIS report of the Vientiane broadcast of Jan. 19, that Laos is a small country that cannot make war on anyone, and that the Pathet Lao seem satisfied with the promise of elections.

## New entries

From the pages the reader read, all with their ledger claims:

- cal.1960-01-08.laos-20: London's authorized circles welcome the coalition government on Friday, Jan. 8 (*Lao Presse*, Jan. 9, A-2).
- cal.1960-01-08.laos-21: a leading CDIN member tells the AP the army was ready to take power by force on Dec. 24 (the *Bangkok Post* clipping in 7000012). The December acts are named in it, as ruling 121 asks.
- cal.1960-01-13.laos-5 and cal.1960-01-20.laos-8: Chafanel's arrival and its announcement, as above.
- cal.1960-01-16.laos-4: the morning alms and prayers for Katay.
- cal.1960-01-17.laos-3: the Malayan delegation arrives.
- cal.1960-01-19.laos-8 and -9: the two press statements at the end of the governors' conference.
- cal.1960-01-20.laos-7 and cal.1960-01-21.laos-7: the Pa Mong final meeting, and the team's departure for Sambor.
- cal.1960-01-20.laos-9, -10, -11: what Ambassador Smith, John Tobler of the ICA and General Heintges each told Jim G. Lucas, "By Jan. 20" (Lucas's first article). One entry each, since each is a separate act.
- cal.1960-01-21.laos-8: the *Times* prints Eden's memoirs on the April 1954 meeting, "By Jan. 21" (from Engers's paragraph 5).
- cal.1960-01-21.laos-9, cal.1960-01-25.laos-5, cal.1960-01-26.laos-7: the Malayan delegation's planned tour of four provinces, its conference at the new Lycée on Monday, Jan. 25, and its departure on Jan. 26. The paper gives each as planned, so each line says "is to".
- cal.1960-01-22.laos-8: Gaillard's round of courtesy calls under Jakhelln's guidance, Jan. 22–24 (Tuomioja's letter of Jan. 29). The two calls of Jan. 23 already have entries; this one covers the round as the letter gives it.
- cal.1960-01-24.laos: Jakhelln leaves Vientiane, Sunday, Jan. 24 ("departed last Sunday").
- cal.1960-01-26.laos-6: Smith's session with Somsanith.
- cal.1960-01-29.laos-4: Tuomioja's letter of Jan. 29 itself: the tranquil climate, his request that headquarters pouch radio monitoring, and the arrangements for Hoffman's two days.
- cal.1960-01-29.laos-5: Falaize tells Ravet of UNESCO that Heurtematte was optimistic at a Paris conversation, "By Jan. 29".
- cal.1960-01-29.laos-6: Guillien leaves Vientiane that morning.
- cal.1960-01-29.laos-7 and -8: the IDA press conference and Engers's talk, as above.
- cal.1960-02-04.laos-4: Tuomioja hands Kou Hammarskjöld's message, "By Feb. 4".

## Items the reader left out, tested against R18

Entered (R18 does not take them out):

- The Colombo Plan questions and answers of Tianethone Chantharasy, Director of International Conferences: cal.1960-01-19.laos-6, "By Jan. 19" (*Lao Presse*, Jan. 19, A-2 and A-3; Jan. 21, A-10). The part printed on Jan. 20 is not in the copy; a Check says so.
- The stamp club forming at the Lao-American Association, which the paper ties to the U.S. Embassy, USIS and Eisenhower's People to People programme: cal.1960-01-19.laos-7, "By Jan. 19".
- The Director of Fine Arts' trip: Chao Sathiène Na Champassak leaves for New Delhi at India's invitation: cal.1960-01-14.laos-4. The day reads as Jan. 14 enlarged, but the figure is poor; a Check names Jan. 17 as the other reading.
- Sport: "Échos sportifs" in the *Lao Presse* of Jan. 12 asks the authorities for a national training programme on the Finnish model. That is a call on policy, so it is entered: cal.1960-01-12.laos-4. The Peninsular Games themselves were in December 1959, out of the span.
- Road accidents: six recorded by the Vientiane prefecture police, Jan. 2–7: cal.1960-01-02.laos-17.
- The final of the national radio's song contest on Jan. 9, the Information Minister present: cal.1960-01-09.laos-2. A state body's event with its minister present has a trace in policy, and the tree already has the announcement.
- Four more items the reader passed over without a word, all entered: the South Vietnamese Embassy's closing for the lunar New Year, Jan. 27–30 (cal.1960-01-27.laos-6); the Vientiane province's examination to recruit two secretaries for Rural Affairs, Jan. 27, 8 a.m. (cal.1960-01-27.laos-5); the court auction of a house, Jan. 26, 9 a.m. (cal.1960-01-26.laos-8); the notice on the annual radio licence fee, "By Jan. 25" (cal.1960-01-25.laos-6).

Left out, with the ground:

- The military wives' committee of Savannakhet (*Lao Presse*, Jan. 9, A-1). It was formed on Dec. 3, 1959, before the span.
- Weather reports and the daily flight boards. I took the default that R18 takes these out: a weather report is "a remark on the weather", and a flight board is the routine of a day. This is a default for the owner to overrule; if overruled, the boards in 7000011, 7000013 and 7000018 would be entered by a reader.

## The two December items

- Lacouture's article in *Le Monde* of Dec. 31, 1959 (7000005, file p. 8), and the Xinhua dispatch of Dec. 25, 1959, printed Dec. 28, on Heurtematte's disclosure of Dec. 24 that the U.N. would have a permanent office (7000005, file p. 9). Both are acts of December 1959. Ruling 121 and R1 keep them out, each to be named in the entry that recounts it.
- The entry that would recount them is Engers's memorandum of Jan. 5, which encloses them. The Y4 audit took that memorandum as a covering note. It praises Lacouture's article, so it is more than a transmittal. Its first page (7000005, file p. 3) was not read in part Y5. A Sonnet reader should read it; if it is entered, it names both December items.

## Waiting for a Sonnet reader (part Y6)

I made no first reading of these. Part Y6's patch already takes up some of them; the rest still wait.

- 7000020, file pp. 7–16 (the Peking dispatches and the FBIS pages with Engers's memoranda of Feb. 1–2). Y6 has file pp. 11–12 and 16.
- 7000021, file p. 5 (the end of Kou's letter). Y6 has it.
- 7000019, from para. 54, file p. 14, to the end, file p. 18 (Engers's Note). Y6 has file pp. 15–18; p. 14 from para. 54 should be checked.
- 7000018, file pp. 11–22 (the rest of Guillien's report). Y6 has file pp. 14–22; file pp. 11–13 still wait.
- 7000015, file pp. 26–86 (the annexes of Heurtematte's report). Y6 has annex II.
- 7000002, file pp. 3–4; 7000005, file pp. 3–13; 7000006, file pp. 3–5.
- Files 7000022 to 7000053, and boxes 552–554 and 559.
- The *Lao Presse* of Jan. 12, page A-3, if any file holds it (the end of "Échos sportifs").

## A duplicate in part Y6

Y6's cal.1960-01-23.laos-9 (Somsanith asked by the press on the elections, from the FBIS summary of *Le Journal d'Extrême-Orient* of Jan. 23) gives the same statements as Y5's cal.1960-01-19.laos-8. It should be folded into Y5's entry as a cite when Y6 is audited.

## Cards owed

None of these has a card yet. Each is in the Hammarskjöld papers, HS L 179:88, Royal Library, Stockholm.

- Sakari Tuomioja to Dag Hammarskjöld, letter, Vientiane, Jan. 15, 1960, with Carl J. Jakhelln to Andrew W. Cordier, Jan. 15, 1960, Jakhelln to Carey Seward, Jan. 15, 1960, and four enclosures (*Lao Presse*, Jan. 9, 11 and 12, 1960) (7000011).
- Sakari Tuomioja to Dag Hammarskjöld, letter, Vientiane, Jan. 22, 1960, with nine enclosures (C. Hart Schaaf's note on the Mekong project; *Lao Presse*, Jan. 16, 19, 21 and 22, 1960; three photographs of Jan. 16) (7000013).
- Sakari Tuomioja to Dag Hammarskjöld, letter, Vientiane, Jan. 29, 1960, with four enclosures (notes on the conversation of Jan. 26 with the American Ambassador, Jan. 27; R. Guillien, last report, Jan. 28; *Lao Presse*, Jan. 25 and 26, 1960) (7000018).
- J. F. Engers to Dag Hammarskjöld, interoffice memoranda on Laos, with clippings: Jan. 15, 1960 (7000010); Jan. 21 (7000012); Jan. 22 (7000014); Jan. 25 (7000016); Jan. 27, with "Note on the Situation in Laos" (7000019); Feb. 1 and Feb. 2 (7000020).
- Roberto M. Heurtematte, "Preliminary Report, Mission to Laos," with annexes I–IV and a covering letter to Dag Hammarskjöld, Jan. 23, 1960 (7000015).
- Foss Shanahan to Andrew W. Cordier, New York, Jan. 29, 1960, with Walter Nash's message to Dag Hammarskjöld (7000017).
- Kou Abhay to Dag Hammarskjöld, letter no. 92/PC, Vientiane, Feb. 4, 1960 (7000021).

## Name entries, for the session

Checked against the series' keys.

- Already in the series, now used: white-lincoln-p (Lincoln White); falaize-pierre-louis; addis-john-m; lincoln-anthony-handley (A. H. Lincoln); heintges-john-a; smith-horace-h; hoffman-paul-g; sisouk-na-champassak; nouphat-chounramany; samlith-ratsaphong; andre-chafanel; lloyd-selwyn; eden-anthony; dulles-john-foster; robertson-walter-s; bao-dai; eisenhower-dwight-d.
- `shanahan` is a bare row. The signature makes it Foss Shanahan, New Zealand's Permanent Representative; the row's name should say so.
- `mr-heurtematte`: his given names are on the report, Roberto M. Heurtematte (the Y4 audit said the same).
- No key yet: J. F. Engers; John Gaillard; Raymond Guillien; Prince Khammao; Kèo Viphakone; Oukèo Souvannavong; René Maheu (maheu-robert-a is another man); M. G. Candau; Feng; C. Wilfred Jenks; B. R. Sen; U Nyun; de Breuvery; Oudone Sananikone; Khamfone Boutsavath (in the tree, untagged); Marcel Vandenabeele; Gordon M. Messegee; Arya Phimmasone; Thip Thammavong; Tianethone Chantharasy; Chao Sathiène Na Champassak; Enche Taib bin Haji Andak; Too; Olivier Kemp; John Tobler; Carey Seward; Quentin-Baxter; Ravet; A. E. Brown; Jim G. Lucas (lucas-robert is another man).

## Merge

- Part Y4 is merged. Y5 merges next, alone. Y6 after Y5: its six add-words name Y5's new entries (cal.1960-01-27.laos-4, cal.1960-01-28.laos-5, cal.1960-02-04.laos, cal.1960-01-25.laos-4) and its Check names cal.1960-01-20.laos-3. All those ids stand.
- The bases: cal.1960-01-04.laos-5, f7290984; cal.1960-01-12.laos, f9dc0edb; cal.1960-01-08.laos-15, 106b8323.
