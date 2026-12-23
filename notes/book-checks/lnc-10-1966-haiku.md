# Lettres, notes et carnets, tome 10, 1966 (lnc-10-1966, Haiku reader, Dec. 23, 2026)

Patch: `inbox/2026-12-23-lnc-10-1966-haiku.yaml` (126 add ops; `./bib patch-check` 0 errors, 66 warnings). Witnesses: `inbox/witnesses/2026-12-23-lnc-10-1966-haiku.yaml` (5 rows).

## Copy and pages

Work: `w.gaulle-lettres-notes-et-carnets-2`, *Lettres, notes et carnets*, tome 10 (the copy covers 1964–1966 in its text files). Drive id 1zhvvUlrsHEyOiRWK-O8_60XvxvwX_-q5 (the e-book). Fetched and read as text: the scratchpad files `lettres_1964-1966-tpc-7.txt` (1431 lines, the letters; read in full for 1966, lines 1–1431), `lettres_1964-1966-tpc-8.txt` (the chronology; the 1966 part, lines 409–510, read in full) and `lettres_1964-1966-not.txt` (the editor's notes; the 1966 notes 1–63 read, found at lines 611–800).

Offset: not applicable. The e-book has no page numbers; every cite is by date and addressee ("[[w.gaulle-lettres-notes-et-carnets-2]], Jan. 15, 1966, to Pompidou"), and the editor's notes are cited by their number (1966 n.N).

Read: the whole of 1966 in the copy, Jan. 1 to June 18, 1966 (letters, notes, a procès-verbal, a draft, the chronology items, notes 1–63). Left: nothing within the 1966 span. The 1965 text was not read here; the Mar. 7 cite below depends on it.

## Cites held up (C29)

- No 1966 cite to this volume was in the calendar before this patch, except the Mar. 7, 1966 `src` row (cal.1966-03-07.europe-and-the-alliance), which cites an editor's note of the 1965 part. That part is not in the copy read here: unchecked.
- Every cite this patch makes was checked against the text of its letter or chronology item, by date and addressee. None was found wrong.

## Entries

126 add ops, each a new entry: the letters and notes of Jan. to June 1966, and the chronology items the volume gives (strikes, audiences, the Six, NATO, the Shah, the Soviet and Polish contacts). Several letters of one day are kept as separate entries (for instance the Jan. 2 New Year letters and the Jan. 8 bundle). Chief ones: the Feb. 4 exposé on Germany; the Feb. 8 draft to Hô Chi Minh; the Feb. 24 defence note (NATO, the return to national sovereignty); the Mar. 9 letters on NATO to Erhard, Wilson and Saragat; the Mar. 10 tête-à-tête with Adenauer; the Apr. 5 letter to Pearson; the May 4 audience with Senator Church; the June 16 letter to Erhard on the Moscow journey.

Each new id was claimed in the ledger and `./bib dupes` was run on it alone, reading every listed line. Claims dropped because the tree already tells the unit: cal.1966-01-10.south-asia, cal.1966-01-31.vietnam-diplomacy-2, cal.1966-02-07.west-germany, cal.1966-02-08.vietnam-diplomacy-2, cal.1966-02-16.france-3, cal.1966-03-25.india, cal.1966-05-11.european-community-2, cal.1966-06-06.europe-and-the-alliance-2, cal.1966-03-13.france-2, cal.1966-03-15.africa-2, cal.1966-03-29.soviet-union-2.

## Passed over (C31)

None set aside under C10 or C11. Items the calendar already told are the entries named in the dupes checks above, and the existing entries are left as they are. Two existing entries would take a cite or added words from this copy but the op needs a page pinpoint the e-book lacks, so they are not changed here (see Leads).

## Leads

- Thread wanting: Luxembourg. The Jan. 8 telegram to Grand Duke Jean is filed under `france` (cal.1966-01-08.france-6) with the Luxembourg place set in the entry text; the Feb. 14 toast to Erhard refers to the Luxembourg meeting of the Franco-German consultations. The volume has no Luxembourg thread.
- Thread wanting: Belgium. The audience with M. Struye, president of the Belgian Senate, Mar. 25–26, 1966 (cal.1966-03-25.europe-and-the-alliance-2) sits under `europe-and-the-alliance`; it should take a `belgium` thread. Not made here.
- Struye: the register holds him as `struye-paul`; the chronology gives only "M. Struye, président du Sénat belge". Confirm before the tag stands.
- Sonanayake (Mar. 30, 1966, prime minister of Ceylon): the text spells the name so; the full name not confirmed. The register row is `sonanayake`.
- The king of Burundi (Jan. 4, 1966) is not named in the chronology; the entry says "the king of Burundi".
- El Afez (Feb. 23, 1966, Syria): the spelling is as the chronology gives it; no name tag.
- Gaultier, Mme Charles Mangin, Mme Mellier, Mme Vincent Auriol: wives and widows named only in the letter lines; no separate register rows.
- Cailliau (Mar. 9, 1966 letter, editor's note 40: son of Mme Alfred Cailliau, née Marie-Agnès de Gaulle): check the identity against a family source before any tag.
- Existing entry cal.1966-01-24.vietnam-hanoi-2 (Hô's letter of Jan. 24): the Feb. 8 draft answers it, and the entry does not yet say so. An `add-words` would need a page pinpoint; not done.
- Existing entry cal.1966-03-07.europe-and-the-alliance (De Gaulle's letter to Johnson by hand): its `src` row cites a 1965 note. Unchecked, as above. The Mar. 10 memo to the fourteen (cal.1966-03-10.europe-and-the-alliance) is the same: its text is in the copy, and a cite there would be a `cite` op, which needs a pinpoint.
- Patch warnings left: 34 `fields-place` (letters written from a place the letter does not name; C15 sets the place only on the record) and 3 `one event?` / `duplicate of` notes on the Jan. 1, Jan. 2, Jan. 8 and Feb. 24 bundles, which are distinct units of the same day. The Loichot letter of Apr. 11 is dated from Colombey on its face and carries no place field in the patch; set `place:` at merge if wanted.
- Day order (C15): no `follows:` links set on the multi-entry days (Jan. 2, Jan. 8, Jan. 21, Feb. 24, Mar. 9–10, Apr. 7, May 2–4, June 13). The volume gives no order between most of those items, so none was inferred.
- Witnesses: the notes name copies of manuscript letters (notes 37–39, Mar. 9 letters to Erhard, Wilson, Saragat), a typed text with manuscript changes (note 51, Belaunde) and a procès-verbal with changes (note 53, Church). The five rows are in the inbox file, with `open: not held`; the by-work edges (`at: 1966 n.N`) were not written to `sources/witnesses/by-work/`, which only its reader writes.

## People rows added to `sources/people.yaml`

Added (32): michel-riquet, bernard-legrand, claude-legrand, general-cornet, jean-teisseire, henriette-de-gaulle, jacques-de-fosseux, jean-bernard-legrand, louis-jacquinot, maurice-herzog, jose-bergamin, raymond-bruckberger, arturo-mor-roig, martine-lami, david-schoenbrun, jacques-godechot, pierre-bourget, louis-fromenty, henry-de-monfreid, joseph-goislard-de-monsabert, victor-chatenay, sonanayake, auguste-gaultier, andre-fontaine, charles-mangin, jacques-chardonne, francois-sommer, otto-of-habsburg, marcel-loichot, lucien-mias, general-mellier, jean-beranger, pierre-pflimlin.
Struye is tagged `struye-paul`, the key another source holds; the Grand Duke is tagged `jean-of-luxembourg`, which exists.
