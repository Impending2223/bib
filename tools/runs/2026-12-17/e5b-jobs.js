export const meta = {
  name: 'jobs-e5b',
  description: 'The rest of the jobs lane: the Opus check of the Dec. 9-17 Drive inventory and the plan rows, then the small readings (Feb. 15, 1961; ruling 110 Italy, Yugoslavia, Thailand; the Drive colophons), each read by Sonnet and audited by Opus',
  phases: [
    { title: 'Jobs', detail: 'inventory check, plan rows' },
    { title: 'Read', detail: 'Sonnet readers' },
    { title: 'Audit', detail: 'Opus audits' },
  ],
}

const REPO = '/home/user/bib'
const ARGS = '/tmp/claude-0/s/572252386377/scratchpad/e5b-args.json'
const OTHERS = 'readers write patches in inbox/2026-12-17-*.yaml; filing agents write notes/threads/new/f17-*, notes/places/eye-2026-12-17-* and inbox/2026-12-17-names-checks-*; a merger lane commits follow-up fixes in this checkout one batch at a time (some make cards: re-read a works/ file just before you edit it). Do not commit or push: the session commits your files.'
const REPORT = {
  type: 'object',
  properties: {
    report: { type: 'string' },
    files: { type: 'array', items: { type: 'string' } },
    left: { type: 'string', description: 'what is left, and questions for the owner' },
    patch: { type: 'string' }, note: { type: 'string' }, patch_check: { type: 'string' },
  },
  required: ['report', 'files', 'left'],
}
function job(j, inputs, output) {
  return `Your role brief is rules/briefs/job.md in ${REPO}: read it first and follow it. Your assignment, in the brief's fixed form:

- The job: ${j}
- Inputs: ${inputs}
- Output: ${output}
- Others at work: ${OTHERS}

Return your report in the structured output.`
}
const ROTHERS = 'other readers write their own patches in inbox/2026-12-17-*.yaml; a merger lane commits follow-up fixes one batch at a time in this checkout; the "Model trials" and "Workflow efficiency trials" sessions read FRUS in their own clones; re-read a base just before you write the op that needs it.'
async function readAndAudit(name, sources, patch) {
  const r = await agent(`Your role brief is rules/briefs/reader.md in ${REPO}: read it first and follow it. Your assignment, in the brief's fixed form:

- Sources: ${sources}
- Patch: ${patch}, with the line "by: Claude (Sonnet), reader, Dec. 17, 2026".
- Others at work: ${ROTHERS}

Return your report in the structured output (patch, note = your book-check file, patch_check = the last line of ./bib patch-check, left = pages or items left unread and why).`, { agentType: 'lean', label: `read:${name}`, phase: 'Read', model: 'sonnet', schema: REPORT })
  const a = await agent(`Your role brief is rules/briefs/auditor.md in ${REPO}: read it first and follow it. Your assignment, in the brief's fixed form:

- Patch: ${patch}, and the reader's book-check file ${r && r.note}. The reader's report: ${JSON.stringify(r)}
- Sources: ${sources}
- Others at work: ${ROTHERS}

Return your report in the structured output (patch = the mended patch, note = your audit note, patch_check = the last line of ./bib patch-check).`, { agentType: 'lean', label: `audit:${name}`, phase: 'Audit', model: 'opus', schema: REPORT })
  return { name, read: r, audit: a }
}

