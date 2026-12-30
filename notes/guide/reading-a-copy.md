# Getting a source and reading its page: the recipes

For every reader and auditor, and for the session that briefs them. These problems are solved; do it this way. The rules are rules C2 and C36 of `rules/content.md`. The owner, Nov. 24, 2026: "these are all solved problems... can you write the solution to them somewhere the readers (and you!) can find and read?"

The recipes below are the ones the Opus auditors used on the night of Nov. 24, 2026, to read both volumes of Yang Shangkun's diary (24 MB and 20 MB scans with no text layer) and seven other works. Earlier runs used the same download line (`notes/book-checks/thomas-robert-kennedy.md`, `young-two-suns.md`).

## 0. The books are on hand

The owner's Drive holds a copy of nearly every work the series cites: the books, the chronologies, the diaries, the documentary collections, the scans in Chinese. Take it that the work you need is there, find it (section 2), and read it. A work's notes are in the same copy as its pages, at the back or at the foot of the page; reading a note is reading that copy. A row is never left unread because the book is thought to be elsewhere, or because reading it would take time: no batch has a time limit (C1). Only where the search of section 2 finds no copy at all does a row wait, and then the note says where you looked. For the rows of the "page and note" batches, `notes/via-read/copies.tsv` gives each work's file on the Drive (the inventory of Nov. 25 and the book-check files); the official histories of the Joint Chiefs of Staff and the Office of the Secretary of Defense that it does not find on the Drive are read in their DTIC copies on archive.org (jcs.mil refuses this machine). The list was made by matching titles; where a file it names is not the work, search the inventory and say so.

A file whose name gives no title (`hathi-wmeat-1963-73.pdf`, `nhhc-ship-force-levels.pdf`) is most often one the series asked the owner to fetch under that name: look its name up in the `save_as:` lines of `notes/procurement.yaml`, which give its title and why it was wanted, before taking it for unknown (the owner, Nov. 26, 2026, on a file an inventory called unnamed: "hathi-wmeat-1963-73 was the name you told me to give the file in the procurement request").

## 1. Work in a directory of your own

The scratchpad is shared by every agent of the session. Make a directory with a name nobody else will pick, and keep everything in it.

```
D=/tmp/claude-0/-home-user-bib/0eff10cc-e92b-525c-82ae-0e08a8f79d60/scratchpad/<your batch or audit name>-$$
mkdir -p "$D" && cd "$D"
```

Never write to a generic name such as `audit/`, `dump.txt` or `ids.txt` at the top of the scratchpad: on Nov. 24 three agents overwrote one another's files that way. Never put a copy of a source in the repository.

## 2. Find the Drive file

Try these in order.

1. The work's book-check file, `notes/book-checks/<card without w.>.md`: it usually gives the Drive id and the page offset.
2. `grep -i '<a word of the title>' notes/drive-inventory-2026-11-25.tsv notes/drive-additions-2026-11.md`: the first column of the TSV is the Drive id.
3. `./bib works show w.<card>`: the card's note may name the file.
4. The Drive search tool. Load it with ToolSearch (`select:mcp__Google_Drive__search_files`). Search by title, in the work's own script too, with `excludeContentSnippets: true`: `title contains '杨尚昆' or title contains 'Yang Shangkun'`. The result gives each file's id and size.

### Files whose names mislead

