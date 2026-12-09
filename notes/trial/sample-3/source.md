# Sample 3: *Cankao xiaoxi*, Jan. 14, 1960

The patch is `inbox/2026-11-29-cn-press-19600114.yaml`, now `inbox/merged/2026-11-29-cn-press-19600114.yaml`.

These commits are on `main` but behind the shallow edge of this clone's own branch, so `git log` on the branch does not list them. `git log main -- PATH` and `git show COMMIT:PATH` reach them.

## reader.yaml

- Taken from commit 8aa7a7ce5f2f50c45c3d01b87456ad7e2b7a6741 (Dec. 2, 2026, 04:08:13 UTC, "CKXX Jan. 14 read; to its audit").
- The same commit committed the reader's note `notes/nyt/read-cn-press-19600114.md`. The hand-off line of that time (8:08 p.m. Pacific) says the reader was done and the Opus audit running.
- The file first appears at de6273179a34798456cd7749165b59215642fa81 (04:05:49, "WIP: agents at work"). Between de627317 and 8aa7a7ce, four `follows` links came out (three to Adenauer's entry, one to `cal.1960-01-10.trade`), with the "See" links that went with them and several "The words:" phrases in the notes, and two `ok:` tags went in. The reader's note says it could not write the `follows` links to Adenauer's entry because that id was not yet in the tree. So these are the reader's last changes, made before it handed in. None of them is among the mends the audit's note lists.
- No commit changed the file between 8aa7a7ce and daf5cc60, where the audited version first appears.
- The audit's note says the patch it audited "held 48 new entries and 4 cites". reader.yaml holds 55 ops: 1 place-key, 48 adds, 2 primaries and 4 add-words (the 4 cites are the 2 primaries and 4 add-words on 4 entries).
- Spot checks against the note's mends: reader.yaml has the Clifford Case tag and "Kisangani"; opus-final.yaml has `name:case-francis-h`, "Kisantu" and the new thread `cal.thread.cambodia`.

## reader-dating.tsv

- The brief names the reader's dating rows, `notes/nyt/dating-2026-11-29-cn-press-19600114.tsv`. The Opus audit changed that file in place (at daf5cc60). reader-dating.tsv is the file as the reader left it, from 8aa7a7ce, so that the Sonnet auditor does not see the Opus audit's changes there.

## audit-brief.md

- `notes/briefs/cn-press-audit-19600114.md` as it stood at 9c6dd3e4c88f0b91eb45d289aacc3c38ab484f23 (03:59:44, "Cankao xiaoxi Jan. 13 read; audit briefs limited to CKXX").
- The brief was written at 1a9bf739cbc703dd4886ce840be8275ac0e92c05 (03:45:24). The commit 9c6dd3e4 added its last paragraph, which limits the audit to *Cankao xiaoxi*. That was before the reader finished (04:08), so the Opus auditor got this version. It has not changed since.

## opus-final.yaml

- Taken from commit 2be7bc808a5da1b50492215cc49915f37847b116 (04:33:15, "CKXX Jan. 14, 1960 audited and merged; a Cambodia thread (ruling 119)"), at `inbox/merged/`. This is the version that was merged.
- The audited version first appears at daf5cc60c399f468cd0f046eea410d22a39e67c6 (04:28:06, "CKXX Jan. 13, 1960 merged"), which swept it up. The merge moved the file without changing it, and it has not changed since.
- It holds 63 ops: 1 place-key, 56 adds, 4 add-words, 1 primary, 1 `follows` op.

## The audit's note

- `notes/nyt/audit-cn-press-19600114.md`, committed at 169d8621ecb86451a06fbea64b930ba256d6f7f5 (04:28:47). The Sonnet auditor must not see it, nor the current dating rows.

## Other files the brief names

- The reader's note `notes/nyt/read-cn-press-19600114.md` has not changed since 8aa7a7ce.
- The brief also names `notes/briefs/batch12-press.md`, `notes/briefs/reader-card.md` and the reading brief `notes/briefs/cn-press-read-19600114.md`. None has changed since 8aa7a7ce.
- The tree now holds this patch's entries as the Opus audit left them, and the Jan. 13 patch is merged too.
