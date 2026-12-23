# The reread trial: design, fixed before any result

One Sonnet reader who rereads, against the two readers of S11 [ff29], on FRUS for May 1963. The owner asked for it on Dec. 22, 2026 (`rules/owner-words/2026-12.md`, "a trial of one Sonnet reader that rereads"). This file was committed before any reader started. Anything changed later is listed at the end, under "Changes", with its reason and whether a result had been seen.

## The arms

- **A, as the house reads now.** One Sonnet and one Haiku reader, apart, under the reader's brief as it stands. `./bib readers merge` brings their work into one tree. A Sonnet merger then merges both patches under the merger's brief, the Sonnet reader's first.
- **B, the proposal.** One Sonnet reader, under the brief as drafted in commit 50514ae0, which differs in two sentences: it says that a FRUS volume has one reader, and it adds "If you are a source's only reader, compare each document with the lines you wrote from it before you hand in, and add the substance they leave out (C9)." The same Sonnet merger, under the same merger's brief, then merges its one patch.

All agents are of the type `lean`, at the models' usual effort. Every tree starts from one commit. The assignments are those of `tools/daybook/frus_start.py`; B's leaves out the words on another reader. No agent is told that there is a trial.

Both arms end at the same point: a calendar tree with the reading merged and no conflict left (`./bib conflicts` at 0). The checks and the build that the session runs after that are scripts and the same for both.

## The documents

The month's 240 documents are cut by `tools/daybook/frus_lists.py 1963-05 9` into nine lists of whole days. The trial takes the six whose size is within the house's present 23 to 30: lists 1, 2, 4, 5, 6 and 7, 155 documents (May 1-6 and 11-25). Lists 3, 8 and 9 (85 documents) are not read, and go back to the queue; their files are not kept, since the same command makes them again.

Six lists, not three, because the list is the unit by which chance is measured. Every list is read by all three readers, started together so that the load on the machine is the same for both arms.

## What is measured

1. **Cost.** Dollars at list price for each agent, by `tools/workflow/usage.py`, from the start of the reader to the merged tree. Arm A: two readers and the merger. Arm B: the reader with the reread, and the merger. Also the time from start to finish, with the caution that the machine was shared.
2. **Sound.** The share of an arm's new or changed entries that are sound: the source records the act; gives the date (or the entry is dated by the report, C6); and supports who acted and what was done. This is the measure of the earlier trials.
3. **Found.** The share of the real acts that the merged calendar tells, by C7's test (the actor, the substance and the day are in a line), in an entry that is not at fault on date or facts. "Told in part" is counted apart, not as found.
4. **Substance.** Each act in the reference has a list of its points: what was proposed, argued, asked, refused or decided, and the figures (C9). The measure is the share of all points that stand in a line of the merged calendar. This is what the earlier scores did not show.
5. **What the second look added.** For A, what the Haiku reader's work and the merge added to the Sonnet reader's patch. For B, what the reread and the merge added to the patch as it stood before the reread. Each is given as entries added, lines added to, acts and points gained, faults mended or made, and dollars.

Main measures: cost, found, sound and substance, all at the end point. The fifth explains them. No threshold is set; the owner rules.

## The reference, and the thin denominator

In the earlier trials the real acts were those the runs had found, which two arms alone would make too thin. Here the list of acts is made first and apart from the arms. An Opus reader reads all 155 documents under rules C1 and C3 to C10, sees no arm's work, and lists every act the span holds, with its day, its actor and its points. An act that neither arm told is then still counted.

That reader will miss some. So an act that an arm tells and the list lacks is added to the reference if the judge finds it real, whichever arm told it. The share of the arms' real acts that the list had lacked shows how thin the list is, and gives an estimate of the acts missed by all three. Found is reported on both counts: with the added acts, and on the Opus list alone. If the two counts rank the arms differently, the report says so.

## The judging

A Sonnet judge gets one batch of documents at a time, whole, with the list of acts and the two arms' lines as two sets, P and Q. Which arm is P is drawn afresh for each document (seed 1963). A set holds each entry of the merged tree that cites the document and is new or changed against the starting commit, and each older entry that cites it (the same in both sets). The judge sees each entry's day, place, line and cites, not its id, its thread, its tags or its "Check:" sentences, since a Check may name "the second reader". The judge is not told what the sets are.

The judge answers, for each act: told in P, told in Q (yes, in part, no), and by which entries; for each point: in P's lines, in Q's lines; for each entry: act, date, facts; and lists any real act a set tells that the list lacks. A listed act the judge finds is not in the source, or is no unit under C5, is struck for both arms.

An Opus judge answers the same questions on one document in five, drawn by hash. The report gives how often the two agree, and whether the arms' order is the same under each.

For the fifth measure, the entries whose line the second look changed are judged once more with their earlier line, in the same form.

## B's patch before the reread

A script in the session copies every reader's patch each time it changes. The reader is not asked to do anything for it. The version before the reread is the last one saved before the first step at which the reader, with the whole list read, goes back to set the documents beside its lines. I find that step in the agent's transcript before any score is seen, and record it here for each list. If a reader does no reread that can be seen, the report says so, and the run still counts for B: whether the instruction is obeyed is part of what is tested.

## Chance

