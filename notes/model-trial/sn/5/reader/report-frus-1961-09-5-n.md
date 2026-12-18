Report (reader, Sept. 1961 FRUS list n-5). I wrote 3 new entries from the one document. The patch is `inbox/2026-12-16-frus-1961-09-5-n.yaml`. I did not merge, commit or push.

**Source**
- Copy: `sources/frus-text/1961-09.json.xz`, FRUS 1961-63 VII-IX microfiche supplement, doc. 53, telegram 566 to USUN, Sept. 16, 1961, 6:19 p.m. I read it whole with its footnote. There is no page offset; it is cited by document number. Made public: 1997.
- Cites held up (C29): none to check. No entry in `lists/cal` cited this document before.
- The earlier patch enters the telegram whole as `cal.1961-09-16.testing-2`. I did not touch it. My notes mention that id in plain text, not as a link, because `patch-check` refuses a link to an entry that is not yet in the tree.
- New entries, all dated Sept. 16, thread `testing`, also `united-nations`, with time 6:19 p.m. and a Check on the place:
  - `cal.1961-09-16.testing-3`: the new U.S. plan to be circulated after the opening General Assembly address, and not put forward for endorsement.
  - `cal.1961-09-16.testing-4`: the draft omnibus resolution, parts A and B. It recalls resolution 1378 (XIV) and recommends principles for general and complete disarmament. It also recommends a twenty-state subcommittee negotiating "as a matter of the utmost urgency".
  - `cal.1961-09-16.testing-5`: the expected outcome, a resolution along the lines of the Canadian one of 1960. The U.S. hopes the Canadians and others submit one like A/C.1/L.255/Rev. 1, and that detailed talks in the Disarmament Commission will counter calls for a world conference.
- Place: the telegram gives none. The entries take Washington, with a Check, as the earlier entry does.
- The telegram says "committee debate" without naming a committee. Entry 5's note flags that, and the line does not name one.
- Witnesses: the footnote names only the telegram's own file, Central Files 600.0012/9-1661. The earlier patch's witness file already has it, so I added no witness file and no `people.yaml` rows.
- Passed over: nothing. The Soviet 5-5-5 and 5-5-3 forecast and the twenty-state list are already in the earlier entry.
- Leads: none.
- Disregarded under C1: nothing in the assignment. I did not treat the earlier patch's entry as limiting what else the telegram records.
- `patch-check`: 0 errors, 5 warnings. They are "one event?" and "duplicate?" flags among my three entries and the earlier entry, which are distinct acts of one telegram. `leaveouts.py`: 0 lines.
- I did not run `./bib dupes` on the three entries. I checked the day by `./bib find` (thread `testing` and a search for "disarmament", Sept. 10-20) and with the patch-check duplicate flags. The only same-thread, same-day entry in the tree is `cal.1961-09-16.testing`.
- Book-check file: `notes/book-checks/frus-1961-09-5-n.md`.
