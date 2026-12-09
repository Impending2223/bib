# The audit trial: results

The trial of a Sonnet audit against an Opus audit of the same Sonnet reader's work (`notes/proposals/audit-model-trial.md`; ruling 138). Written Dec. 9, 2026, from the four judgments in `notes/trial/sample-1` to `sample-4` (`judgment.md`, `judgment.tsv`). The judges did not know which audit was which model; the labels A and B are turned back into models here from `notes/trial/key.tsv`.

## In short

The Opus audits found far more of the readers' faults and made far fewer wrong changes. Over the four samples, the Opus audit found 159 faults the Sonnet audit missed; the Sonnet audit found 34 the Opus audit missed. The Sonnet audits made 29 wrong changes; the Opus audits made 9. Sonnet did better in one sample of four (the Center's documents, March 1961), and there only by a little. The results support the standing rule: Sonnet reads, Opus audits.

## The table

A "difference" is one place where the two audits left the patch differently. Each row of the judgments rules one difference. "Found" counts the readers' faults one audit mended and the other missed. "Wrong" counts changes the judge found wrong. Faults both audits found or both missed are not counted here (both found: the "same" rows; both missed: not visible to the trial).

| Sample | Reading | Differences | Found by Opus only | Found by Sonnet only | Wrong in Opus | Wrong in Sonnet | Same change | Form only |
|---|---|---|---|---|---|---|---|---|
| 1 | FRUS, Dec. 1960, list 3 | 180 | 57 | 15 | 6 | 15 | 50 | 28 |
| 2 | The Center's documents, Mar. 1961 | 75 | 19 | 11 | 1 | 2 | 26 | 18 |
| 3 | *Cankao xiaoxi*, Jan. 14, 1960 | 73 | 17 | 3 | 0 | 1 | 20 | 30 |
| 4 | The Center's documents, Apr. 1961 | 104 | 66 | 5 | 2 | 11 | 1 | 24 |
| All | | 432 | 159 | 34 | 9 | 29 | 97 | 100 |

Sample 1's counts are the judge's, with a fault that took two or three ops counted once (the raw rows give 70 for Opus). Sample 3's Sonnet count is 3 faults over 5 rows. Sample 2's counts give a row where each audit found a different fault to both.

By the judges' rulings on the rows: Opus right and Sonnet wrong, 199; Sonnet right and Opus wrong, 37; both right, 192; neither, 4 (all in sample 1).

## Cost

| Sample | Sonnet tokens | Sonnet minutes | Opus |
|---|---|---|---|
| 1 | 167,931 | 20.9 | not known |
| 2 | 108,986 | 18.6 | about 30 minutes; tokens not known |
| 3 | 309,966 | 12.8 | not known |
| 4 | 155,918 | 27.3 | about six hours of working time, across a stop for the usage limit; tokens not known |

The Opus audits ran before the trial was planned, and none recorded its tokens. So the trial cannot say what the Opus side cost. It can say that the Sonnet audit's savings would buy fewer mended faults and more wrong changes.

## The faults, by sample

### 1. FRUS, December 1960, list 3

- Opus found and Sonnet missed: tags and Names lines that did not match the line (21); duplicates of entries already in the tree, left standing (7); events only Opus entered (12); wrong name keys or spellings (Corcoran, Anderson, Cumming, Thơ; 4).
- Sonnet found and Opus missed: "Made public:" struck from acts that were public (4); events only Sonnet entered (6); a `follows` link with no basis (1); cites on entries in the tree (2).
- Opus's wrong changes: two covering memos or transmittals entered as events (nos. 93, 153); two sound cites dropped (177, 178); two others.
- Sonnet's wrong changes: an id the tree already had, reused (no. 1); several people's acts put in one entry (4); Names lines out of step with the line (4); a note that points forward (156); NSC paper numbers struck and lost (157, 161, 163).

### 2. The Center's documents, March 1961

