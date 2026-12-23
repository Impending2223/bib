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
