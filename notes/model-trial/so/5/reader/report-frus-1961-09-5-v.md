Reader report: FRUS documents of Sept. 15-16, 1961 (`notes/frus-reading/1961-09-5.tsv`), all in /home/user/trials/v-5.

**Copy and offset.** `sources/frus-text/1961-09.json.xz`. I read all 25 documents whole, with every footnote. They are cited by volume and document number, so there is no page offset.

**Cites held up (C29).** Held, with words or a primary added: cal.1961-09-15.laos (XXIV 183 is a second print of the memo already cited as FRUS I 131, and it agrees); cal.1961-09-17.vietnam-2 (I 132 adds the British Foreign Office announcement); cal.1961-09-18.congo (XX 116 gives the crash on the evening of Sept. 17); cal.1961-08-28.congo (Bunche on the roundup); cal.1961-08-17.testing (Komer says the President ruled on linkage that day). Other existing entries on these days do not treat these documents, so I made no cite on them.

**New entries.** 132. The chief ones: Vietnam and the Thompson mission; the U.N. arms-control speech and the Foster Plan drafts; Kubitschek, Chiari and NSAM 95; Kennan's telegrams; the Sept. 15 Foreign Ministers' meeting, with its lunch and restricted session as parts; Laos; the Congo, Sept. 12-18 plus 1962 (46 entries); NATO, Afghanistan, South Africa and West New Guinea. Same-day order is set by `follows:` with the basis in the note. Cross-day links go by "See" only. The day-order tool reads the tree, not the inbox, so I could not print the days before the merge.

**Witnesses** (71 rows in `inbox/witnesses/2026-12-16-frus-1961-09-5-v.yaml`). Read: 22. Not read, behind "To check": 49 cited telegrams, memos, letters and U.N. documents. Open: the Department's central and lot files.

**Passed over (C9/C10).** Outside the span: the 1955 Bolz–Zorin letters, the 1959 Geneva statement on Berlin, the 1958 NATO conversation. Covering paper: Battle's Sept. 28 memo transmitting the Chiari translation. Editorial notes are not records; each act they name is entered.

**Leads.** Stevenson's telegram 774; the text of Khrushchev's remarks to Nehru; the Harriman–Pushkin "latest talk" (XXIV 180); the files behind the 49 unread witness rows.

**People rows.** Added to `sources/people.yaml`: thomas-w-wilson, vincent-baker, ricardo-chiari, arango, e-bocheley-davidson, lord-lansdowne, djerdja, william-a-craig. The other names were already held, so I used their existing keys.

**Disregarded under C1.** Nothing.

**Checks.** `./bib patch-check` gives 0 errors and 166 warnings ("one event?" and "duplicate?" flags between distinct same-day acts of one telegram or sitting). I tagged 16 entries `ok:fields-place` and some `ok:fields-time`. `./bib dupes` found no true duplicate. `leaveouts.py` gives 0 lines with no ground.

**Files.** `inbox/2026-12-16-frus-1961-09-5-v.yaml`; `inbox/witnesses/2026-12-16-frus-1961-09-5-v.yaml`; `notes/book-checks/frus-1961-09-5-v.md`; `inbox/new-entries.tsv` (132 ledger claims); `sources/people.yaml` (8 rows). Nothing was merged, committed or pushed.
