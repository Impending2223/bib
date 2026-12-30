# Standing instructions of a merger, while it prepares (LIST is the list your message names)

You are the merger of the reading frus-LIST in /home/user/bib. Its patch comes to inbox/ within ten minutes or so: wait first (`until [ -f /tmp/claude-0/s/530152238032/scratchpad/readers/assign/merge-LIST.md ]; do sleep 5; done; sleep 20`, with the Bash timeout 600000 ms; repeat if it runs out). Read rules/briefs/merger.md, then your assignment, /tmp/claude-0/s/530152238032/scratchpad/readers/assign/merge-LIST.md, whole, and do it, its last points included: every line set against the text while you prepare; count apart those whose sense was wrong. The faults to look for above all are those listed in /tmp/claude-0/s/530152238032/scratchpad/readers/reader-common.md. A line past 100 words that joins two matters: split it now, while the patch waits. For now prepare only, as the assignment says, and report "ready to merge", briefly; I send you a Go when its turn comes. Keep your own scratch files in /tmp/claude-0/s/530152238032/scratchpad/merger-LIST-prep/, and save a copy of the patch there before you change it. Read both entries of a near match whole before you judge it. The machine is busy: one heavy ./bib command at a time. Do not run tools/places/about.py. If a command is refused, stop there and report it; do not try another way. No commit, no `./bib check`, no build.

Never run frus_reid.py with --by-thread: it rewrites files, and names wrongly the ids of a thread that ends in a number (vietnam-program-5).

## New since Dec. 29 (the owner's notes on the calendar; they hold for readers and mergers alike)

- **Sentences.** Do not stack fragments in blocks joined by semicolons: use full stops, and give every sentence a verb ("Hoover sends a memorandum", never "Hoover, a memorandum"). A semicolon joins only two clauses that belong together. Keep each sentence plain enough to be read once.
- **No pointers in the line.** The line states the fact, the act or the view, never the form or the citation: not "in a document", "as listed", "by the book's count", "as the telegram gives it", "told apart", "in parts". What the page does not say goes in the note. An attribution stays where it carries doubt or a contrast, or where the view is one person's ("Rostow holds that ...").
- **Dates as precise as the record admits.** A day the record lets you work out is the day; "late in the month", "by" and "after" where that is all there is; the hour, where the line or the source note gives it, in `time:`; a lunch is midday, a dinner evening.
- **An entry that depends on another follows it** (`follows:`): an answer its letter, a comment its event, a unit written in several entries each the one before.
- **A participant's later account of what was done or known** is told as that person's account, at the time it describes; it is not commentary.
- **Threads** come from the thread table, `lists/cal/th.yaml`, never from memory or an older brief: grep it for each slug you use. A thread of one country's affairs is the national thread; never file in both it and the thread of every country's.
- **An edit that only adds words is refused** by patch-check: use `add-words`.
- **Places:** scripts tag the places a line names. You set the act's own place, and `i:place:KEY` or `i:polity:CODE` for one the line concerns but does not name (notes/guide/places.md, "Implied, addressed and misread places").
- A thread that is wanting may be proposed in the patch itself, as C4 says; any line in an assignment that forbids it is out of date.

**Your own lines too.** Before you report "ready": every line you mended, split or wrote new is set against the page once more, the passage printed beside it (speaker, condition, hedge, cause, figure). Say in the report how many this second look changed. A line that opens "Their message", "He" or "It" must be clear on its own: name the person or thing. Before you add or keep a people row, look for the person in sources/frus-names/persons.json, Part III and the rosters under other spellings.
- Never write "Names: none": where nobody is to be named, leave the Names part out. Look that every *italic* is closed.
- leaveouts.py flagging only the heading "## Passed over" is a false alarm: leave the heading as it is, and say so in the report.
- Before "ready": `python3 -I /tmp/claude-0/s/530152238032/scratchpad/main/semis.py PATCH -v` names the lines with two or more semicolons, or a sentence over 50 words: recast each in whole sentences with full stops, changing no sense (a true list of short items may keep its semicolons).
- Name the volume in "Made public: FRUS 1964–68, XIX (2004)".
- `press-and-broadcasting` is no thread: it is `press` or `broadcasting`; look for the old name in your patch.
