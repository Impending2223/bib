I audited inbox/2026-12-16-frus-1961-09-5-w.yaml in /home/user/trials/w-5-y and mended it in place. `./bib patch-check` now gives 0 errors and 232 warnings. The warnings are "duplicate?" and "one event?" flags; I read every high-ranked pair and each is a different act. Nothing was merged, committed or pushed.

**Ops checked:** all 155 of the reader's ops (143 adds). The spot check of script-set tags, places and threads found more than two faults, so I checked all of them. The mended patch has 183 ops: 167 adds and 16 additive ops.

**Faults by kind (89):** C12 26 (people in `c` left untagged; tags on people not in `c`); C17 20 (substance the cites give, missing from the line); C14 19 (12 missing `follows`; 3 wrong "Check: the place"; 2 time ranges; 2 others); C25 8 (misreadings, e.g. Welensky made the pilot; Hammarskjöld's jubilation given to Adoula); C8 6; C7 3 (`cal.1961-09-15.laos-13` duplicated the tree entry, the same Rostow memorandum as FRUS I 131, struck and its claim released; two splits); C24 3; C6 2; C20 1; C26 1.

**Entries added (25):** from "Passed over": Bromley Smith's memorandum on NSAM 95 (the reader's ground, "folded into the NSAM", is not one C9 allows; the other five rows stand). From a wrong lead: McNamara's draft memorandum (the reader said no source gives its day; VII 72 n.6 dates it By Sept. 20 under C6). 23 more items in the documents that the reader missed, mostly Congo telegrams (XX 109–115). All new ids are claimed in the ledger.

**Pages left unread for a new reader:** none. The reader read all 25 documents and so did I; I also opened I 131 to compare it with XXIV 183.

**Disregarded under C1:** nothing.

**Still open:** the witness registry (C30): telegrams and papers cited only in FRUS footnotes are not registered as witness rows; not mended, for the registry's keeper. `sources/people.yaml` has four new rows: arango, kasterer, tombelaine, djerdja. O'Brien's *To Katanga and Back* needs a works card.
