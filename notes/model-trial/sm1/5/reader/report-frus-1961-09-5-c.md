Reader report: FRUS documents of `notes/frus-reading/1961-09-5.tsv` (Sept. 15-16, 1961). `./bib patch-check` on the patch ends at 0 errors and 219 warnings. I did not run `day_order.py` over the patch, because it prints only merged calendar entries.

**Copy and offset.** `sources/frus-text/1961-09.json.xz`. No offset: each document is cited by volume and document number. I read all 25 whole, with source notes and footnotes.

**Cites held up.** None. No `lists/cal` entry cited any of the 25 documents. One overlap: `cal.1961-09-15.laos` cites FRUS I doc. 131, which is the same memo as XXIV 183. I added XXIV 183 as a primary cite to it, with Rostow's words and a Check on the day of Craig's briefing.

**New entries.** 157 new entries and 9 additive ops. The largest groups:
- The Congo (about 45, XX 109-116): the Gullion–Hammarskjöld meeting, Rusk–Bunche, the Globemaster request, Kennedy's call to Cleveland, the U.S. statement, the Ndola flight.
- Disarmament (VII 72).
- Laos (XXIV 182/183).
- The Foreign Ministers' meetings (XIV 151/152, sittings with parts).
- Vietnam (I 132).
- Yugoslavia, Panama and Cuba, NATO, Afghanistan, South Africa, Indonesia.

Every uncertain call ends "Check: …". Additive ops also went on `cal.1961-09-17.vietnam-2`, `cal.1961-08-25.latin-america`, `cal.1961-08-28.congo` and `cal.1961-09-18.congo`. The last carries a Check: FRUS puts the crash on the evening of Sept. 17.

**Witnesses.** 66 rows in `inbox/witnesses/2026-12-16-frus-1961-09-5-c.yaml`. 23 are FRUS documents I read. About 43 are records the notes name, unread and closed archive.

**Passed over.** Nothing was left out on a C9/C10 ground inside the span.
- Outside the span: the Bolz–Zorin letters of 1955, the 1959 Geneva statement, a 1958 NATO conversation.
- Covering paper: Battle's Sept. 28 memo to Goodwin. Nitze's covering memo is entered instead, with a Check.
- Editorial-note headings are not acts of their own.

**Leads.** Central Files telegrams and the Taylor and Lemnitzer papers; Macmillan's book and O'Brien's book; the Public Papers of the Secretaries-General; Documents on Disarmament. I could not identify Dean, Foster, Djerdja or Meijer. Craig's Southeast Asia tour has no day, and neither does the Che Guevara decoration, which is entered as '1961'.

**Disregarded under C1.** None.

**Fields left unset.**
- No `time` for "midnight last night", "early Saturday a.m." or the Sept. 15 "that morning" call. The day or hour is unclear, and a morning band would clash with the `follows` order. These carry `ok:fields-time`.
- Craig, William Y. Smith and Che Guevara are untagged (`ok:name-untagged`). I found no unambiguous register key for them.
- No place where the record gives none.
- Follow links only within one day.

**Other files.** I added 6 rows to `sources/people.yaml`: `arango`, `lansdowne`, `maceoin`, `tombelaine`, `e-bocheley-davidson`, `ricardo-chiari`. For Linner, Riches, Welensky, Fredericks and O'Brien I used existing keys. Fredericks (J. Wayne) and O'Brien (Conor Cruise) are guesses from the office and from Katanga. The book-check file is `notes/book-checks/frus-1961-09-5-c.md`. `leaveouts.py` still flags only the required "## Passed over" heading.

**Left warnings.** About 190 of the 219 warnings are "duplicate?" or "one event?" flags between distinct same-day acts of one thread. `./bib dupes` shows its top scores are all inside the patch, between a sitting and its parts. 16 `fields-place` findings are tagged `ok:fields-place`.

**From memory.** Only two identification guesses, Fredericks and O'Brien, as above.

**For memory (learned this session).**
- `./bib ledger add` as a subprocess takes 6–10 s per id under CPU contention. Claiming ids in-process works: `from tools.bib import ledger, store; ledger.add(store.Series(), date, thread, id, words, patch)`.
- The `add-words` op takes `text:` for a FRUS document, not `item:`.
- `patch-check` rejects `follows` across days.
- Register keys that already exist elsewhere must be reused, not re-added.

The patch is `inbox/2026-12-16-frus-1961-09-5-c.yaml`. I did not merge, commit or push.
