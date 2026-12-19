# Merge report, frus-1961-09-8, tree z-8

Patches merged (not audited, by the trial instruction): `inbox/2026-12-16-frus-1961-09-8-c.yaml`, then `-b.yaml`. `./bib check`: 0 errors.

Before the merge both patches were refused by patch-check, for bookkeeping only. The ledger held stale claims (b's ids renumbered after they were claimed; c's five dropped ids) and `sources/people.yaml` had `ejvoda` twice. I re-synced the ledger with `./bib ledger drop` and `add` (ids and patch names unchanged) and deleted the second `ejvoda` row.

Entries added: c 182, b 103. Of b's 103, 94 duplicated an entry of c or of the tree. Each was joined with `combine` into the richer entry (c's), its id kept as an alias. Clause by clause, what only b had was written into the kept line and note: for example the British Embassy's parallel approach (May 15), MacDonald on Pushkin, the Frondizi talks' meat, Congress and aviation points, the Steinstücken incident, Taylor on Killian, Kennedy's UN address Berlin section (into `cal.1961-09-25.testing`, with a source row and `also`). The notes' cites and Checks were unioned. 84 flags between c's own entries are distinct units: `resolve --take keep`. Nine b entries stand (Jorden's three weeks; the Dept. telegram 575 report; Averoff and the Bulgarian chargé; telegram 1836; Steinstücken; Harriman at Saigon, Bangkok and the SEATO Council; Confe 655).

Leads of both runs are in `notes/leads.md`. Neither run wrote press lines.

Left for the session: both runs' witness files had form/kind values outside the vocabulary, which I changed (b: `form: original`; c: `kind: memorandum`), so check these. Thread proposals for Greece, Ghana and others are in the b leads. Not built, not committed.
