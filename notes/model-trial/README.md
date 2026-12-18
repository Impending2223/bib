# The model trials: how they are run

The working record of the trials of `work/proposals/model-trials.md`, run by the session "Model trials" from the night of Dec. 16, 2026. The design is the proposal's; this file says where things are and in what order they are done. The results go to the owner in a report beside this file.

## The readers, the audits and the arms

The owner first chose shared readers (Dec. 16, about 4:05 p.m., to this session: `rules/owner-words/2026-12.md`, "shared readers"), then ruled, later and to the designer's session ("Workflow efficiency trials", about 4:18 p.m.; recorded on its branch): "separate readers, with the cross-audit on one list. do pass it back to the other session." The later ruling stands. So each arm has a reader of its own on each list, audited by the arm's auditor: Haiku and Sonnet each read every list twice. The baseline runs a second time on list 5. On list 5 too, the baseline's reader patch, as it stood before its audit, is audited a second time, apart, by Sonnet: one direct comparison of the two auditors on the same patch. That is 13 readers and 14 audits (`python3 tools/workflow/modeltrial.py plan`). List 5 for the repeat and the cross-audit is the session's choice: the smallest of the three lists.

The arms the report compares: Haiku read and Sonnet audit; Haiku and Opus; Sonnet and Sonnet; Sonnet and Opus, the baseline; the baseline's repeat; and the cross-audit. Every run has a one-letter code that says nothing of the models; agents see only the codes. The table of codes is `arms.tsv` here, outside every agent's tree.

The lists: September's 275 survey documents cut by `tools/daybook/frus_lists.py 1961-09 9` into nine lists of whole days (`notes/frus-reading/1961-09-1.tsv` to `-9.tsv`). The trials read lists 2 (Sept. 6-8, 28 documents), 5 (Sept. 15-16, 25) and 8 (Sept. 26-28, 31): 84 documents, one list in each third of the month, near trial A's size. The designer chose them, on the owner's word that its answer be taken. The other six lists stay for the trials that follow.

## Each run

1. `modeltrial.py setup R LIST`: a reader's worktree at `/home/user/trials/<code>-<list>`, from the commit in `base.txt`, with its own inbox, ledger, people register and book-checks.
2. `modeltrial.py prompt R LIST`: the prompt, the reader's brief whole and the assignment in its fixed form. The agent runs with the reader's model.
3. The reader's last message goes into its tree with `modeltrial.py report`; `modeltrial.py blind` lists any line naming a model, struck by hand before saving.
4. `modeltrial.py save R LIST`: the patch, book-check, report, witnesses and the tree's whole diff, into `<R>/<list>/reader/`. Then `drop` frees the disk (a tree is about 800 MB).
5. `modeltrial.py setup R LIST A`: an audit's tree, the base with the reader's saved work applied; `prompt R LIST A`, the auditor's prompt, the same for every audit but for the codes and the paths. The agent runs with the audit's model.
6. `modeltrial.py save R LIST A`, then `drop R LIST A`.
7. Each agent's use: `python3 tools/workflow/usage.py TRANSCRIPT`, logged in `notes/runs.tsv` (runs named `modeltrial-<R>-<list>-reader` and `modeltrial-<R>-<list>-audit-<A>`), with the dollars in the note.

No patch is merged. At most four agents run at a time, after one Haiku reader on one list alone (the proposal, section 3).

## The order

