# The faults in your notes of Dec. 29: their causes, the cheapest cures, and the changes I propose

Your notes are in `rules/owner-words/2026-12.md`. This is the diagnosis you asked for. Section 1 gives the causes, section 2 what is already done, section 3 the changes that need your ruling, each in its exact words. The rules session has reviewed them.

## In short

Most of the faults have one cause. The series already had, or could cheaply have, a script that mends the fault; the script was run once, when it was written; entries merged later never went through it; and no check failed. The cure is one command run after every run of merges, and a check that fails when it was not run. The command is written (`python3 -I tools/tidy.py`). It takes about three minutes and no tokens.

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

- `tools/tidy.py` runs the passes in order: citation forms, dashes, title case, citation blocks, "told apart", public laws, offices, places, threads. With `--check` it fails if any pass still finds work.
- The build joins serial citations and puts them in date order each time it draws a page, whatever order an agent wrote them in, so the order cannot go wrong again.
- `tools/witnesses/join_notes.py` ties a book's registered notes to its entries.
- `./bib notes-coverage` reads volumes.
- `sources/offices.yaml` and `tools/names/offices.py` name an office's holder by date. `tools/names/join.py --twice` finds one person under two keys.
- `tools/threads/by_words.py` proposes and sets threads by an entry's words. `tools/places/from_openings.py` sets the place a line opens with.
- Recalled register rows carry `authority: recalled`.
- `./bib patch-check` refuses an edit that only adds words to a line without marking them as a part of their own with their own source. `add-words` marks them.
- `tools/places/about.py` tags the nation an entry implies, by its thread or by an adjective in its line. This needs your ruling: section 3, K.

## 3. What needed your ruling

Answered in full on Dec. 31, 2026: "Adopt I, F, G, and H, and drop J." (`rules/owner-words/2026-12.md`). B and C were settled by C8, C17, C20, C21, C27 and C30 as they now stand; E was dropped as out of date. F, G, H and I were adopted as the rules session amended them that day: F warns first, and refuses only at a score where at least half the pairs prove true; G takes out only warnings that `./bib tidy` mends; H waits until the libraries' addresses are seen to be reachable; I is in C2 and L5. J was dropped.

The rules session read every draft at commit 54c18d14 and advised adopting A to F, H and I, most with amended wording, G as a job of its own, and J only after a count. The wording below is as it amended it. All of it fits the size limits. Once you rule, the queue session makes the rule changes in one pull request of their own (S16).

### A. The passes run after every run of merges (S14)

At the end of S14 add: "After the last merge of a run, the session runs `python3 -I tools/tidy.py`, alone (S13), and commits what it writes, before the check. After a book's last merge, it runs `tools/witnesses/join_notes.py` on the book, and gives a reader the parts it leaves."

`./bib prcheck` would then run the passes with `--check`, and fail where one still finds work. A new pass joins the list only after a sample of what it changes has been read.

Cost: about three minutes of machine time a run, and no tokens.

Answered: the last sentence, on `join_notes.py`, was withdrawn when the owner ruled on Dec. 30, 2026. The reader ties each record (C30), and a script that ties writes only a draft (S14): `archive/proposals/briefs-and-assignments-2026-12-30.md`, 5 to 7. The first is already in S14 and S17.

### B. The order of citations (C20, C21, and four that go with them)

You wrote: "all citations sourcing a footnote or an undivided citation block must be sorted chronologically". Several rules put the primary record first. The build already follows your words.

- C20 [a453]: "The primary record, read and linked; the works read, each with its pinpoint;" becomes "The sources read, each with its pinpoint;". After "a period at its end." add "The build sorts the cites by date."
- C21 [416f]: the title becomes "The primary record."; "cite it first, read and linked," becomes "cite it, read and linked,".
- C17: "from the record the note cites first" becomes "from a record the note cites".
- C27: "Where a record gives the same event, the record comes first." becomes "Where a record gives the same event, the line follows the record."
- C30: "it is cited first as the primary record" becomes "it is cited as the primary record".
- `notes/guide/reading.md` changes in two places to match, and `notes/guide/entries.md` gives the order in full, with your exception for numbered sets (FRUS, AAPD, DDF).

### C. No pointers in the line (C8, C9)

