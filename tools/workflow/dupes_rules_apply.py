"""Carry out work/proposals/duplicates-rules.md on a copy of the tree (or on the tree, once the owner rules).

    python3 tools/workflow/dupes_rules_apply.py ROOT

Rewrites rules/content.md (the unit, coverage, C7 on fusing and splitting), the reader's, auditor's and merger's
briefs, and the size limit of rules/content.md in rules/README.md. Each change is an exact replacement that must match
once, so the script refuses if the rules have moved since the proposal was written. Then run ./bib rules stamp.

STYLE 1 (Dec. 17, 2026): written for the owner's preview of the redraft (notes/dupes-trial/rule-diffs.md).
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
    dupes = c7_old[c7_old.index("Before you add an entry, run `./bib dupes`"):c7_old.index(" Where one records the event, add to that one.")]

    C7 = "\n".join([
     "**C7 [42d6]. One unit, one telling: fusing and splitting.** An entry tells at least one unit (C1), and no unit is divided between entries. Only one entry tells a unit; others may name it. Each unit is dated by its own record, and each of these is a unit of its own: an announcement and the act it announces, hearings and the vote, a note and its reply, a call and a comment written after it. A unit that touches several threads is told in one entry, with `also:`. An entry may fuse units, and a reader, an audit or a merge may split one, by the standards below; where they allow either, neither is a fault.",
     "- *Discrete acts*: a unit with its own occasion, actor and substance, particular enough that a reader could tell whether another entry tells it (a named meeting between named people, a dateable proposal tabled at a conference, a promise one government made another), may head an entry of its own or be fused, with its teller named, into the sitting or record that reports it.",
     "- *Named persons*: a unit of a named person is always told, with the person named, and is always a viable seed of a new entry: where an entry that fuses it is split, it may head one (at a sitting, as a unit of the sitting).",
     "- *Items of a sitting*: a speaker's views, reading or understanding; a government's position, plans, intentions or course of conduct as its spokesman gives them; vague indications or suggestions; a sub-point of the matter discussed; a plan with no date of its own. Each is fused into the sitting or record where it was expressed, as its holder's word (C27), and split out only for length.",
     "- *Richness and separability*: a report of a unit, made at about the same time, that adds nothing to the unit's own entry is fused into it and cited there; one that adds substance heads an entry of its own, linked by `follows:`. Two units each told richly, and apart in the record, stand apart. An appendix or enclosure is no unit for being one; a covering paper that adds nothing is fused into what it covers (C8).",
     "- *Days and hours*: an entry is one event-day; spans of two or three days are good, a week the limit. A unit fused into another day's entry keeps its own day in the line (\"at a meeting on Mar. 3\"). Where an entry fuses two units and the record gives an hour for one, split it.",
     "- *Length*: a sitting (an NSC meeting, a session, a conference) is told in one entry, whose line names every unit told at it. Where the line would run past about 100 words (C8), each item discussed and each speech or statement of substance is split out as a unit of the sitting, and the sitting's line names it.",
     "- *Like units of unnamed actors* (greetings from several bodies to one congress), on one day, one matter and one place, may be fused; so may such units in several places, where none of those places has another entry of the same thread that day. Each body and place is named in the line, and every place is in the place field.",
     "- *Mentions*: a clause that names or refers to a unit another entry tells, even with its gist or the speaker's view of it, does not tell it. A line that gives its particulars (what was decided, proposed, said or done) tells it twice: trim it to a mention, or fuse the two.",
     "",
     "A split is marked by one of four links:",
     "- `part_of`: a unit split out of the sitting or record whose entry tells the rest and names it.",
     "- `follows:`: two units with entries of their own, one answering, reporting, announcing or carrying out the other; the build prints \"See\" both ways, with a few words (\"See Mar. 4 (delivered)\").",
     "- *See*: the event's first entry keeps its bibliography (C21); later entries point back to it in their notes (\"See [[id]]\").",
     "- `perhaps:`: two entries that may tell one unit, or overlap, which the source in hand does not settle: written instead of a guess, never a fault, printed both ways (\"Perhaps Mar. 4\"). A later reader of the other entry's source settles it: by fusing the two, by `follows:` or `part_of`, or by taking it out.",
     "",
     dupes + " Where one tells the unit, add to that one. File a new entry under the thread its matter belongs to; never change an id, a thread or a tag to keep an entry off the list.",
    ])

    ed("rules/content.md", [
     # C1
     ("**C1 [c6d6]. Only these rules and the owner's words limit what is an entry.**",
      "**C1 [c6d6]. Only these rules and the owner's words limit what is told.**"),
     ("the day of the report that tells it), is an entry (C5, C6); only C9 and C10 take one out.",
      "the day of the report that tells it), is a unit, and every unit is told in an entry (C5, C6, C7); only C9 and C10 take one out."),
     # C2
     ("What you remember and have not checked is a lead (C32), never an entry.",
      "What you remember and have not checked is a lead (C32), never told in an entry."),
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
      "The kinds below are kinds readers have passed over by mistake; each is a unit."),
     ("Each is an entry, dated by the paper. A FRUS document printed as a heading only is an entry for the act the heading records.",
      "Each is a unit, dated by the paper. A FRUS document printed as a heading only is told as the unit the heading records."),
     ("The first notice Washington or a counterpart took is an entry of its own",
      "The first notice Washington or a counterpart took is a unit, and heads an entry of its own"),
     ("An article a work cites, even only in a note, is an entry where the citation dates it",
      "An article a work cites, even only in a note, is a unit where the citation dates it"),
     ("that a report tells is an entry, dated by the report where it has no day of its own. A meeting called is an entry, with \"Check: whether it met\". A planned act is an entry, with \"Check: that it took place as announced\".",
      "that a report tells is a unit, dated by the report where it has no day of its own. A meeting called is a unit, told with \"Check: whether it met\". A planned act is a unit, told with \"Check: that it took place as announced\"."),
     ("each separate act it tells is an entry of its own.",
      "each separate act it tells is a unit of its own, told in an entry of its own or fused into another as C7 allows."),
     # C6
     ("**C6 [69ba]. Loose dates and dates by report.** An event a source dates only to",
      "**C6 [69ba]. Loose dates and dates by report.** A unit a source dates only to"),
     ("An event a source reports without a day of its own is dated by the report: `when: 'By July 2'`, `date:` the report's day, and \"Check: the day\". \"Yesterday\" or \"last week\" in a report dates the event by the report's day.",
      "A unit a source reports without a day of its own is dated by the report: heading an entry of its own, `when: 'By July 2'`, `date:` the report's day, and \"Check: the day\"; fused into the report's entry, it is given as reported (C7, C27). \"Yesterday\" or \"last week\" in a report dates the unit by the report's day."),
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
      "\"left for the audit\" are not grounds. A unit fused into another entry (C7) is told there, not passed over, but only where that entry's line gives its substance and its day. Run `python3 tools/daybook/leaveouts.py` on your note before you report: every line it prints is a unit to tell, or to give its ground."),
     # C10
     ("do not enter that item's matter and do not file it as a lead.",
      "do not tell that item's matter and do not file it as a lead."),
     # C17
     ("Where a source you cite gives more of the entry's own act than `c` says",
      "Where a source you cite gives more of a unit the entry tells than `c` says"),
     ("A parenthetical is not a second entry:",
      "A parenthetical is not a unit of its own:"),
     ("moves into `c` what a cite's parenthetical has of the entry's own act.",
      "moves into `c` what a cite's parenthetical has of the units the entry tells."),
     # C27
     ("A journalist's narrative is a secondary source: date its events by the record where there is one.",
      "A journalist's narrative is a secondary source: date its units by the record where there is one. What someone reports is given as their report (\"Ayub tells Harriman\", \"McCloy reports\"), never as plain fact, fused or not."),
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
      "each unit the calendar tells that the source treats takes its cite; each unit it does not tell is told, in a new entry or fused into one already in, as C7 allows (C5 to C10). For each new entry: claim it in the ledger, then run `./bib dupes <id>` on it, alone, and compare it with every entry the list gives, before you write its `add`. Where one tells the unit, add to that one and release your claim (`./bib ledger drop`). `./bib patch-check` refuses an `add` on which `./bib dupes <id>` was not run."),
     ("3. Calling an event \"not found\"", "3. Calling a unit \"not found\""),
     ("4. Two acts in one entry (C7).", "4. A unit told in two entries, or divided between them (C7)."),
     ("a list of kinds of event to look for.\n",
      "a list of kinds of event to look for.\n12. Splitting out of a sitting a view, position or other item C7 keeps in it (C7).\n"),
    ])
    ed("rules/briefs/auditor.md", [
     ("Each new entry: is the act on the page, dated as the page dates it, one act to an entry (C7),",
      "Each new entry: is each unit it tells on the page, dated as the page dates it, told in this entry and no other, fused or split as C7 allows (C7), given as someone's report where it is one (C27),"),
     ("Each field (date, place, time) against the record (C14).",
      "Each field (date, place, time) against the record (C14). A fusion or a split that C7 allows either way is no fault: leave it as the reader made it."),
     ("what a cite's parenthetical gives of the entry's own act goes into `c`.",
      "what a cite's parenthetical gives of the units the entry tells goes into `c`."),
    ])
    ed("rules/briefs/merger.md", [
     ("by the rules, never by dropping a cite or a sentence another run wrote.",
      "by the rules, never by dropping a cite or a sentence another run wrote: a flagged pair that tells one unit is fused (`combine`); one that C7 allows either way stands (`resolve --take keep`)."),
    ])
    ed("rules/README.md", [
     ("| `rules/content.md` | 32 KB |", "| `rules/content.md` | 36 KB |"),
    ])


if __name__ == "__main__":
    apply(sys.argv[1])
