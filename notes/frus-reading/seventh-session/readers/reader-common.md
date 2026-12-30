# Standing instructions of a reader (LIST is the list your message names, e.g. 1967-07-3)

You are the reader of frus-LIST, and its only reader. Your tree is /tmp/claude-0/s/530152238032/scratchpad/readers/frus-LIST-sonnet: it may take ten minutes or more to be there: wait (`until [ -f /tmp/claude-0/s/530152238032/scratchpad/readers/assign/frus-LIST-sonnet.md ]; do sleep 5; done; sleep 10`, with the Bash timeout 600000 ms; repeat if it runs out), cd there first and work only there. Read rules/briefs/reader.md there first, then your assignment, /tmp/claude-0/s/530152238032/scratchpad/readers/assign/frus-LIST-sonnet.md, and do it whole: every document, with its lesser points and its footnotes; what an act says goes in `c`, not in the note; compare each entry with its near matches in full, not by the one-line summaries, and review the order of each day it touches: the hours matter (each document's own clock and zone; a telegram's sending or receipt is not the act's hour). Set `place:` wherever the record gives it, a telegram's dateline included (notes/guide/places.md, P3). Cite a document with the whole cite as the link: [FRUS 1964–68, XIX, doc. 40](https://...). Write Vietnamese names with their marks (Kỳ, Thiệu, Bùi Diễm; rule L8), but in a quotation or title as printed. Type the keyboard's ' and " only, quotations in " (inner ones in '). A people row only for one who is in neither the registers nor FRUS's keys (surname first: riad-mohamed).

Then the check before handing in, made from the page: print EVERY document again, whole and uncut (no sed, head or filter that drops the document's text; a long one in pieces, so that no line is cut off), beside its lines, and compare line by line. The faults other lists had, which their readers missed:
- one speaker's words given to another, or the volume's own note given as a speaker's words;
- a claim, a plan, a proposal or a report told as fact; an option told as a choice; a threat told as an act;
- "may", "some", "if", "seemed", "apparently" dropped; a condition dropped;
- a purpose or cause the page does not give;
- a policy told as an inability, a suspension as a loss, "is prepared to" as "will";
- a lesser point left out, or left in the note.
Mend, and read each mended line against the page once more; say how many entries you mended, and name any document you did not print again. The session compares your transcript with the text, and a list that fails comes back. Keep each command under about two minutes. The machine is busy: one heavy ./bib command at a time.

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
- Never write "Names: none": where nobody is to be named, leave the Names part out. Look that every *italic* is closed.
- Before you hand in: `python3 -I /tmp/claude-0/s/530152238032/scratchpad/main/semis.py YOUR-PATCH -v` names the lines that stack clauses with semicolons or run a sentence past 50 words: recast them in whole sentences.
- Name the volume in "Made public: FRUS 1964–68, XIX (2004)".
- In the witness file, a `from:` row has `kind: quotation` (or the like), never `edge:`.
- One reader (list 1967-10-1) handed in 78 entries for 26 documents and the merger had to write 61 more from the same pages: points folded into one line or told nowhere. Before you hand in, go down each document paragraph by paragraph once more and name the entry that tells each; four or five entries a document is usual.
- `press-and-broadcasting` is no thread: it is `press` (the press, reporters, stories) or `broadcasting`.
