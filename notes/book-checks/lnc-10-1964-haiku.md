# *Lettres, notes et carnets*, tome 10 (1964–66): read against the calendar, letters of 1964 and 1965

Card `w.gaulle-lettres-notes-et-carnets-2`. Patch `inbox/2026-12-22-lnc-10-1964-haiku.yaml` (lnc-10-1964, Haiku reader, Dec. 22, 2026). Witnesses `inbox/witnesses/2026-12-22-lnc-10-1964-haiku.yaml`.

## The copy

Drive id 1zhvvUlrsHEyOiRWK-O8_60XvxvwX_-q5 (the e-book the run's text files were taken from). The copy has no page numbers, so every cite is by date and addressee: "[[w.gaulle-lettres-notes-et-carnets-2]], Jan. 15, 1964, to Pompidou". No offset: the text is the book's own text layer, read whole.

## What was read

- 1964: the letter text whole (Jan. 2 to Dec. 31, 1964), with the Dec. 23, 1964 meeting.
- 1965: the letter text whole (Jan. 1 to Dec. 31, 1965).
- The chronology (Aide-Mémoire) for 1964 and 1965, whole.
- The editor's notes (`lettres_1964-1966-not.txt`): the notes numbered 1–9 and 33–56 of the 1965 list were read; the rest were searched for witnesses (manuscript corrections, copies, typed texts) and not read through. Note numbers are cited only where the witness rows cite them.
- The introductory essay of the 1965 volume: its dated acts are told from the chronology where it gives them; its undated summary is not told as units.

## Cites held up

`./bib dupes` was run on each of the 320 new ids and the lists compared, same-day and same-thread entries first. No letter duplicates an existing entry: the same-day matches in the tree are other units (the Malraux China visit of July 1965 and the Chen Yi meetings; the Vietnam briefings of June 10, 1964; the Johnson-Russell call of Jan. 15, 1964).

Eight ids were already in the tree on the same day, for other units. Those entries were given the next free id: `cal.1964-01.china-3`, `cal.1964-02-06.china-2`, `cal.1964-02-15.cyprus-3`, `cal.1964-02-22.soviet-union-2`, `cal.1964-03-27.vietnam-4`, `cal.1964-03-30.latin-america-2`, `cal.1964-06-10.vietnam-3`, `cal.1964-09-07.china-2`. The patch holds no `cite`, `edit` or `variant` op.

`./bib patch-check inbox/2026-12-22-lnc-10-1964-haiku.yaml`: 0 errors, 135 warnings. The warnings are untagged names (a surname or title in `c` with no `name:` tag), place warnings (London, Peking and Geneva in `c` with no `place:`), and same-day "duplicate of" notes between this patch's own entries. None blocks the merge.

## Entries

- New entries: letters and notes of 1964 and 1965 as one unit each (letters on the same day to several people are told as one entry where the texts are thin, C7); the Jan. 18, 1964 meeting's parts follow the meeting (C15).
- Each letter is told with "Made public: [[w.gaulle-lettres-notes-et-carnets-2]], 1986." where the book's letters were first published in it (C28).
- Chronology items: read; the Élysée talks and the speeches in the chronology are the chronology's own units and are not all told in this patch (see "Passed over").

## Passed over

- The chronology's Élysée talks with foreign heads of state and ministers in 1964–65 (about 120 items: e.g. Pearson, Jan. 15–17, 1964; Erhard, Feb. 14–15, 1964; Ben Bella, Mar. 13, 1964; Wilson, Apr. 2, 1965), and its speeches and press conferences (Jan. 31, 1964 and Feb. 4, 1965 press conferences; Apr. 16, 1964 and Apr. 27, 1965 broadcasts; Sept. 9, 1965 press conference), are not told in this patch. This source gives only the day and subject for them; they are left for the calendar's readers to match against existing entries (C18), not told here.
- The chronology's non-French acts (the Tonkin incidents, the Indian–Pakistani war, the Chinese bomb) are the other readers' units and are cited there, not told here.
- The introductory essay's undated summary (the 1965 volume's opening pages).
- Editor's notes not read through (see "What was read").

## Leads

- The Dec. 23, 1965 draft government list: most names are unconfirmed in the book; the first names of the untagged ones are not given.
- The Jan. 27, 1965 Delhi speech and the Feb. 23, 1965 draft Franco-American treaty: the transmission and the day are not fixed by the text.
- The Nov. 1964 Algiers telegram: its day and the addressee's name are blank in the book.
- The Senate president of Dec. 18, 1964 is unnamed in the text.
- The Oct. 17, 1964 Chinese letter is not in the book.
- The Apr. 22, 1965 OTASE note: the book's word "OTASE" (SEATO's Asian staff) is kept; the Bangkok mission is not otherwise described.

## New person rows

188 rows were appended to `sources/people.yaml`, keyed in name order as the register requires. `robert-anderson-2` is `apart` from the two other Robert Andersons already in the register. The keys:

`robert-anderson-2`, `constantin-andronikof`, `marcel-arland`, `raymond-aron`, `robert-aron`, `louis-badila`, `honore-de-balzac`, `batard`, `gerard-bauer`, `andre-beaufre`, `berthelot`, `paul-beynet`, `bizard`, `pierre-de-boisdeffre`, `jacques-boitreau`, `pauline-bonaparte`, `gaston-bonheur`, `georges-bonnet`, `bonneval`, `jacques-de-bourbon-busset`, `charles-braibant`, `georges-buis`, `etienne-burin-des-roziers`, `robert-buron`, `camboulives`, `rene-capitant`, `pere-carre`, `andre-castelot`, `georges-catroux`, `georges-cattaui`, `jacques-chaban-delmas`, `marquis-de-chambrun`, `andre-chamson`, `charlotte-of-luxembourg`, `jacques-chastenet`, `fouad-chehab`, `clementine-churchill`, `maurice-clavel`, `comte-de-paris`, `conquet`, `robert-courrier`, `pierre-daninos`, `francois-darlan`, `emmanuel-dastier-de-la-vigerie`, `didier-daurat`, `dauvergne`, `jean-jacques-de-bresson`, `jean-de-broglie`, `louis-de-broglie`, `bernard-de-gaulle`, `philippe-de-gaulle`, `rene-de-la-croix-de-castries`, `paul-marie-de-la-gorce`, `jean-de-lattre`, `robert-debre`, `dechezelles`, `gustave-ditte`, `sir-pierson-dixon`, `jean-dromer`, `drouillat`, `maurice-druon`, `jean-duche`, `georges-duhamel`, `jean-dutourd`, `paul-ely`, `saint-euloge`, `edgar-faure`, `lucie-faure`, `flohic`, `saint-flora`, `jacques-foccart`, `pierre-fougeyrollas`, `jean-foyer`, `benoit-frachon`, `roger-frey`, `meurice-froment`, `andre-frossard`, `galichon`, `maurice-genevoix`, `robert-gillet`, `christine-goitschel`, `marielle-goitschel`, `georges-gorse`, `jean-guehenno`, `jean-guitton`, `francois-guizot`, `chantal-gutmann`, `michel-habib-deloncle`, `robert-dharcourt`, `charles-helou`, `mohamed-heykal`, `marcel-hott`, `rene-huyghe`, `georges-jacquier`, `jary`, `jean-of-luxembourg`, `pierre-jean-jouve`, `laziz-kettani`, `jacques-kosciusko-morizet`, `andre-labarthe`, `francois-de-laboulaye`, `jacques-de-lacretelle`, `xavier-de-larminat`, `jean-lesage`, `pierre-de-leusse`, `jean-maxime-leveque`, `andre-lichtwitz`, `rene-lucien`, `diosdado-macapagal`, `eugene-mannoni`, `joseph-marie-martin`, `mahmoud-masmoudi`, `pierre-masse`, `rene-massigli`, `jacques-massu`, `malika-massu`, `claude-mauriac`, `francois-mauriac`, `jean-mauriac`, `andre-maurois`, `edmond-michelet`, `mohammad-reza-pahlavi`, `jacques-narbonne`, `marie-noel`, `emile-ollivier`, `mme-ollivier-troisier`, `wladimir-dormesson`, `comtesse-de-pange`, `georges-papandreou`, `roger-parlier`, `jean-paulhan`, `charles-peguy`, `gilbert-perol`, `francois-perroux`, `alain-peyrefitte`, `jean-philippon`, `edgard-pisani`, `mme-f-pisani-ferry`, `pujo`, `rene-de-saint-legier`, `alexandre-sanguinetti`, `schmelk`, `andre-suares`, `louis-terrenoire`, `jean-thorez`, `eugene-tisserant`, `leo-tolstoy`, `raymond-triboulet`, `henri-troyat`, `louis-vallon`, `georges-vanier`, `jacques-vendroux`, `paul-vialar`, `pierre-waline`, `mgr-weber`, `georges-auric`, `alain-bry`, `rene-cassin`, `daniel-rops`, `jean-danielou`, `pierre-emmanuel`, `mgr-gouet`, `marcel-henri-jaspar`, `raymond-marcellin`, `maurice-papon`, `remy-roure`, `lionel-terray`, `jean-auburtin`, `baudouin-i`, `pierre-billotte`, `bourdeau-de-fontenay`, `mme-alfred-cailliau`, `georges-dementhon`, `olivier-guichard`, `camille-gutt`, `mme-andre-hure`, `king-hussein-of-jordan`, `joseph-kessel`, `antoine-de-levis-mirepoix`, `serge-lifar`, `andre-lwoff`, `vijayalakshmi-pandit`, `professor-de-vernejoul`, `jacques-andrieux`, `xavier-de-beaulaincourt-de-marles`, `raymond-escholier`, `romain-gary`, `roger-stephane`

Where a name is the same person as an existing key, the tag goes to that key and no row is made: `bourguiba-habib-ben-ali`, `sekou-toure`, `louis-joxe`, `grandval-gilbert`, `mansholt-sicco-l`, `rahal-abdellatif`, `vinogradov-vladimir-m`, `montgomery-bernard-law`, `ball-george-w`, `leon-mba`. These identifications rest on the surname and polity only; the owner should check them.
