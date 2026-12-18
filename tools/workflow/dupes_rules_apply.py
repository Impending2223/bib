"""Carry out work/proposals/duplicates-rules.md on a copy of the tree (or on the tree, once the owner rules).

    python3 tools/workflow/dupes_rules_apply.py ROOT

Rewrites rules/content.md (the unit and coverage; C7 on units and entries; a new rule, C7a until stamped, on joining
and splitting), the reader's, auditor's and merger's briefs, the size limit of rules/content.md in rules/README.md, and
notes/guide/changing.md (the duplicate search the rule gives up). Each change is an exact replacement that must match
once, so the script refuses if the rules have moved since the proposal was written. Then run ./bib rules stamp.

STYLE 1 (Dec. 17, 2026): written for the owner's preview of the redraft (notes/dupes-trial/rule-diffs.md).
STYLE 2 (Dec. 17, 2026): the two drafts merged, on the owner's word: the second draft's C7 and C8 (C7a here), its
reading of "viable seed", `part_of` kept.
"""
import os, sys


def apply(R):

    def ed(path, pairs):
        p = os.path.join(R, path); s = open(p).read()
        for a, b in pairs:
            assert s.count(a) == 1, (path, a[:80], s.count(a))
            s = s.replace(a, b)
        open(p, "w").write(s)

    content = open(os.path.join(R, "rules/content.md")).read()
    c7_old = next(l for l in content.split("\n") if l.startswith("**C7 [42d6]."))
    C7 = "**C7 [42d6]. Units and entries.** A unit is the least thing the calendar tells: one act, event or condition, or one word or sign, of one actor, with its own day. An entry tells one unit or more; no unit is divided between entries, and none is told in two. A unit is *told* where an entry's line gives its actor, its substance and its day (its own day, where that differs from the entry's: \"at a meeting on Mar. 3\"). Naming a unit is not telling it. A line may recall in a clause a unit another entry tells, as far as the line needs it to be read; that is not a second telling so long as the clause adds nothing to that entry, and what it would add goes into that entry (C17). Each unit is dated by its own record: an act and its announcement, hearings and the vote, a note and its reply, a call and a comment written after it are each a unit. A unit that touches several threads is told once, with `also:`. An entry may join units, and a reader, an audit or a merge may split an entry, by C7a. Where C7a allows either, either is right: it is no fault, and an audit or a merge leaves it as written. An act of a named person is always told, with the person named, and is always a viable seed of a new entry: it may head an entry of its own (C7a, \"Either way\"). Before you add an entry, compare it with each entry `./bib dupes` lists for it; where one tells the unit, add to that one. File a new entry under the thread its matter belongs to; never change an id, a thread or a tag to keep an entry off the list.\n\n**C7a [new]. Joining and splitting.** A unit is *discrete* where it has its own occasion, actor and substance, particular enough that a reader could tell whether another entry tells it (a named meeting between named people, a dateable proposal tabled at a conference, a promise one government made another). A text is *rich* where it gives particulars of its own (the day, the place, the people, the substance, a cause, an effect); two texts are *severable* where each can be read without the other.\n- *Apart*, each in an entry of its own: discrete units with records of their own on different days (a preliminary talk and the meeting it prepares; an arrival, the talks, the departure; a note and its publication); a report of a unit that adds substance of its own, linked to it by `follows:`; two units each told richly and severable in the record; and, in an entry that joins two units, one for which the record gives an hour.\n- *Joined* to the entry of the sitting or record where they were expressed, as their holder's word (C27): a speaker's views, reading, understanding or forecast; a government's position, plans, intentions or course of conduct as its spokesman gives them; a condition or course of events not discrete enough to trace (\"the demonstrations\", \"a reluctance\"); vague indications or suggestions; a sub-point of the matter discussed; a plan with no date of its own. Also joined: a report that adds nothing to the unit it reports (it is cited there); a covering paper that adds nothing (C8); a thin text to the rich one it repeats. These are split out only for length.\n- *Either way*: a discrete unit told at a sitting or in a record (the act itself; the telling of it stays with the sitting) may head an entry of its own, or be told in the sitting's or record's line with its teller named (\"by Ayub's account to Harriman\"). So may like units of unnamed actors (greetings from several bodies to one congress) on one day, one matter and one place, and such units in several places where none of those places has another entry of the same thread that day; each body and place is named in the line, and every place is in the place field.\n- *Length and days*: an entry is one day; spans of two or three days are good, a week the limit. A sitting (an NSC meeting, a session, a conference) is one entry, whose line names every unit told at it. Where a line would run past about 100 words (C8), each item discussed and each speech or statement of substance is split out as a part, and the line names each part. An appendix or enclosure is not a unit for being separate in the record.\n\nThe links between entries:\n- `part_of`: an entry split out of a sitting or record whose entry tells the rest and names it.\n- `follows:`: two entries, one answering, reporting, announcing or carrying out the other; the build prints \"See\" both ways, with a few words (\"See Mar. 4 (delivered)\").\n- The pointer back: the event's first entry keeps its bibliography (C21); later entries point to it in their notes (\"See [[id]]\").\n- `perhaps:`: two entries that may tell one unit, where the source in hand does not settle it (a bare notice of a talk that may be one the calendar has): written instead of a guess, never a fault, printed both ways (\"Perhaps Mar. 4\"). Whoever reads the other entry's source settles it: joins the two, links them by `follows:` or `part_of`, or takes the link out."

    ed("rules/content.md", [
     # C1
     ("**C1 [c6d6]. Only these rules and the owner's words limit what is an entry.**",
      "**C1 [c6d6]. Only these rules and the owner's words limit what is told.**"),
     ("the day of the report that tells it), is an entry (C5, C6); only C9 and C10 take one out.",
      "the day of the report that tells it), is a unit, and every unit is told in an entry (C5, C6, C7); only C9 and C10 take one out."),
     # C2
     ("What you remember and have not checked is a lead (C32), never an entry.",
      "What you remember and have not checked is a lead (C32), never told."),
     # C3
     ("Each entry is a brief statement and its pointers. Names, events.",
      "Each entry is a brief statement of one unit or more, and its pointers. Names, events."),
     ("An act of 1959 or earlier is not an entry; the entry that recounts it may name it.",
      "A unit of 1959 or earlier is not told; the entry that recounts it may name it."),
     ("An act of a province, a Land or a prefecture is an entry under its country's thread;",
      "A unit of a province, a Land or a prefecture is told under its country's thread;"),
     # C4
     ("A thread is where an entry is filed, never a test of whether it is one.",
      "A thread is where an entry is filed, never a test of whether a unit is told."),
     ("An event no thread fits goes under the nearest thread",
      "A unit no thread fits is filed under the nearest thread"),
     # heading
     ("## C. What is an entry", "## C. What is told"),
     # C5
     ("within the span that the work being read dates, however loosely, is an entry, whether or not the calendar has it yet",
      "within the span that the work being read dates, however loosely, is a unit, and is told, whether or not the calendar tells it yet"),
     ("The kinds below are kinds readers have passed over by mistake; each is an entry.",
      "The kinds below are kinds readers have passed over by mistake; each is a unit, and is told."),
     ("Each is an entry, dated by the paper. A FRUS document printed as a heading only is an entry for the act the heading records.",
      "Each is a unit, dated by the paper. A FRUS document printed as a heading only is told as the unit the heading records."),
     ("The first notice Washington or a counterpart took is an entry of its own",
      "The first notice Washington or a counterpart took is a unit, and heads an entry of its own"),
     ("An article a work cites, even only in a note, is an entry where the citation dates it",
      "An article a work cites, even only in a note, is a unit where the citation dates it"),
     ("that a report tells is an entry, dated by the report where it has no day of its own. A meeting called is an entry, with \"Check: whether it met\". A planned act is an entry, with \"Check: that it took place as announced\".",
      "that a report tells is a unit, dated by the report where it has no day of its own. A meeting called is a unit, told with \"Check: whether it met\". A planned act is a unit, told with \"Check: that it took place as announced\"."),
     ("each separate act it tells is an entry of its own.",
      "each separate act it tells is a unit of its own."),
     # C6
     ("**C6 [69ba]. Loose dates and dates by report.** An event a source dates only to",
      "**C6 [69ba]. Loose dates and dates by report.** A unit a source dates only to"),
     ("An event a source reports without a day of its own is dated by the report: `when: 'By July 2'`, `date:` the report's day, and \"Check: the day\". \"Yesterday\" or \"last week\" in a report dates the event by the report's day.",
      "A unit a source reports without a day of its own is dated by the report: heading an entry of its own, `when: 'By July 2'`, `date:` the report's day, and \"Check: the day\"; joined to the report's entry, it is given as reported (C7, C27). \"Yesterday\" or \"last week\" in a report dates the unit by the report's day."),
     # C7
     (c7_old, C7),
     # C8
     ("The line gives the act and its substance:",
      "The line gives each unit it tells, with its substance:"),
     ("A covering memorandum that adds nothing of its own is no entry where what it covers is entered; it is cited there. One that adds substance of its own is an entry. Minutes and a memorandum of conversation are the record of the meeting, not an act of their own: their entry is the meeting's entry. A debrief or report of the meeting made afterwards to others is an entry of its own.",
      "A covering memorandum that adds nothing of its own is no unit where what it covers is told; it is cited there. One that adds substance of its own is a unit. Minutes and a memorandum of conversation are the record of the meeting, not a unit of their own: they are told in the meeting's entry. A debrief or report of the meeting made afterwards to others is a unit of its own. A participant's memorandum of the meeting, for the file or for a superior, is the meeting's record, though written afterwards: it is told in the meeting's entry, and is a unit of its own only where it adds argument or recommendation."),
     # C9
     ("**C9 [97c5]. What is not an entry.** Only:", "**C9 [97c5]. What is not told.** Only:"),
     ("A crime is an entry. A public figure's life off the job is an entry (C5). The art and culture of the socialist states, and what their press prints of it, are entries;",
      "A crime is a unit. A public figure's life off the job is a unit (C5). The art and culture of the socialist states, and what their press prints of it, are units;"),
     ("A draft not sent, and the preparation of a meeting, are entries.",
      "A draft not sent, and the preparation of a meeting, are units."),
     ("and a later report of a development already entered, unless it adds an act.",
      "and a later report of a development already told, unless it adds a unit."),
     ("\"left for the audit\" are not grounds. Run `python3 tools/daybook/leaveouts.py` on your note before you report: every line it prints is an item to enter, or to give its ground.",
      "\"left for the audit\" are not grounds. A unit joined to another entry is told there (C7), not passed over. Run `python3 tools/daybook/leaveouts.py` on your note before you report: every line it prints is a unit to tell, or to give its ground."),
     # C10
     ("do not enter that item's matter and do not file it as a lead.",
      "do not tell that item's matter and do not file it as a lead."),
     # C17
     ("Where a source you cite gives more of the entry's own act than `c` says",
      "Where a source you cite gives more of a unit the entry tells than `c` says"),
     ("and tag each person added. A parenthetical",
      "and tag each person added. Where a source gives a unit the calendar does not tell, and C7a allows it to be joined to an entry already in, join it there by `add-words`, with the source cited for those words, rather than open a new entry; where C7a allows either way, joining is preferred, but a new entry is no fault. A parenthetical"),
     ("A parenthetical is not a second entry:",
      "A parenthetical is not a unit of its own:"),
     ("moves into `c` what a cite's parenthetical has of the entry's own act.",
      "moves into `c` what a cite's parenthetical has of the units the entry tells."),
     # C27
     ("A journalist's narrative is a secondary source: date its events by the record where there is one.",
      "A journalist's narrative is a secondary source: date its units by the record where there is one. What someone reports is given as their report (\"Ayub tells Harriman\", \"McCloy reports\"), never as plain fact, joined or not."),
     # C30: the old word, which would now clash
     ("closes the units it constitutes.", "closes the parts of the line it constitutes."),
     # C31
     ("every dated event within the span that your source treats and you did not enter, a row each (page, date, the event in a few words,",
      "every unit within the span that your source dates and you did not tell, a row each (page, date, the unit in a few words,"),
     ("Never pass over a class of events in a blanket", "Never pass over a class of units in a blanket"),
     # C32
     ("an event no source read dates,", "a unit no source read dates,"),
     ("An event a source in hand dates, however loosely, is an entry, not a lead; so is an event reported with a partial or estimated figure (enter the source's figure,",
      "A unit a source in hand dates, however loosely, is told, not a lead; so is a unit reported with a partial or estimated figure (tell the source's figure,"),
    ])

    ed("rules/briefs/reader.md", [
     ("each event the calendar has that the source treats takes its cite; each event it lacks is a new entry (C5 to C10). Run `./bib dupes` on each event before you add it, and compare it with every entry the list gives; where one records the event, add to that one.",
      "each unit the calendar tells that the source treats takes its cite; each unit it does not tell is told, in a new entry or joined to one already in where C7a allows (C5 to C10, C17). For each new entry: claim it in the ledger, then run `./bib dupes <id>` on it, alone, and compare it with every entry the list gives, before you write its `add`. Where one tells the unit, add to that one and release your claim (`./bib ledger drop`). `./bib patch-check` refuses an `add` on which `./bib dupes <id>` was not run."),
     ("3. Calling an event \"not found\"", "3. Calling a unit \"not found\""),
     # fault 4 struck on the owner's word; the rest renumbered
     ("\n4. Two acts in one entry (C7).\n5. Words the page", "\n4. Words the page"),
     ("\n6. \"No name entry\"", "\n5. \"No name entry\""),
     ("\n7. `Names:`", "\n6. `Names:`"),
     ("\n8. The PDF page", "\n7. The PDF page"),
     ("\n9. A place given", "\n8. A place given"),
     ("\n10. \"Made public:\"", "\n9. \"Made public:\""),
     ("\n11. Taking a word", "\n10. Taking a word"),
    ])
    ed("rules/briefs/auditor.md", [
     ("Each new entry: is the act on the page, dated as the page dates it, one act to an entry (C7),",
      "Each new entry: is each unit it tells on the page, dated as the page dates it, told in this entry and no other, joined or split as C7a allows (C7, C7a), given as someone's report where it is one (C27),"),
     ("Each field (date, place, time) against the record (C14).",
      "Each field (date, place, time) against the record (C14). A join or a split that C7a allows either way is no fault: leave it as the reader made it."),
     ("what a cite's parenthetical gives of the entry's own act goes into `c`.",
      "what a cite's parenthetical gives of the units the entry tells goes into `c`."),
    ])
    ed("rules/briefs/merger.md", [
     ("by the rules, never by dropping a cite or a sentence another run wrote.",
      "by the rules, never by dropping a cite or a sentence another run wrote: a flagged pair that tells one unit is joined (`combine`); one that C7a allows either way stands (`resolve --take keep`)."),
    ])
    ed("notes/guide/changing.md", [
     ("**Changing the code**",
      "**Comparing a new entry** (C7, which keeps only the rule; this is the procedure): before you add an entry, run `./bib dupes <id>` on it and compare it with every entry the list gives: the entries, in the tree, the ledger and the inbox, of its day and the days either side that share a thread, a name, a place or many words with it. Where one tells the unit, add to that one. Where the inbox holds `inbox/.require-dupes`, `./bib patch-check` refuses an `add` on which `./bib dupes <id>` was not run (patchcheck STYLE 17). The session that assigns a reader writes the reader's patch name, one a line, into that file in the worktree where the reader works; git ignores the file, and it is never committed. A mark that names no patch holds every patch in the worktree, old ones too.\n\n**Changing the code**"),
    ])
    ed("rules/README.md", [
     ("| `rules/content.md` | 32 KB |", "| `rules/content.md` | 36 KB |"),
    ])


if __name__ == "__main__":
    apply(sys.argv[1])
