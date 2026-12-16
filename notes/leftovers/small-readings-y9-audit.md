# Small readings, part Y9: the audit

Audited by Claude (Opus), Dec. 10, 2026. The patch is `inbox/2026-12-10-small-readings-y9.yaml`. The reader's note is `notes/leftovers/small-readings-y9.md`.

Disregarded under R0: nothing in the reader's note narrowed the work except the length of the run (boxes 552–554 and 559 not reached; listed under "Waiting" below). I entered every dated event I found on the pages that the reader left out, whatever its kind. One item I took out under R18: the photograph of the Pou Gueu Gna dance at the Luang Prabang New Year festival (*Vientiane World*, Apr. 24, 1960, p. 2; 7000033 p. 34), a festival dance with no trace in politics. One more, under R18 and not entered: the Khmer tale of Thmenh Chey printed in *La Dépêche du Cambodge* of July 2 (7000039 p. 15), a story.

## What I checked

- Every op of the reader's patch against the Royal Library's pages: 7000033 pp. 7–10, 16–18, 22, 28, 30–34; 7000031 p. 7, read as an image; 7000032 from p. 3; the 7000026 clippings; 7000022 enclosures 5 and 6; files 7000034 to 7000053. Files 7000044–47 and 7000050–52 I checked by reading the passages each entry cites, not every page in order.
- Every author against the signature, and every reading of the French and the German.
- Who said or did what in each line.
- Dates by report where the paper gives no day of its own (R15a), with "By" and a Check; loose dates with `at:`.
- One act per entry (R17). A sitting with several statements is now a parent with parts (R8a, ruling 114 as amended).
- Duplicates against the tree, by day, in the Laos, Cambodia, Thailand and United Nations threads.
- The patch passes `./bib patch-check` with 0 errors.

## Changes across the whole patch

