# frus-1961-10-9 (Haiku reader): book-check

Patch: `inbox/2026-12-22-frus-1961-10-9-haiku.yaml` (by: frus-1961-10-9 (Haiku reader), Dec. 22, 2026). Witnesses: `inbox/witnesses/2026-12-22-frus-1961-10-9-haiku.yaml`. People: five rows added to `sources/people.yaml` (myer-rashish, henry-j-m-hubbard, clifton-c-low-a-chee, lloyd-a-searwar, john-hennings).

## Copy and offset

The copy is the series' own text, `sources/frus-text/`, set out in a scratch file of this run (not in the tree). No page offset: each document is cited by volume and number, linked to its address (history.state.gov). Footnotes are read with their documents.

## Pages read

All 26 documents of `notes/frus-reading/1961-10-9.tsv`, each whole with its source note and footnotes: 452 (VII–IX, microfiche supp.); 124 (IX); 260 (XII); 133 (XVII); 53 (XIX); 203 (XXI); 76 and 77 (XXII); 75 (XXIII); 211, 212 and 213 (XXIV); 196 and 197 (I); 86 and 87 (VII); 52 (VIII); 20 (XIII); 194 and 197 (XIV); 106 and 5 (XVI); 54 (XIX); 133 (XX, the Katanga telegram); 51 (XXI); 13 (XXIII). Nothing left unread. Doc 124 prints only Part I of a 40-page report (its own note says so).

## Cites held up (C29)

No calendar entry cited any of the 26 documents (checked by URL across `lists/cal/`). So no cite was checked. Existing entries that tell a unit of these documents are joined, not duplicated (below).

## Dupes and joins (C7, C18)

Run `./bib dupes` on every new entry before its add (STYLE 17 passed).

