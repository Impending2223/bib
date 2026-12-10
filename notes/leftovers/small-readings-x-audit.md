# Small readings, part x: the audit (Dec. 10, 2026)

R0 of the reader's brief, which governed this audit: only the reader's brief and the owner's own dated words limit what is an entry; everything else that narrows is disregarded.

The patch `inbox/2026-12-09-small-readings-x.yaml` and its witness file `inbox/witnesses/2026-12-09-small-readings-x.yaml` were checked op by op against the pages, read again in the copies. Both are corrected in place. `./bib patch-check` gives 0 errors and 13 warnings. The warnings are the reader's own: "one event?" and duplicate flags on entries that are distinct, and four edits that set only the note.

## What was read again

- The First Committee's records A/C.1/SR.1145, 1146, 1147, 1148, 1152, 1153, 1154, 1155, 1158 and 1161, as page images.
- A/PV.995, pp. 489 and 496–97, and resolution 1616 (XV).
- A/C.1/838 and 839, and the drafts L.274 to L.279.
- The *Economic Bulletin for Africa*, E/CN.14/22, Table B.II.1 and its sources.
- Pfeiffer, *Official History*, vol. III: the source notes 1–51 and the body pages where each note number stands.
- *Operation Zapata*, pp. 162–66 and 193–96.
- Branch, *Parting the Waters*, p. 951, the notes for p. 278.
- FRUS 1958–60, VI, docs. 454 and 482, with the headings of docs. 464–481.

## The adds: what was right and what changed

- `cal.1961-04-12.africa`: right. Pavicevic is now spelled Pavićević, as the calendar spells him on Apr. 18.
- `cal.1961-04-12.korea`: The line said Wirjopranoto asked that North Korea take part "on the same basis" as the Republic of Korea. Those words are Australia's Plimsoll describing the amendment (para. 20), not Wirjopranoto's. The line now gives Wirjopranoto's own points (paras. 10–11).
- `cal.1961-04-12.korea`: The motion to adjourn under rule 117 was India's. Jha made it (paras. 12–14 and 33), and Ghana calls it "the Indian motion" (para. 38). The line now says so, and that Check is gone.
- `cal.1961-04-12.korea`: The Check named the wrong other speakers. Liu, Quintero and Belaúnde spoke at the afternoon meeting. The Check now names the morning's speakers with their countries. Shanahan is New Zealand's delegate.
- `cal.1961-04-12.korea`: The vote, Stevenson, Zorin and the hours are all right.
- `cal.1961-04-12.korea-2`: All five votes are right. "Augusto" is now "Auguste" (Haiti). Liberia's Cooper now has the tag `name:henry-ford-cooper`, the register's row for him, and is added to Names.
- `cal.1961-04-12.korea-3`: The telegram invites a representative of each Korea, and it says North Korea must "unequivocally" accept the U.N.'s competence first. The line now says both.
- `cal.1961-04-13.africa`: The line said Hasan found the drafts "rightly rest on African initiative". The page does not say that. He says African sponsorship does not mean Asia has no concern; the bank would depend on outside funds; the Africans should set up the development institute themselves (p. 44, paras. 6–9). The line now says that, and the note pins it.
- `cal.1961-04-13.korea`: The line is now in the record's order: Yost; Zorin; the Chairman's order of items (para. 22); Wieschhoff reads the telegram at Sudan's question (paras. 24–25); Pazhwak's proposal (para. 35); Winiewicz's motion (para. 45).
- `cal.1961-04-14.korea`: Right throughout. The procedural votes the Check listed are all right on the page, and they are now in the line (R33b): four motions to adjourn, the vote under rule 121 and the vote under rule 124, each with its abstentions. What is left in the Check is that their pages are not pinned.
- `cal.1961-04-18.cuba-bay-of-pigs-7` (L.276): The terms match the Russian text. The sponsors are now cited to SR.1161, 108, para. 12, and to the Digital Library's record, which is linked. The note had said the 1155th meeting has Sosa Rodríguez say the draft was submitted; that was not found on the pages read. It now says what was found: the heading of the 1155th meeting (Apr. 19, 10:30 a.m.) already lists L.276. Its Check is now the hour it was tabled.
- `cal.1961-04-21.cuba-bay-of-pigs-8` (the plenary): The line gave a vote on the third preambular paragraph, "55 to 15, with 25". It is not on the pages read (489, 496–97); it would be on p. 495, which is unread. It is struck, and it waits for a reader with pp. 490–95.
- `cal.1961-04-21.cuba-bay-of-pigs-8`: The Cuba item came late in a meeting that opened at 8:30 p.m., so 8:30 p.m. is not the act's hour. `time`, `time_zone` and the hour in the line are removed. The entry takes `ok:fields-time`, and the note says the meeting opened at 8:30 p.m. and the item has no hour of its own.
- `cal.1961-04-21.cuba-bay-of-pigs-8`: The other votes, Roa, the Rapporteur and the resolution's words are all right.

