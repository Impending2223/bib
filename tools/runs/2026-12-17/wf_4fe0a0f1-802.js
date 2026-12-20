export const meta = {
  name: 'filing-e3',
  description: 'Filing passes over listed entries (threads, Cambodia, places by eye, names Check notes): a first pass per slice, the unsure rows to a stronger model, an Opus audit; decisions written as files, nothing applied',
  phases: [
    { title: 'File', detail: 'first pass per slice' },
    { title: 'Unsure', detail: 'the rows the first pass was unsure of' },
    { title: 'Audit', detail: 'Opus audit per slice' },
  ],
}

const REPO = '/home/user/bib'
const JOURNAL = '/root/.claude/projects/-home-user-bib/cd66751a-640f-5bed-bfe1-dba73b83a3af/subagents/workflows/wf_b579255b-cb0/journal.jsonl'
const OWNER = 'rules/owner-words/2026-12.md'
const OTHERS = `other slices of the same list are filed by other agents at the same time, each into its own files; readers write patches in inbox/2026-12-17-*.yaml; nobody applies or commits these files tonight (the session applies them later, by script, alone)`

const RES = {
  type: 'object',
  properties: {
    out: { type: 'string', description: 'the file(s) written' },
    rows: { type: 'number', description: 'rows written' },
    unsure: { type: 'number', description: 'rows left unsure (0 after the unsure pass)' },
    unsure_file: { type: 'string', description: 'path of the unsure rows, if any' },
    health: { type: 'number', description: 'threads only: rows marked as fitting a China: health thread' },
    report: { type: 'string', description: 'the report the brief asks for' },
  },
  required: ['out', 'rows', 'unsure', 'report'],
}

