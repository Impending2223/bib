# The model trials: how they are run

The working record of the trials of `work/proposals/model-trials.md`, run by the session "Model trials" from the night of Dec. 16, 2026. The design is the proposal's; this file says where things are and in what order they are done. The results go to the owner in a report beside this file.

## The readers, the audits and the arms

On the owner's ruling of Dec. 16, 2026 (shared readers, on the designer's advice), each list has one Haiku reader and one Sonnet reader, and each of their patches is copied and audited twice, apart: once by Sonnet and once by Opus. On one list (list 5) a second Haiku reader and a second Sonnet reader run as well; the second Sonnet reader's patch is audited by Opus (the baseline's repeat), the second Haiku reader's is not audited. That is 8 readers and 13 audits (`python3 tools/workflow/modeltrial.py plan`).

The arms the report compares: Haiku read and Sonnet audit; Haiku and Opus; Sonnet and Sonnet; Sonnet and Opus, the baseline; and the baseline's repeat. Every run has a one-letter code that says nothing of the models; agents see only the codes. The table of codes is `arms.tsv` here, outside every agent's tree.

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

1. The Haiku test: the Haiku reader of list 5, alone. If its patch cannot pass `./bib patch-check`, the session stops and reports.
2. The other readers, then the audits as their readers are saved, four agents at a time.
3. The reference (section 4): scripts, agreement, two judges, the owner's questionnaire (a page), the one-in-five search.
4. The six scripts of section 6 on the saved reader patches; the three self-marking versions, Haiku and Sonnet readers alone.
5. The report, the arms side by side.
