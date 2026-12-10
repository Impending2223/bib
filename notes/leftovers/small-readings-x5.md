# Small readings, part x5 (Dec. 10, 2026; Sonnet)

Patch `inbox/2026-12-10-small-readings-x5.yaml`; `./bib patch-check` gives 0 errors. Warnings: the new entries of one day and thread (the six resolution parts, the two Cuba lines, the Aug. 30 and Oct. 18 and 20 and 22 and 24 neighbours) are flagged as possible duplicates; each is a distinct act, so at the merge `./bib resolve ID --take keep`. Part x4 was not yet merged when I wrote (`git log` showed no "Merge 2026-12-10-small-readings-x4"), so I took no base on an entry x4 edits and wrote no op on one; the patch only points to `cal.1960-11-22.united-nations-4`.

R0 was followed whole. I disregarded nothing in the brief. One limit I could not clear is listed below (the Bulletin's treaty table).

## Items

1. ECOSOC resolutions, read from documents.un.org as images (pp. 17–20 of the resolutions of the 30th session). 792 (17–18), 794 (18), 795 (18–19), each dated "1132nd plenary meeting, 3 August 1960". Because the same pages hold 796 (19), 797 (19) and 798 (19–20), also dated Aug. 3, I entered them too. Under ruling 114 as amended (the coordinator's message of Dec. 10) the sitting is one parent, `cal.1960-08-03.united-nations`, and each resolution a part (`-2` to `-7`), with `follows` by the resolutions' numbers. 793 is x4's entry and stays outside; the merger can set `part_of: cal.1960-08-03.united-nations` on it and a `follows` after merging x4. Left: 791 and 799 (XXX) and any later resolution of the meeting (799 begins on p. 20, 800 on its own file); the parent names them in "To check".
2. The note of Oct. 28, 1960 (Bulletin pp. 747–48, read as page images and text). The two "By Oct. 28" items are new entries: `cal.1960-10-28.cuba-12` (the security measures around Cuban ports and military installations) and `-13` (Soviet bloc arms and military technicians). The tree held neither. Each says it is the U.S. note's account, and each has "Check: the day".
3. Eisenhower's Commonwealth Club address: new entry `cal.1960-10-20.united-nations-3`, from the 1960–61 Public Papers, item 332, pp. 784–91 (the govinfo PDF, read as text; PDF page = printed page + 52), and the Bulletin's text, pp. 743–46. The Papers' note gives 9:10 p.m. at the Sheraton Palace Hotel, so `time` is 1960-10-21T05:10Z (America/Los_Angeles) and `place` is `san-francisco`.
4. The Berlin notes. The tree held all three (`cal.1960-09-12.berlin-and-vienna-2`, `cal.1960-09-26.berlin-and-vienna-3`, `cal.1960-10-26.berlin-and-vienna`), each with only FRUS and a "To check". `edit` (`kind: expand`) puts the Bulletin first (pp. 748–49, 750–51, 749–50) and rewrites each line from its text. The Sept. 12 place becomes Moscow (the Embassy delivered it to the Foreign Ministry, 748 n.), which settles its Check.
   The rest of the issue (Nov. 14, 1960, pp. 739–770 and the index):
   - Herter, Oct. 28 (739–41): cited and given substance on `cal.1960-10-28.united-nations`.
   - Wadsworth's UN Day statement (742): same, on `cal.1960-10-22.united-nations`.
   - Amistad Dam declaration (742–43): cited on `cal.1960-10-24.latin-america-2`.
   - Brandt, Freedom Bell letter of Oct. 18 (751): new, `cal.1960-10-18.berlin-and-vienna-2`.
   - Merchant at the Mannerheim stamp (751): words and cite added to `cal.1960-10-26.europe-and-the-alliance`.
   - Satterthwaite at Amherst, Mass., Oct. 24 (752–57): new, `cal.1960-10-24.africa-2`; a `place-key` op adds `amherst-ma`.
   - Proclamation 3376, Oct. 27 (757): new, `cal.1960-10-27.africa`.
   - Eisenhower to Diệm, dated Oct. 22, released Oct. 25 (758): new, `cal.1960-10-22.vietnam-2`. The Public Papers print it under Oct. 26 (807); the entry carries "Check: the day".
   - GATT's 17th session, announced Oct. 28 (758–59): words, a name and a cite added to `cal.1960-10-28.trade`.
   - Tariff Commission reports of Aug. 18 and Aug. 30 and the President's concurrence of Oct. 10 (759): three new entries (`cal.1960-08-18.trade`, `cal.1960-08-30.trade-2`, `cal.1960-10-10.trade`).
   - Wadsworth in the First Committee, Oct. 19 (760–68): a parent for the sitting (`cal.1960-10-19.testing`) and the statement as its part (`-2`). The text layer reads the footnote "Oct. 10"; the page image reads "Oct. 19". The Papers and the Bulletin's own press-release numbers agree with the image.
   Left: the Bulletin's table of treaty actions (p. 770: some twenty agreements, accessions and signatures, each with a day, for example the destroyer loan to China of Oct. 12 and the Colombia investment-guaranty notes of Oct. 20). I did not enter them; they wait for a reader. Also the dated events the Wadsworth statement recounts (the walkout of June 27, the appeal of July 2, the Disarmament Commission of Aug. 16) were not searched for cites in the tree.
5. The U.S. note of Sept. 12 and Mora's reply of Sept. 29. Not found. FRUS VI doc. 594 gives only the sentence already cited, with no footnote on where either is printed. The U.N. documents I opened (S/4397, S/4399, A/4537) do not print them, and the Bulletin of Nov. 14 says "Not printed here". Web searches found no OAS record. They stay behind "To check:" on `cal.1960-09-12.cuba`.
6. Carried from x3.
   - tel-00492: discoverlbj.org still gives 403 (curl and WebFetch). A search result gives its catalogue line as a call of LBJ and Myer Feldman, 12/14/1963, 12:35 p.m., 2 min. 57 s., on the Baker investigation. I did not read the page, so I made no change to `cal.1963-12-14.baker-2`.
   - A/C.1/SR.1157 after p. 89: the U.N. still serves the same two pages; no other copy found. Not read.
   - The press items of January–April 1961: R56 (not readable here); not tried.
