# Duplicates: the rule changes, as diffs

A preview of `work/proposals/duplicates-rules.md` as redrafted on Dec. 17, 2026, on the owner's footing (the unit, coverage, fusing and splitting). Nothing here is in force: the rules are unchanged until the owner rules on the proposal.

How to read it. Each rule is one paragraph in its file. Where a change touches a few sentences, the rule is shown cut at its sentences, each a paragraph of its own: a sentence marked *Out:* and struck through is taken out; one marked *In:* is put in; one with no mark stands as it is, shown for context; where a change falls inside a long sentence, that sentence is cut at its semicolons as well; "…" marks the parts left out of the view. Where a change rewrites most of a rule (C7, and the reader's step 2), the rule is shown whole, as it stands (*Now:*) and as proposed (*Proposed:*); the proposal's section 2 says where each sentence of the present C7 goes. Made with `python3 tools/workflow/rulediff.py OLD_ROOT NEW_ROOT rules/content.md rules/briefs/reader.md rules/briefs/auditor.md`.

Ruled by the owner on Dec. 17, 2026, and shown so: "a dateable proposal"; option (a) for a participant's memorandum; `perhaps:` printed on the pages, both ways, as "Perhaps Mar. 4"; "An act of a named person is always its own entry" kept as a must-include rule, amended to the new standard, with the owner's "viable seed of a new entry". The headings give each rule's present title.

Not shown, because they are not rules: the tools for `perhaps:`, its line in `notes/guide/entries.md`, the guides brought into line, and the mark in the shared inbox that turns on arm C's refusal in `./bib patch-check`. Taken, the rules are stamped (`./bib rules stamp`): C1, C5, C7, C8, C9 and C27 keep their numbers and get new keys, and the briefs' quotation of C1 is refreshed. Checked: with these changes in place `./bib rules` reports only the keys and quotations that the stamp sets.

## `rules/content.md`

### C1 [c6d6], Only these rules and the owner's words limit what is an entry

*Out:* ~~**C1 [c6d6]. Only these rules and the owner's words limit what is an entry.** Every act, event or condition, and every word or sign of a person or body (a remark, comment, opinion, analysis, forecast, attitude or mood;~~

*Out:* ~~a signal, meant or not), that a source dates, however loosely (a year, a season, the day of the report that tells it), is an entry (C5, C6);~~

*In:* **C1 [c6d6]. Only these rules and the owner's words limit what is told.** Every act, event or condition, and every word or sign of a person or body (a remark, comment, opinion, analysis, forecast, attitude or mood;

*In:* a signal, meant or not), that a source dates, however loosely (a year, a season, the day of the report that tells it), is a unit, and every unit is told in an entry (C5, C6, C7);

only C9 and C10 take one out.

*In:* Where these rules say that something is an entry, they mean that it is a unit, told in an entry of its own or fused into another (C7).

Nothing else can narrow that: not a brief, its examples or its wording, not another agent's note, not earlier patches.

…

### C5 [5070], The test

…

A planned act is an entry, with "Check: that it took place as announced".

The report's own points (its findings, arguments and figures) go in its line;

*Out:* ~~each separate act it tells is an entry of its own.~~

*In:* each separate act it tells is a unit, told in an entry of its own or fused into another as C7 allows.

A figure tied to no place and no day (a national total) goes in the line of the report's own entry.

…

### C7 [42d6], One event, one entry; an entry is one event-day

*Now:*

**C7 [42d6]. One event, one entry; an entry is one event-day.** Each act is its own entry, dated by its own record: an announcement and the act it announces, hearings and the vote, a note and its reply, a call and a comment written after it. Spans of two or three days are good, a week the limit. Where an entry of one day has two acts and the record gives an hour for one, split it. One event that touches several threads is one entry, with `also:`. A sitting (an NSC meeting, a session, a conference) is one entry, whose line names every item, speech or statement made at it. Where that line would run past about 100 words (C8), each item the record shows discussed, and each speech or statement of substance, becomes a part of the sitting (`part_of`); the sitting's line keeps the rest and names the parts. Like acts of unnamed actors (greetings from several bodies to one congress), on one day, one matter and one place, may share one entry; so may such acts in several places, where none of those places has another entry of the same thread that day. Each body or place is named in the line, and every place is in the place field. An act of a named person is always its own entry. The event's first entry keeps its bibliography; the rest point back. Where `follows:` links two entries, on one day or across days, the build prints "See" both ways, with a few words on what is seen ("See Mar. 4 (delivered)"). Before you add an entry, run `./bib dupes` on it and compare it with every entry the list gives: the entries, in the tree, the ledger and the inbox, of its day and the days either side that share a thread, a name, a place or many words with it. Where one records the event, add to that one. File a new entry under the thread its matter belongs to; never change an id, a thread or a tag to keep an entry off the list.

*Proposed:*

**C7 [42d6]. One unit, one telling: fusing and splitting.** An entry tells at least one unit (C1), and no unit is divided between entries. Only one entry tells a unit; others may name it. Each unit is dated by its own record, and these are each a unit of its own: an announcement and the act it announces, hearings and the vote, a note and its reply, a call and a comment written after it. One event that touches several threads is one entry, with `also:`. An entry may fuse several units, and a reader, an audit or a merge may split an entry, by the standards below. Where they allow either, either is right, and neither is a fault for the audit or the merge.

