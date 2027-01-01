# Book-check: FRUS reading list 1964-06-10 (June 26-30, 1964)

## Run 1 (patch `inbox/2026-12-30-frus-1964-06-10-sonnet.yaml`, witnesses `inbox/witnesses/2026-12-30-frus-1964-06-10-sonnet.yaml`)

**The copy.** The 23 documents of `notes/frus-reading/1964-06-10.tsv`, read from the run's text copy (`1964-06-10.txt`). No page offset: cited by volume, document and footnote, the cite itself the link to history.state.gov.

**Pages read.** All 23: FRUS 1964-68, I, doc. 226; IX, 228; XII, 101, 156; XVI, 78, 79; XVIII, 74, 75; XXII, 45; XXVI, 52; XXVII, 138, 139; XXVIII, 102-107; XXIX, pt. 2, 16; XXXI, 73, 74; XXXII, 383, 384, each with its footnotes.

**Cites already made.** The calendar cited none of the 23 documents before this run. Added to four entries it had: `cal.1964-06-23.laos`, `cal.1964-06-26.cyprus`, `cal.1964-06-07.egypt-3`, `cal.1964-06-29.laos`.

**People rows added** to `sources/people.yaml`: meyers-of-cia, pietro-ingrao, achille-occhetta, ernesto-rossi, jon-l-boyes, hidetoshi-ukawa, eduardo-lizano, mario-quiros-sasso, fidel-tristan, attorney-general-ramsahoye. The merger may join any of these to a row it knows.

**Check.** Every document printed again whole with its lines (tools/daybook/frus_beside.py); 91 entries compared (87 new, 4 added to), 51 mended, and 5 entries then added. Near matches (./bib dupes): none outside this patch tells the same unit. The patch-check's "one event?" and "a duplicate of" warnings are between distinct units of one document: the merger settles them with `./bib resolve ID --take keep`.

## Passed over

The list was made by setting each document, footnotes included, against its lines. What is not in an entry:

| Page | Unit | Ground |
|---|---|---|
| All 23 | Source notes' classification, distribution, drafting and clearance, where not the time or the author of the unit | C10, covering papers (transmittal) |
| XXII, 45 n.3; XXVIII, 103 n.7; 105 n.4 | Who initialed or signed the copy; the tab of cables | C10, covering papers |
| All 23 | The editors' lists of persons | C10, covering papers (the editors' apparatus) |
| XVIII, 74 | The years of the United States' tie with Egypt before 1960, recounted | outside the span |
| XXVI, 52 n.2; XXVIII, 102 n.3, 103 n.2, 105 n.5, 106 n.2, 107 n.2-4 | Pointers to other printed documents (those among the 23 are entered from their own pages) | C10, covering papers (the editors' apparatus) |

## Leads

### Foreign

- XXXII, 383: whether the abortive Canadian attempt at a PPP-PNC coalition (doc. 384 n.2, telegram 440) has a Canadian record; `cal.1964-06-27.latin-america-british-guiana-2`.
- XII, 156: the Portuguese dossier on the Angolan rebels that Garin asks after is not identified; `cal.1964-06-30.portugal`.

### National

- XXVII, 138-139: the draft letter to Sihanouk, not attached (138 n.2), and Kidder's appointment; `cal.1964-06-30.cambodia`.
- XXVIII, 104 n.2: "Meyers of CIA" is not further identified; `cal.1964-06-27.laos-6`.
- XXVIII, 105: `cal.1964-06-29.laos` (the endorsement of Operation Triangle, banded 9-5) stands before the 5:38 p.m. meeting of the same day that decided it (doc. 106): its time wants a look.
