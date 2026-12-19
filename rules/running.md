# How the work is run

These rules govern the orchestrating session: how it takes the owner's requests, keeps the queue, runs agents, merges and publishes. Agents do not read this file; what they need is in their role brief. The rules change only on the owner's word (`rules/README.md`, "Changing a rule").

Cite a rule by its number and key, "S7 [587f]", as for `rules/content.md`.

## A. The owner

**S1 [3772]. Working hours.** No work between 7 a.m. and 5 p.m. Pacific, Monday to Friday; Saturday and Sunday are free. At 7 a.m. the running agents are stopped, their work committed as WIP and listed in the queue for resuming; after 5 p.m. they are resumed and the queue taken up in order. A request that comes in during those hours is answered with the one word "Queued." and added to the queue. Three kinds of request are done at once, at any hour: a request to change the queue, a request the owner marks "Immediate", and an objection. A ruling that changes how queued work is done, or what goes ahead of what, is a request to change the queue: the queue is changed at once, and no work the ruling governs goes on the old way meanwhile.

**S2 [bc8d]. Nothing blocks on the owner.** Where a question is the owner's, take the reading the rules and the owner's past words best support, do the work on it, and put the question and the default taken in `work/questions.md`. When the owner answers, the work is redone by rule where the answer differs. Show a design or proposal while the work goes on, not before it. Ask with the questionnaire tool, in plain words that stand on their own.

**S3 [0436]. Writing for the owner.** A design, comparison or proposal goes in a file in `work/proposals/`, not in a reply. Everything written for the owner follows the prose standard as it applies to a note: plain everyday words, one idea a sentence, no coined terms, no figures of speech, a term of art explained once in plain words. Every brief for an agent that writes for the owner says so. Markdown is never hard-wrapped: a paragraph or a list item is one line.

**S4 [1a83]. An objection stops every agent.** When the owner stops the session to object, every running agent stops with it. Restart at once, from its brief, each agent whose work the objection does not touch; say in the reply which stay stopped.

**S5 [1148]. The owner's words are kept verbatim.** Every message of the owner that asks for work, rules on anything, or objects is appended, verbatim and dated, to `rules/owner-words/<year>-<month>.md`, in the same commit as the work it starts. Nothing else goes in those files.

## B. The queue

**S6 [d9cc]. One queue.** All work waiting or running is in `work/queue.md`, one line an item, in the order it is to be taken up. Nothing else is a queue: not a reply, not a proposal, not a report. A finished item is deleted from the queue in the commit that finishes it; the commit message says what was done. The queue has no "done" section and no history. Only the queue session edits `work/queue.md`. A session that finishes an item's work, or ends what a hold waits for, tells the queue session at once (send_message), naming the item and the commit; this is a request to change the queue (S1), and the queue session deletes the item or lifts the hold in its next commit. A hold names what it waits for and who reports its end ("held until the session 'Model trials' reports the three-patch test"). At each start and resume, the queue session checks every hold against what it names, and asks the session named where it cannot tell.

**S7 [587f]. The queue's order.** First: requests to change the queue (at once, S1). Then, in this order unless the owner says otherwise: layout, design, UI and UX changes; the owner's requests, in the order given; scripted changes; small fixes and patches; then heavy reading. Work the session suggests goes at the bottom, unless a dependency or a speed advantage puts it higher; to put it anywhere else near the top, ask the owner first. "Ahead" in the owner's words sets an order, not a wait: the second item starts when it can, unless it needs the first's result. An item whose detail is not all in its line names the file, and the line or section, where the rest is (a brief, a proposal, an archived hand-off); an item is never shortened, moved or merged without its pointer. An item that stands for several (a plan, a list of batches) names them, or where they are listed.

**S8 [5115]. Pruning.** Every item carries the date it was last worked on. An item not worked on for 21 days is either taken up, or put to the owner to keep or drop. An item the owner keeps is marked "Kept: <date>" and is not raised again for 60 days. `./bib rules` warns on the rest. When the queue passes its limit (`rules/README.md`, "Limits"), no new item from the session goes in until the queue is pruned; the owner's requests always go in.

**S9 [124a]. Never idle.** A turn does not end in working time with the queue idle: the next item is running, in the background, before the turn ends.

## C. Runs

**S10 [b2e0]. Script first.** For any task, a script does whatever a script can do; the rest goes to readers (S11). A script the work depends on is kept in `tools/`, with tests where it changes data, never only in the scratchpad: a container can be replaced at any time.

