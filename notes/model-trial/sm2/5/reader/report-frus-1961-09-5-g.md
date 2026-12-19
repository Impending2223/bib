Reader report: FRUS documents of `notes/frus-reading/1961-09-5.tsv` (25 documents, Sept. 15-16, 1961). The patch passes `./bib patch-check` with 0 errors and 202 warnings. All 202 are "duplicate?" or "one event?" flags between distinct same-day acts, which I did not clear. I did not run the day-order printout (`tools/times/day_order.py`) before handing in. I wrote `follows:` only where the words or sources show the order, and none across days.

**Copy:** `sources/frus-text/1961-09.json.xz`. Each document was read whole once, with its source note and every footnote. There is no page offset; cites are by volume and document number, with the made-public year taken from the tree's own forms for each volume.

**Cites held up (C29):**
- The tsv's named entries for docs. 151 (XIV) and 113 (XIII) do not treat these documents. They are the F-84 flights, the Gallup poll, Khrushchev-Reynaud, Norstad, Turkey and the Bundestag election. Nothing was moved.
- `cal.1961-09-15.laos` already rests on Rostow's memorandum (printed also as FRUS I doc. 131, which the entry cites). Doc. 183 (XXIV) supports it, so I added its missing words and a Check on the briefing's day.
- `cal.1961-09-18.congo` has the crash on Sept. 18, but doc. 116 puts it on the evening of Sept. 17. I added a Check.
- `cal.1961-09-17.vietnam-2` got a Check that the Foreign Office announced the Mission on Sept. 17.
- `cal.1961-08-17.testing` got words on Kennedy's Aug. 17 linkage ruling.

**Patch:** `inbox/2026-12-16-frus-1961-09-5-g.yaml`, 154 new entries and 5 additive ops (`add-words` and `check`) on existing entries. By thread, the new entries cover:
- **Congo:** the Sept. 12-18 UN operation, with the telephone and telegram acts, Hammarskjöld's last days, and the 1962 reports.
- **Berlin Foreign Ministers:** the Sept. 15 meeting, the White House luncheon and the restricted session, with parts for each item.
- **Disarmament and the UN address:** the Foster Plan drafts, Komer's comments and telegram 566 with its draft resolution.
- **Panama:** Chiari's call, his letter, NSAM 95 and the Ball study.
- **Other threads:** Kubitschek, Kennan on Yugoslavia, the Thompson Mission, the Laos weekly summary, NATO, Afghanistan, South Africa, West New Guinea.

Telegrams that only report a call or meeting (416, 647, 661, 658, 683) are cited in the call's entry under C8, not entered separately. Telegrams with their own instructions or analysis (423, 663, 782, 783) have entries.

**Passed over:** every passage is listed in "## Passed over" in `notes/book-checks/frus-1961-09-5-g.md`, as the trial instruction asks. I first listed several items as "no day" or "lead". `leaveouts.py` flagged them, so I entered all of them as entries dated by the report (18 entries). The one line it still flags is the section heading. What remains passed over is provenance lines (drafted by, approved on, copies to), withheld text, outside-the-span items (1955, 1958, 1959, 1954), covering memoranda, and items already entered. I passed the provenance lines over on C8 (a memorandum of conversation is the record, not an act of its own). That is a judgment call, because C9's list does not name it.

**Witnesses:** 26 rows in `inbox/witnesses/2026-12-16-frus-1961-09-5-g.yaml`. These are the central files, telegrams and diaries the notes name, all marked "not held" and unread.

**People rows added** to `sources/people.yaml`: ricardo-chiari, katherine-w-bracken was dropped in favour of the existing bracken-katherine-w, and likewise sture-linner, derek-riches and william-y-smith use existing keys. Rows added: ricardo-chiari, e-bocheley-davidson, conor-cruise-obrien, roy-welensky, wayne-fredericks, lord-lansdowne, thomas-w-wilson, vincent-baker.

**Leads:** Tito's Sept. 3 speech text, the Sept. 13 UN operation's own entry, the day of Kibwe's and O'Brien's meetings, Khrushchev's talks with Fanfani and Sulzberger (undated here), and the text of the Sept. 16 Department statement.

**Disregarded under C1:** none. Nothing in the assignment narrowed C1.

**Not done:**
- I did not register witnesses for the branches beyond the footnoted central-file records.
- Names with only a surname and no first name (Djerdja, Arango, Canup, MacEoin, Tombelaine, the Belgian Ambassador) are untagged and carry "Check: the name".
- I did not run `./bib check` or `./bib build`.

Files are all under `/home/user/trials/g-5`:
- `inbox/2026-12-16-frus-1961-09-5-g.yaml`
- `notes/book-checks/frus-1961-09-5-g.md`
- `inbox/witnesses/2026-12-16-frus-1961-09-5-g.yaml`
- `sources/people.yaml`
- `inbox/new-entries.tsv`
