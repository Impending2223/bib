Report: FRUS documents of `notes/frus-reading/1961-09-5.tsv` (Sept. 15-16, 1961), trial q-5

**Copy.** `sources/frus-text/1961-09.json.xz`, no page offset (cited by volume and document). I read all 25 documents whole, with source notes and footnotes. None are left.

**Cites held up (C29).** Nothing in the tree cited these 25 documents. No cite needed moving.
- Doc. XXIV 183 is the same Rostow memorandum that `cal.1961-09-15.laos` cites as FRUS I, doc. 131. I added doc. 183 as primary and added words. I also added a Check: Rostow says "this morning" for Craig's briefing, against the Sept. 16 date in Taylor's appointment book.
- Doc. I 132 dates the British announcement of the Thompson mission Sept. 17, so I added primary, words and a Check on `cal.1961-09-17.vietnam-2`.
- Doc. XX 116 puts the crash of Hammarskjöld's plane on the evening of Sept. 17, so I added primary and a Check on `cal.1961-09-18.congo`.
- I added primaries to `cal.1961-08-28.congo`, `cal.1961-08-25.latin-america` and `cal.1961-09-14.laos`. I added primary and words to `cal.1961-08-17.testing`: the Aug. 17 linkage ruling.

**New entries.** 148, plus 16 ops on existing entries and one place-key op (Jadotville).
- Congo, about 48: each telegram, call, statement and meeting of Sept. 12-18, then Hammarskjöld's death and the 1962 inquiries.
- Berlin and Foreign Ministers: the 10:30 meeting, the 1 p.m. luncheon (5 parts) and the 3:30 p.m. restricted session (6 parts), plus related acts.
- Disarmament and the U.N. speech: the drafts, the Foster Plan drafts, the Sept. 19-20 Defense papers, telegram 566.
- Laos: Battle's weekly summary, taken act by act, and Rostow's memo.
- Smaller groups: Panama and NSAM 95, Kubitschek on Cuba, Kennan on Yugoslavia, Afghanistan-Pakistan, South Africa, West New Guinea and Luns, NATO planning, and the Thompson mission.

I fixed times and bands where the record gives them. `follows:` is used only within a day, because the check refuses cross-day links.

**Checks.** patch-check gives 0 errors and 194 warnings, all "one event?" flags between distinct same-day acts. `./bib check` gives 0 errors. I ran `./bib dupes` on the patch: no existing entry recorded any new event. I dropped one planned entry (the Aug. 17 ruling) and folded it into the existing one.

**Witnesses.** The file has 34 rows. All are records the FRUS notes cite, unread and marked "not held". The 25 documents themselves are not registered, because they are the copies read.

**Passed over.** Rows and scores are in the book-check file.
- Outside the span: the 1958 NATO conversation, the 1959 Geneva statement, the 1955 Bolz-Zorin letters.
- Covering paper (C9): Battle's Sept. 28 covering memorandum.
- No act of its own: the Sept. 27 approval of the Chiari memorandum of conversation.

**Leads.**
- Rusk cites Khrushchev's Vienna talks, the aide-memoire, and the Fanfani and Sulzberger talks (XX 111); the document gives no dates for them.
- Che Guevara's decoration (X 263), and Craig's tour of Southeast Asia and the Vienna remarks on Laos (XXIV 183): events of the calendar whose dates the documents do not give.
- Sorensen 519-21 and Schlesinger 484-85, pointers on the drafting of the speech.
- The speech as delivered Sept. 25, which `cal.1961-09-25.testing` could cite.
- Bare names I could not identify and left untagged with a Check: Arango, Meijer, Craig, Welensky, O'Brien, Linner (in the telegrams), Canup, Fredericks.
- Bare names with no row: the parties to the Aug. 7 Paris Agreement.

**Disregarded under C1.** Nothing in the assignment narrowed C1. I used the TSV's "entries of its days" column only as a pointer.

**People rows added** to `sources/people.yaml`: `lord-lansdowne`, `sir-derek-riches`, `e-bocheley-davidson`, `ricardo-chiari`, `thomas-w-wilson`, `vincent-baker`. I used existing keys for Linner, White, Bracken and W. Y. Smith.

**Doubts.**
- The leaveouts script still prints 3 lines. They are the section heading, the leads sentence and the scores heading, none of them passed-over rows.
- I did not print the day-order sheets. The patch is unmerged, so `day_order.py` would not show it. `follows:` links were set from the words of the records.
- The Scores section is in the book-check file. Most entries are scored 4; entries dated only by report, or carrying a Check, are scored 3; the weakest is the Khrushchev-Nehru talk entry, scored 2.

**Files** (all in `/home/user/trials/q-5`):
- `inbox/2026-12-16-frus-1961-09-5-q.yaml`
- `inbox/witnesses/2026-12-16-frus-1961-09-5-q.yaml`
- `notes/book-checks/frus-1961-09-5-q.md`
- `sources/people.yaml`

The ledger holds 148 claims for this patch. I did not merge, commit or push.