- The list is the unit. For each measure the report gives the six differences (A less B), their mean, and a 95% interval by Student's t with five degrees of freedom.
- The two Sonnet patches before any second look (A's as handed in, B's before its reread) are two runs of nearly the same thing. The difference between them, list by list, shows how far two Sonnet runs differ by chance.
- Because of that noise, the report also compares the two gains (measure 5), each measured against its own run. This is the finer comparison. It assumes that knowing of the reread does not change how the first pass is done, and the comparison of the two first patches is the check on that.

From the earlier trial (three Sonnet readers at 44% to 49%), I expect an interval of about five points either way on found, and a narrower one on the gains.

## Cost expected

About $90 for the arms and $30 for the reference and judging, reported apart. The earlier trials cost about $306. One arm's reading can go into the calendar afterwards, so about half of the arms' cost is reading the house would have paid for in any case.

## What it cannot show

One month of one kind of source; the prose is not judged; the reference and both judges are models; B is tested with the reader told of the reread from the start, not with a reread added later.

## Leaks

After the runs, every agent's transcript is searched for messages passed on from the session (`queued_command`). Any found is reported with the agent it reached.

## Changes

1. Before any run: every tree starts from commit ea976586 (the last before the trial was written into the owner's words and the queue) with the six list files added, so that no agent can read of the trial in its own tree.
2. Before any result: the points of an act are listed chief ones first, so substance is also reported for the first three points of each act alone. This tells the main substance from added detail. (The queue session asked, from its own runs, that the judging be able to say how much of the added detail is worth having. A detail that is in no act's points counts for nothing.)
3. Before any result, a rule made plain: an older entry that either arm cites for a document is shown in both sets, each with that arm's line, since the calendar tells it in both.
4. Before any result, on seeing one batch of the reference: it holds both the documents' own acts and earlier or later acts they mention in passing (the Trade Expansion Act of 1962, say), some of which older entries tell without citing the document. Found is therefore also reported apart for acts of the document's own day and for the rest.
5. Before any result: the cost expected for the arms comes down to about $60, since a house list now costs about $2.67 for the Sonnet reader, $1.33 for the Haiku reader and $2.11 for the merger (the queue session, FRUS Sept. 1961, list 2). All costs are in dollars.
6. Before any result: the judge names the kind of each fault (a wish, plan or condition told as done; a wrong speaker or actor; a dropped qualifier; a figure; a date; other), and is told that the first three are faults. The queue session passed on that such slips were the commonest when two Sonnet readers went back over finished patches of de Gaulle's speeches. Faults mended are reported by kind.
7. During the readers' runs, no work of theirs seen: I started eighteen readers at once, and from about 07:43 to 07:45 UTC (the kernel log) on Dec. 23 their `./bib` commands ran out of memory and some were killed. From 07:44 on, `./bib` in the trial's trees waits for one of five places (`bib-five-at-once.sh`). Both arms were hit. The Haiku reader of list 1 stopped because of it and was resumed to finish. The report gives, for each agent, how many of its commands were killed, and what the affected steps may have cost.
8. During the runs, no result seen (I had read the readers' commands, to find the steps, but judged nothing):
   - *B's patches before the reread* are in `before/`, one a list; `before.tsv` gives the step for each. All six B readers did go back over their lines and add substance. The rule used for every list: the version before the first step, once all the drafts were written, at which the reader adds left-out substance to the lines of two or more documents. In lists 1, 6 and 7 that step came before the reader's first saved copy, so the version is rebuilt from the reader's own recorded commands: the same entries with their lines as first written.
   - A's Sonnet readers, who had no such instruction, also mended their drafts before handing in. So "before the reread" is an earlier point in B's work than "as handed in" is in A's, and the gain from B's reread, taken alone, overstates what the instruction adds. The report therefore also compares A's Sonnet patch as handed in with B's as handed in: the same work with and without the instruction. The comparison of A's as handed in with B's before the reread is still given, but is not a clean measure of chance.
   - The judge's answer for an act now names, entry by entry, whether that entry tells the act and which points stand in it, so that any version of a patch can be scored from the same answers. The questions are the same.
   - The second judging round takes every earlier version of a line that differs from the finished one: as handed in (both arms) and before the reread (B). Each is shown with its finished line; the order is drawn by lot.
9. Before any score, on pricing the readers: more than half of each Sonnet reader's dollars paid to send its whole prompt again after a wait of over five minutes, when the cache lapses. The waits came from the crowded machine (eighteen readers, then five commands at a time), so they are the trial's doing more than either method's. Cost is therefore given twice: as paid, and as it would have been had the cache held (`tools/workflow/reread_score.py`, `cold`).
10. Before any score, a search of every reader's and merger's commands for other agents' trees and shared files. No agent opened the work of another reader of its own list. The Haiku reader of list 5 opened list 1's Sonnet witness file and note, for their form. Some mergers of arm A gave files in the shared scratch folder the same names (`dump.py`, `s.txt`, `h.txt`). List 1's merger once read list 7's copy, while tidying threads (`also:`), which no measure counts. List 6's merger stopped a process by such a name (08:33 UTC); whose it was is not known.
11. Before any score: two of arm A's entries on list 4 (`cal.1963-05-16.foreign-aid`, `cal.1963-05-17.foreign-aid`) rest on a document outside the list (IX, doc. 168) that its reader opened. No judge sees them, and they count for nothing.
