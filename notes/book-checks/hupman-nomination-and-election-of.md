# Hupman and Still, *Nomination and Election of the President and Vice President of the United States* (Jan. 1960): read for the Democratic apportionment and the primaries' calendar

`w.hupman-nomination-and-election-of`. The owner's Drive copy, id `10r2ioKYTNUgjMa_Flrra_MUkIEujcrNR` (14 MB, 273 pages, Google's scan of the University of Illinois Library's copy, a text layer by OCR). Fetched Nov. 28, 2026 by the curl line of `notes/guide/reading-a-copy.md`. The Secretary of the Senate's compilation (Felton M. Johnston; compiled by Richard D. Hupman and Samuel H. Still Jr.), printed January 1960: it is the document of the convention's eve, not of the convention. It has no roll calls of the 1960 conventions; it was printed before them. Patch: `inbox/2026-11-28-conventions-1960-dem-records.yaml`.

Read. The foreword and contents; Table B (the 1960 calendar of primaries, 5–6) and Table C (7); the Democratic Party, 25–33: the facts on the 1960 convention, the Advisory Council and its committees, the National Committee's resolution of Sept. 16, 1959 on the distribution of votes (31) and Table F, the apportionment of votes, delegates and alternates (32). Table A (4–5, the States' methods, in rotation) is garbled in the OCR and not read; the State laws (49–190) and the Republican pages (34–48) are not read.

What it gives the 1960-D block (`elections/conventions.yaml`). The Call's 1,521 votes agree with Table F's totals for every delegation: each State's basic number (2½ votes for each Senator and Representative, raised to the 1956 vote where it was higher) and one vote for its two National Committee members. The Call prints no split of at-large and district delegates, so the block gives each delegation's basis from Table F in its `apportion` line, and the check of `conventions.py` takes that in place of at large plus two a district (a three-line change to the tool, reported in the note of the patch).

Not in it, and not found: the convention's roll calls and the Republican convention's; the brief's "Democratic roll calls" are in the Proceedings.

## Passed over

- 5–7 | Jan. 1960 | the primaries' calendar (Table B), the filing deadlines and the congressional primaries | already entries of the calendar's primaries threads; the table is not read against them here. Waits: a reader of the primaries.
- 1–24, 49–273 | Jan. 1960 | the constitutional provisions, State laws on the selection of delegates and electors | not events.

## The Republican pages, read Nov. 28, 2026, with the Republican Proceedings (patch `inbox/2026-11-28-conventions-1960-rep-records.yaml`)

### What was read

The contents and the foreword; "B. The Republican Party" (34–48): the methods of choosing delegates (34), "Facts on the 1960 Republican National Convention" (34–37), the rules of 1956 on the convention's membership and the choice of delegates (37–45), and Table H, the apportionment of Dec. 12, 1959 (46–47); the table of "other important dates" (6–7).

### What it gives that the Proceedings do or do not

- Table H agrees with the Call the Proceedings print (20–29): 1,331 delegates, State by State, Mississippi and South Carolina in the same words as the Call. No variant.
- The majority, 666 ("a simple majority, or 1 more than half of the 1,331," 36): the figure `needed` in the block of `elections/conventions.yaml`.
- The national committee's actions it dates are before the calendar's span: the site, the date and the plans, Apr. 11, 1959; the committees named, May 25, 1959; the committees' meetings, Dec. 10–11, 1959; the Call and the apportionment, Dec. 12, 1959 (the last is the Call's own date, 29 of the Proceedings). Not entries (R18, outside the span).
- The State law of each State on choosing delegates (Part IV) is law as of Jan. 1, 1960, not events of the span; the scheduled dates of primaries and conventions it prints are the calendar's primaries entries' matter.
- The report holds no roll call, no hours and no event of the convention. It is cited on `cal.1960-07-25.elections-1960-chicago-14` (the Call, 46–47, 36), on Nixon's roll-call entry (36) and in the gloss on the opening, `cal.1960-07-25.elections-1960` (36, 46–47; added by the audit of Nov. 28, 2026, which read pp. 36 and 46–47 again in the owner's copy and found them as the reader gave them).
