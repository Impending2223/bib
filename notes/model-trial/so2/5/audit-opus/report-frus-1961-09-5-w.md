Reader report, FRUS documents of Sept. 15-16, 1961 (`notes/frus-reading/1961-09-5.tsv`). Work is in `/home/user/trials/w-5`. Nothing merged, committed or pushed.

Copy: `sources/frus-text/1961-09.json.xz`, whole documents with source notes and footnotes. No page offset; cites are by volume and document number. All 25 documents were read in full.

Cites held up: `cal.1961-09-15.laos` (XXIV 183): supports. Rostow's "this morning" conflicts with the existing Check on Taylor's appointment book (Sept. 16). I kept the Check unsettled and added the cite, words and a "To check:". `cal.1961-09-17.vietnam-2` (I 132): supports the Sept. 17 day. `cal.1961-09-18.congo`, `cal.1961-08-17.testing`: cites added, supported. `cal.1961-09-25.testing`: "To check:" only. No cite was found wrong.

New entries: 143. The tree had almost nothing on these events for Sept. 12-19. Chief ones: the Thompson mission, the disarmament speech drafts, Kubitschek, the Chiari call and NSAM 95, the Foreign Ministers' sessions on Berlin (the luncheon and the restricted session with parts), and about 45 Congo entries. The rest cover South Africa, West New Guinea, Afghanistan, Laos, Yugoslavia and NATO. The TSV's "may record it" entries were other events, except `cal.1961-09-15.laos`.

Witnesses: 22 rows in `inbox/witnesses/2026-12-16-frus-1961-09-5-w.yaml`, all `read: true`. The three editorial notes (I 132, XX 116, XXIII 193) are compilations and have no rows. Still open and unread: Blue's memorandum of the Sept. 15 Belgian Ambassador call, telegrams 405, 774, 444 and Polto 281, the Foster Plan drafts, AFP:CD p. 832, and the NDU Taylor Papers.

People rows: 5 added to `sources/people.yaml` (e-bocheley-davidson, lord-lansdowne, thomas-w-wilson, vincent-baker, ricardo-chiari). Five others were refused as forms of existing keys, so I removed them and re-keyed the tags to `linner-sture-c`, `white-lincoln-p`, `riches-derek-m`, `bracken-katherine-w` and `smith-william-y`.

Passed over (C31): the 1955 Bolz-Zorin letters, Brentano's 1958 remark and Couve's 1959 remark (outside the span). C9 covering papers: Battle to Goodwin, Sept. 28 (XII 396 n.2); Nitze's transmittal, Sept. 20 (VII 72 n.6); Bromley Smith's note on NSAM 95.

Leads (C32): names given by surname only and left untagged (Dean, O'Brien, Tombelaine, Arango, Welensky, Jones, Craig, Fredericks, Kasterer, Djerdja); the McNamara draft memorandum (its day is in no source); FRUS docs 46, 56, 188 and 384; Macmillan, *Pointing the Way*, pp. 442-444; Public Papers p. 624; *Documents on Disarmament, 1961*.

Disregarded under C1: nothing. I treated the brief's list of kinds of events as no limit.

Patch: `inbox/2026-12-16-frus-1961-09-5-w.yaml`. `./bib patch-check` gives 0 errors and 190 warnings ("one event?" and "duplicate?" flags among my own same-day entries and their neighbours; each is a distinct act). All 143 ids are claimed in the ledger. Note: `notes/book-checks/frus-1961-09-5-w.md`. `leaveouts.py` prints one line, the required "Passed over" heading.

Not done: I could not print the touched days, because `day_order.py` reads the tree and the new entries are only in the patch. I set `follows` on one entry only. The merger should print the days after the merge and add `follows` where the order is shown.