- `cal.1961-10-26.congo` (Williams's letter, doc 203): the entry already tells it; a `primary` op adds the FRUS cite and the Kitchen note reference.
- `cal.1961-10.cambodia`: already tells the break with Thailand (month only); the Oct. 23 date comes from doc 75 n.1; an `add-words` op adds the day's fact with its FRUS cite. The claim `cal.1961-10-23.cambodia` released.
- `cal.1961-10-10.european-community`: already tells Heath's opening (Oct. 10); an `add-words` op adds the Brussels analysis of Oct. 17 (doc 20 n.1, not read). The claim `cal.1961-10-10.european-community-2` released.
- `cal.1961-10-27.berlin-and-vienna` and `-3`, the Ulbricht and Checkpoint Charlie entries: not the Thompson–Gromyko talk, the Oct. 27 White House meeting or telegram 620; new entries `-2` and `-4`.
- `cal.1961-09-15.yugoslavia` (inbox, frus-1961-10-4-sonnet): the aide-memoire of Sept. 15 is told there; the Sept. 15 claim `cal.1961-09-15.yugoslavia-2` released; no link made, since that entry is not in the tree. To join when it lands: the Oct. 27 Kennan letter's sentence on the aide-memoire (doc 106, the attachment).
- `cal.1961-10-11.yugoslavia-4` and `cal.1961-10-12.yugoslavia-5`: the Oct. 11 and Oct. 12 Yugoslav letters and telegram are in frus-1961-10-4-haiku and -sonnet's inbox; claims released; the Oct. 27 Kennan entry's words on them carry no link, for the same reason.
- `cal.1961-10-26.laos` (MacDonald's letter), `cal.1961-10-26.cambodia-2`, `cal.1961-10-27.vietnam-4`, `cal.1961-10-27.testing`, `cal.1961-10-30.testing`, `cal.1961-10-27.defense`, `cal.1961-10-27.congo-3`, `cal.1961-10-25.latin-america`: told different matters; new entries (`-2`, `-3`, etc.).

## Calendar threads and places

Threads used: trade, foreign-aid, latin-america-british-guiana, iran, afghanistan, congo, china, china-moscow, cambodia, laos, vietnam, testing, defense, european-community, finland, berlin-and-vienna, czechoslovakia, yugoslavia, africa-algeria-morocco (Algeria), thailand. The Pakistan thread is pending (`pending-threads.md`) and is not made: the Pakistan–Afghanistan transit entries are filed under afghanistan. Where the Pakistan thread lands, those entries should move to `also: [pakistan]`.

Times set where the act's own hour is in the record: the Iran Task Force (5 p.m., Washington), the White House meeting of Oct. 27 (5 p.m.). The Oct. 27 telephone call (Kennedy to Macmillan) and the telegram to London carry no hour (the telegram's 9 p.m. is not put in). Day order: `follows:` set where the entries' words show it (Iran Oct. 26 then 27; Laos; testing; Berlin; Congo; Algeria; Vietnam; Afghanistan). A full print of each day's order was not run; the next reader should check it with `./bib show`.

Places: taken from the record where it gives them (Bangkok, Geneva, Moscow, Vientiane, Kabul, Karachi, Prague, Belgrade, London, Tehran); `ok:fields-place` where a city named in the line is not the place of the act (New York, Peking, Bandung, Rawalpindi, Peshawar, Saigon).

## Passed over (C31)

How made: each document read whole, every date its text and notes give checked against the units told; the list is what a document dates that this run did not enter as its own unit.

- Doc 5 n.2: Allison's protests and the Department's telegrams of May and Aug. 1959 (telegrams 100, 541, 545, 549; Department 81, 85). Ground: outside the span (C3).
- Doc 76 n.0: Barnett's covering memorandum of Feb. 21, 1962 to Harvey, filing the paper. Ground: C10, covering paper adding nothing of its own.
- Doc 196 n.2: Bagley's memorandum of Oct. 27 to Nolting, transmitting Taylor's memorandum for the record of Oct. 25. Ground: C10, covering paper. The memorandum itself is told as "To check" in the Oct. 27 Taylor entry.
- Doc 52 n.0: Blouin's memorandum of Oct. 27 distributing the JCS paper. Ground: C10, covering paper; the paper's entry gives the distribution and its date.
- Doc 51: Komer's covering memorandum to Bundy of Oct. 27 ("FYI"). Ground: C10, covering paper; its substance (the sense of urgency) is the memorandum to the President, which the Oct. 27 Algeria entry gives.
- Doc 54 n.1: the Karachi despatch 282 transmitting memoranda of Merchant's Kabul talks. Ground: C9, the memoranda are the records of the talks, told in the talks' entries.

## Leads (C32)

- Doc 20 n.2: the Rusk–Kreisky exchange on association with the EEC (Austria). The date is not given in this copy; the Kreisky reply is not read. Look for the Austrian exchange of 1961 in a source of the series.
- Doc 133 n.2 and text: Embassy Despatch 186 from Tehran (the political situation) and doc 129 (telegram 277 and its Department action), not in the copy.
- Doc 106 (Kennan): the Tito speech at the Belgrade Conference (Sept. 1961) is named as the performance Kennan discusses; the speech's own date is not given beyond the conference. Its entry waits for a source that dates it.
- Doc 106 n.1, n.2: Kohler's letter of Oct. 12 (doc 102) and the President's telegram Dept 434 of Oct. 11 (doc 101): in the frus-1961-10-4 readers' inboxes; to be joined there.
- Doc 124: Parts II–VII of the report (introduction, opportunities for self-help, flexibility, obstacles, measures, hazards), not in the copy; RG 286, AID Administrator Files, FRC 65 A 481.
- Doc 213 n.2–n.6: Vientiane telegrams 631 and 632 (Oct. 26) and Department telegrams 287, 322, 371 (Laos): not in the copy.
- Doc 197 n.2: memoranda of Kohler's talks with Grewe, Alphand and Hood after the Oct. 27 meeting (762.00/10–2761); Lemnitzer's two pages of notes (NDU, Lemnitzer Papers, box 29).
- Doc 194 n.3: Moscow telegram 1379, Gromyko's statement of Oct. 27 (762.0221/10–2761).
- Doc 194 n.5 (Thompson's telegram 1386): its four alternatives are given in the Oct. 27 entry from the note; the telegram itself is not read.
- Doc 196 n.2 and doc 197: Saigon telegram 536 (doc 190), not in the copy.
- Doc 86 n.2: Foster's memorandum of Oct. 26 to Kennedy (Kennedy Library, NSF, Subjects, Nuclear Weapons Testing 10/16–29/61); Farley's memorandum of Oct. 25 (700.5611/10–1661).
- Doc 76 n.0: Harriman's memorandum of Dec. 11, 1961 (611.93/12–1161); Barnett's memorandum of Jan. 4, 1962 to Ball.
- Doc 77: the Vietnam discussion at the 493d NSC meeting (FRUS 1961–63, I, pp. 607–610), not read here.
- Doc 54 n.1–n.2: Kabul telegrams 314, 317, 318 (the three talks, Oct. 24, 25, 28) and Karachi telegrams 737, 738 (Oct. 21), 768 (Oct. 26), and despatch 281: not in the copy; the talks' days are "Check:".
- Doc 13 n.1 and n.2: Young's New Program memorandum to the Thai Prime Minister of July 28 (doc 414), not in the copy; the entry `cal.1961-07-28.thailand-2` tells its date and that its text is not here.
- Doc 75 n.0 and the Cambodian break: the Thai-side documentation (651H.92) in the Department's files, not read.
- Doc 203 appendix (the Congo routes, n.1): not printed in the copy.

## People

Persons tagged: keys from the FRUS editors' lists or the register, checked by patch-check. Five register rows added (above). `Names:` lines follow the tags.

## Witnesses

Each FRUS document read is one row (its print; the archival file in its note as `where`, `open: not held`). The roots (Central Files, Kennedy Library, Johnson Library, RG 286, RG 330, Taylor Papers, the NDU) are not held in the series.
