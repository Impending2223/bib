export const meta = {
  name: 'readings-e2',
  description: 'The held readings of Dec. 16 (not big, new): wait for the scripts data lane, then a Sonnet reader and an Opus audit per run; patches left in inbox/',
  phases: [
    { title: 'Read', detail: 'Sonnet reader per run' },
    { title: 'Audit', detail: 'Opus audit per run' },
  ],
}

const REPO = '/home/user/bib'
const JOURNAL = '/root/.claude/projects/-home-user-bib/cd66751a-640f-5bed-bfe1-dba73b83a3af/subagents/workflows/wf_b579255b-cb0/journal.jsonl'
const ALWAYS = 'the "Model trials" and "Workflow efficiency trials" sessions read FRUS Feb.-Sept. 1961 in their own clones (leave those documents to them); a merger lane commits follow-up fixes on claude/epic-meitner-egg2mr in this checkout, one batch at a time (re-read a base just before you write the op that needs it); other readers write their own patches in inbox/ at the same time'

const REPORT = {
  type: 'object',
  properties: {
    report: { type: 'string', description: 'the report the brief asks for' },
    patch: { type: 'string' },
    note: { type: 'string', description: 'the book-check file (reader) or audit note (auditor) path' },
    patch_check: { type: 'string', description: 'the last line of ./bib patch-check on the patch' },
    unread: { type: 'string', description: 'pages or items left unread, with why' },
  },
  required: ['report', 'patch', 'note', 'patch_check', 'unread'],
}


const chains = args
const out = await parallel(chains.map(chain => async () => {
  const res = []
  for (const r of chain) {
    const others = [...(r.others || []), ALWAYS].join('; ')
    const read = await agent(`Your role brief is rules/briefs/reader.md in ${REPO}: read it first and follow it. Your assignment, in the brief's fixed form:

- Sources: ${r.sources}
- Patch: ${r.patch}, with the line "by: Claude (Sonnet), reader, Dec. 17, 2026".
- Others at work: ${others}

Return your report in the structured output.`, { agentType: 'lean', label: `read:${r.id}`, phase: 'Read', model: 'sonnet', schema: REPORT })
    const audit = await agent(`Your role brief is rules/briefs/auditor.md in ${REPO}: read it first and follow it. Your assignment, in the brief's fixed form:

- Patch: ${read.patch || r.patch}, and the reader's book-check file ${read.note}. The reader's report: ${read.report} Left unread: ${read.unread}
- Sources: ${r.sources}
- Others at work: ${others}

Return your report in the structured output (patch = the mended patch, note = your audit note).`, { agentType: 'lean', label: `audit:${r.id}`, phase: 'Audit', model: 'opus', schema: REPORT })
    res.push({ id: r.id, read, audit })
  }
  return res
}))
return out.flat()
