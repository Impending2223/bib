# Duplicates: the rule changes, as diffs

A preview of `work/proposals/duplicates-rules.md`, made Dec. 17, 2026 at the owner's asking ("Can you show me what the rule diffs would look like?"). Nothing here is in force: the rules are unchanged until the owner rules on the proposal. Each rule is one paragraph in its file; to make the changes readable, each changed paragraph is shown cut at its sentences, each sentence a paragraph of its own. A sentence marked *Out:* and struck through is taken out; one marked *In:* is put in; one with no mark stands as it is, shown for context. Where a change falls inside a long sentence, that sentence is cut at its semicolons as well. "…" marks the parts of the paragraph left out of the view. Made with `python3 tools/workflow/rulediff.py OLD_ROOT NEW_ROOT rules/content.md rules/briefs/reader.md rules/briefs/auditor.md`.

The proposals they carry out: C1, C5 and the first part of C7, proposal 1 (the reported act); C8's first part, proposal 2 (thin reports); C7's second part, proposals 3 and 5 (the passing mention, `perhaps:`); C8's second part, proposal 6 (a participant's memorandum); C27 and the auditor's brief, proposal 4 (whose account); the reader's brief, section 7 (arm C). The reader's fault 12 and the auditor's check against splitting items out of a sitting follow from proposal 1 and were not in the proposal; they are offered here. The `perhaps:` sentences in C7 are the session's wording; the proposal gave none.

Ruled by the owner on Dec. 17, 2026, and shown so here: option (a) for a participant's memorandum ("Take option (a) for McGhee"), in the wording "for the file or for a superior"; "a dateable proposal", not "a dated proposal", in C7, so that a proposal the source dates only loosely is not passed over ("Make \"dated proposal\" \"dateable proposal\""); `perhaps:` printed on the pages ("put perhaps: on the pages"), both ways, as "Perhaps Mar. 4".

Not shown, because they are not rules: the `perhaps:` field in the entry schema, `./bib check`, `./bib dupes`, the merge flag and the build, with tests, and its line in `notes/guide/entries.md`; the mark `inbox/.require-dupes` in the shared inbox, which turns on arm C's refusal in `./bib patch-check`. Taken, the rules are stamped again (`./bib rules stamp`), and C1, C5, C7, C8 and C27 keep their numbers and keys.

## `rules/content.md`

### C1 [c6d6], Only these rules and the owner's words limit what is an entry

**C1 [c6d6]. Only these rules and the owner's words limit what is an entry.** Every act, event or condition, and every word or sign of a person or body (a remark, comment, opinion, analysis, forecast, attitude or mood;

a signal, meant or not), that a source dates, however loosely (a year, a season, the day of the report that tells it), is an entry (C5, C6);

*Out:* ~~only C9 and C10 take one out.~~

*In:* an item of a sitting is entered in the sitting's line or as a part of it, and that is its entry (C7).

*In:* Only C9 and C10 take one out.

Nothing else can narrow that: not a brief, its examples or its wording, not another agent's note, not earlier patches.

…

### C5 [5070], The test: A report

…

A figure tied to no place and no day (a national total) goes in the line of the report's own entry.

*In:* A report given at a sitting follows C7 on reported acts.

### C7 [42d6], One event, one entry; an entry is one event-day

…

A sitting (an NSC meeting, a session, a conference) is one entry, whose line names every item, speech or statement made at it.

*In:* An act done elsewhere or earlier and reported at a sitting (told, relayed or read out there) is an item of the sitting, in its line or as a part, unless it is a discrete act: one with its own occasion, its own actor and its own substance, told with enough particulars that a reader could tell whether another entry is the same act (a named meeting between named people, a dateable proposal tabled at a conference, a promise one government made another).

*In:* A discrete act may have an entry of its own or be folded into the sitting as an item, with its teller named; either is right, and neither is a fault for the audit or the merge.

