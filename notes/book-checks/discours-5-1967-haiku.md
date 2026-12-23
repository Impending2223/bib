# Book check: discours-5-1967, Haiku reader (Dec. 22, 2026)

Source: `w.gaulle-discours-et-messages-5`, de Gaulle, *Discours et messages*, vol. 5, *Vers le terme*. Span read: the year 1967 only.

## Copy and offset

- The owner's e-book of vol. 5 (Drive id 19xDeWSOR6fQwBHG1O4Vm9t7511aSpaAs), read from its extracted text in the shared folder `/tmp/claude-0/s/796195975337/scratchpad/runs/discours-5-1967/`: `discours_t5-tpc-11.txt` (the 1967 speeches, messages, press conferences and communiqués), `discours_t5-tpc-7.txt` (the 1967 chronology), `discours_t5-not.txt` (the editor's notes, cited by number). The e-book has no page numbers: cites are by date and occasion, the chronology as "chronology, 1967", and notes by number.
- The text is in French; the calendar's lines are my own English.

## Pages read

- Chronology, 1967 (`discours_t5-tpc-7.txt`): read whole.
- Speeches and press conference of 1967 (`discours_t5-tpc-11.txt`): read from the start to the address at the Vatican of May 31, 1967 (the text of the May 31 address to the French ecclesiastical colony at the Villa Bonaparte, which follows, is not yet read).
- Editor's notes (`discours_t5-not.txt`): only the notes cited in the entries written so far were consulted (notes 1 to 46 are cited by number; their text is not yet read in full). This must be done before the entries that cite them are final.

## Cites held up (C29)

- No calendar entry cited this work before this patch; none to check.

## Entries written

