# Answers on the queue's rules, Dec. 18, 2026

Asked by the session "Model trials" on the owner's word (Dec. 18, about 2:15 p.m.: "Ask the repository workspace reorganization session ... Tell it the task is immediate."). The session "Repository workspace reorganization" wrote these drafts. No rule or brief is changed: the owner rules. Each draft is new text to go after, or in place of, the rule named.

## 1. Main into the queue session's branch (S16, not S6)

Recommend: adopt the proposal with two amendments. Put it in S16, which says how the instruments are kept; S6 says what the queue is.

> The rules in force are those on `main`. At each start and resume, and before it starts any run, the session merges `origin/main` into its branch, then runs `./bib rules`; where `rules/` conflicts, main's text is kept (the owner's words: both sides, in date order). A change to `rules/` goes to `main` by itself, in its own pull request, as soon as the owner rules; work under it waits until it is on `main`.

The first amendment names the rules in force, since the fault was reading the rules on a branch. The second closes the reverse gap: the old session changed S11 and C4 on its branch, and those changes never reached `main`.

## 2. Agents without a brief (S12)

Recommend: adopt the proposal, amended to close the route the old session used, which was job agents doing merges. In S12, after "nothing more":

> No agent runs without a role brief. The session adds no step that no rule or brief names: no review, check or fix agent, and no brief or prompt of its own. A job agent does a job (a script, a code change, an inventory, a survey), never a reading, an audit or a merge.

(a) Ultracode. Recommend yes, in S12 or S13: "The queue session runs without Ultracode. It uses the Workflow tool only for a workflow the owner names." Ultracode tells a session to run a multi-agent workflow for every task and to verify adversarially by default, which adds exactly the steps S12 forbids. The owner chose Ultracode for the last session on purpose, so this reverses that choice, and it is the owner's to make. The new session's instructions already start it without Ultracode.

(b) The lean agent type. Recommend yes: name it in S11 (draft in section 4). It gives an agent only the tools a role brief needs. The trial found it no cheaper, and perhaps better, on single runs.

## 3. A ruling that changes queued work (S1)

Recommend: adopt, with a second clause, because the harm the owner named was work going on the old way. In S1, after "and an objection":

> A ruling that changes how queued work is done, or what goes ahead of what, is a request to change the queue: the queue is changed at once, and no work the ruling governs goes on the old way meanwhile.

## 4. The reader standard (S11 and the briefs)

S11 in place of the present text:

> **S11. Who reads and who merges.** Every source is read by two readers, separately: one Sonnet (`model: sonnet`) and one Haiku (`model: haiku`), each under the reader's brief and the same assignment. Each works in a worktree of its own, with its own inbox, ledger and people register, and neither sees the other's patch. A Sonnet merger then merges the two patches, the Sonnet reader's first (S14). There is no audit. The session never reads. Anything that missed a reading (a source that arrived late, pages a reader did not reach) is read the same way. Every agent runs as the `lean` agent type (`.claude/agents/lean.md`). Another model, effort level, number of readers, or an audit, only where the owner names it.

If the three-patch test keeps the third reader's gain, "one Haiku" becomes "two Haiku", and nothing else changes.

The separate worktrees are needed. With one shared ledger and inbox, the second reader's `./bib dupes` sees the first reader's claims and adds to them, so the two readings are no longer separate. The trial did this with `tools/workflow/modeltrial.py setup` and a renaming step (`reid`) that had two faults (`notes/model-trial/README.md`). Before the standard runs, a job agent makes that setup and renaming a `./bib` command with tests (S10), with the people registers joined by script.

The briefs:
- **Reader**: the opening says the patch is merged with another reader's patch of the same pages, and is not audited. The heading "The faults audits find most often" becomes "The faults found most often"; the list stands.
- **Merger**: step 1, "Only an audited patch is merged", becomes "The readers' patches of one source are merged in the order the assignment gives". Add to step 3: "Where the two readers give a fact differently (a date, a figure, a name), keep both as a Check ('Check: the second reader gives ...'); do not choose between them unread." The assignment adds the field "Readers: which patch is whose".
- **Auditor**: move it to `archive/briefs/`, with a line in the archive's map. Audits run only where the owner names one (S11), and the archived brief can then be restored as `rules/README.md` says.
- **The rest**: the other mentions of audits change to fit: C7's "a reader, an audit or a merge"; C18's "A reader or auditor ... An audit checks every entry", whose check now falls to the merger for the entries it joins; S10's "then audits"; S13; and `rules/README.md`. `./bib rules` and a grep for "audit" find them all.

## 5. The merger's folds (merger brief, step 3)

Recommend: a brief change and a cheap check, not a questionnaire. The owner said on Dec. 17: "I really don't want to settle further pairs."

The fault is in the tool's use. `./bib combine` is for one unit told twice. It keeps the dropped entry only as an alias, and the kept line then tells the dropped entry's unit only if the merger wrote it in. C7 and C8 also say that where joining is allowed either way, a merge leaves the entries as written. Step 3 in place of its first sentence:

> A flagged pair that tells the same unit (the same actor, act and day) is combined (`combine`), and the kept line must then tell every unit the dropped entry told (C7: its actor, its substance and its day). A pair that tells two units stands (`resolve --take keep`), even where C8 would allow them joined: a merger does not join units.

The check, before anything is put to the owner: for each of the 32 folds, does the kept line tell the folded act by C7's test (actor, substance, day)? A Sonnet judge under C7 can answer this. Where it does, the act is not lost, and the trial's score should count it. Where it does not, the merger erred, and the new step 3 stops it. A questionnaire is needed only if the judge finds cases where C7 itself does not decide.

## 6. The queue over its limits

Prune it now, as a queue change (S1, at once). Dropping "Workflow efficiency" (section 7) brings it to 40 items and under 16 KB. The new session's clean-up adds one item (the two pages of the fix agent's patches), so join three leftover lines into one, each with its pointer (S7): "Small readings", "After-merges leftovers" and "Work left waiting by old runs". Then raise the items not worked on for 21 days with the owner, as S8 says.

## 7. The queue item "Workflow efficiency"

Drop it. Its claim on FRUS February to September 1961 and on the briefs and tools ends with the session. FRUS from March 1961 returns to the item "FRUS, Jan. 1961 on". What still stands, from `work/proposals/workflow-efficiency.md` sections 3 and 4, waits on the owner: trial B (reading from OCR text, on a Chinese scan), script 3 (the name tagger; check first how much the trials' "names" script already does) and script 7 (the press sorter). Scripts 4 and 5 were done as the "Places" and "Threads rebuilt" items. Put one line under "Waiting on the owner": "Workflow efficiency, the rest: trial B and scripts 3 and 7 (`work/proposals/workflow-efficiency.md`, sections 3 and 4)."
