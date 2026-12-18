# Duplicates: the rule changes, as diffs

A preview of `work/proposals/duplicates-rules.md` (now `archive/proposals/duplicates-rules.md`) as merged on Dec. 17, 2026: the owner's footing (the unit, coverage, joining and splitting), with "unit" throughout, and C7 and a new C8 taken from the second draft the session "Repository workspace reorganization" wrote, on the owner's word ("Take its reading of viable seed, and yes to a new C8"). Carried out on the owner's word of Dec. 17, 2026 ("Alright. Good to go? If so, take it away."), with C17's new sentence and the reader's pointer to it, which the owner asked for the same evening. The headings below give the numbers and keys the rules had before.

The words. A unit is the least thing the calendar tells: one act, event or condition, or one word or sign, of one actor, with its own day (C1, C7). An entry is the calendar's record; it tells one unit or more. A unit is told where an entry's line gives its actor, its substance and its day; naming it is not telling it. An event, as in C3 and C21, is the larger happening whose units several entries may tell, and it carries the bibliography. To join is to tell several units in one entry; to split is to divide an entry's units between entries.

How to read it. Where a change touches a few sentences of a rule, the rule is shown cut at its sentences, each a paragraph of its own: a sentence marked *Out:* and struck through is taken out; one marked *In:* is put in; one with no mark stands as it is, shown for context; where a change falls inside a long sentence, that sentence is cut at its semicolons as well; "…" marks the parts left out of the view. Where a change rewrites most of a rule (C7), the rule is shown whole, as it stands (*Now:*) and as proposed (*Proposed:*), and the new rule follows it under the same heading. The headings give each rule's present number and title, and the new rule is written "C7a [new]". When `./bib rules stamp` is run, C7a becomes C8 and the present C8 to C36 become C9 to C37, every reference to them is renumbered with them, each changed rule gets a new key, and the briefs' quotation of C1 is refreshed; none of that is shown. Made with `python3 tools/workflow/rulediff.py`, from the changes `tools/workflow/dupes_rules_apply.py` made (deleted once they were carried out; git keeps it); with them in place and stamped, `./bib rules` reports 0 errors.

What the second draft changed. C7 is now "Units and entries": what a unit is, what telling it means, that a line may recall in a clause a unit another entry tells without telling it twice, and the must-include rule. The standards for joining and splitting, and the four links, are a rule of their own, the new C8. The present C7's procedure for comparing a new entry with `./bib dupes` goes to the guide (`notes/guide/changing.md`); the rule keeps one sentence of it. Smaller points: C2 says "never told"; C5 says of the kinds it lists "each is a unit, and is told"; the briefs cite the new C8 where they cite the standards.

Ruled by the owner on Dec. 17, 2026, and shown so: "a dateable proposal"; option (a) for a participant's memorandum; `perhaps:` printed on the pages, both ways, as "Perhaps Mar. 4"; "An act of a named person is always its own entry" kept as a must-include rule, read as the second draft reads "viable seed of a new entry"; "unit" throughout; `part_of` keeps its name ("Keep part_of"); the standards in a new C8. The limit on `rules/content.md` goes from 32 KB to 36 KB, since the rules grow from 31.2 KB to 34.8 KB; that still needs the owner's word.

## `rules/content.md`

### C1 [c6d6], Only these rules and the owner's words limit what is an entry

*Out:* ~~**C1 [c6d6]. Only these rules and the owner's words limit what is an entry.** Every act, event or condition, and every word or sign of a person or body (a remark, comment, opinion, analysis, forecast, attitude or mood;~~

*Out:* ~~a signal, meant or not), that a source dates, however loosely (a year, a season, the day of the report that tells it), is an entry (C5, C6);~~

*In:* **C1 [c6d6]. Only these rules and the owner's words limit what is told.** Every act, event or condition, and every word or sign of a person or body (a remark, comment, opinion, analysis, forecast, attitude or mood;