- Patch `inbox/2026-12-22-discours-5-1967-haiku.yaml`: 20 entries (Jan. 1 to May 31, 1967). Each of the speeches and toasts is told by its own day; the press conference of May 16 is told in three subject entries (elections; special powers and the economy; the Rome summit; Britain's application: four entries), each with "Names:" and the person tags.
- Person rows added at the end of `sources/people.yaml`: general-martin, von-kielmansegg, george-brown, ch-soglo, s-okacha, j-drapeau, aydalot, y-zouayen, admiral-cabanier, daniel-johnson, john-lynch-irish.
- Witness file `inbox/witnesses/2026-12-22-discours-5-1967-haiku.yaml`: empty; no document, recording or study named by an editor's note has been registered yet.

## Passed over (C31)

- None passed over so far. The rest of the year is not yet read or told (see below): these are not passed over.

## Not yet read or told

- From the Villa Bonaparte address of May 31, 1967, through to the end of the year: the speeches of June 1 (Venice), June 27 (Sunay: welcome and toast), July 20 (Saint-Pierre-et-Miquelon), July 23 (Anse au Foulon; reply to Johnson), July 24 (Montreal balcony), July 26 (University of Montreal; reply to Drapeau), August 10 (radio and television), September 6 (Ochab; Warsaw reply), September 8 (Cracow), September 11 (Sejm; Wilanów broadcast), October 17 (Ayub Khan: welcome and toast), October 26 (Lenart), November 3 (Cour de cassation; Lynch), November 21 (Soglo: welcome and toast), November 27 (press conference: all parts), December 15 (Zouayen), December 16 (Cabanier), December 31 (New Year broadcast; wishes to the armed forces).
- The chronology's dated acts, checked against the calendar one by one (dupes), not yet done except where the speeches above took them.
- Wilson's Rome visit (Jan. 15 to 17) and his Strasbourg speech (Jan. 23), named in the editor's intro to the Jan. 24 toast, not yet entered.
- The Jan. 24 toast's text is entered; the Feb. 9 and Mar. 4 addresses' notes (1, 2 and the three-party note) are cited by number only.

## Leads (C32)

- None so far.

## Method

Each entry: claimed in the ledger, then `./bib dupes` on its id, one at a time, before its `add`; `./bib patch-check` 0 errors on the patch as it stands. Warnings left: the paired same-day units of the Jan. 1 and May 16 press conference are distinct acts, so they are left unlinked (no `part_of`), with the merge's duplicate flag to be settled by whoever merges.

## Update (Dec. 2026, second part of the run)

- Speeches, messages, press conferences and communiqués of 1967 read whole (`discours_t5-tpc-11.txt`, to its last line, the Dec. 31 wishes to the armed forces). Every speech, toast and press-conference subject of the year is told (entries of the patch, by day).
- Nations with no thread went under `france`, as the session directed: Poland (the Sept. 6 to 11 entries), Ireland (Nov. 3, Lynch), Dahomey (Nov. 21, Soglo). Czechoslovakia: the Oct. 26 Lenart toast is under `soviet-union-czechoslovakia` (no `czechoslovakia` thread in the tree).
- Not yet done: the chronology's dated acts not told in the calendar (checked one by one with `./bib dupes`), Wilson's Rome (Jan. 15 to 17) and Strasbourg (Jan. 23) visits named in the editor's intro, the Sept. 7 talks told from the chronology only, the editor's notes (cited by number in the entries; their text not read yet), and the witness rows for documents or records those notes name (none yet: `inbox/witnesses/2026-12-22-discours-5-1967-haiku.yaml` is empty).
- Patch: `inbox/2026-12-22-discours-5-1967-haiku.yaml`, patch-check 0 errors (warnings: same-day pairs of distinct acts, the merger's duplicate flag; fields-place tags on entries whose text names other places).
- Press conference of Nov. 27: its subjects are told as separate entries (economy, the dollar, the Middle East, Quebec, Britain as an `add-words` to the existing Nov. 27 entry, Poland and Germany, the institutions). The May 16 press conference is told as four entries.

## Update (Dec. 2026, third part of the run)

- The chronology's dated acts checked against the calendar, day by day (`./bib find -l cal --since DAY --until DAY`, then the patch). Added where no entry told them: Jan. 24 and Mar. 5 to Apr. 26 French acts (the elections, the government's change, the declaration, the ordinance request), the Adenauer funeral (Apr. 25), May 10 and May 18, the Eban meeting (May 24), the Rome summit (May 29), the June 2 communiqué, the June 9 and 11 votes, July 3 and 7, the Bonn visit (July 12), the ordinances (July 13), the Lille assembly (Nov. 24). The Dec. 18 to 19 Six meeting is already told by the tree's Dec. 19 entry (Brussels), so nothing was added. The May 22 Akaba blockade is told by the existing May 22 Middle East entry (the Strait of Tiran), so nothing was added.
- Wilson's visits: Rome (Jan. 15 to 17, with the press conference of Jan. 17 from note 38) and Strasbourg (Jan. 23) entered under european-community; the Paris toast of Jan. 24 is already entered.
- Editor's notes of 1967: the block of notes 1 to 117 (`discours_t5-not.txt`, the block that starts "Les candidats de la majorité"; restarts at notes 1 from the Villa Bonaparte block, read whole). The dated acts they tell are entered: Dec. 20 and Dec. 21, 1966 (the Communist-Federation withdrawal; the Franco-German stationing agreement); Feb. 10 to 13 and May 1 (Aden); Mar. 26 (Populorum progressio, the Holy See, filed under france); the Geneva tariff accord of May 16 (economy); May 30 (Giscard d'Estaing calls for a new cabinet); July 3 (law on the Cour de cassation); July 25 (the Ottawa communiqué); Aug. 17 (ordinance on profit-sharing); Aug. 29 (the press reports the Senate-Economic and Social Council reform); and the May 18 censure count (236 votes, 244 needed; Pisani's resignation). Note 52 says Pisani voted the motion on May 22, against 18 May in note 13 and the chronology: the entries follow the chronology's May 18 date, and the discrepancy is left unresolved.
- Witness rows: two, in `inbox/witnesses/2026-12-22-discours-5-1967-haiku.yaml`, for the documents the notes name: the encyclical Populorum progressio (note 46) and the Ottawa cabinet communiqué of July 25, 1967 (notes 54, 57). The edges are in `sources/witnesses/by-work/gaulle-discours-et-messages-5.yaml` (new file, the volume's card). The accords (Geneva, the PCF-FGDS withdrawal), laws and ordinances, the Montreal protest of the journalists, and the press conference of Rome (note 38) are not letters, records or communiqués, so they have no row.
- People: rows added in `sources/people.yaml` for Edgard Pisani and Michel Poniatowski. Giscard d'Estaing (`giscard-destaing-valery`), Pearson (`pearson-lester-b`) and Paul VI keys are the ones already in the lists.
- Tags searched before the merge (the grep of the lists): George Brown, Jean Lesage, Lynch, Soglo, Drapeau, Michener and Okacha already have keys; the new rows use these.
- Patch-check: 0 errors, the warnings are same-day distinct acts and fields-place tags.