- **The Mao nianpu** (`w.zedong-mao-zedong-nianpu`): Drive id `1ch6UXFFBQiWlpRwvFjUhVyGw-CyDKgxy`, an EPUB of 5.6 MB. Until Nov. 24, 2026 its file name contained "年月目录" ("index by year and month"), which named the EPUB's navigation, not its content; the owner took those words out of the name that evening. The EPUB still opens on its index of years and months, so a tool that returns only a file's first pages (the Drive connector's `read_file_content`) shows an index and nothing else. The file is the whole chronology: 123 parts, about 4 million characters, running to 1976 (checked Nov. 24, 2026). It is not "only a table of contents". Fetch it with the curl line below, unzip it, and find the day under its year and month (recipe 6, "An EPUB"); a day is written "7月16日" under the year's heading, so search for the month and day, not the full date.
- A card's Drive id is in `notes/drive-cards-2026-11-25.tsv` (card, id) where the inventory of Nov. 25 found the file; ids are never written into a card's note, which the site prints.

## 3. Get the file onto disk, whatever its size

Use curl on Drive's download address with the file's id. This works for every file in the owner's shared folder. It worked on the first try for files of 20, 24, 25 and 69 MB.

```
curl -sSL -o book.pdf "https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t"
file book.pdf        # must say PDF document (or EPUB, Zip archive)
pdfinfo book.pdf     # the real page count; ignore the page count `file` prints
```

Do not use the Drive connector's own tools to fetch a book. `download_file_content` refuses a file over 10 MB. `read_file_content` returns only the text of about the first 170 pages, and nothing of a scan.

If `file` says "HTML document" and the page's title is "Google Drive - Quota exceeded", the file is shared but Google has stopped downloads from this machine for a time (Nov. 26, 2026, about 3:15 p.m. PT, after a day of heavy reading and an inventory that asked the end of some 1,800 PDFs for their page counts: every file refused, a small one too; the quota is not per file). A task that only lists or counts files uses the connector's listing and the sizes it gives, and never fetches a file to count its pages. Do not retry in a loop and do not cite the pages. Read the parts of your batch that need no Drive copy (records online, the series' own texts), list the entries that wait on the Drive with the work each needs, and report. The quota lifts within a day. To spend less of it: fetch each work once, read it for every entry of your batch that cites it, and only then delete it.

If `file` says "HTML document", the file is not shared by link and curl got a sign-in page. Then, and only then, the file cannot be fetched. Say so in your report, with the file's name and id, so the owner can move it into the shared folder. Do not cite its pages.

## 4. Find the PDF page for a printed page

The PDF page is the printed page plus an offset. The offset differs from volume to volume, and can change after the front matter or the plates.

1. Take the offset from the book-check file if it gives one.
2. Check it: render one page small and read the printed page number on it.

```
pdftoppm -f 485 -l 485 -r 60 -png book.pdf probe      # then open probe-485.png with the Read tool
```

Yang Shangkun's diary: volume I is printed page plus 6, volume II plus 5 on the pages the auditors of Nov. 24 read (to about p. 390). The offset does not hold through volume II: a reader of Nov. 25 found printed 565 at page 520 of the file, and an auditor the same night found printed 649–664 at the file's page less 45 (the printed number is the file's page plus 45 there). So start from the offset, look at the printed number on the image, and step from there. Every page image shows its own printed number, so check each page as you read it. Where an offset from a book-check file does not hold, find the passage by its words instead (recipe 6).

Salinger, *With Kennedy*: in printed pp. 176–88 the printed page is the file's page less 26, not less 20 as the work's book-check file says (an auditor, Nov. 25). Longley, *LBJ's 1968*: the copy on the Drive is the whole book, 380 pages by `pdfinfo`; `file` prints 25, which misled an auditor on Nov. 25 into calling it one chapter (a reader, Dec. 9). Take the page from the image in both, as everywhere.

A page count from the `file` command is not the file's page count: on the copy of the Zhou Enlai nianpu, II, it prints "4 page(s)" for a volume of 773 pages, and a reader of Nov. 25 took the copy for a fragment and left a page unread. Count the pages with `pdfinfo` (or `mutool info`), and open the page.

## 5. Read one page of a scan

Render the page and open the image with the Read tool. You can read a page image directly, in any script. At 80 to 90 dpi a page of Chinese is clearly legible; use 150 or 200 for small print or footnotes.

```
p=479; off=6
pdftoppm -f $((p+off)) -l $((p+off)) -r 90 -png book.pdf page
```

Read the image. That is the reading. A file's size, a missing text layer and poor OCR are never grounds to take a page's content from an earlier reader's parenthetical (C36).

## 6. Find a passage: text layers, OCR, EPUBs, ZIPs

A copy may be read in its text; what C2 names is then checked. A PDF is a scan if `pdfimages -list -f N -l N book.pdf` shows an image the size of the page: a text layer on such a page is OCR. Check it on the image (recipe 5). A page you read as an image needs no second check. OCR text that has no page image to hand (a library's page-text archive) is checked in another copy; failing that, the detail takes a "Check:" (C19).

A PDF with a text layer:

```
pdftotext -layout book.pdf book.txt            # or one stretch: pdftotext -layout -f 300 -l 320 book.pdf part.txt
grep -n "Kharlamov\|Minow" book.txt
sed -n '4120,4160p' book.txt
```

Running heads in the text give the printed page ("212 WITH KENNEDY"). Some text layers come out garbled (old Vietnamese font encodings; broken CJK fonts). They are often still good enough to find a date or an hour; then read the page as an image (recipe 5).

A scan with no text layer, when you need to find where a passage is: OCR the few pages you suspect, only to locate it, and then read the image.

```
pdftoppm -f 480 -l 490 -r 150 -png book.pdf s
for f in s-*.png; do tesseract "$f" "${f%.png}" -l chi_sim 2>/dev/null; done    # chi_tra for traditional; eng for English
grep -l "十二月" s-*.txt
```

`ocrmypdf` is not installed here; use `pdftoppm` and `tesseract`. The languages installed are `chi_sim`, `chi_tra`, `chi_tra_vert` and `eng`. A chronology (nianpu) is in date order, so the date finds the page faster than OCR does: render a page, read its date, and step toward the day you want.

An EPUB:

```
mkdir book && cd book && unzip -q -o ../book.epub
grep -l "8月5日" -r . | head
python3 -I -c "import re,sys; t=open(sys.argv[1],encoding='utf-8').read(); t=re.sub(r'<[^>]+>','',t); i=t.find(sys.argv[2]); print(t[max(0,i-200):i+600])" text/part0094.html "8月5日"
```

An EPUB has no printed pages. Cite it as the card or its book-check file says (by date, chapter or section).

A ZIP (the Drive's five: a text-file archive of a whole collection, page-text archives from library scans, a page-image archive from Duxiu). List it before you extract it, in a directory of your own (recipe 1), and run no file from it:

```
unzip -l book.zip | tail -1                      # file count; a name shows as #U4e2d... under the default locale, which is only how unzip prints it
python3 -I -m zipfile -l book.zip | head         # lists Chinese names correctly (a closed pipe prints a harmless BrokenPipeError)
mkdir x && LC_ALL=C.UTF-8 unzip -q book.zip -d x # or: python3 -I -m zipfile -e book.zip x
```

Extract with `LC_ALL=C.UTF-8`, or with Python: under the default locale `unzip` writes each name as `#U...` escapes, they overrun the file-name limit, and most files of a large ZIP are not written (8,271 files became 158). "mismatching local filename" warnings are harmless. The names are UTF-8, so `-O GB18030` is not needed; a ZIP whose names do come out garbled is re-decoded with `python3 -I -c "import zipfile,sys; [print(i.filename.encode('cp437').decode('gbk')) for i in zipfile.ZipFile(sys.argv[1]).infolist()]" book.zip`. Check the text with `file` (UTF-8 here; for GBK use `iconv -f GB18030 -t UTF-8`). Do not use a `[一-龥]` range in `grep`: it hangs on a large set; use `grep -F` on a word.

- A collection of documents (the Wenku, third edition: 8,271 UTF-8 files of 1 KB to 790 KB, no extension, each name ending in a `[hash]`). Each file opens with `标题：`, `日期：` (written 1967-7-20, no zero padding, a range or a year only in some), `作者：`, `来源：`, then the text. Find a day with `grep -l "^日期：1967-7-2" *`; a title with `ls | grep -F 大事记`; a name or place with `grep -lF 广西 *`. Cite the document by its title and date.
- A page-text archive from a library scan (HathiTrust or the like: `00000001.txt` and on, one file a page, 100 to 600 files). The file's number is not the printed page: the printed number is on the first line (the 1960 Republican proceedings: file number minus 6; the Democratic program: minus 4), so read the first line of the file you land on and step. Find a passage with `grep -il "word" *.txt`, then `sed -n '1,40p' <file>`. The text is OCR: read the page as printed through a scan (recipe 5) where the exact words matter, and know that a file can be empty (a plate or blank page). An OCR that lost Chinese (the Chinese-language one on the Drive reads as Cyrillic and Latin letters) cannot be used as a source; take the Chinese copy of the work as a PDF where the Drive has one.
- A Duxiu (SuperStar) page-image archive (`.pdg` files, `Bookinfo.dat`). `Bookinfo.dat` is GB18030 (`iconv -f GB18030 -t UTF-8`): title, author, page count, date. The cover, front matter and back pages (`cov`, `fow`, `leg`, `bok`, `!`) are JPEG: `convert x.pdg -resize 700x page.png`, then read the image. The body pages (`000001.pdg` and on; the files that start with the two letters `HH`) are SuperStar's own compressed format, and nothing installed here opens them. Say so in the report; do not cite their pages. Read the work from another copy on the Drive if there is one (a PDF of the same series), or ask the owner to convert the file on a computer with SSReader or pdg2pic.

A ZIP has no printed pages of its own. Delete the ZIP and the extracted files when you finish (section 8).

## 7. Records online and in the repository

- FRUS: the document's page at history.state.gov (the entry's note links it). Read it with WebFetch or curl. The daybook keeps each document's date and time under `daybook/`.
- The Public Papers: the govinfo PDF the note links, at its `#page=`; and the item's page on the American Presidency Project (presidency.ucsb.edu), read with WebFetch. Ask WebFetch to quote the date line and the words you need.
- White House recordings: the catalogues under `daybook/recordings/` give each recording's time and participants.
- The Congressional Record, the Statutes and the cases: the links the notes give.
- *Peking Review*, from 1958, every issue with its supplements: massline.org/PekingReview/ (by year, e.g. `https://www.massline.org/PekingReview/PR1963/PR1963-36.pdf`), and the same scans at marxists.org/subject/china/peking-review/ (`.../1963/PR1963-36.pdf`). Page scans with no text layer: OCR to find the page, then read the page image (§5, §6).
- *Hongqi* (Red Flag), 1958–69: bannedthought.net, China/Magazines/Hongqi/. Page scans with no text layer.
- 国务院公报 (State Council Gazette), 1954–66: Wikimedia Commons, one category a year under "State Council Gazette", one PDF per issue.
- *Renmin ribao* and *Cankao xiaoxi*: cn.govopendata.com, `/renminribao/YYYY/MM/DD/PAGE/` and `/cankaoxiaoxi/YYYY/MM/DD/PAGE/`, full text. No session fetches there: since Dec. 30, 2026 it answers scripts with a bot check, and its robots.txt disallows Anthropic's agents by name. Read what is held already (*Cankao xiaoxi* to May 31, 1960, on the Drive) and pages the owner saves, by hand or with `tools/survey/save_pages.py` (the owner runs it, never a session); name the page wanted in your report. Never fetch under a browser's name to pass such a check, here or at any site.
- Before you say a work has no copy, look here and in `notes/proposals/document-collections-inventory.md` (the collections found online, with where each is), not only on the Drive.

A host the session's network does not allow fails with a proxy error. Say which host in your report; do not go round it.

## 8. Clean up, and what never to do

- Delete the PDF, the EPUB's files, the text dumps and the page images when you finish with a work: `rm -rf "$D/<the work's files>"`. Nothing of a copyrighted source stays on disk or goes into the repository.
- Quote no more than a few words of a copyrighted work anywhere.
- Change nothing on Drive: no moves, no renames, no sharing changes, no trash. Each trash needs the owner's word, file by file, so no step may count on one. The one file a session adds is a copy's OCR text (`<copy's name>.ocr.txt`, made by `tools/survey/ocr.py`). Never make a file on Drive to test or as a draft. Where a copy's OCR text is already there (its Drive id is in the work's book-check file), update that file in place; never make a second.
- Wait for a long command in the foreground: run `./bib patch-check` (about ten seconds for a small patch, twice that after a change to the sources; longer when many commands run at once) with the Bash tool's longest timeout, 600000 ms, and read its whole output, not in the background with a watch. Before you report, stop every watch and background command you started (the Nov. 27, 2026 lesson: a reader's watches, left set, woke it after its report and it sent the report three times). Report once, and then end.

## 9. When something still fails

Say in your report exactly what you ran and what came back (the command, the error, `file`'s output). Leave the words that depended on that page out of your patch, and list the entry for the audit. Do not describe a solved problem as an obstacle: if the recipe above was not tried, try it first.
