Reader report, FRUS batch 1961-09-5 (Sept. 15–16, 1961), tree /home/user/trials/r-5. Nothing merged, committed or pushed.

Copy and offset: sources/frus-text/1961-09.json.xz. Cited by volume and document number, so no page offset. All 25 documents read whole, with source notes and footnotes.

Cites held up (C29): none to hold up or fail. A search found no earlier entry citing these documents. The TSV's candidate entries (cal.1961-09-14/15/16.berlin-and-vienna*, cal.1961-09-15.opinion) do not treat them.

Patch: inbox/2026-12-16-frus-1961-09-5-r.yaml. `./bib patch-check` gives 0 errors. Warnings left are the usual "one event?" and "duplicate of" flags between distinct same-day acts of one record. `./bib fields --patch` gives 0 findings. `tools/daybook/leaveouts.py` on the note gives 0 lines with no ground.

New entries: 152. The chief ones: Thompson mission to Vietnam, and the Komer UN-speech memo with the acts in its footnotes; Kubitschek's visit; Panama: Kennedy–Ricardo Chiari call, split into parts, plus the OAS subcommittee; Foreign Ministers' meetings (XIV 151, 152), with parts; Yugoslavia; Congo, Sept. 15–16, about 25 entries; Laos, NATO longer-range planning, Afghanistan, South Africa, the Fanfani entry, West New Guinea (Luns's Sept. 26 speech and the Oct. 9 draft resolution).

Additive ops: 17 (primary, add-words and check) on 9 existing entries: cal.1961-09-15.laos and laos-2, cal.1961-09-17.vietnam-2, cal.1961-08-17.testing, cal.1961-08-25.latin-america, cal.1961-08-28.congo, cal.1961-09-18.congo, cal.1961-09-05.press-and-broadcasting and cal.1961-06-03.berlin-and-vienna.

Discrepancy: FRUS XX 116 puts the Hammarskjöld crash on Sept. 17. cal.1961-09-18.congo has the later account. I added a Check and left the day for the owner.

Day order (C14): day_order.py reads only the merged lists, so it does not show this patch's entries. I set no cross-day `follows`, because the records give no order. Same-day `follows` are set where the record gives the order. For the owner: print and set the order after the merge.

Witnesses: inbox/witnesses/2026-12-16-frus-1961-09-5.yaml, 22 rows, all read, `open: closed archive`. Three editorial notes with no source note (I 132, XX 116, XXIII 193) have no row.

Passed over: C9: Battle's Sept. 28 covering memo. No copy: Nitze's Sept. 20 covering memo, which is behind "To check". Outside the span: the 1955 Bolz–Zorin letters, Brentano's 1958 and 1959 references. Cited, not re-entered: the Aug. 28 Congo operation and Rusk's Feb. 21 Security Council resolution.

Leads (C32): Craig's tour and briefing text; the South African aide-mémoire and Tabs (doc. 384); full names of O'Brien, Tombelaine, Fredericks and Dean; Kubitschek's itinerary; the UN S/ documents on the Congo.

Disregarded under C1: nothing. I used the TSV's "entries that may record it" column only as a hint.

Book-check note: notes/book-checks/frus-1961-09-5-r.md.

Shared file touched: I added 6 rows to sources/people.yaml: vincent-baker, e-bocheley-davidson, ricardo-chiari, thomas-w-wilson, arango, lansdowne. I reused existing keys for Bracken, Linner, Riches and Welensky. Craig is left untagged, since there are several Craigs.