const KIND = {
  threads: {
    first: 'haiku', unsure: 'sonnet',
    job: (s) => `File the entries of your slice by thread. Your slice: data rows ${s.from} to ${s.to} (not counting the header) of ${s.src}. ${s.what} For each row read the entry whole with ./bib show ID (its line, note, tags, thread and also:). Thread slugs: lists/cal/th.yaml (./bib outline cal shows the tree). The owner's words: ${OWNER}, the section of Dec. 16 "notes first drafted for the old session" ("# threads" and the answers "Threads, 1 of 8" to "8 of 8" and "a first cut"); the regional re-filing: notes/proposals/regional-threads-2026-11-28.md; the rebuild's STYLE: the head of tools/threads/rebuild.py. Write ${s.out} (tab-separated, header "id\tprimary\talso\tbasis"): one row for every row of your slice, primary = the entry's thread as it should be, also = its whole also: list as it should be (comma-separated, no spaces; never the primary), basis = a few words why. Where the entry is about health, disease, medicine, hospitals or public health in China, begin basis with "health:" (the owner will decide a "China: health" thread from the count). A row you are not sure of: write it as best you can, and also copy it to ${s.out.replace('.tsv', '-unsure.tsv')} with a fifth column "doubt" saying what you are unsure of. Check by script that every slug is in th.yaml and every id of your slice has one row. Do not run tools/threads/apply_new.py (it needs the audit file, which the audit writes).`,
    unsureJob: (s, r) => `Settle the rows the first filer was unsure of: ${r.unsure_file} (column "doubt"). Read each entry whole (./bib show ID) and its row in ${s.out}; decide its primary and also: by the same rules (the owner's words: ${OWNER}, Dec. 16 "# threads" and its answers; notes/proposals/regional-threads-2026-11-28.md; tools/threads/rebuild.py's STYLE); write your decision into ${s.out} in place of the row, basis beginning "settled:". Rows you still cannot settle: keep the first filer's row and list them in your report for the owner. Then delete ${r.unsure_file}.`,
    audit: (s) => `Audit ${s.out}, the threads filing of data rows ${s.from}-${s.to} of ${s.src}. ${s.what} Read the owner's words (${OWNER}, Dec. 16 "# threads" and its answers), notes/proposals/regional-threads-2026-11-28.md and tools/threads/rebuild.py's STYLE. By script over the whole TSV: one row per id of the slice, every slug in lists/cal/th.yaml, no also: holding the primary, no thread put beside its own parent or child. By eye: every row whose basis begins "settled:", and a sample of one row in five (a fixed seed; name it), each read whole with ./bib show; all rows if you find two faults in the sample. Mend the TSV in place. Write ${s.out.replace('.tsv', '-audit.md')} (the file tools/threads/apply_new.py requires): what you read, the checks and their results, faults by kind with counts, rows changed, and the count of rows whose basis begins "health:". Then run python3 tools/threads/apply_new.py --dry-run ${s.out} and give its last lines. Do not apply.`,
  },
  places: {
    first: 'haiku', unsure: 'sonnet',
    job: (s) => `The places eye pass. Your slice: data rows ${s.from} to ${s.to} (not counting the header) of notes/places/about-exempt-2026-12-16.tsv (columns id, name, tag, why, words). The script left these names untagged because the name may not be the place (a word of the language, a person's name, a government named by its capital, a quotation). For each row decide by eye, reading the words and, where they leave it in doubt, the entry (./bib show ID), whether the name in that entry means the place: if yes, the entry should take the tag in the row (an "about" tag: the entry is about or names the place). Read notes/guide/places.md, "About", first, and the head of tools/places/about.py (STYLE). Write ${s.out} (tab-separated, header "id\tname\ttag\tdecision\tbasis"): one row per row of your slice, decision "yes" or "no", basis a few words. A row you are not sure of: decide as best you can and copy it to ${s.out.replace('.tsv', '-unsure.tsv')} with a sixth column "doubt". Change no entry.`,
    unsureJob: (s, r) => `Settle the places rows the first pass was unsure of: ${r.unsure_file} (column "doubt"). Read notes/guide/places.md, "About"; read each entry (./bib show ID); write your decision into ${s.out} in place of the row, basis beginning "settled:". Rows you still cannot settle: decision "no", basis "unsure: ..." and list them in your report. Then delete ${r.unsure_file}. Change no entry.`,
    audit: (s) => `Audit ${s.out}, the places eye pass over data rows ${s.from}-${s.to} of notes/places/about-exempt-2026-12-16.tsv. Read notes/guide/places.md, "About", and tools/places/about.py's STYLE. By script: one row per row of the slice, decision yes/no only, the tag as in the input. By eye: every row whose basis begins "settled:", and one row in five (fixed seed; name it); all rows of a name if you find two faults on that name. Mend the TSV in place. Write ${s.out.replace('.tsv', '-audit.md')}: what you read, faults by kind with counts, rows changed, yes and no counts. Change no entry.`,
  },
  names: {
    first: 'sonnet', unsure: 'opus',
    job: (s) => `Settle the Check notes on names. Your slice: data rows ${s.from} to ${s.to} (not counting the header) of notes/names/check-notes-names.tsv (columns id, check, characters, tags, language and nation). Each row is an entry whose note holds a Check on a name (a romanization, a given name, a person's identity). Read rules/content.md whole first (C12, C13 on names and characters), then notes/guide/names.md ("The names table" and what it says of Check notes) and notes/guide/entries.md, "Characters". For each row: read the entry (./bib show ID); where the characters, the names table (sources/name-table.tsv), the register (sources/people.yaml) or the page the entry cites settle the Check, write the fix as an op of the patch ${s.out} (edit with base: the rev ./bib show prints; tag ops for name: tags), dropping the Check only where it is settled; where nothing at hand settles it, leave it and say why in one line of ${s.out.replace('.yaml', '-left.tsv')} (id, reason). Never guess a reading. Patch form: notes/guide/changing.md. The patch's by: line: "by: Claude (Sonnet), names Check notes, Dec. 17, 2026". Run ./bib patch-check ${s.out} until 0 errors. Rows you are unsure of go to ${s.out.replace('.yaml', '-unsure.tsv')} (id, doubt) and not into the patch.`,
    unsureJob: (s, r) => `Settle the names Check rows the first reader was unsure of: ${r.unsure_file} (id, doubt). Read rules/content.md (C12, C13), notes/guide/names.md and notes/guide/entries.md "Characters". For each, add the op to ${s.out} where the characters, the names table, the register or the cited page settle it (base: from ./bib show); else a line in ${s.out.replace('.yaml', '-left.tsv')}. Never guess a reading. ./bib patch-check ${s.out} to 0 errors. Then delete ${r.unsure_file}.`,
    audit: (s) => `Audit the patch ${s.out}, which settles Check notes on names for data rows ${s.from}-${s.to} of notes/names/check-notes-names.tsv, and its left-list ${s.out.replace('.yaml', '-left.tsv')}. Read rules/content.md whole, notes/guide/names.md and notes/guide/entries.md "Characters". Every op: does what is at hand (the characters, sources/name-table.tsv, sources/people.yaml, the cited page) bear out the fix? A reading guessed, a Check dropped while unsettled, a name tag on the wrong person, text lost: mend the op or strike it. A sample of one left row in five: could it have been settled? Mend the patch in place; ./bib patch-check to 0 errors; its by: line adds "audited by Claude (Opus)". Write notes/names/audit-${s.out.split('/').pop().replace('.yaml', '.md')}: ops checked, faults by kind with counts.`,
  },
}


