# name-tags-2 audit: Apr.–June 1960

The Opus audit of the Sonnet reader's patch `inbox/2026-12-03-name-tags-2.yaml`, its note `notes/leftovers/name-tags-2.md`, and the 41 rows it added to `sources/people.yaml`. I tested every op and every row of `notes/names/sweep-2.tsv` against the entry's line and the FRUS document it cites. `./bib patch-check` ends with 0 errors and 31 warnings. The warnings are all "sets only n" or "sets only tags", which is what a `kind: correct` edit of a Names line or a tag list does.

## Counts

- Tags added: 24 tags on 23 entries. Names tokens added: 22 by `names` ops, and 1 (Mrs. McConaughy) by rewriting a Names line inside an edit.
- Tags taken out: 7. One is a wrong FRUS Wright, two are a guessed de Leusse, and four are a second key for Gomułka. One more tag was changed from a register row to the FRUS person (Wiggin).
- Register rows: 12 of the reader's rows renamed to the fuller form the record gives; 2 rows taken out (Sylla and Wiggin, each now tagged under another key); 2 rows added (Iwaskiewicz and Sullivan); 27 kept as they were. Because of the renames, 18 tag lines in the patch were rewritten to the new keys.
- New edits: 5, all `kind: correct` with the entry's current rev as `base`. Four replace a tag list (Gomułka). One rewrites the note of cal.1960-05-14.united-nations and `settles` its Check.
- New `check` ops: 2 (de Leusse).
- Reader's edits corrected in place: 6. Four move "To check:" ahead of "See" (R26). Two of those four also get the missing period before "Made public". One rewrites the Names line of cal.1960-05-25.japan-and-korea-rhee.
- `sources/name-forms.yaml`: no line added, and none needed.

## The President

The reader's note says it left Eisenhower untagged where "the line says 'the President' and does not name him". That reading is wrong. The President named in a line takes a tag like any other person. I added `name:eisenhower-dwight-d` and "Eisenhower" to Names in 9 entries:

- cal.1960-04-21.europe-and-the-alliance-2: the paper goes to Herter "for the President".
- cal.1960-04-22.europe-and-the-alliance-3: "the President has read it".
- cal.1960-04-23.foreign-aid-3
- cal.1960-05-02.cuba
- cal.1960-05-07.soviet-union-u2
- cal.1960-06-04.japan-and-korea-far-east
- cal.1960-06-07.japan-and-korea-far-east-2
- cal.1960-06-12.japan-and-korea-treaty-6
- cal.1960-06-18.europe-and-the-alliance-britain: the telegram is to him and the draft speaks for him.

In cal.1960-05-12.middle-east-3 I added him for "the Eisenhower Doctrine". This matches the reader's own tags for the Norstad plan and the Randall Commission, and for Keating in the same entry.

## Other persons the line names, now tagged

All entries below are cal.1960-.

