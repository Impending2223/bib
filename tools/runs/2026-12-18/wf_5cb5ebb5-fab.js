export const meta = {
  name: 'merge-audited-patches-dec-18',
  description: 'Merge the 30 audited patches of Dec. 17-18 one batch at a time (job agents under the merger steps), each batch checked by an Opus reviewer; then fixes and the checks',
  phases: [
    { title: 'Errors', detail: 'the check errors in the witness files and the register, first' },
    { title: 'Batches', detail: 'one batch at a time in the main checkout, committed and pushed' },
    { title: 'Review', detail: 'an Opus reviewer per batch, read-only' },
    { title: 'Fix', detail: 'the reviewers\' findings, then check, build, pages, links' },
  ],
}

const REPO = '/home/user/bib'
const BRANCH = 'claude/epic-meitner-egg2mr'
const TRAILER = '"Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" and "Claude-Session: https://claude.ai/code/session_01SkuBbkzmEsqVSxpoQJyeoA"'
const BATCHES = '/tmp/claude-0/s/572252386377/scratchpad/m2/batches.json'
const OTHERS = `nobody else edits lists/, sources/, works/, inbox/ or notes/ or commits in ${REPO} while you work, except the batch before or after yours in this lane (one at a time); the "Model trials" and "Workflow efficiency trials" sessions work in their own clones (FRUS Feb.-Sept. 1961; leave notes/frus-reading/1961-09-*.tsv and 1961-03-*.tsv alone); the thread-filing TSVs in notes/threads/new/ and the place TSVs in notes/places/ wait to be applied after this lane: do not apply or edit them`

const REPORT = {
  type: 'object',
  properties: {
    done: { type: 'string', description: 'per patch: merged (entries added, changed), conflicts and duplicates and how each was settled; or left and why' },
    commits: { type: 'array', items: { type: 'string' } },
    left: { type: 'string', description: 'what is left, questions for the owner, others\' errors seen' },
    check: { type: 'string', description: 'last line of ./bib check' },
  },
  required: ['done', 'commits', 'left', 'check'],
}
const FIND = {
  type: 'object',
  properties: {
    findings: { type: 'array', items: { type: 'object', properties: {
      unit: { type: 'string' }, ids: { type: 'string' }, fault: { type: 'string' }, fix: { type: 'string' }, severity: { type: 'string', enum: ['error', 'should-fix', 'minor'] } },
      required: ['unit', 'fault', 'fix', 'severity'] } },
    summary: { type: 'string' },
  },
  required: ['findings', 'summary'],
}

const batches = args
const done = []
const reviews = []

phase('Errors')
const e0 = await agent(`Your role brief is rules/briefs/job.md in ${REPO}: read it first and follow it. Your assignment, in the brief's fixed form:

- The job: in ${REPO} on branch ${BRANCH}, bring ./bib check to 0 errors before tonight's merges. Its errors (run it in the background; it takes about 10 minutes) are in the readers' unmerged witness files inbox/witnesses/2026-12-17-*.yaml (a kind, open or made value outside the allowed lists in tools/bib/witnesses.py; a repeated id) and in sources/people.yaml (the key david-langue, which check says should be david-kangue). For each witness value, set the allowed value that means what the reader wrote, judging from the row and its source; where none fits, say so in your report and do not invent a list entry. A repeated id: if the two rows are one witness, keep one row with both edges; if two, give the second a fresh id and change its references in the same patch. For the register key: rename it and every tag and reference that uses it (./bib find, grep), unless a row under the right key already exists, then fold. Commit (only the files you changed, by path) with the trailer lines ${TRAILER}, and push to origin ${BRANCH}.
- Inputs: ./bib check's output; the witness files; sources/people.yaml; notes/guide/reading.md, "Witnesses".
- Output: the edits, one commit, pushed.
- Others at work: ${OTHERS}

Return your report in the structured output.`, { agentType: 'lean', label: 'errors', phase: 'Errors', model: 'sonnet', schema: REPORT })
done.push({ batch: 0, patches: 'the check errors', report: e0 })

