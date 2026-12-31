# CQ Weekly Report: what becomes a table, what becomes entries

Whoever reads or merges an issue of *CQ Weekly Report* reads this guide whole first. It says in what form *CQ*'s standing features are set out. It adds no limit and no ground for passing over: what is told is in `rules/content.md` alone, and the rest of an issue is read as any other source. The owner's words are in `rules/owner-words/2026-12.md` (Dec. 23, 2026, the entries on *CQ*).

## Tables

A table stands beneath one calendar entry, on the issue's date, whose line says what the feature is and gives its totals. Its rows are kept in a data file of their own, not in the line. What each table looks like is settled in the code that draws it (the STYLE notes at the head of the file); a reader writes only the data. Copy the figures, dates and columns as *CQ* prints them, from the page image, in *CQ*'s order; leave a blank blank. Where *CQ* errs, keep its figure in the row and say in the file's `note` what is right, and by what source.

- **Members' scores** (presidential support, party unity, Conservative Coalition, participation, and the like): `congress/scores/<key>.yaml`, the entry tagged `scores:<key>`; `tools/bib/scores.py`.
- **Members' religion**: `congress/religion-<year>.yaml`; `tools/bib/religion.py` and `congress-opening.md`.
- **The legislative box score** ("Congressional Boxscore: Major Legislation"): `congress/boxscores/<date>.yaml`, the entry tagged `boxscore:<date>`; `tools/bib/boxscores.py`. One table for each box score printed, a row a bill, shown open, never folded. The entry's line keeps the date, the party totals and vacancies, how many bills there are and how many are law, signed or vetoed, and what has changed since the last box score.
- **A President's requests** ("Presidential Boxscore": each request, marked at each stage): `congress/boxscores/<date>-requests.yaml`, the entry tagged `boxscore:<date>-requests`; the form is at the head of `tools/bib/boxscores.py`. Every request is a row, under *CQ*'s subject and in its order, told in a few words of our own, never *CQ*'s sentence copied, with its marks as printed, the message that asked it (`from:`, a list where there are two, left out where *CQ* gives none) and the law's number; `inaction: true` where it asks that Congress not act (*CQ*'s #). The totals by subject are counted from the rows by the build; the check holds them to *CQ*'s own total. Where they differ, read the rows again; if they still differ, correct no mark to make them agree, and say so in the report. The entry's line keeps the whole count, the percentage and the years *CQ* compares.
- **A table by State** (what each State gets, spends or asks): `congress/boxscores/<date>-states.yaml`, the entry tagged `boxscore:<date>-states`; the form is at the head of `tools/bib/boxscores.py`: *CQ*'s columns under their heads, its totals, a row a State. No entry a State: the entry's line tells the totals. The check adds the columns; where a column does not come to *CQ*'s total, `over:` says by how much and `note:` says why.

A table does not stand in for entries. Each dated step in a box score (reported, passed, signed, vetoed) is a unit of its own day: find its entry, or make it (C7). Its row then names that entry, and the table links to it.

```yaml
congress: 86
date: '1960-07-01'                  # as of
card: w.cq-weekly-report
issue: '1960-07-01'
page: ii
parties: {Senate: [65, 35, 0], House: [280, 152, 5]}      # Democrats, Republicans, vacant
rows:
  - name: Depressed areas           # CQ's name for the bill, its abbreviations written out
    bills: [S. 722]
    house: [{what: Reported, date: '1959-05-14'}, {what: Passed, date: '1960-05-04', entry: cal.1960-05-04.jobs-and-wages}]
    senate: [{what: Reported, date: '1959-03-18'}, {what: Passed, date: '1959-03-23'}]
    status: {what: Vetoed, date: '1960-05-13', entry: cal.1960-05-13.jobs-and-wages}
  - name: Postal rate increase
    bills: [S. 3192, H.R. 11140]
    house: [{what: Hearings completed}]
note: 'CQ dates the veto of the pay raise June 29; the message is of June 30.'
```

## Entries

- **Race previews and forecasts** (the candidates in each State, the ratings of each race): a parent entry for each State, and a subentry (`part_of:`) for each race in it, Senate, Governor, each House district. The parent states what is true of the State as a whole; the race's candidates, *CQ*'s account of them and its rating go in the subentry. Not a table. How parents and subentries are written: `entries.md`, "Standing conditions and subentries".
- **Polls** (*CQ*'s own of editors, delegates and Members, and those it reports): in the line, never a table (the owner, Dec. 23, 2026). The figures are given whole: who was asked and when, how many answered, each figure as printed, with the earlier poll's and the regions' where the page sets them beside. A poll of many parts gets a subentry or a part for each.
- **Tables whose matter has a home already** (roll calls, committees, appropriations, primaries, returns): `committees.md`, `rosters-elections.md`, `budgets-bills.md`, `primaries.md`, `elections.md`, `governors.md` say where it goes.
- Any other long table: set it out in entries, and say in the report that it might make a table.

## Citing

Give the page as printed. The box score is often on the inside of the front cover, which has no number of its own: the contents list calls it "ii", and so do we ("July 1, 1960, ii"), never the number before the issue's first page.

## Reading an issue

- The copy is the folder `tools/survey/cq_ocr.py` made for the issue: `copy.pdf`, a scan, and `text.txt`, its text by machine, each page under a line "==== PDF p. N | printed p. M ====". Find in the text; check on the image (`pdftoppm -f N -l N -r 96 -png copy.pdf p`; a larger number adds nothing). A page whose text is poor or short is read from the image itself.
- An issue may be shared by pages. A sentence or article that runs over from the page before your first is the other reader's; one that begins on your last page is read to its end.
- The calendar often has the event already, from the *Record*, the *Public Papers* or a State: *CQ* then adds a cite, or the words the entry lacks (C18).
- "What's Ahead" and the bills under way repeat the issue before. Look each up (`./bib find`), and add what is new or changed.
- Every bill in "Bills Introduced" is compared with the page image: its sponsor, number, day and matter. Where a public law is listed, the entry of its signing takes the cite, or is made.
- An edge from *CQ* is anchored by the year, the printed page and a few words of the thing cited: `at: "1960:12 n.few-words"`.

How a line is written, from the owner's notes of Dec. 29, 2026 (`rules/owner-words/2026-12.md`): bills are "H.R. 7" and "S. 7", with periods. No "as listed", "told apart", "told in parts", "by the book's count", or other word about the page or the calendar. Separate facts are separate sentences, not a chain of semicolons.

## Setting out and merging an issue (for the session)

- Each reader: `./bib assign reader cq-1960-07-08-a --source w.cq-weekly-report DIR/1960-07-08/ "issue of July 8, 1960, PDF 2-25"`; for a second reader of the issue, `--tree` the tree the first command made. `CQ_DIR=... python3 tools/survey/cq_quality.py` lists the pages whose text is poor.
- After `./bib readers merge`, `python3 tools/survey/cq_ids.py`, then `./bib assign merger`. After the last merge, `python3 tools/survey/cq_tidy.py`.
- Before the merge, compare the patch's new entries with what the issues before have now put in (a State's race, a scheduled hearing, a bill): one that tells a unit already in becomes `add-words` or a `cite`, and its claim is released (`./bib ledger drop`).
