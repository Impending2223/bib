# FRUS from January 1966: where the reading stopped, Dec. 30, 2026

The owner paused the reading on Dec. 30, 2026 ("Pause the 6th and 7th sessions"). Nothing starts again until they say so.

- **Done:** every FRUS document from January 1966 to Nov. 21, 1967 that the calendar did not cite is read and merged (lists 1966-01-1 to 1967-11-6). No list is read and waiting; no reader was stopped midway.
- **Next:** lists 1967-11-7 to -9, then 1967-12-1 to -7 (cut, in `notes/frus-reading/`); then January 1968 to January 1969, to be cut month by month: `python3 tools/daybook/frus_lists.py MONTH N` (N the number of lists, about 25 documents each), after `tools/daybook/frus_survey.py` has made `notes/proposals/frus-survey.tsv` (never committed). 2,434 documents are left, about $2,250 at the rate of October 1967 ($0.93 a document).
- **After the reading:** the second page comparison of lists 1966-06-6 to 1967-05-4 (the owner approved it, about $500); the catch-up list `../cited-elsewhere.txt`, and with it FRUS 1964-68, XXII, doc. 218.
- **How:** one Sonnet reader a list, who reads every document again from the page before handing in; then one Sonnet merger; merges in the order of the days, each on the session's word. At most four readers at once; hours by S1.
- `readers/`: the standing instructions of readers and mergers, and the scripts that make their trees and assignments. `scripts/`: the session's own checks and imports (`prep.sh`, `near.py`, `cm.sh`, `viet.py` ...). Their paths name the old scratch folder: change them first.
- `log.md`: the session's running log.
- Left open: which General Tri is meant in list 1967-08-1; the keys `hall` and `bannerjee`; whether Oehlert saw Ayub on Oct. 11, 1967 (cal.1967-10-10.pakistan); keys to fold: `berthold-beitz` into `beitz-berthold`, `jean-bedel-bokassa` into `bokassa-jean-bedel`.
