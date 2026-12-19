# Audit: inbox/2026-12-16-frus-1961-09-5-w.yaml

Auditor: Claude (auditor), 2026-12-17. The patch: the reader's 25 FRUS documents of Sept. 15–16, 1961 (`notes/frus-reading/1961-09-5.tsv`), with the reader's note `notes/book-checks/frus-1961-09-5-w.md` and report `notes/book-checks/report-frus-1961-09-5-w.md`. All 25 documents were read again from `sources/frus-text/1961-09.json.xz`, each with its source note and footnotes. Mended in place; `./bib patch-check` gives 0 errors (the warnings are "one event?" and "duplicate?" flags among the patch's own entries and their days, and the tree's loose-dated entries; each flagged pair was read and is a different act).

Ops checked: 155 (143 adds; 4 `primary`, 3 `add-words`, 3 `check`, 2 `to-check`). The mended patch has 183 ops: 167 adds, 3 `primary`, 5 `add-words`, 4 `check`, 3 `to-check`, 1 `names`. Script-set tags, places and threads: the one-in-five spot check found more than two faults, so all were checked (below, C12 and C14).

## Faults by kind

### C25: the line says what the record does not (8)

- `cal.1961-09-15.congo-8` (XX 110 and n.4): the reader had Welensky as the pilot. The page: Rusk takes a dim view of Welensky's position; the pilot of the plane is a Rhodesian. Corrected; the cite moved from n.2 to n.4 (Bernau's notes, on the instructions).
- `cal.1961-09-16.congo-16` (XX 115): the jubilation was given to Adoula; Gullion's telegram gives it to Hammarskjöld ("careful Scandinavian calm"). Corrected.
- `cal.1961-09-15.congo-11` (XX 112): the draft's content was taken from Hammarskjöld's talk with Gullion (XX 115). The line cut to the draft; the talk is the new part `cal.1961-09-16.congo-19`.
- `cal.1961-09-15.congo-15` (XX 110): a phrase not on the page struck.
- `cal.1961-09-16.africa-2` (XXI 385): "adverse in the extreme" is Williams's judgment, not the Department's. Attribution fixed.
- `cal.1961-09-15.cuba` (X 263): "American governments" corrected to "Latin American governments".
- `cal.1961-09-15.laos-12` (XXIV 182): wording not on the page struck.
- `cal.1961-09-15.berlin-and-vienna-4` (XIV 151): rewritten in the page's terms, with a Check on the reading.

### C7: one event, one entry (3)

- `cal.1961-09-15.laos-13` duplicated the tree's `cal.1961-09-15.laos`: XXIV 183 is the same Rostow memorandum as FRUS 1961–63, I, doc. 131, which the tree entry already cites. The add struck and its ledger claim dropped (`./bib ledger drop`). Its substance goes in by `add-words` and `names` on `cal.1961-09-15.laos`; the `primary` there now notes the memorandum is printed twice. The witness file gives the copy I 131.
- `cal.1961-09-15.latin-america-panama-2` (XII 397): Bromley Smith's memorandum on NSAM 95 is its own act. Taken out into `cal.1961-09-15.latin-america-panama-3`.
- `cal.1961-09-28.vietnam` (I 132): the line held both Thompson's ideas and the Department's telegram 351. The telegram is split out into `cal.1961-09-28.vietnam-3`, which follows the first.

### C6: loose dates (2)

- `cal.1961-09-07.vietnam` (I 132): set to "By Sept. 7", with "Check: the day".
- `cal.1961-09-28.vietnam` (I 132): reworded to Thompson's ideas, "By Sept. 28".

### C8: a record's form and number in the line (6)

Moved to the cite: `cal.1961-09-14.congo-5` (XX 110); `cal.1961-09-16.congo-9` (XX 115); `cal.1962-01-19.congo` (XX 116); `cal.1961-10-09.indonesia` (XXIII 193); `cal.1961-09-12.laos` (XXIV 182); `cal.1961-07-20.yugoslavia` (XVI 97).

### C20: the primary record (1)

The `primary` on `cal.1961-08-17.testing` struck: Komer's memorandum (VII 72) is not the record of the ruling. Its `add-words` text now cites the body ("The President ruled on August 17"). A `to-check` gives VII 56.

### C24: "To check:" naming a work not cited by a source (3)

Struck from `cal.1961-09-16.africa-6` (XXI 385), `cal.1961-09-16.south-asia-6` (XIX 43) and `cal.1961-09-18.europe-and-the-alliance` (XIII 113).

### C26: the note and the record (1)

`cal.1961-09-15.congo-8`: the cite gave n.2 for what n.4 says (above, C25).

### C12: tags and names (26)