*In:* a signal, meant or not), that a source dates, however loosely (a year, a season, the day of the report that tells it), is a unit, and every unit is told in an entry (C5, C6, C7);

only C9 and C10 take one out.

Nothing else can narrow that: not a brief, its examples or its wording, not another agent's note, not earlier patches.

…

### C2 [57fb], Read it; nothing from memory

**C2 [57fb]. Read it; nothing from memory.** Every date, figure, name and quotation comes from a page you have read.

*Out:* ~~What you remember and have not checked is a lead (C32), never an entry.~~

*In:* What you remember and have not checked is a lead (C32), never told.

A copy's page you have not checked against the page image is not yet read.

### C3 [2cb7], What the calendar is

…

Not a narrative: a memory aid and a bibliographic record.

*Out:* ~~Each entry is a brief statement and its pointers.~~

*In:* Each entry is a brief statement of one unit or more, and its pointers.

Names, events.

…

Jan. 1, 1960, to Jan. 19, 1970, with November 1970 and the primary seasons of 1972 and 1976.

*Out:* ~~An act of 1959 or earlier is not an entry;~~

*In:* A unit of 1959 or earlier is not told;

the entry that recounts it may name it.

- Covered nations: any nation or state whose politics or policy a source we read treats (`sources/polities.yaml`, which grows as entries need it).

A state is a sovereign state or one of the American States.

*Out:* ~~An act of a province, a Land or a prefecture is an entry under its country's thread;~~

*In:* A unit of a province, a Land or a prefecture is told under its country's thread;

it gets no polity of its own.

### C4 [05b9], Threads

*Out:* ~~**C4 [05b9]. Threads.** A thread is where an entry is filed, never a test of whether it is one.~~

*In:* **C4 [05b9]. Threads.** A thread is where an entry is filed, never a test of whether a unit is told.

Every thread is its matter as the nation or state met it.

*Out:* ~~An event no thread fits goes under the nearest thread of its country, region or matter, and the patch proposes a new thread or subthread;~~

*In:* A unit no thread fits is filed under the nearest thread of its country, region or matter, and the patch proposes a new thread or subthread;

it is never passed over for want of a thread.

Choosing the thread:

…

### The heading C. What is an entry

*Out:* ~~C. What is an entry~~

*In:* C. What is told

### C5 [5070], The test

*Out:* ~~**C5 [5070]. The test.** Every act, event or condition, and every word or sign, within the span that the work being read dates, however loosely, is an entry, whether or not the calendar has it yet and whether or not a thread follows it.~~

*In:* **C5 [5070]. The test.** Every act, event or condition, and every word or sign, within the span that the work being read dates, however loosely, is a unit, and is told, whether or not the calendar tells it yet and whether or not a thread follows it.

Only C9 and C10 take anything out.

…

The term is never read narrowly.

The kinds below are kinds readers have passed over by mistake;

*Out:* ~~each is an entry.~~

*In:* each is a unit, and is told.

- *The public record*: messages, addresses, press conferences, orders, proclamations, signings, statutes, votes, hearings, reports, decisions, elections, nominations, appointments (an appointment made at a Cabinet sitting included).

…

- *The papers of government*: a staff or planning paper, a White House memorandum, a cable from an embassy, command or consulate, an intelligence memorandum or estimate.

*Out:* ~~Each is an entry, dated by the paper.~~

*Out:* ~~A FRUS document printed as a heading only is an entry for the act the heading records.~~

*In:* Each is a unit, dated by the paper.

*In:* A FRUS document printed as a heading only is told as the unit the heading records.

- *The parties and the members*, never "minor": the statements, meetings, decisions, factions and allied groups of any party in any covered nation, in or out of power; the dated public word on policy or politics of any legislator, governor, party officer or party figure out of office.

…

Follow such a body and its leaders from their beginnings, not from the day a government took notice.

