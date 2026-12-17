# Reading and auditing by model: a trial design (September 1961)

The session's design for the trials the owner asked for on Dec. 16, 2026 (`rules/owner-words/2026-12.md`, "the reads and audits themselves"): the reader and the auditor by model, and cheaper ways of catching what a cheaper reader leaves out. Nothing here changes a rule. S11 lets the trials use Haiku, because the owner named it; adopting any of what follows would change S11 and the briefs, on the owner's ruling. The choices the session made that the owner may want to change are gathered in the last section.

## 1. What reading and auditing cost now

In trial A (`notes/workflow-trial.md`) a list of about thirty FRUS documents gave about 185 entries. By the agents' own records, priced at list prices, a list cost:

| | Reader (Sonnet) | Audit (Opus) | Together |
|---|---|---|---|
| The old way | about $5 | about $15 | about $20 |
| The new way, now the baseline | about $7 | about $10 | about $17 |

These figures are lower than the ones the session gave the owner on Dec. 16. `tools/workflow/usage.py` weighed a token read from the cache at a tenth of a fresh one, where for Sonnet 5.5 and Opus 5.5 the price is a twentieth; and it weighed a write to the cache at 1.25 times a fresh token, where the writes in this harness are one-hour writes, at twice. The session "Model trials" corrected the script (Dec. 16, branch `claude/dreamy-pasteur-5sz9fm`). Priced by it, trial A's twelve runs cost: the old way's readers $4.67, $4.78 and $4.87, its audits $13.58, $14.59 and $15.56; the new way's readers $4.80, $5.78 and $10.90 (list 2), its audits $8.41, $9.26 and $12.23. The table gives their means.

The audit is about three-fifths of the cost. A cheaper reader can save at most the other two-fifths, and only if the audit does not grow; it may, since the audits already wrote a quarter to a third of the entries. A cheaper audit, or one that reads less, is the larger saving.

Haiku 5.5 costs $0.10 a million input tokens only while the prompt is under 100,000 tokens, and five times that above it. A reader's working history passes 100,000 tokens early in a run, so a Haiku reader should cost about a quarter of a Sonnet reader, not a twentieth. Its price for a token read from the cache is not stated in the session's sources.

## 2. The month

The trials read FRUS for September 1961. The owner asked for a month where merging and settling against the tree would not swamp the reading. By the FRUS survey (`notes/proposals/frus-survey.tsv`) and the calendar as it stands:

| Month | FRUS documents | Share the survey matched to an entry | Calendar entries now |
|---|---|---|---|
| 1961-04 | 252 | 40% | 882 |
| 1961-05 | 255 | 29% | 715 |
| 1961-06 | 240 | 23% | 507 |
| 1961-07 | 243 | 22% | 446 |
| 1961-08 | 253 | 25% | 518 |
| 1961-09 | 275 | 20% | 444 |

The survey's matches are as they were when it was made, so the share is a guide, not a count. September has the lowest share and the most documents. The trials use three lists of whole days, about a third of the month (`tools/daybook/frus_lists.py`). The rest of the month stays for the trials that follow.

## 3. The model trials

Four arms: Haiku or Sonnet reads, and Sonnet or Opus audits. The fourth, Sonnet reading and Opus auditing, is the baseline. Run together, the four make a 2×2: each can be compared with the baseline, and the effect of the reader's model can be told apart from the auditor's.

Every arm reads the same three lists. In trial A each arm had its own lists, and the difference between lists was larger than the difference between arms.

The baseline runs a second time on one list. The difference between its two runs shows how much two runs of the same arm differ by chance.

Every arm works from the reader and auditor briefs as they stand on `main` when the trial starts. If the duplicate trials change the briefs in the meantime, the four arms still share one brief, so their comparison holds. Whether it would hold under the changed brief is a question for the combined trial (section 7).

The auditor's brief is the same in every arm, and no auditor is told which model did the reading. Told, an Opus auditor might check a Haiku reader harder than a Sonnet one, and the trial would measure that rather than the reading.

Each arm works in a worktree of its own, with its own `inbox/` and ledger. `./bib dupes` and the ledger show a reader the entries of other patches. Arms reading the same days in one tree would see, and borrow from, each other's work.

