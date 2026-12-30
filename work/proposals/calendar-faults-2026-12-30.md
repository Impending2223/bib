# The faults in your notes of Dec. 29: their causes, the cheapest cures, and the changes I propose

Your notes are in `rules/owner-words/2026-12.md`. This is the diagnosis you asked for. Section 1 gives the causes, section 2 what is already done, section 3 the changes that need your ruling, each in its exact words. The rules session has these drafts and answers before you rule.

## In short

Most of the faults have one cause. The series already had, or could cheaply have, a script that mends the fault; the script was run once, when it was written; entries merged later never went through it; and no check failed. The cure is one command run after every run of merges, and a check that fails when it was not run. The command is written (`python3 -I tools/after_merge.py`). It takes about three minutes and no tokens.

The second cause is that agents are asked to do by eye what a script does better: tag names, places, times and threads, order citations, tie a note to a line, copy a catalogue's facts. They do it unevenly, and it costs tokens in reading as well as in writing. Those steps should come off the readers.

The third is a few rules that ask for the thing you object to. C8 tells an agent to name each part in the line, which is where "told apart" and "are told in parts" came from. C20 and C21 put the primary record first, which is why citations are out of date order.

## 1. The causes

**Scripts that were run once.** Before this work, about 46,000 calendar entries had never been read for the places their lines name. 276 citations of public laws had no page in the Statutes. 143 places in China had no province. The scripts for all three existed.

**Facts registered but never joined to the entries.** This is the Nixon books. The readers had registered most of the books' sources (3,864 links for Gellman's *Campaign of the Century* alone), but had not written the rows that carry a source into an entry, so no "To check:" appeared. A script now makes the join by matching each part of an entry's line to the stretch of the page before each note number. For Gellman's *Campaign* it joined 1,227 of 1,351 entries in seven seconds. Three smaller faults hid behind this one. A reader had filed 192 notes of Ambrose's second volume under the page of the Notes section, not the page of the text. Black's notes for pp. 391–488 had mostly not been registered. And `./bib notes-coverage`, the command meant to show such gaps, could not read a page cited with its volume ("vol. 2, 186"), so it counted 3 pages cited where there were 331.

**Duplicates entered beside the entry they repeat.** The Nixon readers entered Kennedy's announcement again although `./bib dupes` lists the first entry. The list is long (15 or so candidates an entry) and ranks a shared thread above shared words. A comparison weighted by how rare the shared words are gave 75 pairs over all these books, of which 19 were true duplicates.

**A name that never became a person.** "The Secretary of State" or "the Ambassador at Seoul" was no link, because nothing resolved an office to its holder on the day. One person under two keys also breaks links without a warning.

**Threads chosen without the finer ones.** Entries on steel, sugar or missiles sat in broad threads because the narrow ones did not exist, and nothing compared an entry's words with the threads there are.

**Facts from memory without a mark.** Gazetteer rows and some card facts were typed from recall and looked like sourced ones. You have since ruled that recall is acceptable in the registers if marked and open to correction.

**The check is slow and noisy.** `./bib check` takes three to five minutes and prints about 27,700 warnings. A warning in a list that long is not read, so a fault that only warns is a fault that stays.

## 2. What is done

- `tools/after_merge.py` runs the passes in order: citation forms, dashes, title case, citation blocks, "told apart", public laws, offices, places, threads. With `--check` it fails if any pass still finds work.
- The build joins serial citations and puts them in date order each time it draws a page, whatever order an agent wrote them in, so the order cannot go wrong again.
- `tools/witnesses/join_notes.py` ties a book's registered notes to its entries.
- `./bib notes-coverage` reads volumes.
- `sources/offices.yaml` and `tools/names/offices.py` name an office's holder by date. `tools/names/join.py --twice` finds one person under two keys.
- `tools/threads/by_words.py` proposes and sets threads by an entry's words. `tools/places/from_openings.py` sets the place a line opens with.
- Recalled register rows carry `authority: recalled`.
- `./bib patch-check` refuses an edit that only adds words to a line without marking them as a part of their own with their own source. `add-words` marks them.
- `tools/places/about.py` now tags the nation an entry implies: by its own thread ("Burma"), or by an adjective in its line ("the Congolese negotiators", "Soviet missiles"). You asked for the first with a question mark, and your lists ask for the second case by case. It added a nation to about 20,000 entries. A sample of 100 read right but for three or four. One line of code turns it off.

