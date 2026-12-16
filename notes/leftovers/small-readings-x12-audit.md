# Small readings, part x12: the audit (Dec. 16, 2026; Opus)

C1 followed whole. Nothing in the assignment narrowed what is an entry, so nothing was disregarded. The reader wrote no book-check file and no "Passed over" list; the pages the reader read are those the patch cites. All of them are in U.N. doc. A/AC.73/3 (the Committee on South West Africa's report, Official Records, 15th Session, Supp. 12), from documents.un.org. Its PDF page is the printed page plus 1. I read every cited page again, the text layer first and then the page image for every date, figure and name: pp. 57–63, 112–117, 167–169, 180–187, 200–203 and 220–235. The other sources the assignment names were not read by the reader, and I did not read them (below, "Left for a new reader").

The patch, `inbox/2026-12-10-small-readings-x12.yaml`, now gives 0 errors in `./bib patch-check`. Its 78 warnings are the possible-duplicate and "one event?" flags. Each flagged pair is two acts, and none of the tree's entries on those days treats South West Africa.

## What the patch now holds

52 new entries: the reader's 32, mended, one of them under a new id, and 20 I added. I claimed the 20 new ids and the new id for petition 50 in the ledger, and dropped the claim on `cal.1960-01-25.africa-3`. I added 21 rows to `sources/people.yaml`, at the end of the file, for the persons the lines now name and tag.

## Faults, by kind

**C2 and C14, a date or a word misread from the text layer (5).**
- Petition 50 is dated Jan. 23, 1960 on p. 167, not Jan. 25. Its entry is now `cal.1960-01-23.africa`. The notes of `cal.1960-01-07.africa-4` and `cal.1960-01-20.africa-6` gave Jan. 25; they now give Jan. 23.
- The circular of Feb. 4 (p. 222) sets the assigning of Vries and the certifying of Xamseb for "Sunday, 3 April", not Apr. 5. That is now its own entry, `cal.1960-04-03.africa`.
- The second pastor is "Apollos Xamseb" on p. 222, in the text and in the signatures; the patch had "Xanseb".
- `cal.1960-04-28.africa-2`: on p. 183 Beukes lists "a telegram on 8 April 1960 - New York, a later telegram on 28 April 1960 - London". The Apr. 8 telegram went to New York (petition 77, received there Apr. 9). So "London" is where the Apr. 28 telegram went, not where it was sent from. The line now says "to London by his later account", and a Check asks for the addressee and the place it was sent from.
- `cal.1960-01-20.africa-6` said police patrols from Derm and Dordabis sought Kooper "in the following days". On p. 168 the Derm sergeant's inquiry was "last week" and the patrol came "today", the day of the letter, Jan. 23. Both are now entries of their own, and the sentence is out of the Jan. 20 line.

**C24, a line the page does not bear out (2).**
- `cal.1960-03-06.africa`: Scott's telegram (p. 117) asks an inquiry into the "allegations" of Judge Hall's commission, not its "findings".
- `cal.1960-04-04.africa-4` said the synod "sits" Apr. 4–6 and gave Apr. 5 acts. The only record is the circular's plan. The line is now the planned act (C5), with "Check: that it took place as announced". The Check also says that Beukes (p. 231) gives Mar. 30 and that his telegram of Apr. 8 (p. 232) protests the synod's "onesided action". The stray Beukes tag and "Names:" are out.

**C7, several acts in one entry, now split (15 new entries).**
- p. 61: the Bechuanaland police stamp of March on the pass (it was only in a Check): `cal.1960-03.africa-3`.
- p. 112: the woman shot dead in the Grootfontein district, by report: `cal.1960-01-02.africa-3`.
- p. 113: the prohibition orders on Lukas, Humu, Hiskiah Nujoma and Isete: `cal.1960-01-21.africa-4`. The traders' licences and the dismissals: `cal.1960-01-21.africa-5`.
- pp. 116–117: Kuhangua held under guard at Okutale, by report of Jan. 22: `cal.1960-01-22.africa-2`. Kerina's line keeps only his own act.
- pp. 167–168: the Rooinasie bring Kooper back to Hoachanas (`-01-23.africa-2`); the patrol of Jan. 23 (`-4`); the farmers' words (`-5`).
- p. 222: the fellow-workers' conference planned for Mar. 31–Apr. 2 (`cal.1960-03-31.africa-4`); the assigning and certifying planned for Apr. 3 (`cal.1960-04-03.africa`).
- p. 231 n.59: Wessels's letter of Mar. 11 returning Beukes's documents (`cal.1960-03-11.africa`); Beukes's sending them to the Prime Minister on Feb. 22 (`cal.1960-02-22.africa-2`).
- p. 231: the Board and community's protest to the Administrator, and his rejection of it, both by Mar. 19 (`cal.1960-03-19.africa-4`, `-5`).
- p. 185: "Old Burgher"'s letter in *Die Suidwester*, June 11 (`cal.1960-06-11.africa`).

**C5 and C30, acts on pages read but not entered at all (5 new entries).**
- p. 58: a second reissue of the Windhoek certificate, fee stamp no. 961, April (`cal.1960-04.africa-3`).
- p. 168: the Derm sergeant's inquiry after Kooper, "last week" (`cal.1960-01-23.africa-3`).
- p. 184 and n.47: the Rehoboth women's deputation to the Captain and Board, from which H.C. Beukes's cable of Jan. 26 came (`cal.1960-01-26.africa-2`).
- p. 185: H.C. Beukes's letter of May 4 accepting "Old Burgher"'s challenge (`cal.1960-05-04.africa`).
- p. 201: Kutako's letter to the exiles at Lake Ngami, by Kavaa's account (`cal.1960-01-01.africa-3`).

**C8, a line short of its record's substance (20 lines).** Rewritten fuller from their own pages:
- p. 57: the certificate is marked duplicate and lets the holder stay until March.
- p. 61: the pass is a Herero's of the Gobabis district, for a month's visit to family.
- Petition 37: the two organizations, and that such killings are never investigated.
- Petition 38: the pressure toward Katutura, and the "reign of terror".
- The ANC letter: the grounds for calling the shootings aggression, the all-white commission, the Union's right to administer.
- Petition 40: the full names.
- Petition 50: the U.N. troops for the named reserves, £6,000 "for the slander of 1956", 36,000 of 50,000 hectares.
- Petition 52: the Government "manufacturing alarming circumstances".
- Petition 53: the cost of living.
- Petition 54: names the three spokesmen, Hans Beukes, Kerina and Kozonguizi; it had "three men".
- Petition 55: the Board without legal authority; the report A/4191 not received.
- Petition 56: the returned letter; the church and school.
- Petition 57: the Volksraad replaced; "Old Burgher" playing with fire.
- Petition 61: Kozonguizi and Toivo ja Toivo as spokesmen.
- Hartwich's letter: the two further years for an M.A.
- Petition 62: the colleges open to whites only.
- Petition 75: the church 113 years old; annexation; the Cameroons.
- Petition 76: the Captain and Vollmer named; ninety representatives; the Four Powers.
- Petition 78: 25,000 Basters; the two church farms.
- The letter of July 18: the church the community's property.

**C11, the prose (1).** `cal.1960-01-02.africa` opened "Hospital:". It now says who stamped the card.

**C12, the tags (6).** Persons named in the line were not tagged:
- Kuhangua;
- Andunga, Pali and Shivute;
- De Klerk, Van Wyk, H.C. Beukes and Bezuidenhout;
- Hartwich;
- Vries and Xamseb.

On `cal.1960-04-04.africa-4` a person was tagged who is not in the line. Petition 40's "Nelengani" is now "Louis Nelengani", as on p. 117.

**C13, a name (2).**
- Xamseb (above).
- Petition 50 is signed "J. Dausab", but the reader wrote "Johannes", a name found only on pp. 144–146, which the reader did not cite. The line now says "J. Dausab", and a Check asks whether he is the Johannes Dausab of p. 144.

**C6, telegrams dated by the day received (5).** Petitions 40, 41, 42, 52 and 53 give only the day received. Each now has "Check: the day sent; the record gives the day received".

**C14, the fields (1, on every entry).** The reader set no place and tagged every entry `ok:fields-place`. I set the place where the record gives the sender's and the gazetteer has it: Johannesburg (the ANC), New York (Kerina), Accra and Tunis (Scott), Berlin (Hartwich). Windhoek, Rehoboth, Hoachanas, Katima, Mamuno and Sehithwa are not in the gazetteer. A `place-key` for them needs `in:` a polity, and `sources/polities.yaml` has none for South West Africa or for the Bechuanaland Protectorate. So those entries keep `ok:fields-place` until the session settles the polity. The places are in each line.

**C14, the day's order (6 links, none before).**
- Jan. 21: the letter `follows` the orders and the licences it reports.
- Jan. 23: the patrol follows the sergeant's inquiry, and the petition follows the patrol ("today").
- Jan. 26: the cable follows the deputation it "originated with" (p. 184).
- Mar. 19: the rejection follows the protest, and the letter follows the rejection.

There are no other pairs: the other days' entries are separate matters.

**C22, pinpoints (1), and the form of the note (about 20).**
- Petition 53 is on p. 180, not 181.
- Most of the reader's notes doubled the parenthetical ("(petition 37) (petition 37)"); each now has one.

## Passed over (pages read, not entered)

The list was made by reading every page cited, item by item, against the entries.

- p. 59, a site permit of 1/7/52, and its rate receipts of 1952: outside the span.
- p. 60, an Outjo site permit of 1953 and its receipts: outside the span.
- p. 62, a stock register of the Aminuis reserve, entries of 1949–57: outside the span.
- p. 63, hospital cards nos. 8545 and 8573, stamped December 1959: outside the span. Nos. 8567 and 8579 bear no stamp of any day, month or year, so no source dates them (C6): not entries.
- p. 112, the deaths of Dec. 18 and Dec. 31, 1959, and the shootings of Dec. 10, 1959: outside the span. The entry that recounts them names them.
- p. 113, two Africans shot by police at Walvis Bay, December 1959: outside the span.
- p. 116, Kuhangua's arrest at Windhoek, Dec. 17, 1959: outside the span.
- p. 167, Kooper's removal, Jan. 29, 1959: outside the span.
- p. 167, Petrus Kooper asked about by the police at Windhoek, December 1959: outside the span.
- p. 169, the "slander" of 1956: outside the span.
- p. 182, the losses of the 1914 war and of the action of 1925: outside the span.
- p. 183, the obligations of Dec. 17, 1920: outside the span.
- p. 221, the Secretary of South West Africa's letter of Sept. 15, 1959 (Marais): outside the span.
- p. 222, the Chief Bantu Commissioner's letter of Dec. 18, 1959 (Blignaut), answering one of Dec. 5, 1959: outside the span.
- pp. 223–229, the Action Committee's letter of Dec. 12, 1959, with its meeting of that day: outside the span. So are the events it recounts of Sept. 11, 12, 13 and 27, 1959.
- pp. 229–231, the ministers' circular of Dec. 9, 1959 and the church council's meeting of Dec. 4, 1959: outside the span.
- p. 184, the replacing of Rehoboth's Captain and Volksraad by an Advisory Board under a proclamation: no source read dates it, and the page treats it as long past. A lead (C31).

Words that stay in their petition's line as the report's own points (C5) are not listed here: a petitioner's arguments, fears and requests.

## Left for a new reader

- A/AC.73/3, pages the patch does not cite:
    - pp. 64–111;
    - pp. 118–166 (but for what X10 read);
    - pp. 170–179 (X10 read petition 51);
    - pp. 188–199, where petition 60's date is; its list of names runs onto p. 200;
    - pp. 204–219;
    - pp. 236–248.
- A/AC.73/3, petitions not yet entered by anyone: 16, 17, 20, 21, 58, 59, 60, 79 and 80.
- The other sources of the assignment, which the reader did not reach:
    - U.N. docs. A/AC.73/SR.132, 133 and 155;
    - the *Bulletin*, July 11, 1960, pp. 40–44, and Aug. 22, 1960, pp. 268 on;
    - the Security Council's records of May 23–27, 1960;
    - the Disarmament Commission's record of Aug. 16, 1960;
    - E/SR.1115, 1116, 1127–1129, 1131 and 1132;
    - the TIAS texts of the treaty actions in the *Bulletin*'s table of Nov. 14, 1960.

## Counts

| Kind | Faults |
|---|---|
| C2/C14, misread | 5 |
| C24 | 2 |
| C7 | 15 entries split out |
| C5/C30 | 5 entries added |
| C8 | 20 lines |
| C11 | 1 |
| C12 | 6 |
| C13 | 2 |
| C6 | 5 |
| C14 place | 1 (every entry) |
| C14 order | 6 links |
| C22 | 1 |
| Note form | about 20 |