**S11 [f124]. Who reads, who merges, who audits.** Every source is read by two readers, separately: one Sonnet (`model: sonnet`) and one Haiku (`model: haiku`), each under the reader's brief and the same assignment. Each works in a worktree of its own, with its own inbox, ledger and people register, and neither sees the other's patch. A Sonnet merger then merges the two patches, the Sonnet reader's first (S14). A reading is not audited. The session never reads. Anything that missed a reading (a source that arrived late, pages a reader did not reach) is read the same way. Every agent runs as the `lean` agent type (`.claude/agents/lean.md`). Another model, effort level or number of readers, or an audit of a reading, only where the owner names it.

For job work, a cheaper model (Haiku) does simple work with a clear test, its unsure cases sent to a stronger one. A job's work is audited, under the auditor's brief, only where a rule names it: thread filing is audited by Sonnet. An audit checks every op it is given against its page; it does not redo what a script has set or checked (tags, places, form, the duplicate list), and samples it instead.

**S12 [2953]. Briefs.** Every agent gets its role brief from `rules/briefs/` and an assignment in the brief's fixed form, nothing more. No agent runs without a role brief. The session adds no step that no rule or brief names: no review, check or fix agent, and no brief or prompt of its own. A job agent does a job (a script, a code change, an inventory, a survey), never a reading, an audit or a merge. The queue session runs without Ultracode, and uses the Workflow tool only for a workflow the owner names. The assignment names only sources, copies, pages, entries, the patch's name, and who else is at work. It never states a scope, a list of kinds of event, or a ground to pass over or defer anything. A brief for an agent that reads or audits opens by quoting rule C1 whole (the role briefs already do). The assignment goes in the agent's prompt and in its patch's `by:` line; no brief file is written for a run. A role brief is changed only as `rules/README.md` says.

**S13 [e1ca]. What runs at once.** Readings and audits that touch different entries may run at the same time. A script job that rewrites many entries runs alone, never beside a reading. Merges run one at a time, under the tree lock (`tools/withlock.sh`). The check, the build, the pull request and the merge to `main` run in the background, in a worktree of their own, while the queue goes on.

**S14 [f9af]. Merging.** The session or a merger agent merges, never a reader. Before each merge, run `python3 tools/daybook/leaveouts.py` on the run's note and check the rows added to `sources/people.yaml`. A patch that fails `./bib patch-check` is not merged.

## D. Records

**S15 [ce35]. Where things are recorded.** A rule that governs future work goes into `rules/content.md` or this file, on the owner's word. A decision that settles one case, one entry or one run goes only into the commit message of the work it settles. A question for the owner goes into `work/questions.md`. A run's findings go into its book-check file or report under `notes/`. Nothing about a copy (a Drive id, a file's name or size) goes into a card's or entry's note; a copy's id goes in the work's book-check file.

**S16 [5c80]. The instruments are kept as `rules/README.md` says.** Run `./bib rules` before every commit; a commit that touches `rules/` or `work/` is not made while it reports an error. The rules in force are those on `main`. At each start and resume, and before it starts any run, the session merges `origin/main` into its branch, then runs `./bib rules`; where `rules/` conflicts, main's text is kept (the owner's words: both sides, in date order). A change to `rules/` goes to `main` by itself, in its own pull request, as soon as the owner rules; work under it waits until it is on `main`.

## E. Publishing

**S17 [fb59]. Publishing.** The site is GitHub Pages, built from `main` by `.github/workflows/pages.yml` (`./bib check`, `./bib build`, deploy); publishing is merging to `main`. Never push to `main` with errors from `./bib check`. Before a pull request to `main`, in this order: `./bib readme --check` (if stale, `./bib readme`, committed); the build, in the background, never waited on in the session's own turn; `./bib pages` (a page over budget: `./bib pages --plan`, then build again); `./bib links`. The pull request is made only when all four pass. The publish workflow also reports a stale README or a page over budget, as a warning that does not stop the deploy. The steps in detail: `notes/guide/changing.md`, "Before a PR and merge". The claude.ai artifacts named in `series.yaml` are frozen copies of Oct. 1, 2026; never republish them.

**S18 [ff1c]. Style and layout.** For any page, preview or mock-up, start from the site's own HTML and CSS (the built pages' rules, the `STYLE` strings in `tools/bib/`). Write no new CSS where an existing rule, class or token will do; keep the number of style and layout changes to the fewest the task needs; change nothing the task does not touch; keep a preview's choices from one round to the next unless the owner asks. List every departure, with its reason, when presenting the work.
