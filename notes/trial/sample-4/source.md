# Sample 4: the Center's documents, April 1961

The patch is `inbox/2026-12-03-cc-wenjian-1961-04.yaml`, now `inbox/merged/2026-12-03-cc-wenjian-1961-04.yaml`.

## reader.yaml

- Taken from commit cb1369be7159e5a5e8666e3cfbed8e5b2db3d437 (Dec. 8, 2026, 01:07:59 UTC, "Reader pass: Zhonggong Zhongyang wenjian xuanji vol. 36, April 1961 ...").
- The reader began on Dec. 3; its work at the weekday pause is at 2229900210abc53a1343ee54a04d3c537c42f2fc (Dec. 3, 14:46:29). When it resumed, it changed only the page of the two Ma'anshan entries (XXXVI, 442), which cb1369be holds. The same commit committed the reader's note `notes/leftovers/cc-wenjian-1961-04.md`.
- The audit had not begun: the reader's report went into the audit brief at 5ab22c55 (01:08:24), after cb1369be, and the audit's note says the audit began at 01:09 UTC Dec. 8.
- No commit changed the file between cb1369be and 640c630d. The work-in-progress commit made when the usage limit stopped the audit (c7166a37, Dec. 9, 00:21:36) holds ledger claims of the audit but not the patch; the audit's note says the limit stopped it during its rewrite of the patch.
- The audit's note gives the reader's patch as 101 ops: 79 adds, 12 cites, 9 add-words, 1 edit. reader.yaml holds exactly those 101 ops.

## audit-brief.md

- `notes/briefs/cc-wenjian-1961-04-audit.md` as it stood at 5ab22c55493623c1dc78e5ef2c5db8d8ccf6c779 (Dec. 8, 01:08:24, "CC Apr. 1961 audit brief: the reader's caveats"). The brief was written at 8629b864 (Dec. 3) and given the reader's report at 5ab22c55. It has not changed since.

## opus-final.yaml

- Taken from commit 65665f16edb0d28184ba330eff7b5849fe879ee2 (Dec. 9, 01:11:58, "Merge 2026-12-03-cc-wenjian-1961-04"), at `inbox/merged/`. This is the version that was merged.
- The audited patch first appears at 640c630d8376bad2aec9be6f4c744069608607e7 (Dec. 9, 01:08:35, "WIP: audits in progress"). It is the same there as at the merge, so 640c630d already held the finished audit. The merge moved the file without changing it, and it has not changed since.
- It holds 117 ops: 90 adds, 12 cites, 11 add-words, 2 edits, 1 check, 1 `names` op. This is the count the audit's note gives.

## The audit's note

- `notes/leftovers/cc-wenjian-1961-04-audit.md`, finished at 914bc8cd7a8522526470222937671d9a0f0e05d3 (Dec. 9, 01:09:25, "Audit of the Center's documents of April 1961 (vol. 36): note completed"). The Sonnet auditor must not see it.

## Other files the brief names

- The reader's note `notes/leftovers/cc-wenjian-1961-04.md` has not changed since cb1369be.
- The tree now holds this patch's entries as the Opus audit left them.