const lanes = await parallel([
  async () => {
    const chk = await agent(job(`Check, as archive/briefs/drive-inventory-check.md asks, the inventory made tonight of the Drive files of Dec. 9-17 (its report is the "inv" key of ${ARGS}): a sample of rows against the Drive copies (title page, copyright page), every new card against ./bib works for duplicates, the same-title pairs. Mend the rows and cards in place; add your findings to the owner's note, notes/proposals/drive-additions-2026-12-17.md.`,
      `notes/drive-inventory.tsv, notes/drive-cards.tsv, the new cards in works/, the Drive, ${ARGS}.`, 'mended rows and cards; findings in the owner\'s note.'), { agentType: 'lean', label: 'b12-check', phase: 'Jobs', model: 'opus', schema: REPORT })
    const plan = await agent(job(`Add rows to notes/proposals/drive-reading-plan.tsv (last changed Nov. 27) for the Dec. 1 and Dec. 8 additions and the Dec. 9-17 works just inventoried, in the table's own form (its header; archive/briefs/drive-plan-rows.md). Rows only: queue no batch (the approved "Drive reading plan" item owns the batches; each goes to the owner before it is queued).`,
      'notes/proposals/drive-reading-plan.tsv; notes/drive-inventory.tsv; notes/drive-cards.tsv; notes/proposals/drive-additions*.md; archive/briefs/drive-plan-rows.md.', 'rows in notes/proposals/drive-reading-plan.tsv.'), { agentType: 'lean', label: 'b12-plan-table', phase: 'Jobs', model: 'sonnet', schema: REPORT })
    const col = await readAndAudit('drive-colophons', `The Dec. 9 Drive check's "Left open" (notes/proposals/drive-additions.md): the title, copyright or colophon pages of zhongguo-gongchandang-xuanchuan-gongzuo, kirpichenko-razvedka, kornienko-kholodnaya-voina, yang-kuisong-...-jianguo-shi, junbao-neibu-xiaoxi, fengyu-rensheng-lu, yige-hongweibing-de-zibai (Drive ids in notes/drive-inventory.tsv and notes/drive-cards.tsv), nikita-sergeevich-khrushchev (DjVu: leave if it cannot be read); set each card (./bib works set) and correct the inventory rows.`, 'inbox/2026-12-17-drive-colophons.yaml')
    return { chk, plan, col }
  },
  async () => {
    const seasons = await agent(job(`Find in Endymion Wilkinson, Chinese History: A New Manual, the page that gives the days the seasons open under the Chinese reckoning (the 24 solar terms: lichun, lixia, liqiu, lidong), read it, and add it to notes/guide/entries.md, "Loose dates", as the authority to cite beside each Chinese season date (C6), with a card (./bib works) if it has none. The owner put a copy in the shared Drive folder on Dec. 16, evening (the old copy, id 1JBreH17a2Q3LUvtjoqksxvPgmmzWTqQo, is not shared by link): find the new copy by searching the Drive for "Wilkinson" and fetch it as notes/guide/reading-a-copy.md says. Cite the page you read (an EPUB: the chapter and section, as reading-a-copy.md says for EPUBs).`,
      'the Drive; ./bib works; rules/content.md C6; notes/guide/entries.md "Loose dates"; notes/guide/reading-a-copy.md.', 'notes/guide/entries.md; a card if needed.'), { agentType: 'lean', label: 'a3-seasons', phase: 'Jobs', model: 'sonnet', schema: REPORT })
    const feb = await readAndAudit('feb-1961-elsalvador', `Public Papers of the Presidents, Kennedy, 1961: the news conference of Feb. 15, 1961 (sources/ppp-text, or the American Presidency Project), for whether Kennedy made the El Salvador statement there (cal.1961-02-15.latin-america-3; cal.1961-02-15.congo).`, 'inbox/2026-12-17-feb-1961-elsalvador.yaml')
    const iy = await readAndAudit('b29-italy-yugoslavia', `Ruling 110's waiting items for Italy and Yugoslavia: the works, copies and pages in the "src" key of ${ARGS}, run "italy-yugoslavia-readings" (its "sources" and "entries"), and what its "left" says has no copy.`, 'inbox/2026-12-17-b29-italy-yugoslavia.yaml')
    const th = await readAndAudit('b29-thailand', `Ruling 110's waiting items for Thailand: the works, copies and pages in the "src" key of ${ARGS}, run "thailand-readings" (its "sources" and "entries").`, 'inbox/2026-12-17-b29-thailand.yaml')
    return { seasons, feb, iy, th }
  },
])
return lanes
