# The model trials: the cheapest way to sound entries, and whether to keep the audit

The owner asked on Dec. 18, 2026 (`rules/owner-words/2026-12.md`, "the cost of coverage", and "Immediate" after it): what is the lowest-cost way to sound entries for 50, 60, 70 and 80% of the real events; can the scripts that point at missed acts be made binding, and should they; and does the reader and audit setup make sense. This file answers from the trial's saved results. No agent was run for it. The figures come from `python3 tools/workflow/modeltrial_score.py coverage`, whose whole output is `notes/model-trial/coverage-2026-12-18.txt`.

## How it is counted

A way of reading is one reader alone, or one reader and its audit, at what its agents cost (`notes/runs.tsv`). A recipe is several ways of reading done apart on the same documents, their patches put together. A recipe gives an act a sound entry where any of its patches has a sound version of the act, by the judges' answers (the report's verdicts).

Three things make the figures for recipes better than they would be in use:

- The patches would still have to be merged, and the merge is not priced.
- The figures assume the merger keeps the sound version wherever two patches enter the same act. A merger who keeps the faulty one lowers them.
- "Real acts" are the acts the runs found, plus the Opus search's. So a recipe of many runs comes near 100% partly by definition.

The second count in brackets corrects for that last point. It is the share of the acts the Opus search counted on its 18 documents, which includes the 17 acts only the search found. That count is the fairer one at the top of the range, but it rests on 18 documents. "Sound" below is the share of all real acts with a sound entry, not the report's share of entries that are sound.

## The cheapest recipes, lists 2, 5 and 8 together (84 documents, 965 real acts)

| Share of real acts with a sound entry | Cheapest recipe found | Cost | On the search's documents |
|---|---|---|---|
| 50% | one Sonnet reader and one Haiku reader | $18.15 | 50% |
| 60% | one Sonnet reader and four Haiku readers | $26.65–30.17 | 55–56% |
| 70% | two Sonnet readers, three Haiku readers, one Haiku reader with a Sonnet audit | about $50 | 63–64% |
| 80% | about eight ways, among them both Opus-audited arms | about $105 | 77–80% |

No single way of reading reaches 55%. The best alone is the Sonnet reader with the Opus audit (52%, $36.33). The cheapest single way near 50% is a Sonnet reader alone (sm1: 49%, $14.85).

List 5 alone (25 documents, 293 real acts) costs less for each step, because it is the smallest list and its readers did better there: 50% for $4.55 (one Sonnet reader), 60% for $6.18 (a Sonnet and a Haiku reader), 70% for $11.89, 80% for $24.57 (three Sonnet and three Haiku readers, no audit).

Every figure is a single run of each reader. The three Sonnet readers alone ranged from 44% to 49% on the same lists, so a recipe's figure can move a few points either way on another month.

## The reader and the audit

The audit, as the trial ran it, adds acts the reader missed. It does little for soundness: the Sonnet readers' entries were already 93–95% sound, and their audits left them there.

Measured as acts with a sound entry, a second reader done apart did as well as an audit or better, for less:

| Recipe | Cost | Sound |
|---|---|---|
| Sonnet reader, Opus audit | $36.33 | 52% |
| two Sonnet readers apart | $28.41–29.80 | 54–59% |
| Sonnet reader, Sonnet audit | $20.58 | 49% |
| a Sonnet reader and a Haiku reader apart | $18.15–19.16 | 48–55% |
| Haiku reader, Opus audit | $33.47 | 44% |
| the same Haiku reader (ho) and a Sonnet reader apart | $18.36 | 53% |
| Haiku reader, Sonnet audit | $12.14 | 34% |
| two Haiku readers apart | $7.29 | 30% |

The Opus audit is on the frontier, where no cheaper recipe gives as much, only at 80% and above. The Haiku reader with a Sonnet audit is the one audited way that recurs on the frontier.

So by this measure the setup is the wrong way round for finding acts. A second reader, cheaper than an auditor, finds more of what the first one missed. That holds only so long as two patches can be merged cheaply and soundly.

What the audit may still be for is what this trial did not measure:

- faults the judges would not see, such as a wrong id, a bad link or a broken claim map;
- the merge that two separate readers would need.

My judgment: before the audit is dropped, one test should price that merge.

## Making the marking scripts binding

It can be done by script. After the reader finishes, the scripts run on its patch, and the documents they mark go back to a reader in an assignment, whether or not the first reader ran them.

Only one script is worth it on the evidence. "Names" marked 21% of documents, and they held 37% of the acts the run had missed. "Dates" marked 60% of documents for 75% of the missed acts, little better than picking documents at random. The other three caught 1–4%. These are measured by document, not by passage.

Whether a reader sent back to a marked document finds the act it missed is not yet known, and the recipes above suggest a plain second reader is the thing to beat. A test that settles it:

- **What runs.** On the three lists, the documents "names" marked for the Sonnet reader sm1 go to one lean Sonnet reader, told to enter what sm1's patch lacks. An equal number of unmarked documents goes to another lean Sonnet reader, as a control.
- **How it is judged.** Sonnet judges both, as in the second round.
- **Cost.** About $8–10 in all. It is my estimate: about 18 documents each, at the Sonnet readers' cost of about $0.17 a document, plus judging.

If the marked documents give clearly more new sound acts than the control, the script is worth making binding. If not, a second whole reader is the better buy.

## For the owner

1. Run the test of the "names" script (about $8–10)?
2. Run a test of merging two separate readers' patches (one Sonnet and one Haiku, on list 5), to price the merge and see whether the merger keeps the sound version? Its cost depends on the merger's model. My estimate is under $10 with Sonnet.

The default, under S2, is to wait for the owner on both: each spends money.