- **Lleras Camargo**, 04-07.transition-and-staff-nsc: "Lleras" in the NSC item.
- **John XXIII**, 05-11.europe-and-the-alliance: "the Pope's prayers".
- **Paul H. Douglas**, 05-12.middle-east-3: the Douglas–Keating Amendment. The reader had tagged Keating.
- **Bhumibol**, 05-13.thailand: "the King".
- **Mrs. McConaughy**, 05-25.japan-and-korea-rhee: the existing row `mrs-mcconaughy`. The two McConaugheys share a surname, so Names now reads "Francesca Rhee, Mrs. McConaughy, Walter McConaughy, Rhee" (R21).
- **Herter**, 06-07.south-asia: "the Secretary", to whom the memorandum goes.
- **Iwaskiewicz**, 06-21.foreign-aid: a new row `edward-iwaskiewicz`. FRUS 1958–60, X, pt. 2, doc. 103 gives "Edward Iwaskiewicz, Commercial Counselor of the Polish Embassy".
- **Kohler**, 06-23.foreign-aid: the reader tagged him but did not put him in Names.
- **Avner**, 06-07.middle-east-2: the tag was already on the entry, but he was missing from Names.
- **Wayne L. Hays**, 04-16.middle-east-2 (also added to Names), 05-17.foreign-aid-2 and 05-17.middle-east (Names already had him). The reader's note gave "which Hays is not in the record in hand" as its ground. The Biographical Directory in `sources/bd` settles it: Wayne L. Hays was the only member of Congress named Hays in 1960. Brooks Hays served to Jan. 3, 1959.
- **John Hare**, 05-14.united-nations. FRUS 1958–60, II, doc. 430 has Dean meeting "Mr. Hare" in London over the British proposal. Volume II's list of persons gives John Hare, British Minister of Agriculture, Fisheries and Food and head of the British delegation. Raymond A. Hare, the other Hare in that list, was Deputy Under Secretary in Washington. The edit says so in the note, adds the period missing before "Made public", and cuts the Check to "Check: that they met."
- **Thomas E. Stephens**, 06-15.japan-and-korea-treaty-2. FRUS XVIII, doc. 180 is addressed "For Secretary, Stephens and Asst Secy Parsons". The Executive roster (`executive/wh.yaml`) has Thomas E. Stephens as Secretary to the President, Mar. 24, 1958 to Jan. 20, 1961.
- **Sullivan**, 05-10.testing and 06-23.testing-2: a new row `mr-sullivan` ("Mr. Sullivan"). FRUS 1958–60, III, microfiche supp., docs. 564 and 572 give "Mr. Sullivan—S/AE" and no given name. No FRUS list of 1958–60 holds a Sullivan.

## Wrong persons, taken out or replaced

- cal.1960-04-21.united-nations-2: `wright-edward-e` taken out of the names op, and `mr-wright` kept. Doc. 424 lists "Department of the Interior: ... Mr. Wright". FRUS's Edward E. Wright is a State Department officer.
- cal.1960-06-23.testing-2: the register row `mr-wiggin` replaced by the FRUS person `wiggin-charles-d`, and the row taken out. The record has Mr. Wiggin of the British Embassy. FRUS 1955–57 lists Charles D. Wiggin as First Secretary of the British Embassy in the United States from July 1956.
- cal.1960-06-23.berlin-and-vienna and 06-28.berlin-and-vienna-2: the guessed `de-leusse-bruno` taken out, and a `check` op added to each. The record (FRUS IX, doc. 198 n.1) gives "de Leusse" alone. FRUS lists both Pierre de Leusse (NATO from 1959) and Bruno de Leusse (Washington, 1964–66). The ground is R4: no identification from memory.
- Gomułka, in cal.1960-04-08.comecon-2, 06-21.foreign-aid, 06-22.foreign-aid and 06-23.foreign-aid. Each entry carried `gomulka-wladyslaw`, and the reader's op added `gomu-ka-w-adys-aw`. These are two keys for one man, joined in `sources/frus-joins.yaml`, and the token resolves only under the second. An edit with `kind: correct` and the entry's base now sets each tag list without `gomulka-wladyslaw`.

## Register rows: key and form

The brief's last paragraph asks that each row name one person, giving the full name from the record or a title with it. I renamed every bare-surname row where the record gives more:

| Old key | New key | From the record |
| --- | --- | --- |
| dhanis | baron-dhanis | FRUS 1964–68, XXIII, doc. 3 n.3: "Baron Dhanis" |
| choi | minister-choi | FRUS XVIII, doc. 304: "Minister Choi" (the `apart` list kept) |
| neese | captain-neese | FRUS II, doc. 424: "Captain Neese" |
| kangles | constantine-kangles | FRUS VI, doc. 509: "Constantine Kangles" |
| northrup | dr-northrup | FRUS III, microfiche supp., doc. 564: "Dr. Northrup" |
| vershinin | air-marshal-vershinin | FRUS X, pt. 1, doc. 152: "Air Marshal Vershinin" |
| lisea | lieutenant-lisea | FRUS VI, doc. 520: "Lieutenant Lisea" |
| durdin | tillman-durdin | FRUS XVI, doc. 136: "Tillman Durdin" |
| kapitsa | ambassador-kapitsa | FRUS XV, doc. 388: "Soviet Ambassador Kapitsa" |
| mr-brewer | tex-brewer | FRUS VI, doc. 526: "Tex Brewer, the Standard Oil of New Jersey representative" |
| agagianian | cardinal-agagianian | FRUS VII, pt. 2, doc. 391: "Cardinal Agagianian" |
| galvez | william-galvez | the line's own sources: "Major William Gálvez Rodríguez 威廉·加尔维斯·罗德里格斯"; chars now 威廉·加尔维斯 |

