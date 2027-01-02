# The 1968 series: start here

Eight linked bibliographies and a calendar for 1961-1974, and a ninth on Vietnam, kept as YAML and built to HTML (https://impending2223.github.io/bib/). **Do not read the whole series, and never read `build/`.** Find the few entries you need with `./bib`, edit those, check, build.

## The rules, and where everything is

- `rules/README.md`: the map of every governing document, the order of authority, and how each document is changed. The session reads it at the start of every session, with `rules/running.md`, `work/queue.md` and `work/questions.md`.
- `rules/content.md`: what goes into the series and how it is written and cited (rules C1, C2 ...). Anyone who writes an entry, card or note reads it whole first.
- `rules/languages.md`: how names, places and titles in other languages and scripts are written and cited (rules L1, L2 ...). Read L1 and the sections for your sources' languages.
- `rules/newspapers.md`: reading newspapers, clippings and news digests (rules N1, N2 ...). Read it before you read one.
- `rules/territory.md`: whose a place is, and who is presumed to know what happens there (rules T1, T2 ...). C15 says when to read it.
- `rules/running.md`: how the work is run: the owner, working hours, the queue, agents and models, merging, publishing (rules S1, S2 ...).
- `rules/briefs/`: the four role briefs (reader, auditor, merger, job). Every agent gets one, with an assignment in its fixed form.
- `work/`: the queue, the questions for the owner, proposals.
- `notes/guide/`: how to carry out the rules (index below). `notes/`: the working records of runs. `archive/`: retired material, with its map.

Cite a rule as "C2 [57fb]": its number and key (`./bib rules find KEY`). Run `./bib rules` before every commit that touches `rules/` or `work/`.

## Entries, in short (full: `notes/guide/entries.md`)

```yaml
- id: kja.beschloss-crisis-years       # permanent; never rename or reuse
  s: 'Kennedy, Robert F.'              # optional subject line (people, memoir subjects); never on calendar entries
  c: Michael R. Beschloss, *The Crisis Years* (1991)
  r: Attorney General, 1961–64         # people (Part III): the role
  n: The note.
  tags: [topic:berlin]
- id: cal.1961-04-15.cuba              # calendar: cal.<date>.<thread>, -2 if taken (./bib new-id cal DATE THREAD)
  when: Apr. 15–19                     # shown as written
  date: '1961-04-15'                   # '1961-02' for month-only entries
  thread: cuba                         # a thread's slug (th.yaml)
  also: [space]
  c: What happened.
  n: Sources. See [[cal.1961-02-20.school-aid]].
```

Markup: `*Title*` italics; `[text](https://…)` a link; `[[w.id]]` a work's card (full cite at first appearance in a year's page, short form after); `[[id]]` another entry (shown as its date). YAML: single-quote a value holding `: ` or ` #` or starting with `*`, `[`, `'`, `"`; double an apostrophe inside (`'Kennedy''s'`). Type the keyboard's `'` and `"`; the build curls them. A calendar note points back to the event's first entry ("See [[id]]"); entries linked by `follows:` get "See" both ways from the build.

## Changing things, in short (full: `notes/guide/changing.md`)

Directly: edit the section file, then `./bib check` (must end "0 errors"), `./bib build` (a page alone: `./bib build cal | names | works | congress ...`), `./bib links`, `./bib pages` (the page budget: `notes/guide/pages.md`).

By patch (readers working at once): `inbox/<date>-<name>.yaml`; ops `add` (claimed first in the ledger: `./bib ledger add DATE THREAD ID "words" PATCH`), `edit` (with `base:` the rev `./bib show` printed), and the additive ops that need no base (`cite`, `add-words`, `primary`, `to-check`, `check`, `src`, `names`, `also`, `variant`, `follows`). `./bib patch-check PATCH` until no errors. `tools/withlock.sh ./bib merge --auto PATCH...` merges, one at a time. `./bib setup` once per clone.

## Finding things

```
./bib status                          counts, conflicts, inbox, pages to republish
./bib outline kja                     sections → files → entry counts (calendar: threads too)
./bib find bay of pigs                every entry containing all the words
./bib find -l cal --thread cuba       one calendar thread
./bib find -l cal --since 1961-08 --until 1961-08
./bib find -t check -l cal            entries with a "Check" to verify
./bib find -t person -t in:cal -l kja tags combine (AND)
./bib show ID [ID...]                 full entry + rev + tags + what links to it
./bib works Parting the Waters        every list that lists or cites a title or person
./bib works list -t in:kja -t pub:1990s --sort year   the cards answering a query (below, "The works catalogue")
./bib works show w.beschloss-crisis-years             a card and every place it is listed
```