Each arm has a reader of its own on each list (the owner's ruling, Dec. 16). On one list the Sonnet/Opus arm's reader patch, as it stood before its audit, is also audited by Sonnet, to compare the two auditors on the same patch. Each reader's patch is copied before its audit begins. That copy is what lets the reader and the auditor be judged apart, and it is the material on which the scripts of section 6 are tested.

No arm's patch is merged. The merged entries are the reference of section 4, built from all of them, so the reading done four times over is not wasted.

Before the four arms run, one Haiku reader reads one list, alone, to show whether Haiku can write patches that pass `./bib patch-check` under the rules at all. If it cannot, the two Haiku arms are dropped before money is spent on them.

## 4. The reference, and who judges it

The owner's rulings are the standard, because what the rules mean is what the owner says they mean. A model judge is at best an estimate of the owner's ruling, and an Opus judge may favour work audited by Opus, or by the abler model. The owner overturned three calls of the Opus comparison and of the session on Dec. 16: they had read as one act what the rules count as two. So the model judges are kept to what taste cannot decide, and they are checked against the owner. The reference is built in four layers, each smaller than the one before.

First, scripts settle what needs no judgment: whether an entry's date is the document's or one the document gives; whether its cited page lies within the document; whether quoted words stand on that page.

Second, every arm's entries, from before and after the audit, are pooled and grouped into candidate acts (the grouping `./bib dupes` makes). Where every arm entered the same act with the same facts, nobody judges it, save for a random sample.

Third, what remains goes to two judges, one Sonnet and one Opus. Neither sees the other's answers or knows which arm wrote what. Neither is asked which version is better; each answers questions about the source. Does this passage record an act under C5? Is it the same act as this other entry, under C7 and C8? Does the page support the entry's date, its actors and what it says was done? The judges see the passage and the entry's facts (its date, its citation, the names in it), and as little as possible of the arm's own wording. That cannot stop a model from knowing its own kind of prose, but it leaves less to know and less room for taste. Where the two judges agree, their answer stands. Where they differ, the item goes to the owner.

Fourth, the owner answers a questionnaire of about fifty items. Some are the items the judges differed on, and the rest are drawn at random from the items they agreed on. Each item shows a few lines of the source and the entry's facts, and asks the same two or three questions, each with fixed answers and room for a note. At about a minute an item it is under an hour, and it can be taken in more than one sitting. It can be a page with buttons that keeps the answers, or a spreadsheet, as the owner prefers. The owner's answers settle those items. They also show how often each judge agrees with the owner and which way it leans where it does not. A judge's other rulings are corrected for that lean, or more of its calls are sent to the owner.

An Opus reader also reads one document in five for acts that no arm entered, to estimate what all four missed. What it finds goes through the same questions.

## 5. What is measured

These are fixed before the results are seen, so that neither the session nor the owner chooses, after the fact, the measure that favours a result. No threshold is fixed and no arm is favoured: the baseline is one of the four.

The main measure is the faults left after the audit, per hundred acts in the reference. A fault is an act missed; a wrong date, actor or fact; a citation wrong or unsupported; an entry with no act behind it; or an act entered twice. Faults of tags, places and style are counted apart, and weigh less, because scripts can set them right.

Beside it: the reader's own hits and faults before the audit; the share of the reader's faults each audit model put right; the cost of each act in the reference, with Haiku's 100,000-token step counted; and the share of entries the audit wrote itself.

The results come to the owner with the four arms side by side: their cost, their faults, and whether each difference is larger than the repeat run shows chance to be. How many faults are worth how many dollars is the owner's judgment, made after seeing them. Where two arms are within chance of each other, the cheaper is the better buy.

## 6. Catching a cheaper reader's omissions without a full audit

Two kinds of method, tested apart and then together.

Scripts after the reader, each marking passages for the audit to read:

1. a document that no entry cites and that the reader did not pass with a reason;
2. a long document, an editorial note or a report with only one entry;
3. a date in a document's text or notes with no entry on that day citing the document (the most direct sign of a missed act);
4. a passage whose proper names stand in no entry citing the document;
5. a citation whose page lies outside the document, or whose quoted words are not on the page;
6. an act already in the tree that the document records and the patch does not cite.

They are tested on the readers' patches saved in section 3, against the reference, with no new reading by any model. Each is measured by the share of faults falling in the passages it marks and the share of pages it marks. An aim like the one set for `./bib dupes` would be nine faults in ten with a third of the pages marked or fewer; that aim is a guess, not a finding. The scripts find gaps in coverage, not misreadings of the rules: a reader that takes a debrief for the meeting, or passes over an act C5 requires, leaves a script nothing to see.

The reader marking its own doubts, in three versions:

- it marks what it doubts, with a reason (not sure this is an act; not sure of the date; page unreadable; rule unclear), by the `to-check` op;
- it lists every passage it chose not to enter, a line on why;
- it scores every entry and every passage it passed over from one to five, and the audit reads all below a set score.

Each version is a reader alone, Haiku and Sonnet, on the same three lists: six reader runs a list, no audit. They are scored against the reference, which their new entries join. A weaker model does not know what it failed to notice: marking catches the calls it hesitated over, not the ones it never saw. The second version should do best, because it makes the choice not to enter something visible; that is an expectation.

A reader-and-audit way that reads only what is marked leaves the rest unread. A full audit of a random sample, perhaps one list in five, would go on showing what the cheaper way misses. The scripts are FRUS's; the press and the *Renmin ribao* would need their own. If a reader errs enough, the scripts mark most of the text and the saving goes; the share of pages marked measures that.

## 7. What may interact, and how far to cross the trials

Some interactions are expected. The reader's model with the auditor's: an auditor's work grows with the reader's faults, and a Sonnet auditor may keep up with a Sonnet reader and not with a Haiku one. The 2×2 measures that.

The reader's model with the self-marking: whether a reader's doubts follow its faults depends on the reader. Section 6 crosses each version with Haiku and Sonnet for that reason. The scripts cost nothing to cross: they run on all four arms' saved patches.

The reader's model with the duplicate instruction: plausible, since a forced `./bib dupes` may help a weaker reader more. It should matter little in September, where the tree is thin, and the duplicate trials run only Sonnet and Opus. It is tested in the combined trial, for the arm that is to be adopted.

The month: March, September and the month of any later run differ in kind, and a result in one may not hold in another. It is not measured here.

A full crossing is not proposed: four arms, three duplicate versions and four marking versions make forty-eight cells. With runs as uneven as trial A's (one reader wrote four times what the others did), each cell would need several lists, and most would tell nothing the main comparisons do not.

The way as a whole can only be judged whole, because a marked audit's results depend on everything before it. The combined trial does that. It runs on further September lists, against the baseline: the cheapest reader that holds up, with its marking and the scripts, a Sonnet or Opus audit of what is marked, and the random full audit.

## 8. Cost, timing and who runs it

By trial A's corrected figures, the 2×2 on three lists with the repeat run, the judges and the one-in-five search costs about $200. The six self-marking readers a list add about $70. These figures are rough.

The model trials do not wait for the duplicate trials. The four arms share one brief (section 3), and September does not touch the March lists. The session's earlier reason for waiting does not hold.

They run in a session of their own ("Model trials"). It owns FRUS September 1961 and the new files it makes (`tools/workflow/modeltrial*.py`, `notes/model-trial/`), and corrects `tools/workflow/usage.py`'s prices: by model, a cache read at the model's own price, Haiku's 100,000-token step. It does not change the briefs, `dupes.py`, `nouns.py`, the merge's duplicate flag or `tools/workflow/matchtest.py`, which stay with "Workflow efficiency trials". Both sessions append to `notes/runs.tsv` and keep both sides of a conflict there. Two sessions each running ten or more agents at once may reach the account's limits, whose size the session does not know; the model trials run their arms in waves of four. Both work after 5 p.m. Pacific on weekdays (S1) unless the owner marks the work "Immediate".

The order: the corrected `usage.py` and the Haiku test; the four arms; the judges and the owner's questionnaire; the scripts on the saved patches; the self-marking readers; the combined trial, when the owner has seen the rest.

## 9. For the owner to rule on

- September 1961, three lists, the repeat run on one.
- The 2×2, with the auditors not told the reader's model.
- The reference: scripts, agreement, two judges of different models, the owner's questionnaire of about fifty items, and the one-in-five search. The questionnaire as a page or a spreadsheet.
- The faults counted, with tags, places and style counted apart and weighing less.
- No threshold; the results side by side for the owner's judgment.
- The six scripts and the three self-marking versions, crossed with Haiku and Sonnet.
- No full crossing; the combined trial for the way as a whole.
- A session of its own, with the division in section 8.