for (let i = 0; i < batches.length; i++) {
  const b = batches[i]
  const list = b.map(u => `${u.patch} (audit note: ${u.audit}${u.witnesses ? `; witnesses: ${u.witnesses}` : ''})`).join('; ')
  const r = await agent(`Your role brief is rules/briefs/job.md in ${REPO}: read it first and follow it. Your assignment, in the brief's fixed form:

- The job: merge these audited patches into the calendar, in this order, in ${REPO} on branch ${BRANCH}, doing for each what rules/briefs/merger.md, "The work", says (read that brief and its "Read first" too): ${list}. For each patch: ./bib patch-check to 0 errors (a stale edit base: rebase the edit on the entry's current text, keeping both; tools/threeway.py helps); python3 tools/daybook/leaveouts.py on the run's notes; check the rows the run added to sources/people.yaml (a duplicate of an existing key is folded into it); merge under the tree lock (tools/withlock.sh ./bib merge --auto PATCH); settle every conflict and flagged duplicate the merge wrote (./bib conflicts; resolve, combine) by the rules, never by dropping a cite or a sentence another run wrote; do what the audit note's lines for the merger say; fold the run's witnesses (tools/witnesses/fold.py; notes/guide/reading.md, "Witnesses"); copy the run's leads into notes/leads.md and its press lines into notes/press.md. A patch empty of ops is archived as the merge archives a patch. When the batch is done: ./bib check to 0 errors (in the background; it takes about 10 minutes), then commit only the files you changed, by path (run ./bib rules first if you touched rules/ or work/), with the trailer lines ${TRAILER}, and push to origin ${BRANCH}. Do not build.
- Inputs: the patches, their audit notes and run notes, their witness files; ${BATCHES} lists every batch of tonight's lane (yours is batch ${i + 1}).
- Output: the merges, one commit for the batch, pushed.
- Others at work: ${OTHERS}

Return your report in the structured output.`, { agentType: 'lean', label: `batch-${i + 1}`, phase: 'Batches', model: 'sonnet', schema: REPORT })
  done.push({ batch: i + 1, patches: b.map(u => u.patch).join(', '), report: r })
  reviews.push(agent(`Review, adversarially and read-only, batch ${i + 1} of tonight's merges in ${REPO} on ${BRANCH}: its commits ${JSON.stringify((r && r.commits) || [])} (git show each). The patches it merged: ${list}. Its report: ${JSON.stringify(r)}. Read rules/content.md whole and rules/briefs/merger.md. For each patch: did every op land as the audited patch wrote it (compare the patch in inbox/merged/ with the entries, ./bib show)? Were the conflicts and flagged duplicates settled by the rules: lost text or cites, combines of distinct acts or a duplicate kept apart (C7), follows pointing the wrong way, ids wrong, people rows that duplicate a key, witnesses folded twice or lost, the audit note's lines for the merger left undone, leads and press lines not copied? Where a judgment rests on a source's page, look at the page. Try to refute each fault before you report it; report only those that survive, with entry ids. Do not edit or commit anything; the next batch may be committing in the same checkout.`,
    { agentType: 'lean', label: `review-${i + 1}`, phase: 'Review', model: 'opus', schema: FIND }).catch(e => ({ findings: [], summary: 'review failed: ' + e.message })))
}
const found = (await Promise.all(reviews)).map((v, i) => ({ batch: i + 1, ...(v || { findings: [], summary: 'no review' }) }))
const findings = found.flatMap(f => (f.findings || []).filter(x => x.severity !== 'minor').map(x => ({ batch: f.batch, ...x })))

phase('Fix')
const fix = await agent(`Your role brief is rules/briefs/job.md in ${REPO}: read it first and follow it. Your assignment, in the brief's fixed form:

- The job: in ${REPO} on ${BRANCH}, (1) fix each of the reviewers' findings below (errors and should-fix) on tonight's merges; for any you judge wrong after looking at the entries and pages, say why in your report. (2) Then: ./bib check (0 errors); the full ./bib build (in the background, poll for its end); ./bib pages (a page over budget: ./bib pages --plan, then build again); ./bib links. (3) Commit only the files you changed, by path, with the trailer lines ${TRAILER}, and push to origin ${BRANCH}. Do not make a pull request. Report each check as passed or failed, with its last line.
- Inputs: the findings (JSON): ${JSON.stringify(findings)}; the batches' reports: ${JSON.stringify(done.map(d => ({ batch: d.batch, left: d.report && d.report.left })))}
- Output: commits on ${BRANCH}, pushed.
- Others at work: ${OTHERS}

Return your report in the structured output.`, { agentType: 'lean', label: 'fix-and-checks', phase: 'Fix', model: 'opus', schema: REPORT })

return { done, found, fix }