- C8 [05d4]: "and the line names each part" becomes "and the line still names each item".
- C9, after "go in the cite, never in the line.": "Nor does the line speak of the calendar's entries or of the page read ("told apart", "as the page gives them", "as listed")."

The script took out whole sentences of the kind you called "in error" ("His further points ... are told in a part."). In 114 lines that sentence was the only place the line named the item (`notes/told-apart-lost-2026-12-29.tsv`). You ruled on Dec. 29: "Name the item in plain words in all 114." Done on Dec. 30, 2026. In eight the item lies in another part of the same record, so the parent names it. About 90 more lines used the bare word ("The letter apart.") and about 100 the head "Parts:"; both were mended on Dec. 30, 2026.

### D. A condition recalled is not commentary (C16)

You called one such item "a primary state or condition recalled, not a secondary gloss or explanation".

Answered: you adopted the commentary rule on Dec. 30, 2026 (C16, C27).

### E. What a script does, a reader does not (the reader's brief)

- Step 3: "Scripts tag the places, offices and laws a line names, after the merge; correct a wrong tag you meet. You set threads (C4), people (C13), the act's place and time, even if given in passing (C15), and any place the line concerns but does not name (`i:`)."
- Step 4: "What the source rests on: every item of the notes of every page you cite, registered (C30) at the text page its mark is on. `./bib notes-coverage <card>` then lists only pages without notes."
- Step 2 loses its last sentence, which `./bib patch-check` enforces anyway.

This takes the tagging of named places, offices and laws, and the "To check:" lines, out of each run. I have no measured figure for the saving. The first run under it should be compared with one like it before.

Step 4 was withdrawn when the owner ruled on Dec. 30, 2026: the reader ties each record to its words (C30; `archive/proposals/briefs-and-assignments-2026-12-30.md`, 5 to 7). Steps 2 and 3 still wait.

### F. Duplicates by a sharper list

`./bib dupes` ranks by shared rare words first, and marks a pair above a set score "likely the same". `./bib patch-check` refuses an `add` with such a pair until the patch adds to the entry found instead, or answers `distinct: ID`. This is code, not a rule. On the Nixon books it would have raised 75 pairs, 19 of them true.

### G. Fewer warnings, and a faster check

Warnings that a pass can mend become that pass's work, and leave the check. What is left is few enough to read. The check runs only the rules a change can affect while work goes on, and the whole set before every pull request that changes entries. This is code, and a job of its own.

### H. Catalogue facts from the catalogue

A card's title, date, volume and publisher come from the copy's title page where the series has the copy, else from a library's record fetched by script (the Library of Congress, the Deutsche Nationalbibliothek and the Bibliothèque nationale de France give theirs without charge), its number kept on the card. This goes in `notes/guide/works.md`; C2 already bars typing a card from memory.

### I. Recall in the registers (C2, L5)

You wrote on Dec. 29: "If the sourcing is properly identified in our names or places registers ("recalled") and properly defeasible by better evidence ("check"; "to check"), I would accept it."

- At the end of C2 add: "Only rows of the gazetteer and the names register may come from recall, marked `authority: recalled`; any source corrects them."
- L5: "A Japanese or Korean reading needs a cited authority;" becomes "A Japanese or Korean reading needs an authority, cited or marked as recalled (C2);". A reading worked out from the characters still does not count.

### J. One paper's issue is one parent

You wrote that the items of a single issue of a single paper should be joined beneath one parent, dated and timed to the morning of its issue. I have not done this. The rules session and I advise counting them first, and then this form: where two or more items of an issue are told, one parent, whose line names the paper, the day and the items. Only items whose event is the publication go under it; an act the paper reports keeps its own day.

### K. Nations a line only implies

Ruled on Dec. 29, 2026: "I'll keep the nation tags from the line's own words"; and of the nations taken from the threads, "Keep them, but take off those three groups." The three are the general China thread's entries on Taiwan, the offshore islands or Hong Kong tagged PRC, the Hong Kong thread's tagged PRC, and the West New Guinea thread's tagged Indonesia. Done on Dec. 30, 2026 (`tools/bib/about.py`, STYLE 10): 189 entries lost the tag and are listed for a reader in `notes/places/thread-nations-off-2026-12-30.tsv`.

## What stays by eye

Merging entries that only partly overlap, whether an act took place that a source only forecast, and the sources of notes that carry no number (Farrell). A script makes the list for each, and a reader settles only the list.