`find` prints `id`, then `file:line` and a one-line summary. Open the file at that line to edit, reading only that section.

## Conflicts and duplicates

A conflict never blocks a merge; it is written into the entry:

```yaml
  conflict:
    - {field: n, ours: …, theirs: …, base: …, from: berlin-autumn}
    - {kind: duplicate, of: [cal.1961-08-13.berlin-and-vienna], from: …}
```

`./bib conflicts` lists them; `./bib check` and `./bib build` fail until they are settled:

```
./bib resolve ID --take ours|theirs|both|base [--field n]
./bib resolve ID --take keep          # a flagged duplicate that is really distinct
./bib combine KEEP DROP               # it is a duplicate: fold DROP into KEEP (a list: --pairs FILE --take ours)
```

`combine` unions tags, threads and citation lines, keeps DROP's id as an alias of KEEP (old links still resolve), rewrites `[[DROP]]` links, and turns any disagreement in text into a conflict on KEEP. Or edit the YAML by hand and delete the `conflict:` block.

## Tags

Stored tags are free; use `namespace:value` (`topic:berlin`, `status:verified`, `todo`, `source:frus`). `./bib tag ID... +topic:berlin -todo` edits them.

Derived tags are computed and searchable with `-t` but never stored: `list:kja section:II.D check person work event thread:cuba month:1961-04 pub:1990s in:opp in:cal conflict perhaps`. `in:<list>` means the same work or person is also in that list.

A deliberate exception to a `check` warning is tagged `ok:<rule>` on the entry (the rule name is printed in brackets), e.g. `ok:thread-first`.

## Do not

- read `build/*.html` or a whole list to find something: use `find`, `show`, `works`;
- change an `id`, or reuse a deleted one (add an alias instead);
- write the thread index by hand, or `s:` on calendar entries;
- edit `published.yaml` by hand;
- push to `main` with errors from `./bib check`;
- keep a script the work needs only in the scratchpad: it goes in `tools/`.

## Guides (`notes/guide/`; read the one your task touches)

- `reading.md`: the mechanics of the content rules: records, the press, *Renmin ribao*, Made public, citation forms, the claim map, witnesses, times and the day's order, people rows.
- `a-run.md`: a run's tree, the commands, the forms of a reader's files. Every reader reads it whole. `./bib assign` writes every assignment (S12).
- `reading-a-copy.md`: getting a source from the Drive whatever its size, finding the page, reading a scan. Read it before you fetch or cite any page.
- `documents.md`: the template for citing a document (a memorandum, telegram, letter, minutes), printed in a volume or only named in a note.
- `entries.md`: entry fields, glosses, spans, subentries, markup, house style, election results, places, Vietnamese names, characters, loose dates, thread statements.
- `places.md`: the place field and the gazetteer.
- `changing.md`: patches, additive ops, the ledger, patch-check, merge, git.
- `layout.md`: every directory and data file, what made it, whether to edit it.
- `site.md`: the decisions on the site's layout the owner approved.
- `works.md`: the works catalogue, cards, the A-Z bibliography.
- `calendar-by-year.md`, `calendar-contents.md`, `calendar-by-day.md`: the calendar's pages, tables and maps, the day layout, the daybook.
- `public-papers.md`: the Public Papers volumes, cites, APP links.
- `names.md`: the Names pages, who is one person, races, hearings.
- `executive.md`: the Executive Branch roster.
- `congress-opening.md`, `committees.md`, `rosters-elections.md`: each Congress at its opening, leaders and committees, roster and race links.
- `cq-weekly.md`: *CQ Weekly Report*: what becomes a table, what becomes entries.
- `elections.md`, `specials.md`, `primaries.md`, `conventions.md`, `governors.md`, `legislatures.md`: returns and their sources.
- `state-sources.md`, `state-finance.md`: the States' publications and law registers; State finance.
- `statutes.md`: public laws' pages in the Statutes and sections of the Code of the day, and the script that writes them.
- `indicators.md`, `armed-forces.md`, `budgets-bills.md`: economic indicators, the war's tables, forces, budgets, bills.
- `indochina-maps.md`, `china-map.md`: the maps.
- `ebooks-feeds.md`, `desk.md`: the ebooks and feeds; the owner's desk.
- `pages.md`: the page budget.