- Lost apostrophes put back ("the Embassys word", "Zellwegers French", "Phoumis strength", "the Ambassadors name" for one ambassador, and some 30 more).
- A full stop added before "Names:" and "Check:" where a parenthesis ended the cite.
- Paper names put in italics, in the line and the note: *Vientiane World*, *Bangkok World*, *Bangkok Post*, *Lao Yai*, *L'Indépendant* (also spelled right where it read "Independant"), *Tham*, *Blitz*, *La Dépêche du Cambodge*, *Réalités Cambodgiennes*, *Le Nationaliste*, *Neak Cheat Niyum*, *Lao Presse*, *Lao Hak Xat* (the paper, not the party), *Nhan Dan*, *Thu Do Hanoi*, *Thoi Moi*, *New York Times*, *La Vérité*, *La Voix du Peuple*.
- "file p. 4–5" made "file pp. 4–5"; a second "(file p. N)" after the cite's own taken out.
- Names and tags: every person in a line with a name row now has the tag and a place in "Names:" (the reader's 44 `name-untagged` warnings are gone). The tag `name:white-thomas-d` came off the jurists' statement (below).
- Ruling 172: name rows added at the end of `sources/people.yaml`, each name in the form the page gives: Hans Bidder, Ouday Souvannavong, Kemp (apart from Jack Kemp), de Beauvais, John P. Gaillard, Jacqueline Granger, McDiarmid, de Selys Longchamps, Uan Bundharm, Hans Keller, Max Petitpierre, La Norindr, Koun Wick, Pierre Gorce, W. Wachtmeister, Adiseshiah, J. Kaemmerer, Khamhou Boutsarat, Raymond Gauthereau, Paul Hubert, L. M. Ravet, Thong Southivongnorath, Rodolphe Parachini, Henry Lautier, Dallier, Nevard, Clarac, Freeland, Van der Plas, Khong Lom, Boupone Makthepharak. No row was needed for Tobler, Sen, Sisavang Vong, Thacher, Zablocki, Nash, Thanom, Khamking Souvanlasy, Sisouk na Champassak, Phoumi Vongvichit, Inpeng, Ou Voravong, Phạm Văn Đồng, Brown or Heurtematte: the register already holds them (`tobler-john-h`, `sen-binay-r`, `sisavang-vong` and the others from the FRUS names), and the entries now carry those tags. The bare `zellweger` row stays as it is: the register refuses a full name under that key.
- One place key added: `paksane` (Paksane, Asia/Vientiane, in `la`).

## The changes, file by file

### 7000022 (enclosures 5 and 6, *Lao Presse* of Feb. 1 and 5)

- The three items of Feb. 1 (the late King's funeral date, the RPL–CDNI alliance, Paul Hubert's visit) are now "By Feb. 1": the clipping gives no day of its own. The funeral item has a Check on the Council's sitting. `united-nations` came off the Hubert item.
- The Finance Ministry's notice on import licences is now "By Feb. 5".
- New: `cal.1960-02-05.laos-11`, several group meetings set "from this evening" to settle the campaign (p. A-4, file p. 17).

### 7000026 (the clippings with Tuomioja's letter of Feb. 26)

- The *Tham* editorial is now `cal.1960-02-06.cambodia-2`, "By Feb. 6": the AP story dates only the apology (Saturday, Feb. 6). The old id `cal.1960-02-04.cambodia-2` is released.
- The rest stands.

### 7000031 p. 7 and 7000032

- `cal.1960-04-08.laos-11` now gives Gen. Dallier following Ambassador Falaize to Paris, and what for. Falaize's own departure is Y7's `cal.1960-03-11.laos-14`. Zellweger's reading of it went to the note.
- New: `cal.1960-04-08.laos-20`, Falaize's audience with de Gaulle; `cal.1960-02.laos-5`, Smith telling Tuomioja in late February that the Americans want the training plan extended six months (8 percent of the Army trained, not 25; para. 11, file p. 7); `cal.1960-03-23.laos-2`, Phoumi's Army Day speech of Mar. 23 claiming political functions for the Army (paras. 3 and 8, file pp. 4, 6).
- The other entries from these pages repeat Y7's: see "The Y7 overlap".

### 7000033 (Apr. 11 Press Summary; Zellweger's letters of Apr. 22 and 29 and their enclosures)

- Bidder's credentials: tags and Names for Bidder and Ouday Souvannavong; "Khamphan" made "Khamphan Panya".
- The radio items of Apr. 8 and 9 (gambling ban, the Cambodian Queen's reply, Ouane's flag presentation) are now "By Apr. 8" and "By Apr. 9".
- Dommen's UPI story (`cal.1960-04-18.laos-2`) now gives what the story says: some 150 candidates for 59 seats, nine of them the NLHX's, a quiet race, and an RPL or CDNI alliance with the Santiphab. The sentence on the lack of a national front is not Dommen's own; it is the CDNI weekly's. New: `cal.1960-04-18.laos-5`, *Lao Hak Sat* on the lack of a national front for some 700,000 voters (one digit unclear) and on candidates withdrawing "under pretext" of pressure.
- Souvanna Phouma in *Lao Yai*: "By Apr. 18".
- The jurists' statement at Brussels is now `cal.1960-04-01.laos-3` (Apr. 1–2; the id followed the wrong day). The air bases are named (Wattay–Vientiane, Ken Thao, Hong Xay, Xieng Long, Muong Khong). The statement's "General White" is not identified; the tag for Gen. Thomas D. White came off, with a Check.
- Hammarskjöld's letter of Apr. 19: "New York [place not given]" taken out of the cite. His talk with the United States: "By Apr. 19".
- Kemp and de Beauvais to Gaillard (Apr. 29 letter, paras. 14 and 16): one talk, so the two entries are one, `cal.1960-04-29.laos-4`, "By Apr. 29"; `cal.1960-04-29.laos-5` is released. Zellweger's own view (para. 15) is now an entry of its own, `cal.1960-04-29.laos-10`, as what he wrote.
- Bong Souvannavong's circular (`cal.1960-04-25.laos-3`): two readings of the French corrected. Item 6 is the winner imposed by authority on electors dependent on a chief, with infractions punished. Item 9 is the unused ballots constantly checked by the Committee "or a certain all-purpose group"; the reader had "spent used ballots". The Directing Committee's urgent meeting and decision is now an entry of its own, `cal.1960-04-25.laos-4`.
- *Vientiane World* of Apr. 24: its "this week" items are now "By Apr. 23" (the page is dated Saturday, Apr. 23). Phoumi's remark on Souvanna Phouma's and Phoui's policies is an entry of its own, `cal.1960-04-23.laos-9`. New: `cal.1960-04-23.laos-10`, the King's full trust in Somsanith; `cal.1960-04-23.laos-11`, the campaign closes.
- The Pou Gueu Gna dance: out under R18 (above). Nai Bua's killing stays.

### 7000034 (Zellweger's letters of May 13, 20 and 27)

- The British Ambassador's call on Khamphan Panya (`cal.1960-05-09.laos-4`) now gives Khamphan's answer: Phoui and Souvanna Phouma slated for President of the Assembly and leader of the Opposition; "that is all"; the talk ends. A Check notes the letter's muddled order.
- Zellweger's call on Khamphan (`-5`): Khamphan will try to arrange the audience for May 12 or 13, and fears the RPL leaders would sabotage cooperation.
- New: `cal.1960-05-08.laos-3`, the three Ambassadors agree on the démarche; `cal.1960-05-09.laos-8`, the British Embassy's dinner for Selkirk.
- Smith's dinner of May 11 is now a parent, `cal.1960-05-11.laos-6`, with six parts in order: the note for the King (`-9`), the analysis of the King's speech (`-10`), the points to stress (`-11`), the two possible Cabinets (`-7`), the intelligence reports (`-8`), Smith's question on the "ratissage" (`-12`).
- Selkirk's audience (`cal.1960-05-12.laos-5`): misattributed. It is the King, not Selkirk, who says the Cabinet will be broad-based and not Army-dominated, the Army's tasks security only, and that he would never call an Army leader to head a Government. Selkirk only guesses Somsanith.
- Smith's audience as the May 20 letter tells it (`cal.1960-05-13.laos`) is the tree's `cal.1960-05-12.laos`: folded there (add-words and a Check on May 13 against May 12), and the add is released.
- The Assembly's validations (`cal.1960-05-16.laos`) split: the confirmations are `cal.1960-05-20.laos-4`, "By May 20".
- Somsanith at a dinner is now `cal.1960-05-20.laos-3` ("this week" in the May 20 letter); the Indian Ambassador's audience is `cal.1960-05-21.laos-2` ("last week" in the May 27 letter). Old ids released.
- Tobler: his talk with Zellweger is now `cal.1960-05-27.united-nations-2`, at Vientiane, "By May 27"; his talks at Headquarters are `cal.1960-05.united-nations-2`. Tagged `tobler-john-h`, the USOM Director of FRUS.
- May 25 (`cal.1960-05-25.laos-2`): the Cabinet's "reported" resignation came out, with a Check pointing to the tree's `cal.1960-05-30.laos`. Khamphan's "within a week" is `cal.1960-05-27.laos-2`.
- McDiarmid's visit split: the session with the Commissaire au Plan of May 27 is `cal.1960-05-27.united-nations-3`.
- Uan Bundharm's complaint: the Kassy meeting lost its place (Kassy is not Luang Prabang). New: `cal.1960-04-21.laos-7`, the teachers and nurse leave at 4:30 a.m.; `cal.1960-04-16.laos`, Uan Bundharm campaigns at Muong Kassy.
- Attopeu (`cal.1960-04-24.laos-2`): the rebels attack about noon and break off after the security forces act; the reader had them "dislodge" a polling place.
- New: `cal.1960-05-13.laos-2`, Phoumi denies to the press his remark on Cambodia's neutrality (para. 12, file p. 6).
- The Nepal communiqué: "By May 20".

### 7000035 (Nash and the FAO experts)

- Nash's letter: file pp. 3–4, not 3–5. The press release: file pp. 5–6, linked to p. 5.
- Heurtematte to Sen: the Check on Sen's name came off; Sen is `sen-binay-r`.

### 7000036 (Zellweger's letter of June 3)

- `cal.1960-05-26.laos-4`: "he called" is Souvanna Phouma, the subject of the sentence, not Phoumi. Rewritten and retagged.
- May 30: the resignation is the tree's `cal.1960-05-30.laos` (a primary cite there). `cal.1960-05-30.laos-2` is now the King's later audiences only, without the morning hours. Phoumi's consultation (`-3`) follows the resignation. The three Ambassadors' agreement just after is `cal.1960-05-30.laos-4`. The sentence on being "more receptive than the King" came out: it is Zellweger's comment, and "they" there are the Paxasangkhom leaders.
- May 31: the audience and the charge are the tree's `cal.1960-05-31.laos`. An edit (kind `correct`) sets its day to May 31 by this letter, settles its "Check: the day", and adds the audience by add-words; `cal.1960-05-31.laos-3` is released. The press conference (`-4`) follows it; Zellweger's comment went to a Check.
- June 3: a primary cite on the tree's `cal.1960-06-03.laos` (the list presented "this afternoon").

### 7000037

- Hammarskjöld's "tout à fait officieusement" means quite unofficially, not "quite officially"; and the contact is with the Swiss Representative at New York. Corrected.

### 7000038 (the neutrality adviser)

- Thanat Khoman (`cal.1960-06-11.thailand`): "votre suggestion" is Hammarskjöld's suggestion that Zellweger raise the matter, not Zellweger's idea. Corrected.
- The Ambassadors on SEATO: "By June 16". Khamphan's request (kürzlich): "By June 20"; his second mention at a reception is `cal.1960-06-24.laos-3`. New: `cal.1960-06-20.laos-3`, Phoui's "tunique de Nessus" in *L'Indépendant*.
- The talks with Souvanna Phouma and La Norindr, and the U.S. Ambassador's farewell call: "By June 24".
- Somsanith to Reuters is now `cal.1960-06-18.laos`, "By June 18", and its broken cite is mended.
- The July 2 cable stands; I read the image.

### 7000039 (Zellweger at Phnom Penh, July 1–4; the July 15 and 22 letters)

- Sihanouk said "read today's *Dépêche*" (July 2): his audience was July 2. `cal.1960-07-01.cambodia` is now the visit (July 1–4), without commentary. The audience is `cal.1960-07-02.cambodia` (the three causes, the Thanat assurances, the press). South Vietnam is `cal.1960-07-02.cambodia-2`; Tep Phan after the audience is `cal.1960-07-02.cambodia-3` (July 2–4). Old ids released. These are separate talks on separate days, so they are entries of their own, not parts of one sitting.
- New: `cal.1960-07-01.cambodia-5`, Gorce's views (the principle of Preah Vihear, Saigon's timing, Sihanouk's visit to Saigon, "not satellites", Diệm); `-6`, Sihanouk's interview with the Czechoslovak agency ("By July 1"); `cal.1960-06-24.cambodia-2`, *Réalités Cambodgiennes* on "communisant"; `cal.1960-06-11.cambodia-3`, Sihanouk's editorial; `cal.1960-03-09.cambodia` and `cal.1960-04-14.cambodia-2`, South Vietnam's notes on the islands; `cal.1960-07-02.thailand-2`, Thanat's Washington press conference ("hier" in the July 2 paper); `cal.1960-07-02.cambodia-4`, Sihanouk's reply to Gorce; `cal.1960-07-02.canada`, the Canadian farming paper (the South Saskatchewan dam).
- The veterans' communiqué: "By July 2"; its council "has held since February 1960" that the moment for a cease-fire had come (the reader had it "sitting since February").
- Holt's statement: "By July 15". The Council of Ministers "early in July" is now `cal.1960-07.laos`.

### 7000040 (the cable of Aug. 9)

- The cable is timed 1040Z: set on `cal.1960-08-09.laos-6`.
- The seven communiqués were one entry. No. 1 stays as `-7`; No. 2 is a primary cite on the tree's `cal.1960-08-09.laos-2`; Nos. 3 to 7 are `-9` to `-13`. The curfew (`-8`) follows them, and the cable (`-6`) follows the curfew.

### 7000041

- Sisouk's statement of Sunday, Aug. 14 is his act; the assurance of confidence in the U.N. is the Mission's, in its release of Aug. 15. Split: `cal.1960-08-15.laos-14`.

### 7000043 (Zellweger's letters of Aug. 25 and Sept. 1)

- Khamphan's letter: file pp. 5–6.
- The Aug. 11 address came out of `cal.1960-08-15.laos-13`; it is `cal.1960-08-11.laos-8`.
- The colonel at Luang Prabang is now `cal.1960-08-19.laos-9`, during Zellweger's stay.
- Zablocki: "By Aug. 16", tagged; "today" in the paper of Aug. 16 is probably Aug. 15 (Check); the *New York Times* under "To check:".
- Phoumi to Thai journalists: the guessed place came off.
- The authorization for Gaillard's trip split into four: the authorization; Zellweger informs four Ambassadors (`cal.1960-08-23.laos-13`); the Foreign Ministry's indignation (`-14`); Phoumi's circle to Thai journalists (`cal.1960-08-25.laos-12`).
- The Luang Prabang mission: the Thai press attacks (`cal.1960-08-25.thailand-2`) and the Quai d'Orsay's criticism of Falaize (`cal.1960-08-25.laos-13`) are entries of their own.
- The blockade entry split: the closing (`cal.1960-09-01.laos`), the rice talks with Cambodia (`-9`), the power rationing (`-10`).
- New: the PEO rumour that France mounted the coup (`cal.1960-08-25.laos-5`); Kong Le made Ouane's deputy (`-6`); Kong Le's speech of Aug. 10 (`cal.1960-08-10.laos-4`) and his "only Lao" speech (`cal.1960-08-25.laos-4`); *L'Indépendant* of July 26 on corruption (`cal.1960-07-26.laos`); the bill on Cassation judgments (`cal.1960-08-02.laos`); the Voice of America's "prime minister designate" (`cal.1960-08-25.laos-7`); the USIS officials (`-8`); the U.S. Ambassador's predisposition for Phoumi (`-9`); the resigning Premier to Souvanna (`-10`); the unsigned Royal Ordinance (`-11`); the NLHX's support for Kong Le and opposition to Phoumi and Inpeng (`cal.1960-09-01.laos-4`); NLHX radio's calls to violence (`-5`); Souvanna's two denials of Radio Bangkok (`-6`, `-7`); his reply to Phạm Văn Đồng (`-8`, with a primary cite on the tree's `cal.1960-08-18.vietnam-diplomacy`).
- "By Aug. 25" and "By Sept. 1" for the items with no day of their own.

### 7000044–47

- No errors found in the passages read. Thacher and Wachtmeister are tagged.

### 7000048 (the firing of Sept. 18; the Sept. 30 letter)

- Paksane: the letter gives Aug. 22, twice, for Phoumi's occupation. It is not a slip. `cal.1960-09-22.laos-10` corrected and placed at Paksane; new `cal.1960-08-22.laos-11`, Phoumi's forces occupy Paksane.
- New: `cal.1960-09-30.laos-4`, Phoumi's word to Thai journalists that he would strangle Vientiane economically first; `-5`, the NLHX Central Committee's positions (cease-fire only in the Government's provinces); `cal.1960-09-23.laos-7`, the Lao protest to Thailand.
- The firing stays Sept. 18. The aide-mémoire's "16 septembre" describes the same night, with Zellweger the witness: a Check.
- Three `follows` ops came out for want of a basis (Sept. 7, 21, 28).

### 7000049

- The aide-mémoire read as an image. No change.

### 7000050

- The two add-words packed several acts into tree lines. Replaced: a primary cite on the tree's `cal.1960-10-06.laos`; new `cal.1960-10-07.laos-6` (the joint communiqué proposed; the talks at Phnom Penh), `-7` (the accreditations), `-8` (the official on training agents). On `cal.1960-10-13.laos-5`, an add-words of the reception's acts only. New `cal.1960-10-21.laos-7`: Kong Le has set up a 3rd Parachute Battalion since Aug. 9.

### 7000051 (Mme Kaemmerer)

- Both entries kept: the looting she reports and Hammarskjöld's reply are dated acts, and Hammarskjöld is a principal.
- `cal.1960-10-24.laos-4` corrected from pp. 3–5, as the Y21 reader and audit found. The letter does not say she is leaving Laos: she hopes to take up her work there again after a settlement, hard as it is at 62 (p. 5). Her house was not cleaned out while she was away: she was at Pakse closing up her house, brought her things to Phou Khao Khouai, and there they were looted at once (pp. 3–4). The place is Phou Khao Khouai, as the letter's heading reads; the entry is placed there.

### 7000053

- The Soviet Ambassador's visit repeated the tree's `cal.1960-11-23.laos` and `cal.1960-11-22.laos-7`. Primary cites there, and a Check on `cal.1960-11-22.laos-6` that Zellweger gives Nov. 23 for the arrival. The entry is now `cal.1960-11-25.laos-6`, the Presidency's communiqué of Nov. 25.
- The letter headed "12 novembre" runs to "hier soir 17 novembre"; it was likely written Nov. 18. The Checks stay. Phongsaly against Nam Tha: the Check stays.

### `follows`

- Removed for want of a basis or replaced by the new order: the reader's ops on May 11, May 30, May 31, June 20, July 1, Aug. 9, Sept. 7, Sept. 21 and Sept. 28.

## The Y7 overlap

Y7 merged on Dec. 10 (commit f0bac492). I then wrote these ops into the Y9 patch, checking each add-words against the merged Y7 line so nothing repeats.

- Dropped, with their ledger claims released (Y7 holds the same act from the same page): `cal.1960-04-08.laos-8` (Y7's `cal.1960-04-01.laos-2`), `cal.1960-03.laos-4` (`cal.1960-03.laos-5`), `cal.1960-04-08.laos-12` (`cal.1960-04-08.laos-18` and `-19`), `cal.1960-04-08.laos-13` (`cal.1960-04-08.laos-15`), `cal.1960-04-13.united-nations-4` (`-5`), `cal.1960-04-22.laos` (`cal.1960-04-22.laos-8`; its last sentence was Zellweger's comment), `cal.1960-04-15.laos-3` (`-4`), `cal.1960-04-08.laos-9` and `-10`, `cal.1960-04-14.united-nations-8`, `cal.1960-03-24.laos-3`.
- Folded by add-words, with names ops: into `cal.1960-04-08.united-nations-5`, what Y7 lacked of paras. 7–8 (Khamphan Panya on South Vietnam's regime, Sarit's influence, the amendment's two thirds, the pay increases, the border, the Army bank); into `cal.1960-04-14.united-nations-9`, what the excerpts give; into `cal.1960-03-24.laos-2`, Kaysone's name and the letter's other proposals. Y7's Check on the vice-chairman's name is settled by this, but an additive op cannot take it out.
- New: `cal.1960-04-02.laos`, *Lao Hak Xat* prints Kaysone's letter (the VNA broadcast of Apr. 9).
- `combine: {keep: cal.1960-04-22.laos-2, drop: cal.1960-04-29.laos-7}`: Y7's "By Apr. 29" condolence letter is Khamphan Panya's letter of Apr. 22, which Y9 read (enclosure 2, file p. 28). The merge will write conflicts on c, when, date and n into the kept entry. For the merger: take Y9's side on each (`./bib resolve cal.1960-04-22.laos-2 --take ours --field ...`), since Y9 read the letter itself and Y7 had not.
- `place: pakse` on Y9's `cal.1960-04-08.laos-5` and `-6`.
- The reader's held ops. `cal.1960-04-27.laos`: the rest of Khamphan Panya's press conference (file pp. 29–30) by add-words: Kaysone's letter, the doubled vote, his conclusion. `cal.1960-04-05.laos`: a primary cite (Apr. 8 letter, paras. 6 and 13) and, by add-words, Phoumi's word that the mission's withdrawal would not change Hanoi's, Peking's and Moscow's radio and press. `cal.1960-03-11.laos-14`: a primary cite (para. 12) and a Check: the letter gives the trip's purpose as whether French military help could grow enough to make the agreement's renewal unneeded. `cal.1960-04-01.united-nations-4`: by add-words, the political letter put off. `cal.1960-03-23.laos`: a Check, and Y9's `cal.1960-03-23.laos-2` (Phoumi's Army Day words by the Apr. 8 letter) made its part, without the U.S. aid sentence the parent already holds.
- The six tree entries: `cal.1960-05-12.laos`, `cal.1960-05-30.laos`, `cal.1960-05-31.laos` and `cal.1960-06-03.laos` are done (above), and `cal.1960-05-11.laos-3` has a primary cite. `cal.1960-05-08.laos-2` (Smith's oral version to Khamphan) takes no cite: Zellweger reports the three Ambassadors' agreement of May 8, which is now its own entry, not Smith's call.

Kaysone has two keys in the register: `kaysone-phomvihan` (FRUS) and `kaysone-phomvihane` (`sources/people.yaml`, used once in the tree). Y9 uses the FRUS key. The session should make them one.

## Waiting

- Boxes 552–554 and 559: not read by Y9 (the reader's note gives the order to read them). Each goes to a Sonnet reader, then an Opus audit.
- 7000044–47 and 7000050–52: I checked the cited passages, not every page in order. A Sonnet reader should read them page by page for events the reader missed; then an Opus audit.
- The King's speech of May 11 (7000034, enclosure 3): its text is in the file and not entered beyond the tree's line.
- The Apr. 8 letter's para. 6 (7000031 p. 5): the CDNI's tour of the provinces with Somsanith, and Bong Souvannavong's word to Gaillard on pressure on his candidates. Y7's pages; not checked here.

## Defaults for the owner (for the session to record in `notes/minor-rulings.md`)

- Separate talks on separate days during one visit (Zellweger at Phnom Penh, July 1–4) are entries of their own, not parts of one parent: a part must share its parent's day, and these were not one sitting.
- An opinion of the writer's that stands alone in his letter (Zellweger on the rigged results, Apr. 29) is an entry as what he wrote; an opinion that only comments on another entry's act goes to that entry's note.
- `polities.yaml` gives Khamking Souvanlasy the polity `us` (from a FRUS role, "Ambassador to the United States"); he was Lao. Not changed: not mine to edit.

## R59, my own pass

1. Nothing passed over except the two R18 items above.
2. Pages not read in order are listed under "Waiting".
3. I searched the tree by day for every entry I added or moved.
4. Several acts in one entry: split where found (above).
5. Words the page does not bear: the misreadings above corrected.
6. Names searched in the register before rows were added; four were found there.
7. Names and tags checked by script against every line.
8. Duplicates: folded into the tree's entries where found.
9. Pinpoints: file pages as the reader gave them, corrected where wrong.
10. Places: guessed places taken off (Bangkok, Luang Prabang, New York).
11. "Made public:" taken off the Sisouk statement, which the Mission made public at once.
12. Every date is inside R1's span.
