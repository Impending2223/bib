# Book check: discours-4-1, Haiku reader (Dec. 22, 2026)

Source: `w.gaulle-discours-et-messages-vol`, de Gaulle, *Discours et messages*, vol. 4, *Pour l'effort* (Paris, Plon, 1970).

## Copy and offset

- Printed text: the owner's e-book of volume 4 (Drive id 1EtekHs1qeP-0zn7ogfqDccJ69twA6ddK), read from its extracted text: the speeches of 1962 and 1963 (`epub-speeches-1962.txt`, `epub-speeches-1963.txt`), the chronology of 1962 to 1965 (`epub-chronology-1962.txt` to `-1965.txt`) and the editor's notes (`epub-notes.txt`). Checked in the e-book: only names, figures and quotations taken from the OCR.
- Scan: Drive id 13I1Gk_gRZU5KIZhBy-a87VCDF7y3h95C (`book.pdf`, `text.txt`), used to find the printed page of each item.
- Offset: printed page = PDF page minus 26 for the speeches (PDF 29 is printed 3). The chronology is in roman numerals: 1962 at XVII and XVIII, 1963 at XIX and XX, 1964 at XXI to XXIII, 1965 at XXIV to XXVI (PDF 17 to 26).
- Copies in the scratch directory `/tmp/claude-0/s/796195975337/scratchpad/runs/discours-4-1/` and deleted after reading (C36).

## Pages read

- Chronology of the front, all years: 1962 (Aug. to Dec.), 1963, 1964, 1965.
- Speeches and messages: Sept. 4, 1962 to Dec. 31, 1963, printed pp. 3 to 156. Read in full, including the headnotes and the press conferences of Jan. 14, 1963 and July 29, 1963.
- Not read: the speeches and press conferences of 1964 and 1965 (printed pp. 157 onward). The chronology items for those years cite the chronology only.

## Cites held up (C29)

- Existing calendar entries that cite the book, on the dates of this patch: none were found in the tree.
- The existing entry cal.1963-01-14.europe-and-the-alliance (press conference of Jan. 14, 1963) was checked against pp. 61 to 78. Its c line (Britain, the Polaris offer of Nassau, the nuclear force) holds. Three add-words ops add the domestic plan, the farm and Common Market points, and the disarmament point from the same pages.
- The cites in the existing entries about 1963 de Gaulle matters were not checked against the book; they are not in this patch.
- Check notes written into the patch: Nov. 25, 1962 seats (the headnote, p. 47, sums to 482); the referendum count of Oct. 28, 1962 (headnote p. 42, 62.3 percent computed); the first day of the miners' strike (chronology Mar. 14 against the headnote Mar. 1, p. 92); the figures in the Dec. 31, 1963 broadcast (population, births, reclassification) to be checked on p. 154; the First President of the Court of Cassation (Bornet, p. 139) and the identity of the Grand Duchess (p. 140, 141), not named in the text.

## The press

No press item is cited in this patch. The Jan. 14, 1963 and July 29, 1963 press conferences are the book's own texts.

## Passed over (C31)

None passed over on a C10 or C11 ground.

The chronology items for the acts of others, which the book lists as context, are already entered in the tree on their dates, so this patch carries none of them as new entries: Diem's overthrow (Nov. 1, 1963, cal.1963-11-01.vietnam-saigon), Kennedy's assassination (Nov. 22, 1963, cal.1963-11-22.assassination), the Saigon coup of Jan. 30, 1964, Khrushchev's removal (Oct. 15, 1964, cal.1964-10-15.vietnam-saigon and the Soviet entries of that day), the South Vietnamese coup of Jan. 25, 1965 (cal.1965-01-25.vietnam-saigon), Ben Bella's overthrow (June 19, 1965, the Algeria entries of that day), and the Algerian and Indian-Pakistani items. A cite to them is for a reader who checks those entries against the chronology page; the book gives only the roman page for them. Listed under Leads.

## Leads (C32)

- The July 29, 1963 press conference is one entry. C9 may ask for its parts (the Plan, Algeria, the United States, the Moscow accord, Germany, the Common Market) as separate units. The entry says so in its n line.
- The Oct. 2, 1963 Court of Cassation and Luxembourg items are one date with three entries (the reopening sitting, the welcome, the toast). The patch warns "a duplicate of" for the toast and the welcome; they are different acts, kept apart.
- The 1964 and 1965 speeches (printed pp. 157 onward) are not read. Their press conferences (Jan. 31, 1964; July 23, 1964; Feb. 4, 1965; Sept. 9, 1965) wait on a reader of the pages from printed p. 157 onward. The entry for Jan. 31, 1964 carries the chronology cite only.
- Existing entries that tell chronology items: cal.1964-01-27.france (the China recognition), cal.1964-07-23.europe-and-the-alliance-france, cal.1965-02-04.europe-and-the-alliance-france, and the Sept. 9, 1965 press conference (lists/cal/196509.yaml, line 2160). Their cites wait on a reader of the 1964 and 1965 speeches; those speeches are not read.
- The Pope John XXIII items (Pacem in terris, Apr. 10, 1963; death, June 3, 1963) sit under the thread france, the nearest thread; there is no Vatican thread.
- Cites for the chronology items of other States' acts (the passed-over-items section above): for the owner and a reader of those entries.
- Day order: the follows ops cover Sept. 4 to 6, 1962 only. The same-day pairs of the 1962 to 1965 entries are warned "one event?" by patch-check and kept as distinct occasions (C8); their order is not set.
- People rows added in `sources/people.yaml`: olav-v, rene-coty, jacques-chaban-delmas, bastien-thiry, alexandre-parodi, abelardo-saenz, gustav-vi-adolf, hassan-ii, milton-margai, meouchi, jean-louis-tixier-vignancour, marcilhacy. Existing keys used for Defferre (defferre-gaston), Lecanuet (lecanuet-jean, a person already held by another source) and the rest.
