export const meta = {
  name: 'merger-lane-e1',
  description: 'After the scripts workflow ends: the scheduled non-reading follow-ups (rebases, merger steps, cards, people rows) in serial batches, each checked by an Opus reviewer; then fixes and the checks',
  phases: [
    { title: 'Batches', detail: 'one batch at a time in the main checkout, committed and pushed' },
    { title: 'Review', detail: 'an Opus reviewer per batch, read-only' },
    { title: 'Fix', detail: 'the reviewers\' findings, then check, build, pages, links' },
  ],
}

const REPO = '/home/user/bib'
const BRANCH = 'claude/epic-meitner-egg2mr'
const SCRIPTS_JOURNAL = '/root/.claude/projects/-home-user-bib/cd66751a-640f-5bed-bfe1-dba73b83a3af/subagents/workflows/wf_b579255b-cb0/journal.jsonl'
const TRAILER = '"Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" and "Claude-Session: https://claude.ai/code/session_01SkuBbkzmEsqVSxpoQJyeoA"'
const UNITS = '/tmp/claude-0/s/572252386377/scratchpad/e1-units.json'
const OTHERS = `readers write their own patches in inbox/2026-12-17-*.yaml and their book-check notes (never lists/); filing jobs write notes/threads/new/, notes/places/ and notes/names/ TSVs; nobody else edits lists/ or commits in ${REPO} while you work; the "Model trials" and "Workflow efficiency trials" sessions work in their own clones (FRUS Feb.-Sept. 1961; leave notes/frus-reading/1961-09-*.tsv and 1961-03-*.tsv alone)`

const REPORT = {
  type: 'object',
  properties: {
    done: { type: 'string', description: 'per unit: done, or left and why' },
    commits: { type: 'array', items: { type: 'string' } },
    left: { type: 'string', description: 'units left, questions for the owner, others\' errors seen' },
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
const reviews = []
const done = []
for (let i = 0; i < batches.length; i++) {
  const b = batches[i]
  const ids = b.join(', ')
  const r = await agent(`Your role brief is rules/briefs/job.md in ${REPO}: read it first and follow it. Your assignment, in the brief's fixed form:

- The job: carry out these follow-up units, in order, in ${REPO} on branch ${BRANCH}. Each unit's text says what to do; where it says to merge a patch, merge it under the tree lock (tools/withlock.sh ./bib merge --auto PATCH) after ./bib patch-check gives 0 errors, and settle what the merge writes (rules/briefs/merger.md, "The work"). New entries: id from ./bib new-id, claimed in the ledger. Where a unit needs a judgment from a source, look at the page and cite it; where the page cannot be had, leave the unit and say so. A unit whose dependency is not met, or that you find already done, is left with a line in your report. Strike each finished step in notes/leftovers/merge-followups-2026-12.md or the audit note that lists it. When the batch is done: ./bib check to 0 errors, then commit (run ./bib rules first if you touched rules/ or work/), with the trailer lines ${TRAILER}, and push to origin ${BRANCH}. Do not build. The units: ${ids}; their full texts are in ${UNITS} (a JSON list of batches, each a list of units with id, kind, size, what, entries, depends_on, notes and sometimes also): read each unit's whole text there.
- Inputs: the units' own files and notes; notes/leftovers/merge-followups-2026-12.md; rules/content.md.
- Output: the edits, one commit for the batch, pushed.
- Others at work: ${OTHERS}

Return your report in the structured output.`, { agentType: 'lean', label: `batch-${i + 1}`, phase: 'Batches', model: 'sonnet', schema: REPORT })
  done.push({ batch: i + 1, ids, report: r })
  // the review of this batch runs while the next batch works
  reviews.push(agent(`Review, adversarially and read-only, batch ${i + 1} of tonight's follow-up units in ${REPO} on ${BRANCH}: its commits ${JSON.stringify((r && r.commits) || [])} (git show each). The units it was given: ${ids} (their full texts in ${UNITS}). Its report: ${JSON.stringify(r)}. For each unit: was it done as its text and rules/content.md (read it whole) require? Check every changed entry with ./bib show and the diff: lost text or cites, wrong ids, combines of distinct acts or splits of one act (C7), follows pointing the wrong way, people rows that duplicate a key, cards that duplicate a card (./bib works), anything a unit's text did not ask for. Where the unit rests on a source's page, look at the page. A unit reported as left: was leaving it right? Try to refute each fault before you report it; report only those that survive, with entry ids. Do not edit or commit anything; later batches may be committing in the same checkout.`,
    { label: `review-${i + 1}`, phase: 'Review', model: 'opus', schema: FIND }).catch(e => ({ findings: [], summary: 'review failed: ' + e.message })))
}
const found = (await Promise.all(reviews)).map((v, i) => ({ batch: i + 1, ...(v || { findings: [], summary: 'no review' }) }))
const findings = found.flatMap(f => (f.findings || []).filter(x => x.severity !== 'minor').map(x => ({ batch: f.batch, ...x })))

phase('Fix')
const fix = await agent(`Your role brief is rules/briefs/job.md in ${REPO}: read it first and follow it. Your assignment, in the brief's fixed form:

- The job: in ${REPO} on ${BRANCH}, (1) fix each of the reviewers' findings below (errors and should-fix) on tonight's follow-up batches; for any you judge wrong after looking at the entries and pages, say why in your report. (2) Then: ./bib check (0 errors); the full ./bib build (in the background, poll for its end); ./bib pages (a page over budget: ./bib pages --plan, then build again); ./bib links. (3) Commit with the trailer lines ${TRAILER} and push to origin ${BRANCH}. Do not make a pull request. Report each check as passed or failed, with its last line.
- Inputs: the findings (JSON): ${JSON.stringify(findings)}; the batches' reports: ${JSON.stringify(done.map(d => ({ batch: d.batch, left: d.report && d.report.left })))}
- Output: commits on ${BRANCH}, pushed.
- Others at work: ${OTHERS}

Return your report in the structured output.`, { agentType: 'lean', label: 'fix-and-checks', phase: 'Fix', model: 'opus', schema: REPORT })

return { done, found, fix }
