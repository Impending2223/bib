# Name tags, sweep 1 (calendar entries dated Jan.–Mar. 1960), Dec. 3, 2026

Patch: `inbox/2026-12-03-name-tags-1.yaml`. List: `notes/names/sweep-1.tsv` (305 rows, 266 entries). Owner's words, Dec. 3, 2026 (ruling 130): "Can't we just give everyone with a name tag a name entry?" Disregarded: nothing; R0 governed.

## Counts

- The script's prefilled ops: 131 ops, 143 tags. Kept: 118 tags (117 as written; one, John Foster Dulles beside Allen Dulles in cal.1960-03-19.cuba-4, kept as the tag the entry already had). Corrected: 3 (Jones in cal.1960-01-19.africa-wheelus, John W. Jones, the Ambassador to Libya, for G. Lewis Jones; Naim in cal.1960-03-14.south-asia-3, `naim-sardar-mohammad` for `naim-mohammad-aziz`; Pella in cal.1960-01-26.united-nations-5, `pella-giuseppe` for `pella-guiseppe`); the surname written corrected in cal.1960-03-10.cuba ("Castro" for "Castro Ruz"). Dropped: 22.
- Tags added beyond the prefilled ones: 56 (in 141 entries with a `names` op in all). Names ops in the patch: 151. Edits (`kind: correct`): 7.
- Register rows added at the end of `sources/people.yaml`: 20: `sounthone`, `weary-wilson`, `fred-clarke`, `monireth`, `john-griffin`, `zhao-yuan`, `marcos-diaz-lanz`, `eugenia-alvarez-martinez`, `brohi`, `vilma-espin`, `israel-castellanos`, `wollmar`, `taboada`, `d-hers`, `ruda`, `amoedo`, `norman-armour-jr`, `molly-flynn`, `bruskin`, `james-e-walsh`.
- Lines added to `sources/name-forms.yaml`: 2: `Germán Vergara Donoso: [Vergara Donoso]` (the entry's "Names:" line writes the surname alone); `James E. Walsh: [Bishop Walsh]` (the line writes "Bishop Walsh").

## Ops dropped (the line does not name the person, or names a thing called after him)

- cal.1960-01-07.laos, Souvannavong (Ourot R.): the line's Souvannavong is Oudong, already tagged.
- cal.1960-01-07.soviet-union-leadership, `rodionov-georgiyi`: a Soviet foreign-ministry man in FRUS; the Rodionov of the line is the Kazakh second secretary (see below).
- Castro, Fidel, where the line names only "anti-Castro" or "Cuba, Castro, and Communism" (a title) or Raúl Castro: cal.1960-01-11.cuba-4, cal.1960-02-02.cuba-4, cal.1960-02-20.cuba-2, cal.1960-03-07.cuba, cal.1960-03-09.cuba-2.
- cal.1960-01-19.middle-east, Haikal (Yusuf): the line's Haikal is Mohamed Hassanein Heikal, the editor; tagged `heikal-mohamed-hasanayn` (a name entry, no other calendar entry tags him yet).
- cal.1960-01-20.cuba-5, Díaz Lanz (Pedro Luis): the letter went to Marcos Díaz Lanz, his brother; register row `marcos-diaz-lanz`. (cal.1960-02-24.cuba-4 names Pedro Luis's leaflet flight: kept there.)
- Johnston (Eric A.) in cal.1960-01-20.middle-east-2 and cal.1960-01-28.middle-east, "the Johnston Plan" and "the Johnston mission's engineer"; Morse (cal.1960-02-23.latin-america-2, "the Morse Amendment"); Mansfield (cal.1960-02-29.foreign-aid, "the Mansfield Amendment"); Norstad (cal.1960-03-17.berlin-and-vienna, "the Norstad Plan"); Johnson (cal.1960-03-25.europe-and-the-alliance-2, "the Johnson Act"): a thing called after a person, no act of his (the reader's brief: not a namesake, not a name in a title; applied by analogy).
- cal.1960-01-26.united-nations-5, `pella-guiseppe`: a misspelled form of Pella; the entry takes `pella-giuseppe`.
- cal.1960-02-01.cuba-6, Da Cunha (Leitão): the entry tags `leitao-da-cunha-vasco`, the same man.
- cal.1960-02-04.berlin-and-vienna-4, Black (Eugene R.): the line names no person (Lightner is in the note only).
- The President: cal.1960-02-19.berlin-and-vienna-3 (named as the man the British may speak to), cal.1960-03-22.testing-8 (the Legal Adviser's finding, not his act); the President is tagged where the entry is his act (the reader's brief, `tags`).
- cal.1960-03-19.cuba-4, John Foster Dulles; the Dulles of the call is Allen, tagged.
- cal.1960-03-23.europe-and-the-alliance-3, White (Ivan B.): the line does not name him.
- cal.1960-03-25.europe-and-the-alliance-4, `haakon-vii`: the "VII" of a FRUS citation; the "Names:" line had run on into the note, and is restored by an edit.

## FRUS rows not tagged

Rows of the first kind (the FRUS list gives a person of the surname; the line names another man):

- Musa Nasser (Jordan), 14 rows: the line is about Gamal Abdel Nasser.
- John Foster Dulles, 18 rows: the line's Dulles is Allen W. Dulles, tagged.
- Milton S. Eisenhower, 14 rows; John S. D. Eisenhower (cal.1960-03-10.testing-2, -3, -4, cal.1960-03-29.transition-and-staff-nsc: a note-taker, not named in the line); B. K. Nehru, 6 rows; Earl E. T. Smith, 4 rows; George O. Gray, 3 rows; Marselis C. Parsons, Findley Burns, John C. Hill Jr. where the line has Robert C. Hill (cal.1960-01-24.cuba, cal.1960-01-26.cuba-2), Thomas F. Hickey where the line has the tagged `hickey-john-j` (see below), John O. Bell, Robert A. Brand, Fisher Howe, Wayne Morse, Eric Johnston.
- The same man under a second name entry, where the entry already tags him: Selwyn Lloyd (`lloyd-john-selwyn-brooke`, 15 rows), William David Ormsby Gore (`ormsby-gore-william-david`, 9), Mohammad Aziz Naim (`naim-mohammad-aziz`, 7 rows; he is Sardar Mohammad Naim), Guiseppe Pella (9 rows), Andrei Andreevich Smirnov, Jonkheer J. L. R. Huydecoper, S. E. Rae (cal.1960-03-16.united-nations), Leitao da Cunha. They want a join in `sources/frus-joins.yaml`, not a tag.

## Names-line rows

- Tagged under an alias or another form: the canonical key is added as a tag (Sarraj, Beale, Huang Zhen, U Ba Swe, Sékou Touré, Roa, Grewe, Mossadeq, Gomułka).
- "Kasa-Vubu" (cal.1960-01-09.congo): the tag was right; "Kasavubu" added to the line.
- "the Shah": `pahlavi-mohammed-reza` was tagged already; "Pahlavi" added to the line, and "the Shah" stays. `name-forms.yaml` takes forms of a person written in his own order, and this person is a FRUS entry written surname first. A form for him ("the Shah", all 1960–74 entries) wants a rule in `lives.py` or a line in `frus-joins.yaml`: later.
- Amory, Fernández, Fernández Font, John S. D., White (a "Names:" line that had run on): edits to the line (`kind: correct`).
- Rodionov (cal.1960-01-07.soviet-union-leadership): not tagged. The Kazakh second secretary of Jan. 1960; the protocol gives no forename and no name entry exists. A register row `rodionov` would join the physician Rodionov of cal.1982 (a different man).

## Persons the lines name and I did not tag

- Kalonji (cal.1960-01-09.congo): the entry's own Check says the Chinese gives the head of the delegation only as 卡隆吉; no source read.
- Brandin (cal.1960-02-01.europe-and-the-alliance): a Department officer; `brandin-robert-m` appears in FRUS only in 1962, as Office of German Affairs.
- Bot (cal.1960-02-19.indonesia-7), Hare of Britain (cal.1960-03-19.united-nations-2), Fields of Defense (cal.1960-03-22.middle-east), Nugent of the Embassy (cal.1960-02-27.latin-america-trip, `nugent-julian-l` is a candidate), Moe (cal.1960-03-24.middle-east-5), Berger in cal.1960-02-19.europe-and-the-alliance is the Counselor and is tagged: for these the record read gives the surname only and I could not say which man.
- "Wilson" and "Clarke" of cal.1960-01-06.south-asia-8: given as "General Weary Wilson and Colonel Fred Clarke"; registered as written, the rank not stated.

## For a later reader

- Tags found wrong, not removed (an edit that sets the whole tag list would collide with other patches): cal.1960-01-07.cambodia `name:trimble-james-w` (the Ambassador is William C. Trimble, added); cal.1960-01-29.cyprus-3 `name:ross-michael` (FRUS lists Archibald D. M. Ross, added); cal.1960-02-12.defense-3, -4, -5 and cal.1960-02.defense `name:hickey-john-j` (the Hickey study is Thomas F. Hickey's, added); cal.1960-02-19.indonesia-7 `name:cameron-ben-f` (FRUS lists Turner C. Cameron Jr., added).
- Register rows made from a surname and a title alone, with no forename in the record read: `brohi` (Pakistan's High Commissioner), `taboada`, `d-hers`, `ruda` (the Argentine Foreign Office), `amoedo` (the Argentine Ambassador), `monireth`, `wollmar`, `bruskin`, `sounthone`. A reader with the forenames can fill them.
