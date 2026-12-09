# Sample 2: the Center's documents, March 1961

The patch is `inbox/2026-12-03-cc-wenjian-1961-03.yaml`, now `inbox/merged/2026-12-03-cc-wenjian-1961-03.yaml`.

## reader.yaml

- Taken from commit bed1c34bcd72b74a86b2e7fe1d578694635a9d9f (Dec. 3, 2026, 13:59:21 UTC, "CC Mar. 1961 reader; its audit brief").
- This is the first commit that holds the file. No work-in-progress commit holds an earlier state.
- The same commit wrote the reader's report into the audit brief and committed the reader's note `notes/leftovers/cc-wenjian-1961-03.md`. So the reader had handed in its work, and the audit had not begun.
- No commit changed the file again before the merge.
- The audit's note gives the reader's patch as 63 ops: 3 place-keys, 44 adds, 12 cites, 3 add-words, 1 `follows` op. reader.yaml holds exactly those 63 ops.
- Spot checks against the note's list of mends: reader.yaml has "work group" (29 times), "skating" and "Yonghe"; opus-final.yaml has "work team", no "skating", and "Yongle". So none of the audit's mends is in reader.yaml.

## audit-brief.md

- `notes/briefs/cc-wenjian-1961-03-audit.md` as it stood at bed1c34b. The brief was written at e6873e4d and given the reader's report at bed1c34b. It has not changed since.

## opus-final.yaml

- Taken from commit 2f8c4c71ec25b36a54ac5f5d52b3d99584d1f7d9 (14:20:48, "Merge 2026-12-03-cc-wenjian-1961-03"), at `inbox/merged/`. This is the version that was merged.
- No commit holds the audit's work before the merge: the merge commit is the first place the audited patch appears in git. The merge tool only moves the file (`os.replace` in `tools/bib/cli.py`), so the merged file is the patch as the audit left it. It has not changed since.
- It holds 76 ops: 3 place-keys, 51 adds, 12 cites, 4 add-words, 3 `names` ops, 2 checks, 1 `follows` op. This is the count the audit's note gives.

## The audit's note

- `notes/leftovers/cc-wenjian-1961-03-audit.md`, committed at e8d5f915ce8bed71b1ba1ca55d3ff4ea8d5ec027 (14:18:18). The Sonnet auditor must not see it.

## Other files the brief names

- The reader's note `notes/leftovers/cc-wenjian-1961-03.md` has not changed since bed1c34b.
- The tree now holds this patch's entries as the Opus audit left them.