1. The Haiku test: one Haiku reader on list 5 (the first arm's), alone. If its patch cannot pass `./bib patch-check`, the session stops and reports.
2. The other readers, then the audits as their readers are saved, four agents at a time.
3. The reference (section 4): scripts, agreement, two judges, the owner's questionnaire (a page), the one-in-five search.
4. The six scripts of section 6 on the saved reader patches; the three self-marking versions, Haiku and Sonnet readers alone.
5. The report, the arms side by side.

## Found along the way

For the queue, not for the trial; nothing here was changed.

- `notes/frus-reading/1961-09-2.tsv` dates FRUS 1961–63, VII–IX, microfiche supplement, doc. 57 Sept. 7, 1961, but its
  title reads "Telegram 1123 from USUN, October 7" (the date is the survey's). The Haiku reader of arm ho dated its
  entry by the document. Every arm reads it, so the reference will show how each took it.
- Three readers of list 5 found FRUS XX, doc. 116 placing the Hammarskjöld crash on Sept. 17, against
  `cal.1961-09-18.congo`; each left a Check.

### The lean agent type (Dec. 16, 2026)

At the owner's word, `.claude/agents/lean.md` gives an agent only Read, Write, Edit, Bash, Grep, Glob and the Drive search tool. It was measured in a fresh Sonnet session started from this branch. Two Haiku subagents had the same one-line task. The first request's prompt was 11,344 tokens for `lean` and 71,276 for `general-purpose`, all of it cache. The test cost $0.29.

Repricing three finished Haiku readers with 59,932 tokens taken off every request (an estimate: their own reading held the same):

| Reader | Cost | Requests over the step | Lean cost | Lean requests over the step |
|---|---|---|---|---|
| ho/5 | $1.33 | 65 of 87 | $1.05 | 51 |
| hs/2 | $1.20 | 48 of 59 | $0.99 | 42 |
| ho/2 | $0.64 | 40 of 46 | $0.44 | 28 |

Most requests still pass the 100,000-token step, because a reader's own reading fills its context; staying under it would take shorter runs as well. The trial's arms keep `general-purpose`, so that they stay comparable.

### The owner's messages reach running agents (Dec. 16, 2026)

The harness hands the session's queued messages to background agents that are running at the time. They arrive as "queued_command" attachments in each agent's transcript. A Haiku reader of list 8 said in its report that it had seen "coordinator messages about judges and orchestration" and set them aside. A search of every trial agent's transcript for such attachments (Dec. 16, about 8:15 p.m. PT) found the owner's messages of that evening in the agents that ran from about 7:10 p.m.:
- two judges;
- the Sonnet audit of list 2's Sonnet reader;
- both Haiku readers of list 8;
- the Sonnet audit of the hs/8 reader;
- the Sonnet reader of list 8 for the so arm.

The rest held only a generic line and the notices of their own commands. One message speaks of "the Haiku readers" in general. None names the model that read the patch an auditor was given, so the auditors stay blind on that point. Every agent that saw them read them as context, not as its task.

### The lean test and the tests of Dec. 18, 2026

At the owner's word ("Yes, run the lean test. Immediate."; then "Both. Immediate." for the two tests of `work/proposals/model-trials-coverage.md`), all as the `lean` agent type, no audits: arm hl (Haiku) on lists 2, 5 and 8 and arm sl (Sonnet) on list 5; the names test, arms sn (the documents the names script marked for sm1) and sc (as many unmarked documents, nearest in length), lean Sonnet readers in trees holding sm1's saved work; the merge test, mg, a lean Sonnet merger of sm1's and hm1's patches of list 5 (`modeltrial.py` point 10). These ran beside each other, ten at once at the most, past the trial's four at a time: the owner asked for them at once, and each has its own tree.

The control's documents are shorter than the marked ones on lists 2 and 8 (25,819 characters against 37,518; 16,971 against 20,785), there being no unmarked document as long as the longest marked; on list 5 they match (5,143 against 5,135). The results are compared by the dollar as well as by the document.

sl's code is "h", a slip: the trial's codes avoid the letters h, s and o, and the test that says so found it after sl's reader had started. It is kept, so that the saved work matches the code.

### The end-to-end test (Dec. 18, 2026)

At the owner's word ("Don't we need a full end-to-end A/B test?", then "it's immediate"), each arm's work is merged into the calendar and the merged calendar judged and priced (`modeltrial.py` point 11). The merges run in trees from main (`merge-base.txt`), under the merger brief and the rules on joining and splitting as the owner revised them after the workflow trials; the reading is as it was read, under the trial's base rules. Arms: ma, arm so's reader patch after its Opus audit; mg, sm1's and hm1's patches, unaudited. The merge of sm1 and hm1 begun under the old rules (point 10) finishes apart, as mo.

A third arm, lean Haiku readers in pieces of at most four documents meant to stay under the 100,000-token price step, was scrapped by the owner (about 12:15 p.m.). Its pieces did not stay under the step: a piece's context filled with the rules and guides it read (about 85,000 characters) and the output of `./bib` (about 121,000 characters in one piece), against about 15,000 characters of documents. Three pieces finished ($0.51, $0.90 and $0.71, for 2, 4 and 1 documents; kept in `hc/<LIST>/pieces/`); 22 were stopped unfinished, at $14.86 between them (`notes/runs.tsv`, modeltrial-hc-*).

Two faults in the setup of the merges of two readers (mg), found by the mergers on Dec. 18. The id renaming (`reid`) matched a reader's ledger rows by the dated patch name, but the rows carry the name without the date, so no claim was renamed and the merger had to release and re-claim them (list 2: 48 claims). And both readers' rows in `sources/people.yaml` were joined as they stood, so the merger had to remove repeated keys (list 2: six; list 5: two). Each is work a shared tree would not have given a merger, so the mg merges' costs run a little high. The first is fixed in `modeltrial.py`; mg/8 was set up before the fix.

The three-patch merge (Dec. 18, the owner: "Yes, run the three-patch merge test. That's immediate."): arm m3, code u, merges sm1, hm1 and the lean Haiku hl on lists 2, 5 and 8 under the revised rules (merge-base.txt), with no new reading. It answers whether a third reader's gain before the merge (`work/proposals/model-trials-coverage.md`, "Two readers or three") survives the merge. Set up after the fix to the id renaming, so its ledger claims match its patches.
