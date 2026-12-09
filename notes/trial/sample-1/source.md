# Sample 1: FRUS, December 1960, list 3

The patch is `inbox/2026-12-03-frus-1960-12-3.yaml`, now `inbox/merged/2026-12-03-frus-1960-12-3.yaml`.

## reader.yaml

- Taken from commit 5aea143fcc6c12e3aa2a5a4b3571c1dfb5f6dd38 (Dec. 3, 2026, 11:09:42 UTC, "Dec. list 3 reader; its audit brief").
- This is the commit that wrote the reader's report into the audit brief and committed the reader's note `notes/leftovers/frus-1960-12-3.md`. So the reader had handed in its work by then.
- The patch file is the same at 5aea143f as at 86ffd7aeda05cabd0d36b9517f9c2142387f75a9 (11:08:24, "Readers' work in progress"). That WIP commit made the reader's last change to the file: it rewrote the line of the NSC's 469th meeting. Nothing changed the file between 86ffd7ae and 5aea143f.
- The audit had not begun at 5aea143f: the audit brief was written in that commit.
- The work-in-progress commits after it (f6d1543c to 653cf70d, 11:11 to 11:47) swept up other files in `inbox/` but did not change this one. The first audit change appears at 87eda4d54ce7355786fdcb377fb36a0c18eae00f (11:52:19). That commit is labelled "Dec. list 4 audit", but it also swept up the list 3 audit's work then in progress.
- The audit's note gives the reader's patch as 124 ops: 112 adds, 9 primaries, 2 edits, 1 check. reader.yaml holds exactly those 124 ops.

## audit-brief.md

- `notes/briefs/frus-1960-12-3-audit.md` as it stood at 5aea143f. The brief was written at 51e275c4 and given the reader's report at 5aea143f. It has not changed since, so the copy is the brief the Opus auditor was given.

## opus-final.yaml

- Taken from commit f2bc460f16271ba60247fd640e42050f0b6cd5c2 (13:02:19, "Merge 2026-12-03-frus-1960-12-3"), at `inbox/merged/`. This is the version that was merged.
- The audit's last change to the file is at e644bcf0f8315b186d30279d9af2d5b36d7e0477 (12:03:02, "Dec. list 3 audit; notes"). The merge moved the file to `inbox/merged/` without changing it, and it has not changed since.
- It holds 164 ops: 141 adds, 11 primaries, 6 checks, 4 add-words, 2 edits. This is the count the audit's note gives for the patch after the audit.

## The audit's note

- `notes/leftovers/frus-1960-12-3-audit.md`, committed at e644bcf0. The Sonnet auditor must not see it.

## Other files the brief names

- The reader's note `notes/leftovers/frus-1960-12-3.md` has not changed since 5aea143f.
- The brief also names the ledger and the other open patches (12-1, 12-2, 12-4 to 12-8). All of those have since been merged, and the tree now holds this patch's own entries as the Opus audit left them.