- *Discrete acts*: a unit with its own occasion, its own actor and its own substance, told with enough particulars that a reader could tell whether another entry tells the same (a named meeting between named people, a dateable proposal tabled at a conference, a promise one government made another), may head an entry of its own or be fused into the sitting or record that reports it, with its teller named.
- *Named persons*: an act or word of a named person is always told in some entry, with the person named, and is always a viable seed of a new entry: where an entry that fuses it is split, it may head an entry of its own (a part, where it was said or done at a sitting).
- *Items of a sitting*: a speaker's views, reading or understanding; a government's position, plans, intentions or course of conduct as its spokesman gives them; vague indications or suggestions; a sub-point of the matter discussed; an intention or plan with no date of its own. Each is fused into the sitting or record where it was expressed, as the word of whoever holds it (C27), and is split out only as a part of the sitting, for length.
- *Richness and separability*: a report of a unit, made at about the same time, that tells no more than the unit's own entry is fused into that entry and cited there; a report that adds substance of its own heads an entry of its own, linked to the unit by `follows:`. Two units each told richly, and apart in the record, stand apart. An appendix or enclosure is no unit for being one; a covering paper that adds nothing is fused into what it covers (C8).
- *Days and hours*: an entry is one event-day; spans of two or three days are good, a week the limit. A unit fused into an entry of another day keeps its own day in the line ("at a meeting on Mar. 3"). Where an entry of one day fuses two units and the record gives an hour for one, split it.
- *Length*: a sitting (an NSC meeting, a session, a conference) is one entry, whose line names every unit told at it. Where that line would run past about 100 words (C8), each item the record shows discussed, and each speech or statement of substance, is split out as a part of the sitting; the sitting's line keeps the rest and names the parts.
- *Like acts of unnamed actors* (greetings from several bodies to one congress), on one day, one matter and one place, may be fused into one entry; so may such acts in several places, where none of those places has another entry of the same thread that day. Each body or place is named in the line, and every place is in the place field.
- *Mentions*: a clause in one entry's line that names or refers to a unit another entry tells, even with its gist or the speaker's view of it, does not tell it, and both entries stand. A line that gives the unit's substance (what was decided, proposed, said or done, in its particulars) tells it a second time: trim it to a mention, or fuse the two.

The entries in which one event's units are told are joined by four links, one for each kind of split:

- `part_of`: a unit split out of the sitting or record that fuses the rest; the parent's line names its parts.
- `follows:`: two units, each heading an entry of its own, where one answers, reports, announces or carries out the other, on one day or across days; the build prints "See" both ways, with a few words on what is seen ("See Mar. 4 (delivered)").
- *See*: the event's first entry keeps its bibliography; the entries that tell its later units point back to it in their notes ("See [[id]]").
- `perhaps:`: two entries that may tell one unit, or overlap, where the source in hand does not settle it; written in place of a guess, and never a fault; the build prints it both ways, as "Perhaps Mar. 4". A later reader of the other entry's source settles it: by fusing the two, by `follows:` or `part_of`, or by taking it out.

Before you add an entry, run `./bib dupes` on it and compare it with every entry the list gives: the entries, in the tree, the ledger and the inbox, of its day and the days either side that share a thread, a name, a place or many words with it. Where one tells the unit, add to that one. File a new entry under the thread its matter belongs to; never change an id, a thread or a tag to keep an entry off the list.

### C8 [4023], A record's entry gives its substance

…

A debrief or report of the meeting made afterwards to others is an entry of its own.

*In:* A memorandum of the meeting by one who was there, for the file or for a superior, is the meeting's record and its entry, though written afterwards and sent to one who was not there; it is an entry of its own only where it adds argument or recommendation of its own.

Minutes are a sitting (C7): the sitting's line names every item of business they list, with what they say of it: what was decided, argued or put off.

…

### C9 [97c5], What is not an entry

…

(without citing it there), "adds nothing", "left for a later pass" and "left for the audit" are not grounds.

*In:* A unit fused into another entry (C7) is not passed over: it is told there, and only where that entry's line gives its substance and its day.

Run `python3 tools/daybook/leaveouts.py` on your note before you report: every line it prints is an item to enter, or to give its ground.

### C27 [ee3a], Accounts

…

A journalist's narrative is a secondary source: date its events by the record where there is one.

*In:* What someone reports at a sitting, or in a record, is given as their report ("Ayub tells Harriman", "McCloy reports"), never as plain fact, whether it is fused into the sitting or heads an entry of its own.

## `rules/briefs/reader.md`

### The work, for each source in order: 2

*Now:*

2. The whole source against the calendar over its span: each event the calendar has that the source treats takes its cite; each event it lacks is a new entry (C5 to C10). Run `./bib dupes` on each event before you add it, and compare it with every entry the list gives; where one records the event, add to that one.

*Proposed:*

2. The whole source against the calendar over its span: each unit the calendar tells that the source treats takes its cite; each unit it does not tell is told, in a new entry or fused into one already in, as C7 allows (C5 to C10). For each new entry: claim it in the ledger, then run `./bib dupes <id>` on it, alone, and compare it with every entry the list gives, before you write its `add`. Where one tells the unit, add to that one and release your claim (`./bib ledger drop`). `./bib patch-check` refuses an `add` on which `./bib dupes <id>` was not run.

### The faults audits find most often: 12

*In:* 12. Telling a unit a second time, or splitting out of a sitting a view, position or other item C7 keeps in it (C7).

## `rules/briefs/auditor.md`

### The work: 1

…

Each cite: does the page support what it is cited for (C25, C26)?

*Out:* ~~Each new entry: is the act on the page, dated as the page dates it, one act to an entry (C7), with the record's substance (C8), in the house prose (C11)?~~

*In:* Each new entry: is each unit it tells on the page, dated as the page dates it, told in this entry and no other, fused or split as C7 allows (C7), given as someone's report where it is one (C27), with the record's substance (C8), in the house prose (C11)?

Each field (date, place, time) against the record (C14).

*In:* A fusion or a split that C7 allows either way is no fault: leave it as the reader made it.

Tags, places and threads a script set: check one entry in five, and all of them if you find two faults.
