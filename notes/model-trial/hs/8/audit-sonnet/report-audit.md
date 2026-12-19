Audit of inbox/2026-12-16-frus-1961-09-8-k.yaml (tree /home/user/trials/k-8-x) is done. The patch is mended and `./bib patch-check` gives 0 errors, 125 warnings. Warnings left for the merger: same-day "one event?" notices, 9 fields-place hints, and untagged names such as Hood and Welensky.

I checked all 100 adds and 3 cites against the 31 documents, each read whole. `./bib dupes` found only same-document pairs inside the patch and no clash with the tree. I did not run a one-in-five sample. I read every entry because faults showed up early.

Faults found, by kind (about 70 entries touched):
- **Line says what the page does not (11):**
  - Dillon: the 1961 surplus was "shrinking as imports rose"; the page says the gain came from fewer imports.
  - IBRD: "57 member countries" belongs to the 292 loans in all, not the 27 of fiscal 1961.
  - Steinstücken: "first helicopter removal" is wrong; the refugees walked in.
  - Rusk–Gromyko: "two Ulbricht statements contradict each other" is not on the page.
  - Others: Britain also supports enlarging IDA; Kaiser and the Department's debt-service points were swapped; the Canup letter was garbled; Taylor's "withdrawn at its start" lacked its subject; Clay 640's "taken up on it"; "Secretary" for "Acting Secretary"; "expects" for "tentatively anticipates".
- **Loose dates (7):**
  - Dakha and Poko was dated Sept. 1, which doc. 139 does not give.
  - Four Harriman talks were dated by the telegrams' dates, not the talks'.
  - The Co-Chairmen's agreement was dated Sept. 24 though the report is Sept. 23.
  - "This week" was quoted for Bundy items that do not say it.
- **Times and places (9):**
  - The Carlyle private talk had a made-up hour; the note gives 9–10:15 a.m.
  - The advisers' meeting was given an a.m. range against the note's p.m.
  - Six telegram hours and the Canup call were silenced with `ok:fields-time` instead of set as `time` or `time_range`.
  - Places were guessed on Rusk's memo, the loan memorandum and Ulbricht's press conference.
- **Form and number in `c` (10):** telegram, Deptel and CM numbers in `c`, plus one "Check:" inside `c`.
- **Substance missing from a cite's page, C8/C17 (about 25 entries):** extended from the cites.
- **Wrong cites (3):** a note cited without "To check:" for the record it names (Clay 640); a misprinted "paras. 4"; Syria para. 5 cited as printed in doc. 75, which omits it.
- **Passed over on the wrong ground (2 of 3 rows):**
  - Battle's Oct. 4 covering memorandum was struck as "after the span". Oct. 1961 is inside the span, and the memo adds its own substance.
  - Clifton's note adds its own words.
  - Both are entered. The third row cited a note (245 n.2) that does not exist; it now cites doc. 110.
- **"Leads" that are not C9/C10 grounds (5):** all entered, dated by the report.
  - Colombian proposal; Checkmate; Nkrumah's statements.
  - South Africa's "aide-memoire" is the US's, not South Africa's; entered as the aide-memoire plus Louw's reaction.
  - Friedrichstrasse: no closing is told, only Clay's fear, which is in his two cables.

I added 19 new entries, each claimed in the ledger. They cover the IBRD surveys and missions (6), Bulgarian claims, Jorden's three weeks in Vietnam, Tshombe's telegram to the President, Nasser's speech, the Russians and Bui, and telegram 1836 to Paris (the Rusk–Gromyko debrief). The rest are the five leads above plus the Battle and Clifton papers. The `by:` line now reads "audited by … notes/book-checks/audit-frus-1961-09-8-k.md". I also corrected the reader's Leads section and Passed-over rows in `notes/book-checks/frus-1961-09-8-k.md`. The leave-outs check on that file now prints 0 flagged lines. The reader's report file still flags 4 lines; I left it as the reader's own.

Not done:
- **Name tags:** I added tags only for Souphanouvong, Phoui Sananikone, Bassompierre, Fowler Hamilton and U. Alexis Johnson. Hood, Welensky, del Carril and the other advisers are untagged; I did not check them against the people register.
- **Berlin entry order:** a `follows` link from the telegram 1836 entry to the Sept. 27 Rusk–Gromyko entry was refused as cross-day, so I dropped it. The entry's note says "See" instead.
- **Ejvoda "last night":** the entry keeps `ok:fields-time`.
- **Tokens:** not metered here, so the audit note gives no count.

Pages left unread for a new reader: none. Disregarded under C1: the reader's "undated" ground for the leads and "after the span" for the Oct. 4 memo, neither of which is a C9 or C10 ground.

Audit note: /home/user/trials/k-8-x/notes/book-checks/audit-frus-1961-09-8-k.md. Nothing was merged, committed or pushed. I started one `./bib names` run by mistake and stopped it; nothing else is left running.

Memory used: none.
