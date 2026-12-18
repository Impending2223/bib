Reader report: FRUS documents of notes/frus-reading/1961-09-2.tsv (28 documents, Sept. 6-8, 1961), in /home/user/trials/q-2.

Copy: sources/frus-text/1961-09.json.xz, cited by document number, no page offset. All 28 documents read whole, with source notes and footnotes. The TSV dates doc 57 (VII-IX supp.) Sept. 7, but it is dated Oct. 7, so I entered it on Oct. 7.

Patch: inbox/2026-12-16-frus-1961-09-2-q.yaml. It has 192 new entries and 8 additive primary/check ops on 5 existing entries. patch-check shows 0 errors and 266 warnings. The warnings are "duplicate?" or "one event?" flags between distinct same-day, same-thread acts. `./bib fields --patch` shows 0 findings, and `./bib check` ends at 0 errors.

Cites held up (C29):
- cal.1961-08-08.testing is not held up as written. Doc 70 (Taylor to Kennedy, pars. 2 and 6) puts the agreement of Lemnitzer, Dulles and Wiesner on resuming testing in Taylor's later meeting, not at the Aug. 8 NSC meeting. A check op says so.
- cal.1961-06-07.defense-soviet-forces is held up. A primary op adds doc 240.
- cal.1961-07-08.berlin-and-vienna-2 gets a primary and a check op. Doc 240's announcement of 3.1 billion rubles may be this speech.
- cal.1961-09-03.berlin-and-vienna gets a primary and a check op. Doc 142 does not give Khrushchev's approval of the Sept. 21 talks.
- cal.1961-09-07.berlin-and-vienna-2 gets a primary op adding NSAM 92's plan to call four National Guard divisions.

New entries: 192, almost all on topics the calendar did not hold.
- Congo (docs 103, 104): the Sept. 6 UN meeting with parts, and Sept. 8 reports from Léopoldville and Elisabethville.
- Iran Task Force (doc 105): the Sept. 7 meeting with parts a-h, and about 17 reported acts.
- Tin agreement (doc 343): 12 entries.
- Soviet forces (doc 240): the Cabell memorandum of Sept. 6, plus 13 by-report entries and NIE 11-4-61.
- South Asia (doc 39): 10 entries.
- Brazil (doc 214), Somalia (doc 274), Kaunda (doc 323), Indonesia (doc 186), Laos and Thailand (docs 176, 177), Philippines (doc 360), NRO (doc 90), NSAM 91 (doc 41), the Macmillan-Kennedy exchange (docs 68-70) and the Cuba reports.
- Entries carry the Made public year, "To check:" lines, the Names and Checks.

Witnesses: inbox/witnesses/2026-12-16-frus-1961-09-2-q.yaml has 52 rows. 28 were read and 24 are cited and not read: telegrams, the tin letters, SNIE 11-9-61, NIE 11-4-61, Macmillan's Sept. 5 letter and others. I found no open copy of any of the 24.

People rows: I appended 17 rows to sources/people.yaml, with `apart` where another man of the name is held. I used existing FRUS keys for linner, khiari, arsenjani, mariani, miner, polk, bowling and Prío, and the existing johnson-robert-h.

Passed over (C31): nothing, since no item fell on a C9 or C10 ground. By-report items were entered as "By <day>" with "Check: the day". Under C1 I disregarded only the TSV's date label for doc 57. leaveouts.py prints one line, the "## Passed over" heading itself.

Leads (C32):
- Documents on Germany 789-93.
- Documents on Disarmament 403-04.
- Public Papers 1961, p. 833.
- NIE 11-4-61.
- FRUS XVII docs 94, 97, 102 and XII docs 253, 254.
- Presidential Correspondence, Lot 66 D 204.
- Names to settle: "Mau", Bobozo's post, the Ambassador to Thailand, Thurston and Bond.

Scores: the book-check file lists one 1-5 line per entry id, with the doubt given below 4.
- Method: the scores are assigned by entry kind, not judged one by one. 5 means the document gives the act and its day with no Check. 4 means a Check remains on the substance, a part, or a planned act. 3 means the day is only by report or a name is in doubt.
- Spread: the entries scored 3 are the by-report entries dated from the report's day (the Soviet-forces ones are the largest group), plus entries with a name in doubt (Dean, Thurston, Bond).
- No passage was chosen not to enter, so there are no passed-over scores.

Order of the days (C14): follows links are set only where the record shows the order. I dropped follows links that crossed days, since the checker rejects them. Many same-day by-report entries have no stated order. They are left unlinked and I did not guess an order.

Files:
- /home/user/trials/q-2/inbox/2026-12-16-frus-1961-09-2-q.yaml
- /home/user/trials/q-2/inbox/witnesses/2026-12-16-frus-1961-09-2-q.yaml
- /home/user/trials/q-2/notes/book-checks/frus-1961-09-2-q.md
- /home/user/trials/q-2/sources/people.yaml (appended)
- /home/user/trials/q-2/inbox/new-entries.tsv (ledger claims)

Nothing was merged, committed or pushed. lists/cal was not edited.
