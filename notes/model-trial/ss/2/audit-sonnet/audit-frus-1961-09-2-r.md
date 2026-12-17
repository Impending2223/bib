# Audit: inbox/2026-12-16-frus-1961-09-2-r.yaml (FRUS documents of Sept. 6-8, 1961)

Auditor, Dec. 17, 2026. Reader's patch of 134 new entries plus 3 additive ops; read against the 28 documents of `notes/frus-reading/1961-09-2.tsv` in `sources/frus-text/1961-09.json.xz` (all 28 opened, each whole with its footnotes). Tokens: about 190,000. Pages opened: 28 documents, no others.

## Method

Every op against its document. `./bib dupes` on the patch: the high pairs are against the Laos, Berlin, Cuba and testing entries already in the tree (cal.1961-09-07.china-leadership-7, cal.1961-09.laos, cal.1961-09-05.testing, cal.1961-09-03.testing and the like); each is a distinct act, none a duplicate. Tags, places and times checked on every entry, not one in five, because two faults turned up in the first pass.

## Faults found, by kind

C14 (time not the act's): 2. cal.1961-09-07.laos-3 and cal.1961-09-08.congo carried the telegram's dispatch hour as the hour of a discussion and a talk; the time is struck and the entries tagged `ok:fields-time`, the hour left in `n`.

C25 (a cite stands for more than it says): 5. cal.1961-09-07.testing-3 gave Caccia's covering note (doc. 68 n.2), which describes Macmillan's Sept. 5 letter, as the content of his Sept. 7 message; moved to cal.1961-09-05.testing-2, and testing-3 now says only what doc. 68 shows. cal.1961-08-28.europe-and-the-alliance-britain said what Macmillan's letter was "on"; the text says only that Kennedy called it thoughtful. cal.1961-08-27.europe-and-the-alliance-britain and cal.1961-08-26.china restated Kennedy's description as the fact; reworded to say so. cal.1961-04-27.latin-america and cal.1961-08-22.latin-america-3 gave the Embassy at Rio as sender and Rio as place of telegram 1499 and despatch 140; telegram 713 does not say who sent them (an Embassy telegram of that number by April is implausible). Sender and place struck, with a Check.

C12 (tags): 3. name:hammarskjold-dag on cal.1961-09-08.congo-2 (the text does not name the Secretary-General; Check kept). cal.1961-09-08.indonesia named Burgess in `c` with "Names: Burgess is not tagged": row `david-s-burgess` added to `sources/people.yaml`, tagged, Names sentence mended. cal.1961-09-07.philippines (Romulo's plea) tagged Garcia, who is not in its line; he now has his own entry.

C8 (substance): 6. cal.1961-09-01.trade named a meeting of "complete agreement on further procedure" without the procedure: the 50,000 tons, the waiver for 10,000, the London talks, the price too high (doc. 343 para. 1-4). cal.1961-09-07.berlin-and-vienna-3 lacked Thompson's own part of the talk with Gromyko. cal.1961-09-08.testing-3 lacked paras. 4-5 of Taylor's memorandum (the JCS paper and the stockpile knowledge). cal.1961-09-08.latin-america lacked the Embassy's advice that no new commitment should be expected and that the debate on Mariani's implication be avoided. cal.1961-09-08.indonesia lacked the second ICA remark. cal.1961-06.africa fused Abdirascid's talks (a named person) with the Bloc's promises of aid, which are a separate act. Mended in place.

C14 (order): 3 `follows` links added: cal.1961-09-06.defense-soviet-forces after the request (-2); cal.1961-09-06.cuba after the meeting it reports (cuba-2); cal.1961-09-07.testing after the USIB approval (testing-2). The reader did not run `day_order.py`; the other pairs of Sept. 6-8 were read from the documents' own words, and no further order is shown (the Sept. 8 Ball initialing and the meeting; the By-Sept. 8 Congo reports and the talk).

C9 / C31 (passed over on a ground that is not one): 1. The Second International Tin Agreement signed in London Sept. 1, 1960 was passed over as "outside the span". The span begins Jan. 1, 1960. Entered as cal.1960-09-01.trade-2; the book-check row is mended.

C1 / C5 (dated acts, conditions and words in the documents that were never entered, against the reader's claim that every dated act is entered or cited): 30 entries added.
- Iran Task Force (doc. 105): Talbot's visit to Iran; Hansen's eight hours there; the White House memorandum of Aug. 7; the Department's letter of Aug. 11; the Embassy's reply of Aug. 27; Bowling's memorandum of Sept. 6 with the ad hoc group report; the show of force on 30 Tir; Amini's replacement of the Central Bank's chief; Amini's muzzling of Arsenjani; the German aid protocol; and a sixth part of the sitting for the discussion the five parts did not reach (Komer, Thurston, Hansen, Bennett, Spain, Stoops, Lardner, Polk).
- Brazil (doc. 214): the letter and memorandum to the IMF; the thesis of Communists and others that the United States was behind the military movement; the parliamentary form in effect.
- Cuba (doc. 259): the Council's broadening of its base. Philippines (doc. 360): Romulo's assurance to Garcia.
- Thailand and Laos (doc. 176): Russian pressure on Thailand; Thai pressure for joint activities; South Vietnam and Phoumi cooperating; Sarit's and Thanat's remarks on infiltration (one entry each); the Thai view of a French military mission. Geneva: the debate on the ICC's powers (doc. 177).
- Somalia (doc. 274): Ethiopian incursions; the Cabinet crisis; the Italian Parliament's adjournment; the tripartite aid agreed in principle late in 1960; the UK-Italian talks; the Bloc's June promises.
- Tin: the signing, above.

C11 (prose): 1. "the Embassy asks to ask the new officials" in cal.1961-09-08.latin-america, reworded.

Counts: C14 2 (time) + 3 (order); C25 5; C12 3; C8 6; C9 1; C1/C5 30 entries added to cover 29 acts of the documents and one split. Entries checked against the page: 134 of 134; ops 137 of 137.

## Held up

The Congo, Pakistan-Afghanistan, NRP, SNIE, Chiang, NSAM 91 and 92, Korea NIE, tin, Kaunda, Gromyko, Rio and Bangkok entries match their pages in date, hour, figures and names. The UTC hours (8 p.m. New York = 00:00Z next day, and so on) check against `zoneinfo`; 5 p.m. Moscow and Bangkok, 6 p.m. Rio and 7 p.m. Léopoldville agree. The Check on the Aug. 23/24 date of the Congolese ordinance and the Aug. 26/27 date of Macmillan's statement are kept as the reader left them.

## Disregarded under C1

The reader's report disregarded the "entries that may record it" column; so do I. The reader's ground "outside the span" for the Sept. 1, 1960 signing is not a ground (C3 gives Jan. 1, 1960).

## Pages left unread for the next batch

None unread in this list. Leads for a reader: FRUS XVII docs. 94, 97, 102 (the Iran papers of Aug. 7, Aug. 11, Aug. 27); XII docs. 253-254 (British Guiana cables, the reader's lead); XIV doc. 138 (Deptel 660); the Sept. 9 Kennedy-Macmillan statement.
