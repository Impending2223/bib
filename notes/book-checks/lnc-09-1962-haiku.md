# de Gaulle, Lettres, notes et carnets 9 (1962), the whole year (lnc-09-1962-haiku, Haiku reader, Dec. 22, 2026)

Patch: `inbox/2026-12-22-lnc-09-1962-haiku.yaml` (202 ops: 201 `add`, 1 `cite`). Witnesses: `inbox/witnesses/2026-12-22-lnc-09-1962-haiku.yaml` (175 rows); edges: `sources/witnesses/by-work/gaulle-lettres-notes-et-carnets-1986.yaml` (175). People rows: `sources/people.yaml` (58 added, listed below).

## Copy and pages

Work: `w.gaulle-lettres-notes-et-carnets-1986`, tome 9 (1962). Copies: the e-book text (Drive 1gEa9yMUYFohAO0eBij3edSmVdROUYcPy, read as text) and the scan (Drive 1stscSSFEelR_NcaWsErMYO222Nh7JWSq, text layer read). Offset: printed page = PDF page − 4. Copies are in the shared run folder `/tmp/claude-0/s/796195975337/scratchpad/runs/lnc-09-1962/` (not deleted: the brief keeps that folder).

Read: the whole 1962 letters and notes (e-book lines 5–2263: 176 dated items, the Jan. 17 draft counted with its Council minute), the 1962 chronology (printed pp. 407–422, 108 items), and the 1962 editor's notes (1–75).

Page cites: printed pages found by searching the body text of each letter in the scan text (monotone in book order), then read against the volume's contents list (pp. 451–460) where its line was legible: 35 agree, the rest of the list is split or noisy. Not every page was opened by eye: treat cites as located, not each checked by eye.

## Cites held up

Read against the text when written: the 175 entered letters and notes, with their dates and names; the Jan. 11 Kennedy letter; the Feb. 13 apostille (its figures are the editor's, note 13, kept in `n`); the Mar. 25 Moscow message (split as its acts); the Apr. 11 list of personalities (scan p. 228; names read from the scan's table). Not every date and name was re-read after the entry was written: a second pass on the dates is owed.

Dates the book does not print: Jul. 11 apostille (the date is the note it marks, editor's note 46); Aug. apostille on Antoine's letter (after Aug. 23, note 56); Unesco address "s.d., novembre 1962" (month only, in `n`); Somali Coast draft "s.d. [janvier]" (`1962-01`, thread africa); early October note (`when` "Oct., early", `at` before Oct. 18).

Joined to an existing entry: Jan. 11 Kennedy letter (cal.1962-01-11.europe-and-the-alliance-france): `cite` at 191; that entry rests on the FRUS translation. Folded: the Jan. 17 Common Market draft (p. 197) into the Jan. 17 council minute entry (its `n`).

## Chronology

Of the 108 chronology items, 28 are visits or talks with a named visitor that no calendar entry on the day names: entered as new (cal.1962-01-15 to 12-05, the `C` keys in the claims). Cite: the chronology, printed page. The other events are on days that already hold entries; they were checked by day only and are not joined (a follow-up pass could join them by `cite`).

## Passed over

None on C10 grounds. Item 28 of the scratch list (Feb. 7 note on American forces) is the same note as the Feb. 7 entry; entered once.

## Leads

- Names: surname-only in the book and not tagged: Schoenbrun (Jul. 20), Gambiez (Jan. 30, general; Check: the first name), Revol (Mar. 6), Fourquet (Apr. 17, Check: first name), Degraeve (farmer, Jan. 7), Boulin (Dec. 14), Peyrefitte (tagged). Name withheld by the book: "M. X…", a Brussels Commission official (Dec. 2).
- Threads: no thread for Tunisia, Guinea, Monaco, Mauritania, Dahomey, Madagascar, Somali Coast, the Vatican. Entries use africa, france, middle-east, europe-and-the-alliance. Proposed for the owner: tunisia, guinea, monaco, vatican. Not created.
- Keys: messmer-pierre-a, mollet-guy and de-courcel-geoffrey-chodron are used as they stand in the register (their rows are held by another source). The register check passed.

## Warnings left in the patch (no errors)

- 56 `fields-place`: the place named in `c` is the topic, not where the letter was written (mostly Paris or Colombey). Not tagged `ok:`; the owner to decide.
- 14 `duplicate of` at the merge: same-day other units (the Oct. 22 Macmillan letter against the missile-crisis entries; Jan. 8 and Jul. 10 with the other threads). Not duplicates of the same act: they will need `./bib resolve ID --take keep` at the merge.
- `add … also holds` (same-day siblings in this patch): distinct letters.
- Three `ok:fields-time` tags (Feb. 26 "at night", Mar. 25 "that evening", Mar. 27 the offered hours).

## Disregarded under C1

None.

## People rows added (sources/people.yaml)

alfred-cailliau, alfred-grosser, andre-lichtwitz, andre-maurois, andre-passeron, andre-paul-antoine, antoine-de-levis-mirepoix, bernard-legrand, camille-gutt, camille-rougeron, charles-ailleret, christian-de-la-malene, daniel-halevy, daniel-rops, duc-de-castries, edgar-de-larminat, edmond-michelet, emile-pelletier, emmanuel-dastier-de-la-vigerie, etienne-burin-des-roziers, felix-tilly, francis-marroux, gaston-monnerville, georges-duhamel, gerard-bauer, guy-camus, henri-coury, jacques-bloch-morhange, jacques-chastenet, jacques-foccart, jacques-massu, jacques-vendroux, jean-amrouche, jean-cocteau, jean-morin, jean-raymond-tournoux, joseph-paul-boncour, josephine-baker, jules-romains, louis-vallon, lucien-paye, lucienne-julien-cain, marcel-achard, otto-of-habsburg, pierre-brisson, pierre-jean-jouve, pierre-maillard, pierre-sudreau, raoul-salan, raymond-aron, robert-aron, robert-kemp, roger-frey, roger-parlier, romain-gary, thierry-dargenlieu, wladimir-dormesson, yves-guena.

## Witnesses

175 rows, each a letter or note as printed in the book: kind from KINDS, form `print`, made contemporaneous, agent name:de-gaulle-charles, open `not held` (the original is not held in the series), read true. Edges (`print`) to the book's card at each page, in the by-work file. The chronology and editor's notes are not witnessed.

Patch check: 0 errors, 63 warnings (listed above). Nothing committed or merged; `./bib check` and `./bib build` not run.
