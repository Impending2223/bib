# The audit trial: the samples

The samples for the trial of Sonnet audits against Opus audits (`notes/proposals/audit-model-trial.md`; ruling 138). Each sample's directory holds the reader's patch as the Sonnet reader handed it in (`reader.yaml`), the Opus auditor's brief word for word (`audit-brief.md`), the patch as the Opus audit left it and as it was merged (`opus-final.yaml`), and the commits used and why (`source.md`). All files were taken from git with `git show`.

## The four samples

| Sample | Reading | Reader's patch from | Opus audit's patch from | Brief from | Opus audit's note |
|---|---|---|---|---|---|
| 1 | FRUS, December 1960, list 3 | 5aea143f (same file as 86ffd7ae) | f2bc460f, the merge (last changed at e644bcf0) | 5aea143f | `notes/leftovers/frus-1960-12-3-audit.md` |
| 2 | The Center's documents, March 1961 | bed1c34b | 2f8c4c71, the merge | bed1c34b | `notes/leftovers/cc-wenjian-1961-03-audit.md` |
| 3 | *Cankao xiaoxi*, Jan. 14, 1960 | 8aa7a7ce | 2be7bc80, the merge (first at daf5cc60) | 9c6dd3e4 | `notes/nyt/audit-cn-press-19600114.md` |
| 4 | The Center's documents, April 1961 | cb1369be | 65665f16, the merge (first at 640c630d) | 5ab22c55 | `notes/leftovers/cc-wenjian-1961-04-audit.md` |

Each audit's note gives the count of ops in the reader's patch and in the patch after the audit. For every sample, `reader.yaml` and `opus-final.yaml` hold exactly the counts the note gives. Spot checks of the mends the notes list (samples 2 and 3) find them in `opus-final.yaml` and not in `reader.yaml`.

Sample 3 also holds `reader-dating.tsv`, the reader's dating rows as the reader left them. The Opus audit changed the dating rows in place, and the brief tells the auditor to read them.

## What is doubtful

- No sample's reader state is mixed with an audit's edits, as far as git shows. In samples 1 and 4 the audit's first edits were swept into commits labelled for other work (87eda4d5, "Dec. list 4 audit", holds the list 3 audit in progress; 640c630d, "WIP: audits in progress", holds the finished April audit). In both, the reader's state is the last one before those commits, and nothing changed the file between the reader's commit and them.
- Sample 1: 86ffd7ae is a work-in-progress commit, but it is the reader's last change. The reader's report commit, 5aea143f, came 78 seconds later and holds the same file.
- Sample 2: no commit holds the audited patch before the merge, so the audit's work can be seen only whole, in the merge commit.
- Sample 3: between the first commit of the file (de627317) and the reader's commit (8aa7a7ce), four `follows` links and some phrases in the notes came out. The reader's note explains the `follows` links, so these are taken as the reader's own last changes. If the session made them instead, they were still made before the audit.
- Sample 3: the brief does not fit the patch. Its counts (17 new entries, 7 cites, 1 variant, 1 check), its points on *Renmin ribao*, and its branch name come from an earlier reading of both papers. Its last paragraph limits the audit to *Cankao xiaoxi*. The Opus auditor got this same brief and said in its note that the counts did not match. The Sonnet auditor gets the same brief, so the two arms are alike.
- Sample 3's commits are behind the shallow edge of this clone's branch. `git log` on the branch does not list them; `git log main` and `git show` reach them.
- Sample 4: the proposal calls it live, with the Sonnet audit to run beside the Opus audit. The Opus audit has since finished and been merged (65665f16, Dec. 9). So sample 4 now runs like the other three.
- Sample 4's minutes: the audit's note says it finished "about 01:30 UTC" on Dec. 9, but the finished patch is in a commit of 01:08 UTC and the note in one of 01:09 UTC. The note's own time may be wrong. It also says it cannot tell its tokens. The Opus side's cost for this sample is uncertain.
- The tree has moved on. Every patch named here is now merged, so the calendar holds each sample's entries as the Opus audit left them. A Sonnet auditor checking for duplicates in the tree will find the patch's own entries there, already audited. The other open patches, the ledger claims and the tree entries each brief names are also in their later state.
- The briefs name the patch's path in `inbox/` and the note to write, which is the path of the Opus audit's own note. The trial runs on a copy outside `inbox/`, and the Sonnet auditor must not see the Opus note. So the trial's runner has to say where the copy is and where to write the note, beside the brief, without changing the brief's words.
- The reader's brief and CLAUDE.md have changed a little since the audits. `notes/briefs/reader.md` gained one sentence (a list of words that are not grounds to pass an item over) after sample 3's audit; it is the same now as at samples 1, 2 and 4. CLAUDE.md changed one line (the rule that advice never sets a work aside as of less use) after samples 1–3. The Sonnet auditor will read the current versions.
