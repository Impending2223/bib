Reader report, batch frus-1961-09-8-m (31 FRUS documents, Sept. 26–28, 1961)

Copy and offset: `sources/frus-text/1961-09.json.xz`, cited by document number, no page offset. All 31 documents read in full, from a scratch extract only.

Cites held up (C29): no existing calendar entry cites these 31 documents by URL. Overlaps checked against the text: PFIAB (cal.1961-05-04.intelligence) and the Colombia determination (cal.1961-01-05.latin-america) were already recorded. I dropped my duplicate entries and added primary cites to the existing entries. The Foreign Assistance Act entry (cal.1961-09-04.foreign-aid) was also already recorded; my duplicate was dropped. cal.1961-09-26.laos cites doc. 187 correctly.

New entries: about 124 in the patch, counted by grep (eight came from the last pass). Chief ones: the IMF/IBRD/IDA items from the newsletter (doc. 1), one entry per loan; Laos cables and the Geneva summary; Berlin and Vienna acts; Congo/Belgium and Volta; Bizerte; SEATO/Thailand; Colombia aid; Argentina; law-of-the-sea memos; the Bundy memo, one entry per act, cited to the printed document; Syria and the UAR; Elisabethville; South Africa.

Witnesses: 31 rows, read: true, one per document. Not read: none. Open: the Clay telegram's separate report, Exercise Checkmate dates, telegram 561, Circular 580, Part II telegram 768.

Passed over (C31): withheld "not declassified" text (docs 24, 25); unrelated articles marked by the copy (docs 1, 2); aggregate figures folded into the Jacobsson entry (doc 1); telegram texts not printed.

Leads (C32): the Rusk–Gromyko Sept. 30 meeting (cal.1961-09-30.berlin-and-vienna-2) is planned in the document and marked for a check that it happened; Nasser speech date; Harriman–Thai King date; Friedrichstrasse closing date; doc. 14 footnote hour misprint (entered without a time, Check); doc. 27 IMF "July 5" with no year (Check); print years missing for XII, XIV, XVI, XX, XXIII, XXIV, XXV and the supplements; names without keys (Carcano, Sen, Kibwe, Dovas, Frontistis, De Gaulle, Calhoun, Desai, Phoui Sananikone, the Thai King, Dodd group).

Disregarded under C1: none of the assignment's scope was narrowed. Coordinator messages about judges and orchestration were not treated as tasks.

Patch written: `inbox/2026-12-16-frus-1961-09-8-m.yaml`, by line as assigned. `./bib patch-check` gives 0 errors and 139 warnings. Warnings not cleared: "one event?" flags on same-day, same-thread entries (kept as distinct acts); 7 fields-place; 5 name-untagged. Day order (C14) was not completed: I did not print each touched day and set `follows` on every day. That still needs doing before merge.

Book check: `notes/book-checks/frus-1961-09-8-m.md`. `tools/daybook/leaveouts.py` flags only the mandated heading "## Passed over (C31)".

People: added `sadok-mokkadem` and `ejvoda` to `sources/people.yaml` (+2 lines). Other keys were already held by other sources and were not added.

Ledger: claims under frus-1961-09-8-m added to `inbox/new-entries.tsv`; three released after duplicate checks. Nothing merged, committed, pushed; no `lists/cal` edits; no background processes running.

Memory: nothing from memory was used in this run.
