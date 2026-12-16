# Small readings, part x9: the audit (Dec. 10, 2026; Opus)

R0 followed whole. Nothing was set aside on any other ground. Every page the patch cites was read again as an image: the Bulletin of Oct. 31, 1960, pp. 671, 672, 701, 702, 703; of Aug. 15, 1960, pp. 261, 262; of Aug. 29, 1960, p. 350; of Nov. 14, 1960, p. 754; E/SR.1132, pp. 151–56. For the ECOSOC speakers' full names I read the Council's list of representatives to the 30th session (E/INF/77, with its addenda and corrigenda) as page images. Rulings touched: 114 as amended (a sitting is one parent entry, each speech or statement a part), 121 (an act before the span is named in the entry that recounts it), 172 (register rows).

The main patch, `inbox/2026-12-10-small-readings-x9.yaml`, now gives 0 errors in `./bib patch-check`. Its warnings are the possible-duplicate flags, which are all distinct acts, and four notices that an `edit` sets only `n` (each also takes words out, so an additive op would not do). The held file, `inbox/held/2026-12-10-small-readings-x9-held.yaml`, gives only the errors that come from x5–x8 not being merged yet.

## What I checked

- Each of the 46 new entries against its page: one act each (R17), the date, the place, the words and the names.
- The four entries made from titles alone in the check lists of press releases, for their dates (R15a).
- The Courier message's day.
- The edit that settles the Check on `cal.1960-10-14.africa-2`.
- The two `cite` ops and the `add-words` on `cal.1960-11-22.united-nations-4`.
- In the held file: every vote, every part's words, the order of the parts against the paragraph numbers, every `follows`, the closing time, and the speakers' names.
- The four register rows the reader added (Kyle B. Mitchell, Harold E. Schwartz, Valentin M. Ivanov, Roger C. Foss). None is a FRUS person. FRUS's Igor A. Ivanov and Harry H. Schwartz are other men. The rows stand.

## Changes to the main patch

- The Courier message (Bulletin, Oct. 31, 671). Read at high resolution, the faint figure is an italic 4, not a 7. Courier's launch that day fits. The entry is now `cal.1960-10-04.space`, dated Oct. 4, with no "By" and no Check. I claimed the new id in the ledger and dropped the claim on `cal.1960-10-12.space`. The line now follows the message's own words: the first flight of a communications satellite built to send a teletyped message; 17 new nations independent and 16 admitted to the United Nations in under two years; his hope that they will see more such advances.
- A new entry, `cal.1960-10-04.united-nations-8` (claimed in the ledger). Berding says on p. 671 that he handed Herter the President's message at the General Assembly in New York, just after it reached the delegation. That is an act of its own (R17: a reception after its sending). It is dated Oct. 4 from the message's day and "just been delivered", and it `follows` the message.
- Berding at Rensselaer (pp. 671–72). The page says "below the 4.75 degree of power", not "in magnitude". The reader had the satellites put as a request to scientists; the page says verification satellites will support an agreement against surprise attack. Under ruling 121 the line now names the Geneva conference on surprise attack of nearly two years before: held at U.S. urging, it failed because the Soviets sent political men. Eisenhower is now tagged, since the line names his program. The address runs on to p. 673, which no one has read; it stands behind "To check:".
- Merchant's speech (release 594) and the letters to the High Commissioner for Refugees (595). The check list gives only the releases' day, Oct. 13, and both were held for a later issue. Under R15a both are now "By Oct. 13" with "Check: the day". Releases 591 (the Danish program) and 593 (cultural exchange) are the releases themselves and keep their days.
- The Columbia River talks (release 414). The title does not say when the talks took place, or whether they had happened yet. The line now records the release itself, and the Check asks for the talks' days.
- Rubottom's nomination (release 422). The release gives no day for the nomination itself, so the entry is now "By July 29" with "Check: the day".
- The Powers statement (Aug. 29, 350). Added "on any aspect of" the trial, "despite all efforts of this Government", and "Soviet past practices", all on the page.
- The France agreement ended Sept. 19 (Oct. 31, 702). The page says only "Terminated"; it does not say by exchange of notes. The line now says the agreement is terminated.
- Nepal's accession (701). The note said the touring convention was in force "for the United States" on Sept. 11, 1957. The page gives that date as the convention's entry into force, so I took out "for the United States".
- Pointers forward taken out of new notes (a calendar note points back): Villard's to Nov. 28, Reams's to Nov. 20 and Dec. 6. The Danish program's pointer to Oct. 12 now points back to `cal.1960-01-29.europe-and-the-alliance`, the first entry on the visit.
- New ops on tree entries, from p. 702, which the reader read but cited for only one entry. Release 596 says Lukens, chargé resident at Brazzaville, presented credentials in the Central African Republic, Chad and Gabon on each one's day of independence, and that Norland, resident at Abidjan, did the same in Dahomey, Niger and Upper Volta.
    - `cite` on `cal.1960-08-11.africa-2`, `cal.1960-08-13.africa-2` and `cal.1960-08-17.africa-3` (Lukens). For Chad the parenthetical says the page supports the credentials, not the line's "Consul General".
    - `cite` on `cal.1960-08-05.africa-3`, and an `edit` on `cal.1960-08-03.africa` (Norland in Upper Volta and Niger). Each says the page supports the credentials and not the message.
    - An `edit` on `cal.1960-08-01.africa-4` (Norland in Dahomey). It turns the plain "To check" into the card cite.
    - An `edit` on `cal.1960-08-15.africa-3` (Lukens and the Republic of Congo). The page was read and does not bear the line out: it names the Republic of Congo only as Lukens's post. So the "To check" goes, and the Check is reworded to say what the page shows. The old Check is listed in `settles:`.
