# The notes-pass trial, second run: reading allowed against reading not allowed

The owner asked on Nov. 28, 2026: "Can we do two trials, blind to one another, to compare the 'fetching and reading allowed' to the 'fetching and reading disallowed' passes?" The first run did not test that, and was withdrawn (`notes-trial-comparison-2026-11-28.md`). This is the second run, set out in ruling 96 as amended.

## How it was run

- **The month.** May 1962, not February 1960, the month of the first run. Both sides had the same list: the 147 entries of May 1962 whose cites hold words the line lacks (`notes/notes-pass/rows-1962-05.tsv`).
- **Kept apart.** Each side worked in its own copy of the repository, made from tonight's tree. The other side's brief, list and notes were taken out of it. Each was told never to read the shared checkout.
- **Side A (reading).** Its Sonnet readers had to read the cited page for every change. Its Opus audits read every page any change rests on.
- **Side B (no reading).** Its Sonnet reader opened no copy of any work. It wrote nothing its notes did not hold, and listed what would need a page. Its Opus audit also read no pages: it checked the work against the notes alone.
- **The judges.** After both audits, 40 of each side's final changes were drawn at random, leaving out the changes that only add name tags. The 80 were mixed and numbered with no side marked. Two Opus judges read the pages for them, 40 each, grouped by book. They worked in a copy with every brief, note and ruling about the trial taken out. The list saying which change came from which side was opened only after both had reported.

## What the judges found

| | A (reading) | B (no reading) |
|---|---|---|
| Changes judged | 40 | 40 |
| Borne out by the page | 40 | 39 |
| Wrong | 0 | 1 |
| Not on the page | 0 | 0 |

B's one wrong change is Liu Shaoqi's talk of May 11. The page says the town population is to be cut by twenty million; the change says "more than twenty million". The entry's own note already says "more than twenty million", and B copied it. So the error came from the tree, not from B's reader. That note is wrong whichever side is merged, and is to be fixed.

So what each side wrote held up on the page about equally well. Writing from the notes alone did not bring in errors the judges could find.

## What each side did

The figures are of the final work, after the audits.

| | A (reading) | B (no reading) |
|---|---|---|
| Entries changed or made | 135 | 64 |
| Words added to lines | 3,410, in 124 places | 1,182, in 72 places |
| New entries | 32 | 3 |
| Checks raised | 11 | 1 |
| Other field changes (time, place, wording) | 22 | 6 |
| Variants | 4 | 2 |
| Links in the day's order | 3 | 0 |

**A did about twice as much, and made ten times the new entries.** Reading the page turned up acts the notes only hint at or leave out. A made, among others:
- the party at Arthur Krim's after the gala, May 19;
- the Carnegie School boycott in Chicago, May 18;
- Bolshakov's meeting with Robert Kennedy, May 22;
- Harvey in Miami, Apr. 21, and Rosselli's report that the pills and guns had reached Cuba;
- Wofford's letter asking leave, March;
- the Berlin notes of Feb. 26, Mar. 10 and May 5;
- seven Laos meetings, calls and cables of May 10–15, two of them timed (the Joint Chiefs' cable at 9:31 p.m., the White House meeting at 2:30 p.m.);
- the Senate's roll call of May 9 on the literacy-test bill;
- the Standing Committee's meeting of May 1, at 5 p.m., split from Mao's reading of the report.

**B's audit listed 14 entries it could not make.** Each needed a page it was not allowed to read. A made most of them: the Krim party, the Carnegie boycott, the May 22 meeting, Harvey and Rosselli, and Wofford's letter.

**B has 17 changes A lacks** (`notes/notes-pass/trial-2/B-not-in-A.tsv`). Most are hours of the day that the notes already held and A's readers passed over: Zhou's of May 6, 20 and 22, the Mongolian Ambassador's call on May 8. The rest are two variants, a Check, and a few small facts such as Zhu De at the May 1 meeting. So reading did not catch everything the notes hold.

**B left the hours its notes did not hold.** Where an hour would need a field set by the page, B's reader left it. Its audit added some from the notes.

## What the audits found in the readers' work

The audits mostly corrected the readers' work rather than strike it. In both sides the readers' errors were of one kind: writing a little more than the page or note says.

- **A.** Its last audit held 23 of 40 changes, corrected 17 and struck 1. Errors of fact it found:
  - a work conference said to agree fully with a report, when the page says the Center agreed;
  - a defence figure of "about 3 million" written as 3 billion;
  - a letter credited to the Chinese party, not to the five men who prepared it;
  - a later exchange on troops in Thailand dated May 22;
  - Poole's claim of landings in Thailand, which Forrestal's memorandum says did not happen (now a Check).
- **B.** Its audit corrected 18 changes and struck 4. Errors of fact it found:
  - two men welcomed written as two men welcoming;
  - three later acts written into the day's line (Mao's agreement, the end of the Nam Tha campaign, Mao's return);
  - a Check that left out one chronology's word.

B's audit could only check against the notes, so it could not catch a change that went past the page. The judges' sample suggests few did.

## What it cost

Tokens counted from the agents' reports:

| | A (reading) | B (no reading) |
|---|---|---|
| Readers | about 1.83–1.90 million, in ten runs | 173,487, in one run |
| Audits | 955,885 known, in three runs, plus two runs whose cost was lost in the container's restart | 286,951 |
| Both, as known | about 2.8 million | 460,438 |
| Both, with an estimate for the lost runs | about 3.2–3.6 million | 460,438 |
| Per entry of the list (147) | about 22,000–24,000 | about 3,100 |

The two judges cost 475,028 between them, counted apart.

**A cost about seven times as much as B.** Readers who read pages fill their room fast. A's first reader ran out after about 47 entries. The work had to be split into ten runs, the last six by book.

**The whole calendar** has about 19,500 such entries. At this month's rates the full pass would cost about 420–470 million tokens by A, or about 60 million by B. A's rate is about five times my estimate after the first run, which counted no reading.

**Time** was not measured: the restart lost most of the runs' times. B's reader did the month in one run; A's needed ten.

## What this says

- Both ways of working are accurate. Reading the page did not make A's changes more often right than B's; both were nearly always right.
- Reading is what finds new acts. A changed twice the entries and made ten times the new ones. Most of what A added that B did not was a new entry, or an hour or a name only the page holds.
- Reading costs about seven times as much per entry.

## What I have done, and would do

**Taken as defaults (ruling 99), to undo by your word:**
1. Merge side A's May 1962 work, once it is checked again against the present tree. It is audited, every sampled change held, and it holds nearly all of B's work. Fix the twenty-million figure in the same patch.
2. Leave side B unmerged. A script will list any change of B's that A does not have, for a short Sonnet reading and an audit.
3. Run the comprehensive pass by method A, month by month, in its place in the queue. That is the pass you asked for (full reading, full audits), and the trial found nothing against it but the cost. Each month is a stopping point.

**Yours to choose:**
- Method A at about 420–470 million tokens, method B at about 60 million, or something between. One untried middle course: a B reader first, then a Sonnet reader of only the pages B lists as needed, then an audit that reads the pages behind every change. Its cost would fall between the two. The trial did not test it.
- Whether the pass goes ahead now, or after the sequence pass.

All the trial's files are kept in the scratchpad copies (`trial2-A`, `trial2-B`, `trial2-J`), and will be copied into `notes/notes-pass/trial-2/` with the merge.
