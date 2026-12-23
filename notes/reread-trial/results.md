# The reread trial: results

The design, and every change to it, is in `README.md`. Arm A is one Sonnet and one Haiku reader apart, then a Sonnet merger. Arm B is one Sonnet reader who goes back over the work before handing in, then a merger. Six lists of FRUS for May 1963, 155 documents. Full tables: `scores/`.

## The finished calendar

| | A | B | A less B, mean of six lists | 95% interval |
|---|---|---|---|---|
| Real acts found (of 961) | 63.3% | 63.2% | +0.2 | -8.4 to +8.9 |
| The same, with the 30 acts the list lacked | 62.9% | 63.3% | -0.3 | -9.0 to +8.3 |
| Told only in part | 28.1% | 28.4% | -0.6 | -8.8 to +7.6 |
| Substance: all points (of 2,689) | 82.9% | 82.9% | 0.0 | -3.6 to +3.7 |
| Substance: first three points | 81.1% | 79.7% | +1.3 | -2.6 to +5.2 |
| Entries that are sound | 84.6% | 84.6% | -0.3 | -3.2 to +2.5 |

Found by both 481 acts, by A alone 127, by B alone 126, by neither 227.

## Cost, six lists

| | A | B |
|---|---|---|
| As paid | $68.95 | $52.49 |
| Had the prompt cache held | $41.69 | $23.31 |
| The same, one list | $6.95 | $3.88 |

The reference and the judging: $30.85, apart from both.

## What the second look added (points of 100, over the arm's own earlier version)

| | Acts found | Substance | Sound |
|---|---|---|---|
| A: the Haiku reader and the merge, over Sonnet's patch as handed in | +2.6 (0.3 to 4.9) | +2.9 (1.6 to 4.3) | -1.2 (-2.7 to 0.2) |
| B: the reread, over the first draft | +2.3 (-0.2 to 4.9) | +5.0 (2.1 to 7.8) | -0.7 (-1.7 to 0.4) |

A's Sonnet readers also mended their drafts unasked. Sonnet's patches as handed in, A less B: found +1.7 (-6.7 to +10.2), substance -2.9 (-6.6 to +0.9), sound +1.9 (-1.3 to +5.2). So the trial does not show that the instruction to reread, by itself, made the difference.

## The judges

- Opus and Sonnet, on the same 31 documents: the same answer on whether an arm tells an act 422 times in 462, and on whether an entry is sound 222 in 252. Opus: found 60.6% (A) and 63.2% (B); substance 79.5% and 75.6%; sound 88.4% and 86.2%. No interval excludes nought.
- Sonnet, shown the same finished line twice, gave the same answer on soundness for 189 of 226.
- The second round was stricter: on it B's finished calendar scores 60.2% found, not 63.2%. The table of gains uses the second round's answers on both sides of each comparison.

## Limits

- Six lists. A true difference of up to about nine points in acts found, or four in substance, could be missed.
- One month of one kind of source. The prose was not judged. The reference and the judges are models.
- An act told only in an entry that cites another document can be scored as not told.
- The machine was overloaded, and some commands were killed, in both arms (`scores/cost.tsv`). That is why the cost as paid is so far above the cost had the cache held.
- Every agent's messages were searched. They hold the harness's own notices and none from the session.

## Added after the report: how B's readers reread

Asked by the queue session. The brief said: "If you are a source's only reader, compare each document with the lines you wrote from it before you hand in, and add the substance they leave out (C9)." It did not say to print the documents again, and the sentence before it but one said "Read each page once." The transcripts (`tools/workflow/reread_printed.py`):

- Lists 1, 2, 4, 5 and 6: no document was printed again for the reread. At most a scrap was, for one document. The text was printed once, at the start, and still stood in the reader's context when it reread 25 to 66 minutes later; none of the five was compacted.
- List 7: the reader was compacted at 08:31:35 and at once read all 24 documents again, in three long pieces, not each beside its lines. It then changed eight passages. Its earlier pass, from 06:45, was like the others'.

So the trial tested a reread that is mostly from memory of a text read once. It did not test one with each document printed again beside its lines, which may mend more and will cost more. Neither its gain nor its cost can be read off these results.
