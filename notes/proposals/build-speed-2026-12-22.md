# What the build recomputes: measurements of Dec. 22, 2026

Made by the queue session at `ff6ce908` (84,092 calendar entries) for the owner's question whether footnotes and citation forms should be made anew at every build. Unfinished: handed to a session of its own the same day. Times marked * were taken with two to four processes running, so they run high; use them for shares, not totals.

## The whole build (prcheck of `e73eab6c`, 51 minutes)

- The calendar 1,631 s (its 50 or so pages 1,194 s of that, the rest in writing them), Places 479, Names 445, threads 269, ebooks 156, the Congress and Executive cuts 46.
- The first calendar page carries the one-time work: 165 s against about 20 for the others.
- One process does all of it, on a machine of 4 processors. `.github/workflows/pages.yml` keeps nothing between runs.

## Where the time goes

- `works.first_cites`, once a build: 36 s* (29 of them `footnotes.unread`).
- `vispage.claims`, once an entry: 69 to 73 s*, on the first page or stage that asks.
- One calendar page (Apr.-June 1965, 1,832 entries): footnotes and citation forms about 3 s of 30*. 16 s of the 30 went to `calsplit.half_of_date`, which works out the page a date is on, asked 825,940 times; the profiler makes this share look larger than it is.
- The same function with its answers remembered, and no profiler: that page 15.2 s against 22.7, two others 12.6 against 20.6 and 15.8 against 23.3*. The pages' bytes differed between the two runs. Not known: whether the change did it, or whether two plain runs differ too (Python's set order). This has to be settled before any work is kept from one build to the next.
- `congress.inject`: 3 to 5 s a calendar page*, about 20 s on the first.
- Names: `footnotes.build` called 163,703 times and Places 220,347, for 84,092 entries: each entry's footnotes are made again for each page that shows it. In Names the footnote and citation functions take about 190 s of 728*, in Places about 170 of 753*. Threads and the ebooks were not measured.

## What a footnote depends on besides its own entry

- Its work's card (`works.yaml`), the statutes' register, the FRUS document tables and the code.
- Whether it is its work's first citation on its page (`works.first_cites`): a change to one entry can change the form in a later one on the same page.
- On a day page or in a run of notes, the note before it ("*Id*.").

## Measured again, the same day, by the session on the build's design

At `2a02582b`, one job at a time, 4 processors, no profiler, the entries' cache warm but for the first load.

- One-time work: `first_cites` 27.1 s and 17.5 s (two runs), `cjk.firsts` 38.1 and 36.3; the first calendar page after them 115.9 s, against 14.5 to 17.6 for the next eight.
- `footnotes.build` and `with_first_cites` once for each of 83,706 entries: 26.7 s after `first_cites`; 9,344 have numbered footnotes.
- Eight calendar pages (cal1962H1, 1962Q3, 1963Q1 to 1964Q2), through every `inject`, not the writing: 126.6 s in one process; 37.5 s in four forked after the one-time work; 27.1 s in four with `half_of_date`'s answers remembered. Lowest free memory 10.1 GB of 15.
- `half_of_date` remembered: the eight pages the same byte for byte as without it, on the same hash seed. Settled: the earlier difference was not the change's.
- Two seeds of Python's set order (`PYTHONHASHSEED` 1 and 2): all nine pages differ, 4 to 26 tags each, all the links to `places-nyc.html` and `places-new-york-city.html` in one "Places:" line, two places both named New York (`sources/places.yaml`, `nyc` and `new-york-city`), in the order of a set (`placepages.line`, `keys`).
- Places: 160 of 367, picked at random, 225 files: 86.1 s in one process, 29.6 in four, the same bytes.
- Publishing, run of Dec. 22, 15:54 UTC: 67 minutes; tests 2, check 4.6, build 57.
- 48 merges to `main` from Nov. 28: rules, `work/`, `archive/`, guides, `.claude` or `CLAUDE.md` alone, 14; entries or data with `tools/bib/`, 13; without it, 10; `tools/bib/` without entries or data, 5; neither, 6.

## On the owner's second message, the same day

- `works.short_form` and the full `render` for all 6,512 cards, once: 0.11 s. No cache now: `short_form` was called 102,231 times in 18,349 `entry_html` calls (60 places, 62 pages).
- All Places (367 places, 646 files, 219,928 `entry_html` calls), one process: 138.7 s with `entry_html` kept by entry id (81,933 made) and `cjk.as_page` turned off, a timing alone, the pages not the right ones. 225 of the files the present way, 75.8 s for 52,756 calls (three processes at once), so about 316 s for all.
- `footnotes.build` starts each entry with no note before it, so "*Id*." never depends on the page; `works.first_cites`, `_line_firsts`, `zhcite` and `cjk.firsts` do.
- The first calendar page's one-time work, profiled (285.6 s, so shares): `vis.entry_claims` 110, `placepages.gather` 73, `congress` and `lives` lists about 45.
- A later calendar page (cal1963Q1, 36.0 s profiled): `half_of_date` 8.8, `congress.inject` 8.0, `footnotes.apply` 1.3. `calsplit.nav_data`, the thread highlights' data, is under 0.7.

## The build as changed, the same evening

Four processors, 15 GB, no other work: 6 min. 49 s (00:54:35 to 01:01:24 UTC, Dec. 23, `PYTHONHASHSEED` 11); profiled, 7:45.

- The stages: Congress and the Executive cut 34 to 38 s; every entry made once, about 100; the calendar about 80, its writing with it; Names 59; Places 21 to 25; Threads 17 to 19; the ebooks about 90, nearly all of it the whole calendar's one EPUB, in one process.
- Entries shown on the calendar, Threads and Places: 435,569 times; 114,061 different by their firsts, 83,706 by id.
- The writing of the calendar's pages, 7 minutes before: `calsplit.forward` made the table of months again for each anchor (`by_rule`, `years`). Made once now.
- The old code on the same machine: about 35 minutes (00:02 to 00:37), other work beside it for most of that.
