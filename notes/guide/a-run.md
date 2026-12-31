# A run: your tree, the commands, the forms of your files

Every reader reads this whole. It says how a run is carried out; it adds no limit and no ground for passing anything over (C1).

## Your tree and the machine

- Work only in your tree, and run `./bib` there. Put your working files in the scratch folder beside it, `../work/<your run's name>/`, which `./bib assign` made. Your run's name is in the heading of your assignment.
- A copy may be shared: read it where it lies, and do not change, delete or fetch it again. A copy that is a folder holds the PDF, its text, and sometimes the volume's index of persons (`persons.txt`). A text made for a run heads each page with its page in the PDF and its printed page; cite the printed one.
- Run one `./bib` command at a time, and give it several ids at once where it takes them (`./bib show A B C`). A command that takes a minute or two is not broken. Stop only a program you started, by its process id, never by its name.
- `./bib check`, `./bib lives`, a build and the tests are not yours to run: the session runs them after the merge.
- Write the patch as you go, a stretch of pages at a time, with the page open before you.

## Your files

- The patch has the name and the `by:` line your assignment gives, the sheet's number in it. `./bib patch-check` refuses a reader's patch without the number.
- The book-check file: where the work has one already, or other readers share the work, yours is `notes/book-checks/<your run's name>.md`. Read the older one first; do not edit it.
- Where other readers work in your tree, its ledger and people register are common. Claim before you write, and touch no file of theirs. Your edges then go in `notes/book-checks/<your run's name>-edges.yaml`, in the form of the by-work file, not in the by-work file itself.
- A patch of another run may wait in the tree's `inbox/`. `./bib dupes` compares with it. Change none of them.

## Persons

- Where the volume has an index of persons, take the full name from it. A French "M." is *Monsieur*, not an initial.
- Look for the person by surname in `sources/people.yaml` and in `sources/polities.yaml`, where Members of Congress and officials have their keys (`bush-prescott-s`), before you add a row. A row has the person's name alone, with no title or office (`reading.md`, "People rows").

## The records behind the page (`reading.md`, "Witnesses")

- In witness rows, `kind`, `form` and an edge's kind come only from the lists KINDS, FORMS and EDGES in `tools/bib/witnesses.py`. `made` is `contemporaneous` or `later`, never a year.
- An edge's `at:` is the page, then the note: "187 n.2". In an e-book with no pages, the year stands for the page ("1966 n.12").
- A document that a volume prints is a witness, and the volume is its print: an edge of `kind: print`, its `at:` the page and note of the document's heading.
- `./bib patch-check` lists each entry you rest on a page with a registered note and tie to no record. Tie the record, or say in your book-check file that the note gives none.

## Before you hand in

- Where the copy is a scan, check each date, figure, name and quotation you take on the page image, one page at a time.
- Check by printing each page again beside the lines you wrote from it. Say in your note how many entries you compared and how many you mended.
- Run `./bib patch-check` when the patch is whole, in the foreground, with the longest time limit.

## Particular sources

- **FRUS.** The copy is the documents' full text with their notes, from `sources/frus-text/`; there is no page offset. The pages are a reading list, `notes/frus-reading/<list>.tsv`, whose last column names entries of the day that may already tell a document.
- **The AAPD and the DDF.** The pages are a list, a row a document. The AAPD's PDF leaves out blank pages, so its offset changes; take the printed page from the head. How a printed document is cited: `documents.md`.
- ***CQ Weekly Report*.** `cq-weekly.md`, whole, before the first page.