The Sylla row is also gone. FRUS XIV, doc. 326 gives "Lamine Sylla, Secretary of Embassy", and sweep 3 had already added the row `sylla-lamine` for the same man, so both of this patch's Sylla tags now use that key.

Every Names token still resolves under the new keys. `lives.register_problems` reports no error on any of this sweep's rows. A full `./bib check` before my changes showed 7 errors, all on other sweeps' rows (cyrus-eaton, karl-brandt, rahman, mizuta-mikio, harry-f-stimpson-jr). After my changes, only karl-brandt was left.

Kept as they are, because the record gives the surname alone or the row already names one person: Pedraza, Lombardo Toledano, Patricio Fernández, Vasily Stalin, Morozov, Bajpai, Sen, Daftary, Colonel Kent, Colonel Khoi, Mr. Wright, Bud Arvey, Subarna Rana, Ago, Quiroga, S. K. Patil, Shergalis, Ugalde Carrillo, Tabernilla, Díaz Balart, Furui, Nogami Susumu, Georges Depi, Herman Burns, Air Marshal Mills, David Owen, De Schrijver. For Morozov, Bajpai, Sen, Daftary, Ago, Quiroga, Pedraza and Shergalis, the record gives no title or given name. Their rows pass the check, with `apart` where FRUS holds a man of the surname.

## Kept as the reader made them

The reader's replaced keys stand: Menon, Roa, Sarraj, Van Roijen, Manac'h, and Trimble in three entries. So do the Norstad, Panofsky, Randall and Hagerty tags. The reader dropped 31 prefilled ops, and I checked each one. Each named another man of the surname, or a man the line does not name: John Foster Dulles for Allen, Milton or John S. D. Eisenhower, Musa Nasser, James H. Douglas, Lyndon Johnson for the Johnson Act, Douglas MacArthur II for the statue, Long, Sherman Kent, and the rest.

## Persons still untagged, with the ground

- cal.1960-04-04.south-asia, Bartlett: the entry's own Check asks which Bartlett, and "of the Embassy" in the line does not fit FRUS's only Bartlett, the Director of South Asian Affairs. R4.
- cal.1960-06-23.berlin-and-vienna and 06-28.berlin-and-vienna-2, de Leusse: two FRUS men of the name, and the record gives the surname alone. R4, with a Check on each entry.
- Persons named only by office, whom the record does not name: the Czechoslovak, Swedish and Afghan ambassadors, the Israeli Counselor, and the Pole in the chair. Each needs a record that names him.

## For a later reader

- cal.1960-05-25.europe-and-the-alliance-turkey: the reader tagged G. Lewis Jones. FRUS X, pt. 2, doc. 368 has Owen T. Jones briefing on Turkey on June 15. Which Jones spoke on May 25 needs the OCB record.
- Sweep 3's row `sylla-lamine` writes the name "Sylla Lamine", but the record has "Lamine Sylla". The order is for sweep 3's audit to settle. The row `de-schrijver` ("De Schrijver") is shared with sweep 3, and the record writes "de Schrijver".
- `mrs-mcconaughy` has no given name. A record that gives one would let the row carry it.
- cal.1960-06-18.europe-and-the-alliance-britain has Gates in Names, but `c` names only "Defense".
- `key_of` drops "ł", so Gomułka is filed under `gomu-ka-w-adys-aw`. A key fix and a join belong to the names tools.
- The Morozov of cal.1960-04-09.soviet-union-leadership is the recorder in RGASPI's record of Voroshilov's talk. A reader of [[w.prezidium-tsk-kpss-1954]], III, 119–24 may find his given name.
