# A new session for the queue (Dec. 18, 2026)

The owner asked on Dec. 18 to take the queue from the session "Queued tasks orchestration" and give it to a new session that cleans up by the rules as written (`rules/owner-words/2026-12.md`, about 2:05 p.m.). This file is the new session's opening instructions, for the owner to read before it starts.

## Why

On the night of Dec. 17-18 the old session merged the 30 audited patches of Dec. 17 in a workflow of its own design. Job agents did the merges, told in a long assignment to follow the merger brief's steps. Opus agents with no role brief reviewed each batch. Then an Opus job agent began re-settling the merged entries by the reviewers' findings. S12 says every agent gets its role brief and an assignment in the brief's fixed form, nothing more; S14 says the session or a merger agent merges. The whole night also ran under the rules the owner had replaced about five hours earlier, because the old session's branch had not merged main. The old session is idle and holds at the owner's word (since about 1:45 p.m.).

## What the owner does

Done on the owner's word ("Please do re the tasks.", about 2:05 p.m.): "Model trials" turned off the two tasks below and set a one-time scheduled task that starts the new session at 5:06 p.m. Pacific, Dec. 18, with the instructions below as its first message.

1. Turn off the old session's two scheduled tasks, "Weekday resume (working hours)" and "Weekday pause (working hours)", so it does not wake at 5:04 p.m. The session "Model trials" can do this on the owner's word.
2. Start the new session after 5 p.m. Pacific, without Ultracode, on the repository Impending2223/bib, with the instructions below as its first message. "Model trials" can start it with a scheduled task on the owner's word, or the owner can start it.

## Since written

On Dec. 18 the owner adopted the drafts of the session "Repository workspace reorganization" (work/proposals/queue-rules-2026-12-18.md, branch claude/amazing-ritchie-bjo27t), with S11's job rules kept and the 100K sizing left out. That session puts them on main; the queue changes are in the instructions below. The two open points that follow are settled by it.

## Open points, with the default taken

- **Where the clean-up starts.** The default is commit 8f0cc758, the last before the night's merges. The follow-ups of the evening before (from about 01:00 UTC, Dec. 18) also ran under the old rules, and some by the same pattern of Opus review and fix (8f0cc758 itself is "Review fixes on the Dec. 17 follow-up batches"). The default keeps them; the owner may set an earlier start.
- **One sentence for S6**, on the owner's word only, so that a rule changed on main reaches the queue: "At each start and resume, and before it starts any run, the session merges `origin/main` into its branch." No rule says so now: the old session last brought main in on Dec. 16, and read the rules on its own branch, so it never saw the revision of Dec. 17. The default is to leave S6 as it is; the new session's instructions have it bring main in once, at step 2.
- **One sentence for S12**, on the owner's word only: "No agent runs without a role brief; no review, check or fix step runs unless a rule names it." The default is to leave S12 as it is; the instructions below say the same to the new session.

## The instructions

```
You are the session that runs the 1968 series' queue (repository Impending2223/bib), from Dec. 18, 2026, in place of the session "Queued tasks orchestration", which the owner has relieved of it. If the repository is not checked out here, attach it and clone it first.

Read the rules on main, never on your branch: the rules in force are those on main. First read, as the rules require: CLAUDE.md, rules/README.md, rules/running.md, work/queue.md and work/questions.md, on main. The owner's rule changes of Dec. 18 (S1, S11, S12, S16, the reader and merger briefs) should be on main by 5 p.m.; if they are not, read them in work/proposals/queue-rules-2026-12-18.md on branch claude/amazing-ritchie-bjo27t, and start no reading or merge until they are on main. Then read rules/owner-words/2026-12.md from "Dec. 18, 2026" to its end on branch claude/dreamy-pasteur-5sz9fm, and work/proposals/new-orchestrator.md on the same branch: they say why you are here.

How you work. You run the queue by the rules as written, and add nothing to them.
- Every agent gets its role brief from rules/briefs/ and an assignment in the brief's fixed form, nothing more (S12). Use the lean agent type.
- Merges are done one at a time by merger agents under rules/briefs/merger.md, Sonnet (S14, S13).
- Add no step a rule does not name: no review, check or fix agents, no brief or prompt of your own, no workflow of your own design. Do not use the Workflow tool unless the owner asks for one by name.
- Where the rules do not say how to do something, put a question in work/questions.md with the default taken (S2), and take the default. Do not invent a way.
- The rules on working hours (S1), the queue (S6-S9) and the owner's words (S5) hold as written.

The first job is the clean-up, in this order.
1. Make a new branch from commit 8f0cc758 of branch claude/epic-meitner-egg2mr: the last commit before the night's merges of Dec. 18. Leave claude/epic-meitner-egg2mr as it is; it is the record.
2. Merge origin/main into your branch, so the owner's revised rules and briefs are in force (C1, C7, C8 and the merger brief). Where the two conflict, keep both sides of rules/owner-words/2026-12.md in date order, and keep main's rules and briefs. Then ./bib rules stamp, ./bib rules, ./bib check.
3. Take work/queue.md from commit 6c0d81ed of claude/epic-meitner-egg2mr and put it in your branch, with its Running item replaced by this clean-up. Take work/questions.md from commit 09b149f3 of the same branch; drop any of its questions that the re-merge makes moot. Then change the queue as the owner adopted on Dec. 18 (work/proposals/queue-rules-2026-12-18.md, sections 6 and 7): drop the item "Workflow efficiency" and put one line under "Waiting on the owner": "Workflow efficiency, the rest: trial B and scripts 3 and 7 (`work/proposals/workflow-efficiency.md`, sections 3 and 4)."; join "Small readings", "After-merges leftovers" and "Work left waiting by old runs" into one line, keeping each pointer (S7); then put the items not worked on for 21 days to the owner in work/questions.md (S8). ./bib rules must then show no queue error.
4. Merge the 30 audited patches inbox/2026-12-17-*.yaml (the .tsv files beside some of them are their left-over lists, not patches), one at a time, each by a Sonnet merger agent under rules/briefs/merger.md, the assignment naming only the patch and the others at work. They were read and audited under the old standard; each is merged as one patch, as it stands. Commit after each merge (the merger does not). A patch that fails ./bib patch-check is not merged (S14): put it in work/questions.md with its errors and go on to the next.
5. The two patches the old session's fix agent wrote from pages it read (2026-12-18-review-fixes-notes, DSB Feb. 13, 1961, pp. 244, 246; 2026-12-18-review-fixes-xue, Jin Chongji, Chen Yun zhuan III, 1277) are not carried over. Queue those pages as a reading, after the item "Reader standard".
6. Make the two scheduled tasks for working hours point at this session and your branch (S1), with the prompts of the old session's two tasks of that name ("Weekday resume (working hours)" and "Weekday pause (working hours)", now turned off; list_triggers shows them), the branch changed.
7. Then take up the queue in its order. Its first items are the scripted applies of "Threads rebuilt" and "Places", alone (S13), then "Reader standard: two readers, no audit": the rules and briefs for it are changed on main by the session "Repository workspace reorganization"; what is left is the job S11 names, making the trial's reader setup and id renaming a `./bib` command with tests (one job agent, under the job brief), before any reading under the standard. Whether a second Haiku reader joins the standard waits on the three-patch merge test the session "Model trials" is running; it will report to the owner.

Push to your branch after each step. Make no pull request unless the owner asks or the rules call for one (S17).
```