*Out:* ~~The first notice Washington or a counterpart took is an entry of its own (its tag:~~

*In:* The first notice Washington or a counterpart took is a unit, and heads an entry of its own (its tag:

`notes/guide/entries.md`).

…

- *The press*, where it treats politics or current events and has reach, influence or access, in every covered nation: its comment, its decisions on what to cover, its coverage where a work or a record treats it as an event, and its people's dealings with officials.

*Out:* ~~An article a work cites, even only in a note, is an entry where the citation dates it within the span and says what it says.~~

*In:* An article a work cites, even only in a note, is a unit where the citation dates it within the span and says what it says.

The daily list:

…

- *Trips and the operations of an event*: a trip, tour or campaign swing, its places named; the days, stops, actions and incidents of an event the calendar records.

*Out:* ~~- *A report*: every act of any body, and every happening at a named place, that a report tells is an entry, dated by the report where it has no day of its own.~~

*Out:* ~~A meeting called is an entry, with "Check: whether it met".~~

*Out:* ~~A planned act is an entry, with "Check: that it took place as announced".~~

*In:* - *A report*: every act of any body, and every happening at a named place, that a report tells is a unit, dated by the report where it has no day of its own.

*In:* A meeting called is a unit, told with "Check: whether it met".

*In:* A planned act is a unit, told with "Check: that it took place as announced".

The report's own points (its findings, arguments and figures) go in its line;

*Out:* ~~each separate act it tells is an entry of its own.~~

*In:* each separate act it tells is a unit of its own.

A figure tied to no place and no day (a national total) goes in the line of the report's own entry.

…

### C6 [69ba], Loose dates and dates by report

*Out:* ~~**C6 [69ba]. Loose dates and dates by report.** An event a source dates only to a year, month, season or stretch of days is dated so (`date: '1961'`, `'1961-03'`), with its place in the month in `at:` where the source gives one ("July, after the convention").~~

*In:* **C6 [69ba]. Loose dates and dates by report.** A unit a source dates only to a year, month, season or stretch of days is dated so (`date: '1961'`, `'1961-03'`), with its place in the month in `at:` where the source gives one ("July, after the convention").

A season word is dated by the source's own calendar, and `when` says so ("1961, early winter (Chinese seasons)"); the season's days come from an authority on that calendar, cited in the note, with "Check: the season's days" until one is read (`notes/guide/entries.md`, "Loose dates").

Never "undated": only what no source dates even to the year is undated, and it is a lead.

*Out:* ~~An event a source reports without a day of its own is dated by the report:~~

*Out:* ~~`when: 'By July 2'`, `date:` the report's day, and "Check: the day".~~

*Out:* ~~"Yesterday" or "last week" in a report dates the event by the report's day.~~

*In:* A unit a source reports without a day of its own is dated by the report: heading an entry of its own, `when: 'By July 2'`, `date:` the report's day, and "Check: the day";

*In:* joined to the report's entry, it is given as reported (C7, C27).

*In:* "Yesterday" or "last week" in a report dates the unit by the report's day.

The forms:

…

### C7 [42d6], One event, one entry; an entry is one event-day

*Now:*

**C7 [42d6]. One event, one entry; an entry is one event-day.** Each act is its own entry, dated by its own record: an announcement and the act it announces, hearings and the vote, a note and its reply, a call and a comment written after it. Spans of two or three days are good, a week the limit. Where an entry of one day has two acts and the record gives an hour for one, split it. One event that touches several threads is one entry, with `also:`. A sitting (an NSC meeting, a session, a conference) is one entry, whose line names every item, speech or statement made at it. Where that line would run past about 100 words (C8), each item the record shows discussed, and each speech or statement of substance, becomes a part of the sitting (`part_of`); the sitting's line keeps the rest and names the parts. Like acts of unnamed actors (greetings from several bodies to one congress), on one day, one matter and one place, may share one entry; so may such acts in several places, where none of those places has another entry of the same thread that day. Each body or place is named in the line, and every place is in the place field. An act of a named person is always its own entry. The event's first entry keeps its bibliography; the rest point back. Where `follows:` links two entries, on one day or across days, the build prints "See" both ways, with a few words on what is seen ("See Mar. 4 (delivered)"). Before you add an entry, run `./bib dupes` on it and compare it with every entry the list gives: the entries, in the tree, the ledger and the inbox, of its day and the days either side that share a thread, a name, a place or many words with it. Where one records the event, add to that one. File a new entry under the thread its matter belongs to; never change an id, a thread or a tag to keep an entry off the list.

*Proposed:*

**C7 [42d6]. Units and entries.** A unit is the least thing the calendar tells: one act, event or condition, or one word or sign, of one actor, with its own day. An entry tells one unit or more; no unit is divided between entries, and none is told in two. A unit is *told* where an entry's line gives its actor, its substance and its day (its own day, where that differs from the entry's: "at a meeting on Mar. 3"). Naming a unit is not telling it. A line may recall in a clause a unit another entry tells, as far as the line needs it to be read; that is not a second telling so long as the clause adds nothing to that entry, and what it would add goes into that entry (C17). Each unit is dated by its own record: an act and its announcement, hearings and the vote, a note and its reply, a call and a comment written after it are each a unit. A unit that touches several threads is told once, with `also:`. An entry may join units, and a reader, an audit or a merge may split an entry, by C7a. Where C7a allows either, either is right: it is no fault, and an audit or a merge leaves it as written. An act of a named person is always told, with the person named, and is always a viable seed of a new entry: it may head an entry of its own (C7a, "Either way"). Before you add an entry, compare it with each entry `./bib dupes` lists for it; where one tells the unit, add to that one. File a new entry under the thread its matter belongs to; never change an id, a thread or a tag to keep an entry off the list.