*In:* A speaker's views, reading or understanding; a government's position, plans, intentions or course of conduct as its spokesman gives them; vague indications or suggestions; a sub-point of the matter discussed: these are items of the sitting, never entries of their own.

Where that line would run past about 100 words (C8), each item the record shows discussed, and each speech or statement of substance, becomes a part of the sitting (`part_of`); the sitting's line keeps the rest and names the parts.

…

Where `follows:` links two entries, on one day or across days, the build prints "See" both ways, with a few words on what is seen ("See Mar. 4 (delivered)").

*In:* A clause in one entry's line that names or refers to the act another entry records, even with its gist or the speaker's view of it, does not repeat that act: both entries stand, linked by `follows:`.

*In:* A line that gives the substance of another entry's act (what was decided, proposed, said or done, in its particulars) repeats it: trim it to a mention, or fold the two.

*In:* Where two entries may record one act, or overlap, and the source in hand does not settle it, write `perhaps:` with the other's id; never fold on a guess.

*In:* The build prints it both ways, as "Perhaps Mar. 4".

*In:* A `perhaps:` is not a fault: a later reader of the other entry's source settles it, by folding the two, by `follows:`, or by taking it out.

Before you add an entry, run `./bib dupes` on it and compare it with every entry the list gives: the entries, in the tree, the ledger and the inbox, of its day and the days either side that share a thread, a name, a place or many words with it.

…

### C8 [4023], A record's entry gives its substance

…

One that adds substance of its own is an entry.

*In:* So too a report of an act: one that tells no more than the act's own entry, made at about the same time, is cited on that entry, not entered; one that adds substance of its own is an entry, linked to the act by `follows:`.

*In:* An intention or plan with no date of its own is entered with the sitting or record where it was expressed.

*In:* An appendix or enclosure is no entry for being one; what it records is entered by these rules.

Minutes and a memorandum of conversation are the record of the meeting, not an act of their own: their entry is the meeting's entry.

A debrief or report of the meeting made afterwards to others is an entry of its own.

*In:* A memorandum of the meeting by one who was there, for the file or for a superior, is the meeting's record and its entry, though written afterwards and sent to one who was not there; it is an entry of its own only where it adds argument or recommendation of its own.

Minutes are a sitting (C7): the sitting's line names every item of business they list, with what they say of it: what was decided, argued or put off.

…

### C27 [ee3a], Accounts

…

A journalist's narrative is a secondary source: date its events by the record where there is one.

*In:* What someone reports at a sitting, or in a record, is given as their report ("Ayub tells Harriman", "McCloy reports"), never as plain fact, whether it stands as an item of the sitting or as an entry of its own.

## `rules/briefs/reader.md`

### The work, for each source in order: 2

2. The whole source against the calendar over its span: each event the calendar has that the source treats takes its cite; each event it lacks is a new entry (C5 to C10).

*Out:* ~~Run `./bib dupes` on each event before you add it, and compare it with every entry the list gives;~~

*Out:* ~~where one records the event, add to that one.~~

*In:* For each new entry: claim it in the ledger, then run `./bib dupes <id>` on it, alone, and compare it with every entry the list gives, before you write its `add`.

*In:* Where one records the event, add to that one and release your claim (`./bib ledger drop`).

*In:* `./bib patch-check` refuses an `add` on which `./bib dupes <id>` was not run.

### The faults audits find most often: 12

*In:* 12. Splitting out of a sitting, as an entry of its own, an item reported there that is not a discrete act (C7).

## `rules/briefs/auditor.md`

### The work: 1

…

Each cite: does the page support what it is cited for (C25, C26)?

*Out:* ~~Each new entry: is the act on the page, dated as the page dates it, one act to an entry (C7), with the record's substance (C8), in the house prose (C11)?~~

*In:* Each new entry: is the act on the page, dated as the page dates it, one act to an entry and not an item of a sitting already entered (C7), given as someone's report where it is one (C27), with the record's substance (C8), in the house prose (C11)?

Each field (date, place, time) against the record (C14).

…
