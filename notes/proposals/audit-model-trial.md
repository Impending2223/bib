# A trial: Sonnet audits against Opus audits

The owner, Dec. 8, 2026: "Could you schedule a trial of "Sonnet reader and Sonnet audit" vs "Sonnet reader and Opus audit" before the first reading job?" Made Dec. 8, 2026. The defaults are ruling 138.

## The question

Every reading now has a Sonnet reader and an Opus audit (the owner, Nov. 24). The trial asks whether a Sonnet audit finds the reader's faults as well as an Opus audit does, and at what cost. The readers stay on Sonnet in both arms, so the only thing that changes is the auditor.

## The samples

Four reader patches, of the kinds of reading still to come:

1. FRUS, December 1960, list 3 (a list of about 30 documents).
2. The Center's documents, March 1961.
3. *Cankao xiaoxi*, Jan. 14, 1960.
4. The Center's documents, April 1961.

The first three are already read and audited on Opus and merged. Git keeps each reader's patch as the reader left it, before the audit. So their Opus side is already done and paid for, and only the Sonnet audit has to run. The fourth is live: its Opus audit was stopped by the usage limit and resumes tonight, and a Sonnet audit runs on the same reader's patch beside it.

## How it runs

1. For each sample, a Sonnet auditor gets the same brief the Opus auditor got, word for word, and a copy of the reader's patch as the reader left it. It works on the copy, outside `inbox/`, so nothing it does can be merged. It does not see the Opus audit's note.
2. A script lists every place where the two audits differ: an op one changed and the other left, an entry one added or struck, a date, a time, a place, a name tag, a cite, a follows link.
3. An Opus judge reads each difference against the source's own page and rules which audit is right, or that both are wrong. The two audits are labelled A and B, shuffled per sample, so the judge does not know which model made which change. The judge reads only the differences, not the whole patch.

## What is counted

For each sample and each audit:

- the reader's faults it found and mended, as the judge confirms them;
- the faults the other audit found and it missed;
- the changes it made that the judge finds wrong;
- the tokens and the minutes it took.

A fault both audits missed will not show up. The trial measures the two audits against each other, not against a perfect reading.

## When

Before any new reading batch, and after the work that the owner put ahead of it (Dec. 8): the audits already under way (the three thread audits and the April 1961 audit, which finish on Opus as begun), the script jobs, the layout items and the queued requests. The trial's own cost is four Sonnet audits and four judgings of the differences.

## What happens after

The results go to the owner as a table, with the faults themselves listed. Until the owner rules on them, the standing rule holds: Sonnet reads, Opus audits. If the owner then moves audits to Sonnet, it can be for every reading or only for some kinds, since the four samples are three kinds of reading.
