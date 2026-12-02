# The ZIP files on the Drive: can the readers open them?

The owner asked (Dec. 1, 2026) whether readers will know how to open the ZIP files. An agent fetched each of the five ZIPs on the Drive by the guide's curl line, listed it, extracted it and read some of it. No other ZIP is on the Drive or in the older inventories: the rest of the 566 inventory rows are PDFs, PNGs and EPUBs (an EPUB is a ZIP, and the guide already covers it).

The guide did not say how to open a ZIP. A reader would have run `unzip`, which fails on the largest one. I added a recipe for ZIPs to `notes/guide/reading-a-copy.md`, in recipe 6 after the EPUB one.

What each ZIP holds:

- The Wenku, third edition (55 MB): 8,271 text files, one document each, in UTF-8. Each starts with title, date, author and source. A reader can use it. A day is found with `grep -l "^日期：1967-7-2" *`. It is the whole third edition, not only the Guangxi part.
- Xiao sanxian jianshe yanjiu lunchong, vol. 2 (103 MB): 485 body pages and 13 cover and front pages, as Duxiu `.pdg` page images, and a book-info file. The 13 cover and front pages are ordinary JPEG and can be read. The 485 body pages are in SuperStar's own format, and nothing installed here opens them. A reader cannot use the body. The inventory said "JPEG inside"; that is true only of the 13. The work is wanted from another copy: the Drive has volumes 1 and 3 as PDFs, but volume 2 only as this ZIP. The owner can convert it on a computer with SSReader or pdg2pic, or send a PDF.
- Zhonggong zhongyao lishi wenxian ziliao huibian, parts 29 to 32 (280 KB): 540 page-text files from a library scan. The OCR turned the Chinese into Cyrillic and Latin letters. The files hold only numbers, and a reader cannot use them as a source. The Drive also has a PDF of this work, which is the copy to read.
- The 1960 Democratic convention program (137 KB): 124 page-text files in English. A reader can use it. File number minus 4 is the printed page. Some files are only an OCR of a plate.
- The 1960 Republican convention proceedings (481 KB): 412 page-text files in English. A reader can use it. File number minus 6 is the printed page. Thirteen files are empty.

Chinese file names are not garbled: they are UTF-8, so no GBK fix was needed. The trouble is `unzip` under the default locale. It writes names as `#U4e2d...` escapes, the names grow too long, and the large ZIP then extracts only 158 of 8,271 files with errors. `LC_ALL=C.UTF-8 unzip` or `python3 -I -m zipfile -e` extracts all of them. The recipe gives both. It also warns that a `[一-龥]` pattern in `grep` hangs on the big set.

What I changed in the guide: one recipe, "A ZIP". It gives the listing and extraction commands, the locale fix, the GBK fallback, how to find a day or a page in each of the three kinds, and what a reader says about the Duxiu body pages. No Drive id, file name or size went into a card or an entry.

What a reader still cannot do: read the body of the Xiao sanxian volume 2, or use the Chinese in the ED parts 29 to 32 ZIP. Both need another copy.

All downloads and extractions were deleted.
