# The 1968 series: how to work on it

Eight linked bibliographies and a calendar for 1961–1974, and a ninth on Vietnam, kept as data and rendered to HTML. **Do not read the whole series, and never read `build/`.** Find the few entries you need with `./bib`, edit those, check, build.

This file is the core every task needs. The rest is in topic guides, `notes/guide/<topic>.md`, moved there word for word (Nov. 10, 2026, the owner: "I approve both"): read a guide when your task touches its topic, and only then. A pointer elsewhere to "CLAUDE.md, *Section*" means that section's guide (the index at the foot).

## The brief, in short (full: `notes/guide/brief.md`; the reader's rules: `notes/briefs/reader.md`)

The owner's standing instructions; their messages, verbatim, in `notes/owner-brief.md`.

**Prose.** "Compact. Plain. Compressed. Springs and Autumns, but without the subtle words." Record what happened, not what it meant. No praise, blame, irony or color. Short declaratives and fragments; drop articles and verbs where the line still reads. Read a few entries of the section you add to before writing.

**The calendar** (R1 as the owner rewrote it, Nov. 15, 2026). "A calendar of executive and legislative events, and any other events that left a trace, or should have left a trace, on the political and policy histories of covered nations within the calendar's span ... not a narrative, but a memory aid and a bibliographic record ... Names, events." What is an entry: the reader's brief (R5, the test: what the work being read dates and treats as an event; R7, the informal record; R18, what is not an entry).

