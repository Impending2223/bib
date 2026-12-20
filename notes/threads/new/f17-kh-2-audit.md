# Threads filing, Cambodia slice 2: the audit

This is the audit of `f17-kh-2.tsv`, the threads filing of data rows 185-367 of `notes/threads/new/kh-ids.tsv` (183 entries tagged polity:kh, dated Mar. 1964 to Nov. 1969, none yet in the Cambodia thread). I mended the TSV in place. Nothing was applied or committed.

## What I read

- The job brief (`rules/briefs/job.md`) and the assignment.
- The owner's Dec. 16 "# threads" notes and the answers "Threads, 1 of 8" to "8 of 8", and the Dec. 15 answer "A thread beside its parent? Never beside any ancestor", in `rules/owner-words/2026-12.md`.
- `notes/proposals/regional-threads-2026-11-28.md`, the STYLE note of `tools/threads/rebuild.py`, and the statements in `lists/cal/th.yaml` of Cambodia, Vietnam: Diplomacy and Vietnam: Hanoi.
- The two earlier reports (first pass: 183 rows, 28 unsure; unsure pass: 28 rows settled).
- Every row, whole, with `./bib show` (the id, place, thread, also and text of each entry; the notes and tags of the 28 "settled:" rows and of the first 16 sample rows). This is all 183 rows, because the sample found two faults (see below).

## The rule I audited against

Cambodia is the primary where Cambodia (its government, Sihanouk, its people) is the actor and the matter. Where China hosts, receives or speaks, the Chinese thread stays primary and cambodia goes in also. Where Cambodia hosts or writes, cambodia is primary and the Chinese thread goes in also. Cambodia as one name in a list leaves the thread as it is.

## The checks by script

I ran these over the whole TSV before and after the mends. After the mends all pass.

- One row for each of the 183 ids of the slice, in the slice's order; none missing, none doubled, none from outside.
- Four columns in every row.
- Every slug, primary and also, is in `lists/cal/th.yaml` (381 threads).
- No also holds the primary, and none lists a thread twice.
- No thread sits beside its own parent, child or other ancestor. Before the mends this found 4 faults.
- Rows whose basis begins "settled:": 28. Rows whose basis begins "health:": 0.

## The eye check

- All 28 "settled:" rows, read whole with `./bib show`.
- A sample of one row in five: 31 of the 155 other rows, drawn with Python's `random.Random(1968).sample` over the rows in file order, then sorted. It found two faults (1964-11-08.china-leadership-14 and 1964-11-09.china-leadership-14, Sihanouk as host), so I read all the rest, 139 more rows.

## Faults by kind

Thread beside its ancestor (4 rows):

- cal.1964-08-05.china-leadership-2 and cal.1969-02-11.vietnam-hanoi: vietnam beside vietnam-hanoi; vietnam dropped (both already stood so in the entries).
- cal.1968-01-05.vietnam: vietnam beside vietnam-diplomacy; vietnam dropped, so cambodia primary, also vietnam-diplomacy.
- cal.1967-12-04.vietnam-2: vietnam beside vietnam-diplomacy; vietnam-diplomacy made primary, cambodia in also.

Cambodia the actor but filed under China (5 rows):

- cal.1964-06-20.china-leadership-7: Cambodia's foreign minister writes to Chen Yi; now cambodia primary, also laos and china-foreign.
- cal.1965-09-29.china-leadership-11: Kantol cables Chen Yi; now cambodia primary, china-foreign also.
- cal.1964-11-08.china-leadership-14, cal.1964-11-09.china-leadership-14, cal.1964-11-10.china-leadership-16: Sihanouk or the Prime Minister host Chen Yi at Phnom Penh; now cambodia primary, china-foreign also. The Chen Yi entries of the same visit, where Chen Yi is the one who acts, stay in china-foreign.

Total faults 9; rows changed 9 (7 carry a new basis with "audit:"; the two ancestor mends of 1964-08-05 and 1969-02-11 keep their basis). The sample held 2 of them. No row has a wrong slug, a missing or doubled id, or a lost earlier also.

Judgments left as filed: the hosted Cambodian military delegations (china-army primary); Chinese statements backing Cambodia (china primary, cambodia in also); the cable on China's nuclear test (china-bomb); the list rows (Cambodia one of many names); 1964-05-15, where the Chinese minister receives the ambassador.

## Count

Rows whose basis begins "health:": 0.
