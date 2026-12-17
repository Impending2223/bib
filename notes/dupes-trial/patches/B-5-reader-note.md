# FRUS 1961-63 documents of Mar. 21-25, 1961, fifth list (`notes/frus-reading/1961-03-5.tsv`): reading note

Reader, Dec. 17, 2026. Patch `inbox/2026-12-17-frus-1961-03-5.yaml`: 180 new entries and 25 other ops (10 `check`, 5 `primary`, 5 `add-words`, 3 `names`, 1 `to-check`, 1 `follows`, 1 `place-key`); patch-check 0 errors, the warnings all "duplicate?" or "one event?" flags between distinct acts of one thread and day, and the parts of one record. Witnesses `inbox/witnesses/2026-12-17-frus-1961-03-5.yaml` (79 rows: the 32 documents read, the records they cite not read). New people rows in `sources/people.yaml`: `frank-bender`, `guillermo-salazar`, `sergio-rojas-santamaria`, `bernardo-rueda-osorio`, `taieb-sahbani`.

## The copy

The series' own `sources/frus-text/1961-03.json.xz` (documents keyed `frus:frus1961-63vNN/dNNN`; no page offset: a FRUS document is cited by volume and document number, with the paragraph or note), with the source note and footnotes of each document.

## Read

All 32 documents whole, each footnote included. None was cited in `lists/cal` as a record of what it reports before (`./bib find` and `./bib ledger find` on the days and the volumes). Records the footnotes name were not read; each is a witness row with `read: false` and a lead.

## Cites held up (C29)

No cite of these documents existed. Cites of the tree that the documents bear on, and what was done: the Mar. 22 Cuba working group (X, doc. 71): `primary`, `add-words` and a Check on `cal.1961-03-22.cuba`; Miró Cardona's elation (X, doc. 70): `add-words` on `cal.1961-03-20.cuba`; Webb's presentation (XXV, doc. 359): `add-words` and a Check on `cal.1961-03-22.space`; the Mar. 21 White House meeting (XXIV, doc. 38 "decisions" against "No decision"): a Check and a `follows` on `cal.1961-03-21.laos`; Harriman and Souvanna Phouma (XXIV, doc. 37 n.2 puts the memorandum at Mar. 22, Kaplan has Mar. 21): `primary` and a Check on `cal.1961-03-21.laos-4`; telegram 624 (XXIII, doc. 398 n.3, dated Nov. 3) against `cal.1960-11-02.thailand`: a Check; the Sept. 27 and Dec. 19, 1960 Macmillan contacts: a To check and a Check; the Berlin report (XIII): `primary` and `add-words` on `cal.1961-03-30.berlin-and-vienna`; the Korean elections and Chang's confirmation (XXII, doc. 206): `primary` and Checks on `cal.1960-07-29.korea` (the seat count: 174 here, 177 there) and `cal.1960-08-19.japan-and-korea`; Ayub's review of the Naim talks and of Bajaur (XIX, doc. 11): Checks on `cal.1960-01-11.south-asia` and `cal.1960-09-23.south-asia-5`.

## Entered

