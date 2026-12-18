**Source: FRUS 1961-63, XXIII, doc. 192 (Stevenson's telegram 783, Sept. 16, 1961), the only document in `1961-09-5-p.tsv`.**

- **Copy:** `sources/frus-text/1961-09.json.xz`, cited by document number, so there is no page offset. I read the document whole, with its source note and three footnotes.
- **Cites held up:** none to check. The tree has no cite to doc. 192. The earlier patch's `cal.1961-09-16.indonesia-2` (the lunch with Luns) cites it, and I left it untouched.
- **New entries: 8, all thread `indonesia`.** All eight are in `inbox/2026-12-16-frus-1961-09-5-p.yaml`, with ids claimed in the ledger.
  - `cal.1961-09-16.indonesia-3`: Stevenson's own assessment of Luns's position (the telegram's last paragraph).
  - `-4`: Stevenson outlines his Sept. 14 talk with Sukarno to Luns.
  - `-5`: the U.S. comment to Luns that the new Dutch position is "extremely forthcoming".
  - `-6`: Luns on the advantage of the colonial item over a separate item.
  - `-7`: Luns on Sukarno's position, his talks with Nehru, and the two-thirds majority.
  - `-8`: the Dutch consultations with India, Malaya, Japan and 40 countries, dated "By Sept. 16".
  - `-9`: Sukarno fails to win endorsement at Belgrade, dated "By Sept. 16", with "Check: the day".
  - `cal.1960-12-14.indonesia-2`: the Netherlands and New Zealand support Resolution 1514 (XV).
- **Witnesses:** the earlier patch's witness file already registers `x.1961-09-16.frus-xxiii-d192` as read. I added no witness file. I added no rows to `sources/people.yaml`. Meijer is not named further in the document.
- **Passed over:** none. Every act in the document is entered, either here or in the earlier patch's lunch entry. The earlier lunch entry already covers Luns's proposal and its models, Parliament's refusal of Indonesian participation, and the commission question.
- **Leads:** Meijer's identity, and the vote on Resolution 1514 (footnote 2 cites *Current Documents, 1960*, pp. 110-111, which I did not read).
- **C1:** nothing in the brief or assignment narrowed what I entered, so I disregarded nothing.
- **Fields I left unset:**
  - No `time`. I tagged `ok:fields-time` on all eight; "7 p.m." is the telegram's hour and "at lunch" is the lunch's, not an act's time.
  - No place on `-8` and the Dec. 14 entry, because the document gives none.
  - No `follows:`. `-3` follows the earlier patch's lunch entry and `-4` to `-7` are items of that lunch, but that patch is unmerged, so the merger can add them.
- **Check:**
  - `./bib patch-check` gives 9 errors and 14 warnings. All 9 errors are links to the earlier patch's unmerged entries (`cal.1961-09-16.indonesia-2` and `cal.1961-09-14.indonesia`), which resolve once it merges. The warnings are the same-day "one event?" notices and `./bib dupes` hits against the earlier patch's lunch entries.
  - I ran `./bib dupes` on three of the eight: `cal.1960-12-14.indonesia-2`, `cal.1961-09-16.indonesia-3` and `cal.1961-09-16.indonesia-9`. The other five I checked only against the earlier patch's entries by eye.
  - `leaveouts.py` on the book-check note prints one line, which is the required "## Passed over" heading itself.
- **Ledger:** I first claimed `cal.1961-09-01.indonesia` by mistake and released it. The claims in `inbox/new-entries.tsv` now carry the patch name, which patch-check needs.

**Files, in `/home/user/trials/p-5`:**
- `inbox/2026-12-16-frus-1961-09-5-p.yaml`
- `notes/book-checks/frus-1961-09-5-p.md`

Nothing was merged or committed.
