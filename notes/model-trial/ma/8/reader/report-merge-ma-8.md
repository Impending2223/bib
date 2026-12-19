Patch `inbox/2026-12-16-frus-1961-09-8-v.yaml` merged in `/home/user/trials/t-8`. patch-check ran at 0 errors, and `./bib check` ends at 0 errors, 4163 warnings. I did not build, commit or push.

**Changes:** 175 entries added and 111 changed. The `steinstuecken` place-key went in.

**Leaveouts:** `leaveouts.py` flagged one line, the "Passed over" heading, which is a false hit. I removed the table row on the 1960 and 1959 trade surplus from the reader's note. Dillon's Sept. 20 address entry already tells those figures, so nothing was left out.

**Conflicts:** The merge wrote 89 duplicate flags.
- **Combined:** `middle-east-syria-6` (Amer's intercepts) folded into `-3` (Nasser's speech), since both are Komer's one reading. `-6` is kept as an alias, and I merged the notes by hand.
- **Kept:** the other 88, via `resolve --take keep`. They are distinct units, or parts and reports that C8 allows either way.
- **Judgment call:** `cuba`, `latin-america-2` and `-3` retell the Cuban part of `latin-america`'s line (the Kennedy–Frondizi talk). I left them as written under C8. The session may want to look at that overlap.

**Leads and press:** 5 leads went into `notes/leads.md`. The run had no press lines.

**People rows:** I did not separately check the 14 rows the run added to `sources/people.yaml`.

**Left for the session:** The reader asked the merger to set the day's order (`follows`) for Sept. 26, 27, 28 and 30 against the existing entries. I did not set it. My report is also at `notes/book-checks/merge-frus-1961-09-8-t.md`.

**Disregarded under C1:** nothing.
