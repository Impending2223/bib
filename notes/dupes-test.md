# The test of `./bib dupes`

Dec. 16, 2026. The figures are from `python3 tools/workflow/dupes_test.py` (and `... sweep` for the table of levels), run on the tree as it stood that day. The command is `tools/bib/dupes.py`; its STYLE says what it does.

## What was tested

The test uses the pairs of entries that `combine` joined as duplicates. A pair is used where both entries' `add` ops are still in `inbox/merged/`, so that each entry can be read as its patch first added it. There are 212 such pairs.

The command looks only at the day of an entry, the day before and the day after. So the test keeps the 172 pairs whose days meet in that way. It leaves out 40 pairs: 23 where one entry is dated to a day and the other only to a month or a year, and 17 where the two days are two or more days apart. Another 52 joined pairs could not be used, because one of the two `add` ops is not in `inbox/merged/`.

For each pair, the test runs the command on the entry that was dropped, against the tree with the kept entry as first added. The pair is found if the kept entry is in the list.

## Results

- Found: 172 of the 172 pairs (100%). The assignment asked for at least 95%.
- Where the kept entry stands in the list: first in half the lists; third or higher in 90% of them.
- Length of the lists, run on every one of the 80,482 dated entries of the tree: mean 13.9 entries, median 7, 90th percentile 33, longest 313.
- Length of the lists for the 172 test entries: mean 13.9, 90th percentile 28.

## The levels chosen

Words: an entry is kept on its words alone where at least 0.3 of the shorter text's words are in the other text (`LEVEL = 0.3`). Only words of four letters or more count, less a short list of common ones.

The sitting President: his name tag alone does not keep an entry, because he is tagged on all his own acts. It keeps one only on the same first day, and only where at least 0.1 of the words are shared (`PRES_LEVEL = 0.1`). Where his name never keeps an entry alone, 19 of the pairs are lost, almost all of them a news conference split into one entry a subject.

The levels tried, on lists for 5,000 entries chosen at random:

| Words level | President level | Pairs found | Mean list | 90th pct |
|---|---|---|---|---|
| 0.25 | 0.10 | 172 | 14.0 | 33 |
| 0.30 | 0.10 | 172 | 13.8 | 33 |
| 0.35 | 0.10 | 171 | 13.7 | 33 |
| 0.40 | 0.10 | 171 | 13.7 | 33 |
| 0.50 | 0.10 | 169 | 13.7 | 33 |
| 0.60 | 0.10 | 168 | 13.7 | 33 |
| words never alone | 0.10 | 166 | 13.7 | 33 |
| 0.40 | 0.00 | 171 | 14.0 | 33 |
| 0.40 | 0.05 | 171 | 14.1 | 33 |
| 0.40 | 0.15 | 165 | 13.6 | 32 |
| 0.40 | 0.20 | 160 | 13.6 | 32 |
| 0.40 | never alone | 152 | 13.6 | 32 |

0.3 is the highest words level that finds every pair. Below it the lists grow and no pair is gained. 0.1 is the highest President level that keeps 171 pairs at a words level of 0.4; at 0.15 six pairs are lost.

## What makes the lists long

On the same 5,000 entries, about 6 of the 14 entries in an average list share only a thread with the entry. Only 10 of the 172 pairs were found by a thread alone. Names alone add about 1.2 entries a list, and a place alone about 0.4. Five pairs were found by names alone, and none by a place alone. The ranking puts the entries that share several things first, so the long lists matter less than their length suggests.

## Not done

- The command is not wired into `patch-check` or the merge, as the assignment said.
- The 40 joined pairs whose days are further apart, or dated to a month against a day, are out of its reach by design.