Tagged and named, each person in `c`:
- Arango, in the Panama and Dominican Republic entries of XII 396 (new register row `arango`, apart from `sanchez-arango-aureliano`).
- Kasterer (`cal.1961-09-15.berlin-and-vienna-6`, XIV 151; new row).
- Dibelius (`-11`, XIV 152; the register's `dibelius-otto-friedrich-karl`).
- Wieschhoff, Hammarskjöld, Linner and Fredericks (`cal.1961-09-15.congo-2`, XX 109; `fredericks-j-wayne`).
- O'Brien (`obrien-conor-cruise`) in `cal.1961-09-15.congo-4`, `-5`, `-8`, `cal.1961-09-16.congo-8` and `cal.1961-09-15.congo-14`.
- Tombelaine (`cal.1961-09-16.congo-8`, XX 114; new row).
- Welensky (`cal.1961-09-15.congo-8`; `welensky-roy`).
- Fanfani, Sulzberger and the De Staercke clause (`cal.1961-09-15.berlin-and-vienna-12`, XX 111).
- Djerdja (`cal.1961-09-15.yugoslavia-2`, XVI 97; new row).
- Persons tagged with a "Check: whether ... tagged so": Dean (`cal.1961-09-16.testing`), Jones (`cal.1961-09-14.indonesia-2`, XXIII 191), Robert Johnson (`cal.1961-09-18.laos`, XXIV 183).
- Souvanna Phouma, Harriman and Brown (`cal.1961-09-15.laos-6`, XXIV 182); Souvanna Phouma and Addis (`-3`).
- Louw (`cal.1961-09-16.africa`, XXI 385).

Names and tags struck where the person is not in `c`: `cal.1961-09-19.testing`, `cal.1961-09-20.testing-2` (Nitze), `cal.1961-09-16.africa-7` (Satterthwaite), `cal.1961-09-15.congo-11` and `cal.1961-09-16.congo-8` (the drafters), `cal.1961-09-15.vietnam` (Rostow).

### C14: the place, the time and the order (19)

- "Check: the place" struck where the dateline gives Washington: `cal.1961-09-15.testing-5` (VII 72), `cal.1961-09-16.south-asia` (XIX 43), `cal.1961-09-16.africa-7` (XXI 385).
- `cal.1961-09-16.congo-4` (XX 113): `time_range` corrected to the night of Sept. 15–16 (04:00Z–10:00Z).
- `cal.1961-09-16.congo-5` (XX 113): `time_range` 10:00Z–13:00Z; `ok:fields-time` struck.
- `cal.1961-09-14.indonesia-3` (XXIII 191): "Check: the place" added.
- `cal.1961-09-15.congo-15` (XX 110): "an hour", not on the page, struck.
- `follows` missing, each added with its basis: `cal.1961-09-15.berlin-and-vienna-6` after `-2`; `cal.1961-09-15.congo-2` after `-3`; `cal.1961-09-15.congo-10` after `-9`; `cal.1961-09-16.congo-4` after `-3`; `-5` after `-3` and `-6` after `-5`, each with "The order: after ..., the printed order (FRUS 1961–63, XX, doc. 113)"; `-7` after `congo`; `-8` after `-7`; `-12` after `-11`; `-15` after `-9` and `-10`; `-16` after `-13`; `cal.1961-09-16.indonesia-4` after `-3`.

### C17: what the cites give of the entry's own act, missing from the line (20)

- `cal.1961-09-15.testing-2` (VII 72): the content of the memorandum's last two pages.
- `cal.1961-09-15.berlin-and-vienna-2`, `-3`, `-7`, `-8`, `-9` (XIV 151, 152); `cal.1961-09-16.berlin-and-vienna-3` (XIII 113).
- `cal.1961-09-15.congo-9` (XX 111): the clear record; the mercenaries. `cal.1961-09-15.congo-5` (XX 109). `cal.1961-09-18.congo-4` (XX 116).
- `cal.1961-09-15.laos-3` (XXIV 182); `cal.1961-09-16.laos` wording.
- `cal.1961-09-14.indonesia` (XXIII 191): the businessmen. `cal.1961-09-14.indonesia-3`: Luns.
- `cal.1961-09-15.yugoslavia-2` and `cal.1961-06.yugoslavia` (XVI 97).
- `cal.1961-09-16.south-asia-2` (XIX 43) wording.
- `cal.1961-09-20.testing-2` (VII 72 n.6): a Check whether this is the Joint Chiefs' paper of `cal.1961-09.testing` (Poole). A `check` op on the tree's `cal.1961-09.testing` asks the same from its side.
- `cal.1960-12-14.africa` (tree): `add-words` from XXIII 192, "The Netherlands and New Zealand vote for it."

## Counts

C25 8; C7 3; C6 2; C8 6; C20 1; C24 3; C26 1; C12 26; C14 19; C17 20. In all, 89 faults.

## New entries (25)

The reader's "Passed over" rows: the three rows outside the span (1955, 1958, 1959) stand. The two covering papers (XII 396 n.2, Battle to Goodwin; VII 72 n.6, Nitze to McNamara) stand on C9. The third C9 row gave as its ground "folded into the NSAM's entry", which C9 does not allow: Bromley Smith's memorandum is entered, `cal.1961-09-15.latin-america-panama-3` (XII 397).

The reader's lead "the McNamara draft memorandum: its day is in no source" is wrong: VII 72 n.6 has it before Nitze's transmittal of Sept. 20, so C6 dates it "By Sept. 20". Entered, `cal.1961-09-20.testing-3`.

Items the reader missed, now entries (by document):

- I 132: `cal.1961-09-28.vietnam-3` (telegram 351; split, above).
- VII 72: `cal.1961-09-15.testing-6` (Nitze and perhaps Gilpatric against the two Foster proposals; to-check Schlesinger, *A Thousand Days*, 484–85).
- X 263: `cal.1961-04.cuba-5` (Kubitschek in Europe at the time of the invasion), `cal.1961.latin-america` (Quadros, Guevara's decoration, the military's reluctance).
- XII 396: `cal.1961-09-15.latin-america-dominican-republic-2` (the OAS subcommittee's visit, Arango in it).
- XIV 151: `cal.1961-09-15.berlin-and-vienna-13` (Soviet broadsides mailed across the United States).
- XX 109: `cal.1961-09-14.congo-10` (Kamina), `cal.1961-09-15.congo-12` (Kibwe reappears), `-13` (the Jadotville attack led by two Belgians), `-14` (Tshombe and O'Brien expected to meet at 6 p.m.), `-16` (the U.N. in the Stanleyville camp; Gizenga).
- XX 110: `cal.1961-09-15.congo-15` (Katanga radio's announcement), `cal.1961-09-13.congo-6` (Hammarskjöld at Accra reads the Reuters report; with XX 115).
- XX 111: `cal.1961-09-14.congo-11` (the Belgian Consulate in Léopoldville being closed), `-12` (Hammarskjöld's assurances to Spaak).
- XX 113: `cal.1961-09-16.congo-17` (Irish troops surrounded at Jadotville), `-18` (Kamina and Elisabethville under attack; napalm).
- XX 115: `cal.1961-09-16.congo-19` (part of `-15`: what Hammarskjöld would put to Tshombe).
- XXI 385: `cal.1961-09-16.africa-8` (State and Defense agree on the aircraft sales).
- XXIII 191: `cal.1961-09-14.indonesia-4` (the Dutch consider a U.N. commission, by Sukarno's account), `-5` (Luns already in the United States).
- XIX 43: `cal.1961-09-16.south-asia-7` (State drafts the presidential letter to Zahir).
- XXIV 183: `cal.1961-09-15.cambodia` (Cambodia announces an engagement with Viet Minh forces).

Every new id claimed in the ledger; the struck `cal.1961-09-15.laos-13` released. `./bib dupes` on the patch: each high-ranked pair with a tree entry was read (`cal.1961-09-16.congo-19` and `cal.1961-09-18.congo`, the crash; `cal.1961.latin-america` and the Punta del Este entries of Aug. 1961; `cal.1961-04.cuba-5` and the April Cuba entries; `cal.1961-09-15.cambodia` and `cal.1961-09-15.laos`); all are different acts. `./bib find` gives no tree entry on Guevara's decoration or Kubitschek in Europe.

## Passed over (C31), each row outside the span

- XXIII 191, 1958: Sukarno on the "US-supported rebellion": outside the span.

## Pages opened

The 25 documents of the reading list, each whole with its notes; and FRUS 1961–63, I, doc. 131, to compare with XXIV 183. Docs 46, 56, 188 and 384 belong to other readers' lists and were not opened; they are only cited in the notes.

## Pages for a new reader

None: the reader read all 25 documents.

## Leads

- O'Brien, *To Katanga and Back*: no card yet.
- Telegrams 774, 405, 444 and Polto 281 (cited by XX 109–115); *American Foreign Policy: Current Documents, 1961*, p. 832.

## Remarks

- The witness registry (C30): the telegrams and papers that the footnotes cite are given only as "To check:" lines, not as witness rows. Not mended here; for the registry's keeper.
- The register: new rows `arango`, `kasterer`, `tombelaine`, `djerdja` in `sources/people.yaml`.
- Tokens: about 400,000 (two contexts).
- Under C1, nothing in the assignment was disregarded.
