# The test of `./bib dupes`

Dec. 16, 2026. The figures are from `python3 tools/workflow/dupes_test.py` (and `... widen` and `... sweep` for the other settings), run on the tree as it stood that day. The command is `tools/bib/dupes.py`; its STYLE says what it does.

## The result in short

The owner's test is that the command finds at least 95% of the joined pairs. It does not. It finds 192 of the 212 joined pairs (90.6%). No setting tried reaches 95%: the best found 193 (91.0%). The two widenings asked for can reach at most 195 of the 212 pairs (92.0%), because the other 17 pairs are dated too far apart (below).

It finds every one of the 172 pairs whose two entries are dated within a day of each other.

## What was tested

The test uses the pairs of entries that `combine` joined as duplicates. A pair is used where both entries' `add` ops are still in `inbox/merged/`, so that each entry can be read as its patch first added it. There are 212 such pairs. Another 52 joined pairs could not be used, because one of the two `add` ops is not in `inbox/merged/`.

For each pair, the test runs the command on the entry that was dropped, against the tree with the kept entry as first added. The pair is found if the kept entry is in the list.

Of the 212 pairs, 172 have both entries dated within a day of each other, day with day or month with month. The first trial looked only at those.

## The settings tried

Each row gives the pairs found of 212, and the length of the lists when the command is run on every one of the 80,482 dated entries of the tree.

| Days either side | Month- and year-dated entries | Pairs found of 212 | Mean list | 90th pct | Longest |
|---|---|---|---|---|---|
| 1 | like with like only | 173 (81.6%) | 15.1 | 36 | 313 |
| 1 | also across, one shared key | 190 (89.6%) | 42.6 | 103 | 665 |
| 1 | also across, two kinds of key | 189 (89.2%) | 18.4 | 44 | 367 |
| 2 | like with like only | 176 (83.0%) | 21.8 | 51 | 350 |
| 2 | also across, one shared key | 193 (91.0%) | 49.4 | 121 | 665 |
| **2** | **also across, two kinds of key** | **192 (90.6%)** | **25.1** | **59** | **367** |

"Like with like" compares a day-dated entry with day-dated entries, a month-dated one with the month-dated of its month, and a year-dated one with the year-dated of its year. "Also across" adds what the coordinator asked for: a day-dated entry is also compared with the month-dated and year-dated entries of its month and year, and a month-dated entry with the day-dated entries of its month and the year-dated of its year. A year-dated entry is also compared with the month-dated entries of its year. Comparing it with every day-dated entry of its year was tried as well: it found no more pairs, and some lists grew to 1,255 entries.

"One shared key" keeps an entry dated to another precision on any one shared key, as for entries of the same precision. "Two kinds of key" keeps it only where it shares two of these four: a thread, a name other than the President's, a place other than Washington or Peking, or similar words. Every pair found across precisions shared two kinds but one. This halves the lists for one pair fewer.

## The setting kept

Two days either side, also across precisions, on two kinds of key (the bold row). It finds one pair fewer than the best row, with lists half as long. To take the best row instead, set `CROSS = 1` in `tools/bib/dupes.py`.

With this setting:

- Found: 192 of 212 (90.6%); and all 172 of the pairs dated within a day of each other (100%).
- Where the kept entry stands in the list: first in half the lists; fourth or higher in 90% of them.
- Length of the lists over the whole tree: mean 25.1, median 14, 90th percentile 59, longest 367.
- Length of the lists for the 212 test entries: mean 21.7, 90th percentile 48.

The first trial (one day either side, like with like only) had lists of mean 13.9 and 90th percentile 33. In that figure the year-dated entries had empty lists, as they were then compared with nothing.

## The 20 pairs it misses

- 12 pairs whose days are 4 to 95 days apart, for example Feb. 21 and Feb. 25, 1964, or Sept. 15 and Dec. 19, 1960.
- 3 pairs dated to two different months; one of them, October 1961 and October 1962, is probably a slip of the year.
- 2 pairs of a year-dated entry and a day-dated one (1960 and Nov. 7, 1960; 1964 and Oct. 9, 1964).
- 3 pairs that are in reach but share too little: Sept. 1962 with Sept. 30, 1962; Aug. 19 with Aug. 21, 1966; 1968 with November 1968.

The first 17 are out of reach of both widenings. Looking a week either side would bring in only 4 of them, so 95% (202 pairs) is out of reach of any sensible window.

## The word and President levels

These were set in the first trial, on the 172 pairs and lists for 5,000 entries chosen at random, with one day either side and like with like only.

Words: an entry is kept on its words alone where at least 0.3 of the shorter text's words are in the other text (`LEVEL = 0.3`). Only words of four letters or more count, less a short list of common ones.

The sitting President: his name tag alone does not keep an entry, because he is tagged on all his own acts. It keeps one only on the same first day, and only where at least 0.1 of the words are shared (`PRES_LEVEL = 0.1`). Where his name never keeps an entry alone, 19 of the pairs are lost, almost all of them a news conference split into one entry a subject.

| Words level | President level | Pairs found of 172 | Mean list | 90th pct |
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

In the first trial, about 6 of the 14 entries in an average list shared only a thread with the entry. Only 10 of the 172 pairs were found by a thread alone. Names alone added about 1.2 entries a list, and a place alone about 0.4. Five pairs were found by names alone, and none by a place alone. The ranking puts the entries that share several things first, so the long lists matter less than their length suggests.

## The tests

`tests/unit/test_dupes.py` has 45 tests, and all pass. They cover the days compared (one and two days either side, spans, and month- and year-dated entries), the word ratio, the keys kept, the President's rule, the rule of two kinds of key across precisions, the ranking, and the command run on the test fixture with a patch and ledger claims written for the test.

## Not done

- The command is not wired into `patch-check` or the merge, as the assignment said.
- Nothing is committed.