- Checked and unchanged:
    - The appointments and designations (702).
    - The other treaty actions (701, 702, 350).
    - The Foreign Service examination and Sears's resignation (261–62).
    - The Iran trade agreement (261).
    - Ivanov (350).
    - The edit settling the Check on `cal.1960-10-14.africa-2`: the announcement is on 702 and FRUS's 701 is wrong.
    - The cite on `cal.1960-10-13.africa` (Nov. 14, 754).
    - The cite on `cal.1960-08-10.testing` (350).
    - The vote on resolution 793 (E/SR.1132, 153: unanimous).

## Changes to the held file

- Dropped the `edit` setting `part_of` on resolution 793 (`cal.1960-11-22.united-nations-4`). x5 carries the same edit.
- Every vote in the 27 `add-words` agrees with pp. 151–53. No change.
- The order of the 53 parts agrees with the paragraph numbers. Each `follows` basis now names its paragraphs, in place of "the new part first".
- `-31` (Tabibi, para. 4). The record says the six members of the Technical Assistance Committee who are not Council members would lose a vote. The reader had the Council's members losing it. Also dropped the "For:" and "Against:" labels, which are not in the record.
- `-34` (Hassan, para. 10). He speaks on annex VI, after the vote on annex V. He expresses his government's appreciation of the proposal; he does not thank the Secretary-General.
- `-38`, `-52`, `-61`. The record and E/INF/77 spell the name Auboin; the reader had "Aubouin".
- `-49`. The record spells the name Hessellund-Jensen.
- `-58` (Dudley, para. 36). "An appreciably increased budgetary provision", where the reader had "much larger budget".
- `-41` (Hill, para. 18). Added the Secretary-General's request that the Council understand unavoidable changes in priorities. Tagged Hammarskjöld and de Seynes, whose words Hill reports.
- `-78`. "The Deputy Under-Secretary" is now "Hill", so the name reads in the line.
- `-82`. 12:45 p.m. is when the meeting rose, so it is not the exact time of this decision. The time is now marked approximate (`time_approx`). The words "The meeting rises at 12:45 p.m." moved from the line to the note.
- `-37`, `-66` (Meijer). E/INF/77 lists two Meijers on the Netherlands delegation. The tag takes J. Meijer, the deputy chairman, and a Check names the other, the adviser A. F. W. Lunsingh Meijer.
- The x5 `add-words` on `cal.1960-10-24.africa-2` agrees with Nov. 14, 754. "He" is now "Henderson", and the specialists are the Department's.
- Names: every speaker now has a tag and a "Names:" entry, from E/INF/77 or a register:
    - FRUS keys: Cheng Paonan (`cheng-pao-nan`), Hessellund-Jensen (`hesselund-jensen-aage`), Dudley (`dudley-a-a`), Hill (`hill-w-martin`). E/INF/77 does not list Hill, since he is Secretariat staff. The UN library catalogue gives him as Martin Hill, Deputy Under-Secretary for Economic and Social Affairs, and FRUS has W. Martin Hill in the Secretariat.
    - Shanahan takes the register's existing row, `shanahan`.
    - New register rows under ruling 172, at the end of `sources/people.yaml`: Abdul Hakim Tabibi, Mohammad Sarwar Omar, Hassan Mohamed Hassan, Henrique de Souza-Gomes, J. Meijer, Roger Auboin, Ichiro Kawasaki, Adam Meller-Conrad, P. M. Chernyshev, and Miss Seymour (the Secretariat; no given name found).

## After the x5–x8 merges

1. Merge x5, x6, x7 and x8, patches and held files, before this held file.
2. Merge this held file. Its 53 parts fit inside x8's chain, and the two chains agree with E/SR.1132. These x8 `follows` links then have new parts between them and can go:
    - `-27` after `-22` (Tabibi now comes between);
    - `-28` after `-26` (Omar and Hassan);
    - `-29` after `-28` (Hassan and de Souza-Gomes);
    - `-3` after `-29` (the request on the Special Fund study);
    - `-4` after `-6` (Meijer, Auboin and the amendment);
    - `-7` after 793 (Kawasaki).
   x8's other links stand.
3. x5's parent `cal.1960-08-03.united-nations`: x8's step 3 gives it the `time_range` 09:45Z–11:45Z, the zone Europe/Zurich, and a sentence on the sitting's hours. The close agrees with `-82`.
4. This file does not repeat the `part_of` edit on 793. x5's carries it.
5. x8's held file has an `add-words` on `cal.1960-10-24.africa-2` that goes at the end of the line. This file's goes after "Henderson is visiting the other capitals." They do not overlap.
6. The duplicate flags on the new entries are all distinct acts: `./bib resolve ID --take keep`.

## Waiting for a Sonnet reader (then an Opus audit)

- The Bulletin of Aug. 15, 1960, p. 261: the table of treaty actions.
- The same issue's pages printing releases 414, 415, 416, 417, 420 and 421. The check list marks only 422 "not printed", so the rest are printed somewhere in the issue, on pages not yet read.
- The Bulletin of Oct. 31, 1960, p. 673: the end of Berding's address.
- The rest of the Oct. 31 issue, pp. 673–700, and the left column of p. 701.
- The Bulletin of Aug. 29, 1960, p. 351, where the item on the Brazzaville embassy continues. That item is x8's.

## Left for the owner

- The register row `shanahan` could become Foss Shanahan, the name the tree's own lines use. I left it alone, since it belongs to another reading.
- Miss Seymour has a row with no given name.