**C7a [new]. Joining and splitting.** The standards, from the owner's rulings (`notes/dupes-trial/owner/`). A unit is *discrete* where it has its own occasion, actor and substance, particular enough that a reader could tell whether another entry tells it (a named meeting between named people, a dateable proposal tabled at a conference, a promise one government made another). A text is *rich* where it gives particulars of its own (the day, the place, the people, the substance, a cause, an effect); two texts are *severable* where each can be read without the other.

- *Apart*, each in an entry of its own: discrete units with records of their own on different days (a preliminary talk and the meeting it prepares; an arrival, the talks, the departure; a note and its publication); a report of a unit that adds substance of its own, linked to it by `follows:`; two units each told richly and severable in the record; and, in an entry that joins two units, one for which the record gives an hour.
- *Joined* to the entry of the sitting or record where they were expressed, as their holder's word (C27): a speaker's views, reading, understanding or forecast; a government's position, plans, intentions or course of conduct as its spokesman gives them; a condition or course of events not discrete enough to trace ("the demonstrations", "a reluctance"); vague indications or suggestions; a sub-point of the matter discussed; a plan with no date of its own. Also joined: a report that adds nothing to the unit it reports (it is cited there); a covering paper that adds nothing (C8); a thin text to the rich one it repeats. These are split out only for length.
- *Either way*: a discrete unit told at a sitting or in a record (the act itself; the telling of it stays with the sitting) may head an entry of its own, or be told in the sitting's or record's line with its teller named ("by Ayub's account to Harriman"). So may like units of unnamed actors (greetings from several bodies to one congress) on one day, one matter and one place, and such units in several places where none of those places has another entry of the same thread that day; each body and place is named in the line, and every place is in the place field.
- *Length and days*: an entry is one day; spans of two or three days are good, a week the limit. A sitting (an NSC meeting, a session, a conference) is one entry, whose line names every unit told at it. Where a line would run past about 100 words (C8), each item discussed and each speech or statement of substance is split out as a part, and the line names each part. An appendix or enclosure is not a unit for being separate in the record.

The links between entries:

- `part_of`: an entry split out of a sitting or record whose entry tells the rest and names it.
- `follows:`: two entries, one answering, reporting, announcing or carrying out the other; the build prints "See" both ways, with a few words ("See Mar. 4 (delivered)").
- The pointer back: the event's first entry keeps its bibliography (C21); later entries point to it in their notes ("See [[id]]").
- `perhaps:`: two entries that may tell one unit, where the source in hand does not settle it (a bare notice of a talk that may be one the calendar has): written instead of a guess, never a fault, printed both ways ("Perhaps Mar. 4"). Whoever reads the other entry's source settles it: joins the two, links them by `follows:` or `part_of`, or takes the link out.

### C8 [4023], A record's entry gives its substance

*Out:* ~~**C8 [4023]. A record's entry gives its substance.** The line gives the act and its substance: what was proposed, argued, asked, refused or decided, and the figures, in the record's terms.~~

*In:* **C8 [4023]. A record's entry gives its substance.** The line gives each unit it tells, with its substance: what was proposed, argued, asked, refused or decided, and the figures, in the record's terms.

That a letter "on" a subject was written is not enough.

A document's form and number (telegram 18, airgram A-2), its classification, its file and its transmission go in the cite, never in the line.

*Out:* ~~A covering memorandum that adds nothing of its own is no entry where what it covers is entered;~~

*In:* A covering memorandum that adds nothing of its own is no unit where what it covers is told;

it is cited there.

*Out:* ~~One that adds substance of its own is an entry.~~

*Out:* ~~Minutes and a memorandum of conversation are the record of the meeting, not an act of their own: their entry is the meeting's entry.~~

*Out:* ~~A debrief or report of the meeting made afterwards to others is an entry of its own.~~

*In:* One that adds substance of its own is a unit.

*In:* Minutes and a memorandum of conversation are the record of the meeting, not a unit of their own: they are told in the meeting's entry.

*In:* A debrief or report of the meeting made afterwards to others is a unit of its own.

*In:* A participant's memorandum of the meeting, for the file or for a superior, is the meeting's record, though written afterwards: it is told in the meeting's entry, and is a unit of its own only where it adds argument or recommendation.

Minutes are a sitting (C7): the sitting's line names every item of business they list, with what they say of it: what was decided, argued or put off.

…

### C9 [97c5], What is not an entry

*Out:* ~~**C9 [97c5]. What is not an entry.** Only:~~

*In:* **C9 [97c5]. What is not told.** Only:

- *Outside the brief*: outside the span (C3); or a sport, or a work of art or entertainment, with no trace in politics or policy.

*Out:* ~~A crime is an entry.~~

*Out:* ~~A public figure's life off the job is an entry (C5).~~

*Out:* ~~The art and culture of the socialist states, and what their press prints of it, are entries;~~

*In:* A crime is a unit.

*In:* A public figure's life off the job is a unit (C5).

*In:* The art and culture of the socialist states, and what their press prints of it, are units;

their sport is not, unless it left a trace.

- *Private*: the routine of a household or a day (a meal, sleep, the weather).

…

- *Covering papers*: a covering note or a transmittal that adds nothing of its own.

*Out:* ~~A draft not sent, and the preparation of a meeting, are entries.~~

*In:* A draft not sent, and the preparation of a meeting, are units.

- *Chinese domestic reports*: in *Renmin ribao*'s reports on China's own economic and social affairs, one workshop's, worker's or commune's tool, output record or model deed, unless it is the first of its kind in the country;

*Out:* ~~and a later report of a development already entered, unless it adds an act.~~

*In:* and a later report of a development already told, unless it adds a unit.

The clauses and the log of what is passed over:

…

(without citing it there), "adds nothing", "left for a later pass" and "left for the audit" are not grounds.

*Out:* ~~Run `python3 tools/daybook/leaveouts.py` on your note before you report: every line it prints is an item to enter, or to give its ground.~~

*In:* A unit joined to another entry is told there (C7), not passed over.

*In:* Run `python3 tools/daybook/leaveouts.py` on your note before you report: every line it prints is a unit to tell, or to give its ground.

### C10 [d06f], An item the owner cut short