function brief(job, inputs, output) {
  return `Your role brief is rules/briefs/job.md in ${REPO}: read it first and follow it. Your assignment, in the brief's fixed form:

- The job: ${job}
- Inputs: ${inputs}
- Output: ${output}
- Others at work: ${OTHERS}

Return your report in the structured output.`
}

const TF = "Each row is an entry the rebuild script could not file (columns id, thread, also, proposed, why, line; proposed is the script's guess: a slug, 'stays', or '?'). Choose its primary thread and also: list: a China subthread (agriculture: pigs, agriculture: irrigation, forests, timber, lumber, shipping, industry: ...) only where that is the entry's matter; Europe and the alliance only for NATO and the other security arrangements with non-Bloc European states to which the U.S. is a party (the owner, Dec. 16), else the nation's thread (Britain, France, West Germany, Turkey and the other nations' threads); an entry on a Communist party of a noncommunist state files under the nation's thread, with communist-parties-abroad in also:; the Turkish coup's entries outside April-June 1960: Turkey or Turkey: 1960 coup by their matter."
for (const s of args.slices) if (!s.what && s.name.startsWith('file-')) s.what = TF
const res = await pipeline(args.slices,
  (s) => { const K = KIND[s.kind]; return agent(brief(K.job(s), `${s.src}, rows ${s.from}-${s.to}; the entries by ./bib show.`, s.out), { agentType: 'lean', label: `file:${s.name}`, phase: 'File', model: K.first, schema: RES }) },
  async (r, s) => {
    const K = KIND[s.kind]
    if (r && r.unsure > 0 && r.unsure_file) {
      const u = await agent(brief(K.unsureJob(s, r), r.unsure_file + '; ' + s.out, s.out), { agentType: 'lean', label: `unsure:${s.name}`, phase: 'Unsure', model: K.unsure, schema: RES })
      return { first: r, unsure: u }
    }
    return { first: r, unsure: null }
  },
  async (prev, s) => {
    const K = KIND[s.kind]
    const a = await agent(brief(K.audit(s), `${s.out}; the first pass's report: ${JSON.stringify(prev.first)}; the unsure pass's: ${JSON.stringify(prev.unsure)}`, `${s.out} mended, and the audit note`), { agentType: 'lean', label: `audit:${s.name}`, phase: 'Audit', model: 'opus', schema: RES })
    return { name: s.name, ...prev, audit: a }
  })
return res