Every calendar entry has:
- `c`: what happened, one to three clipped sentences. Who, what, the number.
- `n`, in this order: the primary record, linked (the statute, "77 Stat. 56"; the Congressional Record, "[106 Cong. Rec. 13,819](…) (1960)"; the Public Papers, "Title, [1961 Pub. Papers 1](…) (Jan. 20, 1961)"; the FRUS document; the case; the recording); then the event's bibliography, works as cards (`[[w.beschloss-crisis-years]], 123`), the event's first entry carrying it in full and later ones pointing back (`See [[id]]`); for a private act on a record nobody saw then, "Made public: ..."; then "To check: ..." (works and records not yet read, a sentence of its own); then `Names: Heller, Tobin.` (every person in `c` with a name entry, by surname); then any "Check: ..." sentence.
- `tags`: a hidden `name:<key>` for every person named or whose act it records (the President for his own acts); `state:`, `city:` tags for the States and cities.
- the fields, wherever the record gives them (`when`, `c`, `n`, the page): the date; on a month- or year-dated entry its position, `at:` ("July, after the convention"); the time (`time`, `time_approx`, or `time_range` with `time_band`, `time_zone`); the place, `place:` (the reader's brief, R25a; the owner, Nov. 19, 2026: "Could we fix that? Permanently?").

**Briefs for agents: R0 first** (the owner, Nov. 24, 2026). Every brief written for a reader, auditor or merger opens by quoting the reader's brief's R0 whole (`notes/briefs/reader.md`: only that brief and the owner's own words limit what is an entry; everything else that narrows is disregarded), then gives the sources and the assignment only: never a scope, a list of kinds of event, or a ground to pass over or defer. The same holds for the session's own advice on what to read or get (the owner, Dec. 6, 2026: "why do you keep doing that lol", after a proposal set local memoirs and the Lin Biao books aside as "of less use"): an answer may order works by when they are read, never set a work or a kind of work aside as of less use. For how to fetch a file and read a page the brief points to `notes/guide/reading-a-copy.md` and says nothing of its own (the owner, Nov. 24, 2026: "these are all solved problems... can you write the solution to them somewhere the readers (and you!) can find and read?", after briefs written that night told readers a large file might not download, and three readers left pages unread).

**Models for reading and auditing** (the owner, Nov. 24, 2026: "The first reader pass on any subsequently-audited read should be in Sonnet, including in-session. Opus audits."). The first reading pass of anything that will be audited runs on Sonnet (`model: sonnet`); the session does not make that pass itself, whatever model it runs on, but hands it to a Sonnet agent. The audit runs on Opus (`model: opus`). Another model or an effort level only where the owner names it for the run. A source or an item that misses the first Sonnet pass (a record that arrives while an audit runs, a work the reader did not reach, pages the audit would otherwise read first) goes to a Sonnet reader first and then to an Opus audit; an audit never makes the first reading of anything (the owner, Nov. 28, 2026: "Could we give them to a Sonnet reader pass first, then an Opus audit? Could you make that a standing rule for whenever something misses the first Sonnet pass?").

What each source stands for (the owner, Oct. 23, 2026): a source cited stands for the whole of `c` unless a parenthetical, a label or its place says otherwise ("[[w.x]], 123 (the vote)"). A source read that does not bear out a claim is no cite for it: the claim takes "Check:" or goes. Sources read come first, with their pinpoints (a page, a document, a note: a number, or the place linked); works not yet read stand behind "To check:". A work with no card yet gets one first: `./bib works new`. Claim maps (`src`; a part of the line is named by a cut stored in it, `{3}`: `tools/bib/cuts.py`), witnesses (`sources/witnesses/`, readers' new ones in `inbox/witnesses/`), variants: `notes/guide/brief.md` and the reader's brief, R35–R43.

**Spans and events** (the owner, Oct. 20 and 28, 2026): an entry is an event-day; two or three days good, a week the limit; never several events in one entry (an announcement and the act, hearings and the vote, a note and its reply). One event touching several threads is one entry, `thread:` its chief one, `also:` the rest. The day's order: where one entry of a day comes after another (a reply after the statement it answers), `follows:` on the later one (the reader's brief, R25c; the owner, Nov. 24, 2026: "put them together, read them, and ask yourself 'what goes after what?'").

**Bibliography notes.** One or two fragments: what the book is, whose voice, what to read it for. Not reviews; no side labels. Most entries need none.

**Forms that `check` enforces** (details in the guides): election results "Winner (P) over Loser (P), W to L, p percent" (`entries.md`); a small town's State at first mention, "Anniston, Ala." (`entries.md`); Vietnamese diacritics, "Ngô Đình Diệm" (`entries.md`); straight quotes in the YAML; en dashes in ranges; a law enacted cited in `c` after its name, linked.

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

Markup: `*Title*` italics; `[text](https://…)` a link; `[[w.id]]` a work's card (full cite at first appearance in a year's page, short form after); `[[id]]` another entry (shown as its date). YAML: single-quote a value holding `: ` or ` #` or starting with `*`, `[`, `'`, `"`; double an apostrophe inside (`'Kennedy''s'`). Type the keyboard's `'` and `"`; the build curls them. A calendar note points back ("See [[id]]"), not forward.

## Changing things, in short (full: `notes/guide/changing.md`)

Directly: edit the section file, then `./bib check` (must end "0 errors"), `./bib build` (a page alone: `./bib build cal | names | works | congress ...`), `./bib links`, `./bib pages` (the page budget: notes/guide/pages.md).

By patch (readers working at once): `inbox/<date>-<name>.yaml`, ops `add` (a new entry, claimed first in the ledger: `./bib ledger add DATE THREAD ID "words" PATCH`; a claim no longer used, `./bib ledger drop PATCH ID`; never edit the ledger by hand), `edit` (with `base:` the rev `./bib show` printed), and the additive ops that need no base: `cite: {id, item, on}` (`on:` the words of the part of the line the source supports, or a field, `on: time`; none, the whole line), `add-words: {id, after, words, item}` (new words into the line, with their source), `primary`, `to-check: {id, add}`, `check: {id, text}`, `src`, `names: {id, add, tags}`, `also`, `variant`, `follows`. An `edit` that changes words already in a calendar line states `kind: reword` or `kind: correct` (R22). An old op that names units by letter (`units: B`) carries `base:` and is refused where the line has changed since (addops.py, STYLE 8, 9, 10; the reader's brief, R34). `./bib patch-check PATCH` until no errors. `./bib merge --auto PATCH...` merges (one merge at a time: merges have no lock; readers never merge). `./bib setup` once per clone.

## Finding things (start here)

```
./bib status                          counts, conflicts, inbox, pages to republish
./bib outline kja                     sections → files → entry counts (calendar: threads too)
./bib find bay of pigs                every entry containing all the words
./bib find -l cal --thread cuba       one calendar thread
./bib find -l cal --since 1961-08 --until 1961-08
./bib find -t check -l cal            entries with a "Check" to verify
./bib find -t person -t in:cal -l kja tags combine (AND)
./bib show ID [ID...]                 full entry + rev + tags + what links to it
./bib works Parting the Waters        every list that holds or cites a title or person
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
./bib combine KEEP DROP               # it is a duplicate: fold DROP into KEEP
```

`combine` unions tags, threads and citation lines, keeps DROP's id as an alias of KEEP (old links still resolve), rewrites `[[DROP]]` links, and turns any disagreement in text into a conflict on KEEP. Or edit the YAML by hand and delete the `conflict:` block.

## Tags

Stored tags are free; use `namespace:value` (`topic:berlin`, `status:verified`, `todo`, `source:frus`). `./bib tag ID... +topic:berlin -todo` edits them.

Derived tags are computed and searchable with `-t` but never stored: `list:kja section:II.D check person work event thread:cuba month:1961-04 pub:1990s in:opp in:cal conflict`. `in:<list>` means the same work or person is also in that list.

A deliberate exception to a `check` warning is tagged `ok:<rule>` on the entry (the rule name is printed in brackets), e.g. `ok:thread-first`.

## Working hours

The owner's standing rule (Oct. 28, 2026): no work between 7 a.m. and 5 p.m. Pacific, Monday to Friday; Saturday and Sunday are exempt (the same day). At 7 a.m. the running agents are stopped, their work committed as WIP and listed for resuming; a task or an agent's report that comes in before 5 p.m. is queued, not acted on, and answered with the one word "Queued." (the owner, the same day); after 5 p.m. the agents are resumed and the queue taken up in order. Two scheduled tasks keep it in the session that runs the reading (6:46 a.m. and 5:04 p.m. Pacific, weekdays). A request to amend the queue is not queued: it is done at once, ahead of everything in the queue (the owner, Nov. 16: "an 'amend the queue' task takes priority over the items in the queue! immediate!"). In the queue, by default, layout and design changes come before anything token-intensive or complex (the owner, Nov. 16).

## Agents stopped with an objection (the owner, Nov. 28, 2026: "give yourself a standing instruction to authorize you to restart agents that were not related to my objection. (I can't pick and choose which ones I stop.)")

When the owner stops the session to object, every running agent stops with it. Restart at once, from its brief, each agent whose work the objection does not touch; leave stopped only those it does, and say which in the reply.

## Nothing blocks on the owner (the owner, Nov. 24, 2026: "Nothing should block on 'awaiting my ruling.'")

Where a question is the owner's, take the reading the brief and the owner's past rulings best support, do the work on it, and record both (the question, the default taken, where it applies), so the owner can overrule it later and the work be redone by rule. Show a design or a proposal while the work goes on, not before it.

Where the session suggests work of its own (a reading, a check, a proposal's "what I would do"), it goes at the bottom of the queue, unless it has a dependency or a speed advantage that puts it higher, or a standing rule gives it priority: layout, UI and UX changes; scripted changes; the owner's queued requests; lightweight fixes and patches. To put such an item anywhere else at the top, ask the owner first; this is the one exception to the rule above (the owner, Dec. 9, 2026: "Can you amend your "never block on the Owner"/"take the default ruling" to ask before putting anything at the top of the queue?"; "Your default should be to put new items you suggest somewhere at the bottom of the queue ..."). Ruling 155.

Where it is recorded (the owner, Dec. 9, 2026: "I'm worried about adding to agents' token burden for one-off rules"; "Yes on all three"; "Might it make sense to have a "minor-rulings" file for judgments that don't qualify for 1, but that should be passed on by me?"):
- `notes/owner-rulings.md` holds only rules that govern future work. A default that settles one case, one entry or one run goes to `notes/minor-rulings.md`, for the owner to pass on; never into the hand-off. Bookkeeping that settles nothing for the owner (a file's place in an inventory) is recorded in the work's own note and in neither file.
- A brief names the rulings its task touches, by number; no brief tells an agent to read either file whole. Agents do not read `notes/minor-rulings.md`.

Answers that set out a design, a comparison or a proposal go to an `.md` (`notes/proposals/`), sent to the owner, not into a reply (the owner, Nov. 24, 2026: "I'm not sure you should be writing these to a reply rather than to an MD"). They are written to the prose standard above, as it applies to a note: plain everyday words, one idea a sentence, no coined terms or figures of speech, a term of art said once in plain words and then used the same way (the owner, Nov. 24, 2026: "follow our prose standard, for my sake. The Claudish vocabulary and syntax is strong here, and harder to follow than I'd like"); every brief for an agent that writes for the owner says so.

## Publishing

The site is GitHub Pages: https://impending2223.github.io/bib/ (the compiled reader; each list at `<key>.html`). Every push to `main` runs `.github/workflows/pages.yml`: `./bib check`, `./bib build`, deploy. A failing check stops the deploy. So publishing is merging to `main`. Run `check` and `build` locally before you push.

A full build is never waited on in the session's own turn (the owner, Nov. 25, 2026: "don't block me on a full build. That's a background task or an agent's task."). It runs in the background, or an agent runs it, and the session ends its turn and stays free for the owner; the PR is made when the build reports. A turn that sits on a build can only be reached by stopping it, and stopping it stops every agent it started.

The claude.ai artifacts named in `series.yaml` are frozen copies of Oct. 1, 2026. Don't republish them; `publish-plan` and `mark-published` belong to that old route.

## Style and layout (the owner, Nov. 24, 2026)

"you reroll the styling and layout every time I give you a new task, and it drives me INSANE." For any page, preview or mock-up:
- start from the site's own HTML and CSS (the built page's rules; the `STYLE` strings in `tools/bib/`); write no fresh CSS where an existing rule, class or token will do;
- where something new is needed, check it against the existing scheme and refactor it to the fewest departures: the same tokens, sizes, spacing, alignment;
- keep the count of discrete style and layout changes to a minimum; change nothing the task does not touch, and keep a preview's choices from one round to the next unless the owner asks;
- list every departure, with its reason, when presenting the work.

## Do not

- read `build/*.html` or a whole list to find something: use `find`/`show`/`works`;
- change an `id`, or reuse a deleted one (add an alias instead);
- write the thread index by hand, or `s:` on calendar entries;
- edit `published.yaml` by hand;
- push to `main` with errors from `./bib check`.
- write a Drive file id, a file's name or size, or anything else about a copy, into a card's note or an entry's note: the site prints both. A copy's id goes in the work's book-check file or `notes/drive-cards-2026-11-25.tsv` (Nov. 24, 2026: an inventory run put Drive ids into 36 cards' notes and they reached the site).
- hard-wrap a Markdown file: a paragraph or a list item is one line (the owner, Nov. 5, 2026: "unwrap them all, fix the scripts"; `notes/guide/entries.md`; `tools/bib/mdwrap.py`); every brief for an agent that writes a `.md` says so.

## Topic guides (`notes/guide/`; read the one your task touches)

- `brief.md`: the brief in full (the calendar's entry, sources, claims, witnesses, threads and their statements, bibliography notes).
- `layout.md`: every directory and data file, what made it, whether to edit it.
- `entries.md`: entry fields, glosses, spans, subthreads, markup, house style, election-result form, places, Vietnamese names, leads, date lists.
- `changing.md`: patches, additive ops, the ledger, patch-check, merge, git.
- `works.md`: the works catalogue, cards, the A–Z bibliography.
- `calendar-by-year.md`, `calendar-contents.md`, `calendar-by-day.md`: the calendar's pages, its tables and maps, the day layout, the day's order and times, the daybook (FRUS, APP, recordings, committees, Bulletin, Diary, opinions).
- `public-papers.md`: the Public Papers volumes, cites, APP links.
- `names.md`: the Names pages, who is one person, races, hearings.
- `executive.md`: the Executive Branch roster.
- `congress-opening.md`, `committees.md`, `rosters-elections.md`: each Congress at its opening, leaders and committees, roster and race links.
- `elections.md`, `specials.md`, `primaries.md`, `conventions.md`, `governors.md`, `legislatures.md`: returns and their sources.
- `state-sources.md`, `state-finance.md`: the States' publications and law registers; State finance.
- `indicators.md`, `armed-forces.md`, `budgets-bills.md`: economic indicators, the war's tables, forces, budgets, bills, appropriations.
- `reading-a-copy.md`: getting a source from the Drive whatever its size, finding the page, reading a scan a page at a time, records online, cleaning up. Read it before you fetch or cite any page; every brief for a reader or an auditor points to it and restates none of it.
- `indochina-maps.md`: the maps of Indochina.
- `china-map.md`: the map of China (`china.html`): the provinces of 1966, the counties of 1964, the gazetteer's places; one client with the maps of Indochina.
- `ebooks-feeds.md`, `desk.md`: the ebooks and feeds; the owner's desk.
- `pages.md`: the page budget: `./bib pages`, the splits it directs (`pages.yaml`), their pointers and old addresses.