*Out:* ~~**C10 [d06f]. An item the owner cut short.** In the newspaper pages, clippings and screenshots the owner supplies, where the owner appears to have left an item out on purpose (only its headline, its tail or the edge of its column shows, beside items given whole), do not enter that item's matter and do not file it as a lead.~~

*In:* **C10 [d06f]. An item the owner cut short.** In the newspaper pages, clippings and screenshots the owner supplies, where the owner appears to have left an item out on purpose (only its headline, its tail or the edge of its column shows, beside items given whole), do not tell that item's matter and do not file it as a lead.

This gives way to the owner's words, to the same matter in an item given whole, and to a cut that looks like an accident.

…

### C17 [c749], Build on the entry

**C17 [c749]. Build on the entry.** A reader or auditor may, and should, add to an entry already in.

*Out:* ~~Where a source you cite gives more of the entry's own act than `c` says (who took part, the number, the words spoken, what was decided, the hour), put it into `c` by `add-words`, with the source cited for those words, and tag each person added.~~

*Out:* ~~A parenthetical is not a second entry: a list of those present, a speech's points or a figure belong in `c`.~~

*Out:* ~~An audit checks every entry against its cites and moves into `c` what a cite's parenthetical has of the entry's own act.~~

*In:* Where a source you cite gives more of a unit the entry tells than `c` says (who took part, the number, the words spoken, what was decided, the hour), put it into `c` by `add-words`, with the source cited for those words, and tag each person added.

*In:* Where a source gives a unit the calendar does not tell, and C7a allows it to be joined to an entry already in, join it there by `add-words`, with the source cited for those words, rather than open a new entry; where C7a allows either way, joining is preferred, but a new entry is no fault.

*In:* A parenthetical is not a unit of its own: a list of those present, a speech's points or a figure belong in `c`.

*In:* An audit checks every entry against its cites and moves into `c` what a cite's parenthetical has of the units the entry tells.

### C27 [ee3a], Accounts

…

A scholar's own reading of an act goes to a variant or the gloss (C15), not the line; a participant's account stays in the line as "X writes".

*Out:* ~~A journalist's narrative is a secondary source: date its events by the record where there is one.~~

*In:* A journalist's narrative is a secondary source: date its units by the record where there is one.

*In:* What someone reports is given as their report ("Ayub tells Harriman", "McCloy reports"), never as plain fact, joined or not.

### C30 [683e], Register the witnesses

…

Independence is counted by distinct roots and agents, never by works.

*Out:* ~~The record that constitutes the act (the statute, the order, the decision, the certified canvass) closes the units it constitutes.~~

*In:* The record that constitutes the act (the statute, the order, the decision, the certified canvass) closes the parts of the line it constitutes.

The forms:

…

### C31 [14ea], Passed over

*Out:* ~~**C31 [14ea]. Passed over.** Your book-check file has a section "## Passed over": every dated event within the span that your source treats and you did not enter, a row each (page, date, the event in a few words, and which ground of C9 or C10).~~

*In:* **C31 [14ea]. Passed over.** Your book-check file has a section "## Passed over": every unit within the span that your source dates and you did not tell, a row each (page, date, the unit in a few words, and which ground of C9 or C10).

Say how the list was made.

*Out:* ~~Never pass over a class of events in a blanket ("minor throughout").~~

*In:* Never pass over a class of units in a blanket ("minor throughout").

Want of room is not a ground: stop at a page boundary and say which pages are left.

…

### C32 [23ef], Leads

*Out:* ~~**C32 [23ef]. Leads.** A lead is only what cannot yet go into the calendar from a source in hand: a source not reached or a host refused, an event no source read dates, a figure no source read gives, a thing you remember and have not checked, a press figure to propose.~~

*Out:* ~~An event a source in hand dates, however loosely, is an entry, not a lead;~~

