# aapd-1962-r02 (Sonnet reader), 2026-12-23: *Akten zur Auswärtigen Politik der Bundesrepublik Deutschland 1962*

Patch: `inbox/2026-12-23-aapd-1962-r02-sonnet.yaml`. Witnesses: `inbox/witnesses/2026-12-23-aapd-1962-r02-sonnet.yaml`.

## Copy

The volume's PDF with a text layer (Drive id 1hul5LJOy80nIV6PgczN0IRNiLfbewLqI). Printed page = PDF page - 106. Cited pages compared with the page images. The page prints two years wrong: p. 113 n.7 has "21. November 1962" for 1961, and p. 116 gives the German memorandum as of Oct. 24, 1962, where its number line has 24.10.61.

## Pages read

Documents 17, 22, 23, 26, 28, 29, 32, 35, 38, 41, 44, 45, 46, 47, 49, 50 and 51 of `notes/aapd-reading/1962-r02.tsv`, each whole with its notes: pp. 112-118, 142-147, 153-156, 160-172, 182-185, 193-197, 207-209, 219-221, 231-244, 247-256. No document of the list is left.

## Cites checked

No calendar entry cited [[w.akten-zur-auswartigen-politik]] for these documents before this patch, so none was held up to be changed. Cites and words were added to entries already in the tree (the `cite` and `add-words` ops). The Bonn record dates the Thompson–Gromyko talk Jan. 12, as the tree now does: cal.1962-01-11.berlin-and-vienna is cited. The Poodle Blanket talk with Strauss is added to cal.1961-11-26.berlin-and-vienna.

## Not done

The witness edges are listed for the merger in the witness file's header. No `src` (via) rows were written on the new entries. Witness rows cover the records behind the lines told, not every publication the notes point to. The entries of one record are chained by `follows`; `patch-check` warns that several of them may be flagged as duplicates at the merge: they are distinct parts of one record (`./bib resolve ID --take keep`). `day_order.py` reads the tree only, so pairs from different records on one day are left without a link where neither record gives an order.

## Register

Rows added to `sources/people.yaml` (10), first names from the volume's index of persons: herbert-siegfried, ulrich-scheske, karl-eduard-von-schnitzler, gerhard-kegel, escott-reid, paul-willem-segers, michel-melas, lawrence-levy, kurt-arthur-schwartze, johannes-steinhoff.

## Passed over

| p. | date | unit | ground |
| --- | --- | --- | --- |
| 112-256 | 1962-01 to 1962-02 | marks of who saw and passed on each paper, with Ritter's and Reinkemeyer's notes of handling on p. 145 | C10, covering paper |
| 155 | 1941-03-11; 1942-06-11; 1945-10-15; 1951 | Lend-Lease act and agreements, talks on the Soviet debt | outside the span |
| 165 | 1959-12-06 | Norstad at Pasadena on sharing control of nuclear weapons | outside the span |
| 167-168 | 1945-12-20; 1946-08-01; 1958-07-02 | McMahon bill, Atomic Energy Act and its amendment | outside the span |
| 182-183 | 1944-09-12; 1944-11-14; 1945-07-26; 1952-05-26; 1954-10-23; 1955-05-05 | protocols and declarations on Berlin | outside the span |
| 182 | 1959-05-11 to 1959-08-05; 1959-06-10 | Geneva foreign ministers' conference, Gromyko's interim offer | outside the span |
| 220 | 1953-02-27 | London debt agreements | outside the span |
| 237 | 1952-12-09; 1957-05-23 | MC 14/1 and MC 48/2 on defense far forward | outside the span |

Merger: "Kennedy takes office" (194 n.10) is cited at cal.1961-01-20.transition-and-staff.

## Leads

- Paul H. Nitze, *From Hiroshima to Glasnost*, 202-205: the "Poodle Blanket" paper and whom it was discussed with.
- *Documents diplomatiques français* 1961, II, 672-675: the talk with Messmer in New York, Nov. 29, 1961.
- Stikker, *Bausteine für eine neue Welt*, 386: his weighted-vote idea of early 1961.
- Adenauer, *Briefe 1961-1963*, 80: the letter to Macmillan of Jan. 22, 1962.
- Franz Josef Strauß, *Erinnerungen*, 357: the November 1961 visit.
- *Auswärtiger Ausschuss des Deutschen Bundestages 1961-1965*, I, 49-62: the committee on the Soviet memorandum of Dec. 27.
- FRUS 1961-63, XIII, 353-355 and XIV, 767-775: the Council of Jan. 17, the White House talk of Jan. 18 and Thompson's instructions of Jan. 29.