## The edits

- `cal.1961-04-17.korea-2` (A/C.1/838): right.
- `cal.1961-04-17.korea` and `cal.1961-04-17.africa`: right.
- `cal.1961-04-18.cuba-bay-of-pigs-6` (the Soviet statement, A/C.1/839, pp. 4–7): The terms were right, but the statement's last point was missing. The Soviet Union reserves the right, if the armed interference is not stopped, to take all measures with other countries to help Cuba. The line now has it.
- `cal.1961-04-18.cuba-bay-of-pigs-6`: The line said the statement was "circulated by Zorin with Khrushchev's message to Kennedy". That is another act, Zorin's at the 10:30 a.m. meeting (`cal.1961-04-18.cuba-bay-of-pigs-4`). It now stands in the note only, so the Zorin, Khrushchev and Kennedy tags and the Names sentence are gone.
- `cal.1961-04-18.cuba-bay-of-pigs-6`: The statement carries no date of its own, so the date stays "By Apr. 18" (R15a) rather than becoming "Apr. 18". The edit's kind is now `expand`, not `reword`.
- `cal.1961-04-18.cuba-bay-of-pigs-5`: The sentence on the drafts' texts stood after "Names:". It now stands before the See (R26). L.277 is dated Apr. 19, and the note had called that "the day after the sitting". The sitting ran past midnight, to 12:25 a.m. on Apr. 19, and the note now says that.
- `cal.1961-04-21.cuba-bay-of-pigs-7`: The sentence on the tabled texts also stood after Names. It is moved before the See, and L.278 and L.279 are now linked. Sudan's and Nigeria's amendments and the votes of SR.1161 are right.
- `cal.1961-04-17.africa-2` (the *Bulletin*, January 1961): Table B.II.1 is at p. 75, and the shares are right. The line now adds that the plan comes to about $4 a head a year, and that the figures cover all the overseas provinces, including those outside Africa (the table's note 1).
- `cal.1961-04-17.africa-2`: Its source, Trindade Martinez, is listed at p. 89, not 88. The note now gives that article's title. The date is quoted ('1961-01'). The odd Check about the month is replaced by the Check the reader kept on the plan's other terms.

## The witness rows

- All 48 rows match the note texts of Pfeiffer vol. III, notes 1–51 (printed pp. 352–56).
- The page of each note number was checked on the page images. Two were wrong: notes 7 and 8 stand on p. 35, not 36. Their edges now read `III, 35 n.7` and `III, 35 n.8`.
- The Eisenhower Library rows now read `open: not held`, not "closed archive", because the library's files are open. They are the OCB minutes of Mar. 2 and Mar. 9, Belk's memorandum and briefing note of Mar. 9, Lay's memorandum of Mar. 15 and Gray's memorandum of Mar. 12.
- FRUS 1958–60, VI, prints two of the rows. Doc. 454 is Gray's memorandum of the Feb. 17 meeting with the President, prepared Feb. 19. Doc. 482 is Belk's memorandum to Gray of Mar. 16, with its briefing note. Both rows now carry the FRUS copy and give the Eisenhower Library file FRUS names, and both read `open: none known`.
- The two *Operation Zapata* testimonies run longer than the rows said. Dennison's runs pp. 163–65 and Lansdale's pp. 194–96. The rows and their edges now say so. The dates and places are right: Apr. 28 and May 2, 1961, at the Pentagon.
- Branch 278 n.4 was checked on p. 951 and the order of its items is right.
- The reader's new row for the John Lewis interview of May 31, 1984, duplicated `x.1984-05-31.interviews-john-lewis-may-31-1984`, already in the registry and cited at 274 n.3. The new row is dropped, and edge 278 n.4g now points to the existing row.
- The registry's one *Christian Century* row named all three issues. An amend row now narrows it to Mar. 16, 1960, p. 309, because June 8 and Aug. 10 have rows of their own.

## Part g's Pfeiffer pages, settled from the volume

- Note 32 stands on p. 60. The Helms note is quoted across pp. 59–60, but the note number is on 60.
- Note 46 stands on p. 70. The drafts are described across pp. 69–70, but the note number is on 70. Note 45 is on p. 69.
- Note 23 stands on p. 50. Page 58 mentions Dulles's agreement of Feb. 17 but carries no note. "III, 58 and n.23" is only wording in part g's audit note (`notes/leftovers/small-readings-g-audit.md`), not a cite in any entry. The two entries for Feb. 17, 1960 already cite "50 n.23", which is right.
- Part g is merged, so these entries need the session's fix:
  - `cal.1960-03-08.cuba-bay-of-pigs-2` (rev c5ef415e): "59 n.32" becomes "60 n.32", in its To check.
  - `cal.1960-03-14.cuba-bay-of-pigs-2` (rev abd6416d): "69 n.46" becomes "70 n.46", in both places.
  - `cal.1960-03-15.cuba-bay-of-pigs-3` (rev 7e139e80): "69 n.46" becomes "70 n.46", in both places.

## Names that have no register row

The new entries name these people without a register row: Ahmed (U.A.R.), Pavićević, Wirjopranoto, Jha, Santiso Gálvez, Kurka, Rafael, Hasan, Álvarez Restrepo, Pazhwak, Winiewicz and Matsudaira. Their Checks say so. No row was written, because this audit could not touch `sources/`.

Pakistan's Hasan may be the register's `syed-fida-hasan`; that is not settled from the record.

The calendar uses two keys for the Korean Foreign Minister: `name:yil-hyung-chyung` (no register row) and `name:chyung-il-hyung` (a register row). The Check on `cal.1961-04-17.korea` asks whether they are one man. They very likely are, but the record read here does not settle it.

## Waiting for a Sonnet reader

These are pages and records the reader listed as left or partly read, and what this audit found unread. None was read here for the first time.

- A/PV.995, pp. 490–95: the explanations of vote; the votes on the preambular paragraphs, including the third, struck from the line; the hour the meeting rose.
- The earlier speakers on the Africa item, at the 1137th to 1144th meetings. Also the rest of SR.1145 and SR.1146 on Africa, and the texts of A/C.1/L.271/Rev.1.
- A/C.1/SR.1157: the page missing from the U.N.'s file, pp. 90–92.
- A/C.1/SR.1155, p. 81 onward: what Sosa Rodríguez says of L.276.
- The press items of row 4: the *New York Post* of January 1961; the *Wall Street Journal* of February 1961; the *New York Times* of Apr. 7; the *Herald Tribune* and *Miami Herald* of Apr. 19; the three editorials.
- A/4725, the complaint of Apr. 6, read as page images, to find which of Roa's flights is that of Mar. 24 (`cal.1961-04-17.cuba-bay-of-pigs-13`).
- Szulc's *Times* item of March 1960 and his article of Apr. 14, 1961.
- The *Yearbook of the United Nations* 1960, pp. 154–64.
- The two recordings: WH6408-37-5187 (`cal.1964-08-25.elections-1964-vice-presidency-3`) and the recording behind Dec. 14, 1963, 12:30 p.m. (`cal.1963-12-14.baker-2`).
- The Drea and Miller edges: Drea 446 n.74a–f and 450 n.90c; Miller 291 n.43a–d and 227 n.34c.
- Part p's Pfeiffer notes 207 n.4, 221 n.22, 228 n.31a, 244 n.3 and 249 n.7. They are in vol. III, Parts IV and V; their sections are not settled.

## Disregarded under R0

Nothing. No item was passed over or put off for any reason other than R18 or the lack of a copy. Waiting for a reader is not a judgment on any item's worth.