*Out:* ~~so is an event reported with a partial or estimated figure (enter the source's figure, and "Check:" for the final one).~~

*In:* **C32 [23ef]. Leads.** A lead is only what cannot yet go into the calendar from a source in hand: a source not reached or a host refused, a unit no source read dates, a figure no source read gives, a thing you remember and have not checked, a press figure to propose.

*In:* A unit a source in hand dates, however loosely, is told, not a lead;

*In:* so is a unit reported with a partial or estimated figure (tell the source's figure, and "Check:" for the final one).

Leads go at the end of your book-check file, under the headings of `notes/leads.md`, with the entry concerned and where to look.

## `rules/briefs/reader.md`

### The work, for each source in order: 2

*Out:* ~~2. The whole source against the calendar over its span: each event the calendar has that the source treats takes its cite;~~

*Out:* ~~each event it lacks is a new entry (C5 to C10).~~

*Out:* ~~Run `./bib dupes` on each event before you add it, and compare it with every entry the list gives;~~

*Out:* ~~where one records the event, add to that one.~~

*In:* 2. The whole source against the calendar over its span: each unit the calendar tells that the source treats takes its cite;

*In:* each unit it does not tell is told, in a new entry or joined to one already in where C7a allows (C5 to C10, C17).

*In:* For each new entry: claim it in the ledger, then run `./bib dupes <id>` on it, alone, and compare it with every entry the list gives, before you write its `add`.

*In:* Where one tells the unit, add to that one and release your claim (`./bib ledger drop`).

*In:* `./bib patch-check` refuses an `add` on which `./bib dupes <id>` was not run.

### The faults audits find most often: 3

*Out:* ~~3. Calling an event "not found" without running `./bib dupes` on it, and without a search by date, name and thread.~~

*Out:* ~~4. Two acts in one entry (C7).~~

*In:* 3. Calling a unit "not found" without running `./bib dupes` on it, and without a search by date, name and thread.

Faults 5 to 11 stand as they are, numbered 4 to 10.

## `rules/briefs/auditor.md`

### The work: 1

…

Each cite: does the page support what it is cited for (C25, C26)?

*Out:* ~~Each new entry: is the act on the page, dated as the page dates it, one act to an entry (C7), with the record's substance (C8), in the house prose (C11)?~~

*In:* Each new entry: is each unit it tells on the page, dated as the page dates it, told in this entry and no other, joined or split as C7a allows (C7, C7a), given as someone's report where it is one (C27), with the record's substance (C8), in the house prose (C11)?

Each field (date, place, time) against the record (C14).

*In:* A join or a split that C7a allows either way is no fault: leave it as the reader made it.

Tags, places and threads a script set: check one entry in five, and all of them if you find two faults.

### The work: 5

*Out:* ~~5. Each entry against its cites (C17): what a cite's parenthetical gives of the entry's own act goes into `c`.~~

*In:* 5. Each entry against its cites (C17): what a cite's parenthetical gives of the units the entry tells goes into `c`.

## `rules/briefs/merger.md`

### The work, for each patch in order: 3

3. After: settle every conflict and flagged duplicate the merge wrote (`./bib conflicts`;

*Out:* ~~`resolve`, `combine`), by the rules, never by dropping a cite or a sentence another run wrote.~~

*In:* `resolve`, `combine`), by the rules, never by dropping a cite or a sentence another run wrote: a flagged pair that tells one unit is joined (`combine`);

*In:* one that C7a allows either way stands (`resolve --take keep`).

Copy the run's leads into `notes/leads.md` and its press lines into `notes/press.md`.

## `rules/README.md`

### Limits

*Out:* ~~| `rules/content.md` | 32 KB |~~

*In:* | `rules/content.md` | 36 KB |

## `notes/guide/changing.md`

### A new paragraph, before "Changing the code"

*In:* **Comparing a new entry** (C7, which keeps only the rule; this is the procedure): before you add an entry, run `./bib dupes <id>` on it and compare it with every entry the list gives: the entries, in the tree, the ledger and the inbox, of its day and the days either side that share a thread, a name, a place or many words with it.

*In:* Where one tells the unit, add to that one.

*In:* Where the inbox holds `inbox/.require-dupes`, `./bib patch-check` refuses an `add` on which `./bib dupes <id>` was not run.