## 3. What needs your ruling

### A. The passes run after every run of merges (S14)

Add at the end of S14: "After the last merge of a run, the session runs `python3 -I tools/after_merge.py` and commits what it writes, before the check. `./bib prcheck` runs it with `--check`, and fails where a pass still finds work."

Cost: about three minutes of machine time a run. It replaces the by-eye passes that notes like yours now need.

### B. The order of citations (C20, C21)

You wrote: "all citations sourcing a footnote or an undivided citation block must be sorted chronologically". C20 [a453] and C21 [416f] say the primary record comes first. I have followed your words. The rules should agree.

In C20, for "The primary record, read and linked; the works read, each with its pinpoint;" put: "The sources read, each with its pinpoint, in the order of their dates (a record by its own day, a work by its publication);". In C21, for the title "The primary record first" put "The primary record", and for "cite it first, read and linked" put "cite it, read and linked".

Add to C20: "The build puts them in this order; an agent need not."

### C. No pointers in the line (C8)

You wrote that "told apart" and "are told in parts" are not written in the line. In C8, for "and the line names each part" put: "and the line tells the whole in brief; the build links the parts, and the line never mentions them."

### D. A condition recalled is not commentary (C16)

You wrote that Katzenbach's later testimony on what he had not realized is "a primary state or condition recalled, not a secondary gloss". Add to C16: "A person's later account of what the person did, knew, felt or saw at the time is no commentary: it is told as a unit at the time it describes, as that person's account (C27)."

### E. What a script does, a reader does not

The reader's brief, step 3, already says that tags set by script are a starting point. I would go further, and replace step 3 with: "Do not tag places, laws, offices or threads, or order citations: scripts do that after the merge. Tag each person the line names, and set the place and the hour of the act where the source gives them, even where it gives them only in passing."

Replace step 4 with: "Register every item of the notes of every page you cite (C30), each at the page of the text where its mark stands, never the page of the Notes. A script ties them to the lines. Before you hand in, `./bib notes-coverage <card>` lists no page you cite, or your note says the page has no note."

This takes out of each run the tagging, the "To check:" lines and the `via` rows, for reader and merger both. I have no measured figure for the saving; the first run under it should be compared with one like it before.

### F. Duplicates by a sharper list

`./bib dupes` should rank by shared rare words first, and mark a pair above a set score "likely the same". `./bib patch-check` should refuse an `add` with such a pair until the patch answers it (`distinct: ID`, or the entry added to instead). This changes code, not a rule. On the Nixon books it would have raised 75 pairs, 19 of them true.

### G. Fewer warnings, and a faster check

Warnings that a pass can mend become that pass's work, and leave the check. What is left is few enough to read. The check should run only the rules a change can affect, and the whole set before a pull request. This is code, and I would do it as a job of its own.

### H. Catalogue facts from the catalogue

A card's title, date, volume and publisher come from a library's record, fetched by script (the Library of Congress, the Deutsche Nationalbibliothek and the Bibliothèque nationale de France all give theirs without charge), with the record's number kept on the card. Nothing on a card is typed from memory. The 1963 volume of the *Documents diplomatiques français* was wrong for this reason.

### I. Recall in the registers (C2)

You wrote on Dec. 29: "If the sourcing is properly identified in our names or places registers ("recalled") and properly defeasible by better evidence ("check"; "to check"), I would accept it." Add to C2: "The gazetteer and the names register may hold a row from recall, marked `authority: recalled`; any source outweighs it. An entry, card or note may not."

### J. One paper's issue is one parent

You wrote that the items of a single issue of a single paper should be joined beneath one parent, dated and timed to the morning of its issue. A script can make the parents from the citations. It would add a great many entries (I have not counted them), so I have not done it. It also needs your word on whether the parent has a line of its own, or only the paper's name and day.

## What stays by eye

Merging entries that only partly overlap, whether an act took place that a source only forecast, and the sources of notes that carry no number (Farrell). A script makes the list for each, and a reader settles only the list.