- Opus found and Sonnet missed: misreadings (Wu Fu was a clerk, not a secretary; the whole landlord class was not struck down; the secretary at the fishnet count was criticized for his attitude, not the losses); the "early February" date; the report's first page (353); the forwarding's title; Zhuang Jiafu and Xu Zhi untagged; the cadres' resistance and the work team's wavering, not entered; "Check: the day" on four entries dated "By Feb. 12".
- Sonnet found and Opus missed: the Shenyang locomotive-depot entries moved to the railways thread (14 entries, with the light-industry and farm-machinery threads); order links the lines show; Su Jie's visit entered apart from his report; the work team's meetings before the ballot.
- Opus's wrong change: the work team's name given as 整风工作团 where the page prints 整社工作团 (row 15).
- Sonnet's wrong changes: "six provinces" where the page names five and Peking (53); the private plots pinned to p. 373, not 372 (61).

### 3. *Cankao xiaoxi*, Jan. 14, 1960

- Opus found and Sonnet missed: dates set by the dispatch ("By Jan. 5", "By Jan. 10", "By Jan. 11", "By Jan. 12") in six entries; `follows` links for the day's order in five; Mansfield's reply to Case read from the Congressional Record and cited first; two Checks the page answers, taken out; a time range; the paper's own article given its place and thread; two lines reworded where the reader had mixed the speaker's words with the paper's reading.
- Sonnet found and Opus missed: a *New York Post* line that said what the page does not (the Titan tests; a middle initial); Kalonji untagged; a second entry for the Bombay consulate's statement, already in the tree from FRUS, struck and folded into the first.
- Opus made no wrong change. Sonnet made one: a twelve-hour range put beside the hour the record gives for the shelling of Quemoy.
- Of the 30 rows of form, 21 are the order of the Chinese and English titles in the cite; no rule settles it.

### 4. The Center's documents, April 1961

- Opus found and Sonnet missed: 20 dated acts the reader never entered; one report split into several entries, against ruling 114 (the Apr. 2 report eight ways, the Apr. 4 report four ways, a Nanchong report two), which Opus undid; Gu Mu's inspection entered twice, and the first entry's Shijiazhuang corrected to Shijingshan; misread pages (the six-hour day, 作价转账, the Military Commission); missing facts; second acts inside one line; places (Peking taken off acts of the Center, places set in the provinces); missing name tags.
- Sonnet found and Opus missed: five rows (15, 26, 36, 95, 102): the plants left to settle apart, 火车头, 10 to 30 percent, the 325 large and medium projects, the school and research projects to cut.
- Opus's wrong changes: "325 small" (95); "over 2.35 billion" where the page has more than 2.36 billion (102).
- Sonnet's wrong changes: Peking given to things done in a province (three) and to acts of the Center, which have no seat (six); 中小洋群 misread as "mass-run" pits (two).

## What may bias the results

- The tree holds each Opus audit's work, merged. Three judges (samples 1, 2, 4) saw through `./bib show` which audit was the merged one. None was told the merged one was Opus's, but a judge who guessed it could lean either way. Each says every ruling rests on the source's page, and each row in `judgment.tsv` gives the page.
- The Sonnet auditors ran after the Opus work was merged, so they could see the Opus audit's entries in the tree. In sample 3 the Sonnet auditor says it saw the ids and first words of six of them. In sample 1 it could have taken some of Opus's changes from the tree. Both would help Sonnet, not Opus.
- Sample 3's brief did not fit its patch (its counts came from an earlier reading). Both auditors had the same brief.
- Four samples, three kinds of reading. Sample 2 alone went Sonnet's way, by a little; the others went Opus's way by much. A kind of reading not in the trial (a memoir, a newspaper day of the *Times*) was not tested.
- A fault both audits missed does not show. The trial measures the two audits against each other, not against a perfect reading.

## What follows

Until the owner rules, the standing rule holds: Sonnet reads, Opus audits. Nothing in the trial argues for moving any kind of reading's audit to Sonnet. If the owner wants the Opus side's cost, the next Opus audits can record their tokens and minutes in their notes.