180 entries: Congo (32: Dayal and Hammarskjöld, the Mar. 22 meeting of the three Western representatives in parts, telegrams 2573, 2580, 2022, 2071, the Mar. 24 exchanges, Seven Seas Airlines and the transportation order), South Asia (28: Harriman and Ayub in parts, Harriman and Nehru in parts, the Afghan build-up, Kennedy's letter to Nehru), Latin America (24: Brazil and Quadros, British Guiana in parts, Haiti, Colombia), Cuba (16: the checklist, the working group's tasks in parts, Lamberty's memorandum, Lemnitzer's CM-154-61), Korea (15: SNIE 42-61 in parts), foreign aid (12: the Marshall study, the DAG talks in Bonn and London), Laos (7), Yugoslavia (7: Kennan's farewell call in parts), United Nations (6), the European Community (6), Britain (5), trade (5), the Middle East (4), Berlin (4), Thailand (3), the Soviet Union (3), and one each for space, the Dominican Republic and the transition. Loose dates are set with `at:`; times are set where the record gives the act's own (Harriman and Ayub at 11:30 a.m. Karachi; the noon and 5:00 and 7:10 p.m. Cleveland-Martin-Bowles calls); a telegram's own stamp is not the act's hour, so the entries it reports carry `ok:fields-time`.

## Passed over (C9, C10, outside the span, or already entered)

Rows by ground (C31).

| Item | Ground |
|---|---|
| The covering memorandum Battle to Dungan (Lamberty paper, IX) | covering paper with no content of its own (C9) |
| The Dec. 1960 Moscow conference and Khrushchev's speech of Jan. 6, 1961, named in a footnote | already in the calendar (`cal.1960-12-01...`, `cal.1961-01-06...`); the footnote gives only Pravda dates |
| The Feb. 10-11 Six Heads of Government meeting | already in the calendar |
| The Mar. 22 foreign-aid message | already in the calendar |
| The Sept. 27, 1960 Eisenhower-Macmillan meeting, the Oct. 28, Nov. 2 and Nov. 3, 1960 Thailand telegrams | already in the calendar; Checks and a To check added, no second entry |
| Chinese events | none in these documents |
| Items outside the span | none (1960 events are inside it) |

"Only referred to" is no ground.

## Leads (C32)

The telegrams and despatches the footnotes name, not read (each a witness row); the Pravda dates of the Moscow conference and the Jan. 6 speech (typed 1961 and 1962 in the footnote); the first names of Weiss, Marshall, Hughes and Newman (VII-IX supp. 371), Boonchoo, FitzGerald and Dumontet; the second Bowles-Cleveland report of Mar. 29; the DAG meeting "March 18-30" against the Bonn telegram's Mar. 27 (doc. 380 n.6); the Galbraith hearing of Mar. 24 against the announcement of Mar. 29; the text of Eisenhower's Nov. 1960 letter to Sarit; Kennan's "yesterday" call (doc. 89), which dates it Mar. 21.

## Pairs settled

`./bib dupes` on the whole patch: the pairs scoring 4 or over with the tree and with the patch's own entries (several hundred, almost all one thread on one day). Merged into the tree's entries, as ops, with the entry dropped from the patch and its ledger claim released: Harriman and Souvanna Phouma (XXIV, doc. 37) into `cal.1961-03-21.laos-4` (`primary` and the Check on the day); the July 1960 Korean elections (XXII, doc. 206) into `cal.1960-07-29.korea` (`primary`, Check on 174 and 177); Chang's confirmation into `cal.1960-08-19.japan-and-korea` (`primary`, `add-words` for Kim Toyon's rejection, Check); Ayub's talks with Naim in Jan. 1960 into `cal.1960-01-11.south-asia` (Check); the Bajaur operations as Ayub recounts them into `cal.1960-09-23.south-asia-5` (Check). Kept, `cal.1960-08.korea`, as the break of Kim's faction and the divisions, a later act (`at: after 1960-08-19`).

Kept as distinct, with reasons:
- `cal.1961-03-21.laos-6`, `-7`, `-8`, `thailand`, `-2` against `cal.1961-03-21.laos` and `-4`: the instructions to Harriman, the telegram to Vientiane on what was decided, the briefing of the ambassadors and the telegram to Bangkok are other acts than the White House meeting and Harriman's talk.
- `cal.1961-03-22.cuba-bay-of-pigs-2` to `-6` against `cal.1961-03-20.cuba`: Lamberty's memorandum of Mar. 22, one act per complaint (C7), not the Revolutionary Council's formation.
- `cal.1961-03-24.united-nations` and its parts against `cal.1961-03-23.soviet-union`: Stevenson's lunch with Gromyko against Bohlen's telegram.
- `cal.1961-03-30.berlin-and-vienna-2` against `cal.1961-03-30.berlin-and-vienna`: Bundy's request for a streamlined version against McGhee's paper.
- `cal.1961-03-22.foreign-aid-7` (Galbraith) against `cal.1961-03.foreign-aid-3` (Williams on Tunisia): other papers.
- `cal.1961-03-20.congo-2` to `-4`, `cal.1961-03-22.congo` and its parts, `congo-5` to `-13` against `cal.1961-03.congo`, `cal.1961-03-21.congo`, `cal.1961-03-22.laos-2`: Dayal's term, Stevenson's talk, the Mar. 22 meeting and its parts, and each telegram are separate acts.
- The entries of one sitting or one record with `part_of` (Harriman and Ayub, Harriman and Nehru, the Mar. 22 Congo meeting, the Cuba working group, the Kennan call, the Gromyko lunch, the Bonn talks, Colombia): parts of one act, each its own fact (C7).
- The SNIE 42-61 Korean entries (`cal.1961-03-21.korea` to `-11`) and SNIE 87.2-61 British Guiana entries (`latin-america-4` to `-8`): one finding each, on one record.

Day order: `follows` is set where the words show it (Cleveland's calls of Mar. 29, the Soviet censorship, the State and USIA statements, Kennan's reporter after the call, Congo replies); no other order is shown, and likelihood and the printed order are not used.
