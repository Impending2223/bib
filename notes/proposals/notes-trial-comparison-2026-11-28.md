# The notes-pass trial: reading allowed against reading not allowed

**Withdrawn, Nov. 28, 2026, about 8:20 p.m.** The trial was not run as asked, and its figures do not answer the question. The two readers were not kept apart in fact: their copies lacked the briefs and the list, so both read them from the one shared checkout, where both briefs sat side by side. Their copies were also of an older tree. Reader A was allowed to read and hardly did, so reading was never tested. The two audits did not read to the same depth. The trial is being run again with these fixed (`notes/briefs/notes-trial-A2.md`, `-B2.md`). The text below is kept as it was.

The owner asked on Nov. 28, 2026: "Can we do two trials, blind to one another, to compare the 'fetching and reading allowed' to the 'fetching and reading disallowed' passes?" (ruling 96).

## How it was run

Both readers had the same list: the 134 entries of February 1960 whose cites hold a parenthetical of four words or more, each with the words the line lacks marked (`notes/notes-pass/rows-1960-02.tsv`). Both were Sonnet. Each worked in its own copy of the repository and could not see the other's files. Each got its own full Opus audit, also kept apart.

- Reader A was allowed to fetch and read any page of any cited work.
- Reader B was not allowed to read any copy. It worked from the entries, their notes and the list. Where it would have needed a page, it listed the entry instead.

Two things to know before the figures:

- **Reader A barely used its freedom.** It read one record, a FRUS telegram, and wrote one new entry from it. Everything else it wrote rests, like B's work, on what earlier readers' notes say of their pages. So the trial mostly compares two readers working from notes, one of which also made a single new entry from a page.
- **Both worked on an older copy of the calendar.** Their copies started from the tree as it stood at the last merge to the site (#239), not tonight's. The script's name tags for February were not in it, so each wrote name tags of its own (A 75, B 52). Before either patch is merged, it has to be checked again against the present tree.

## What each did

| | A (reading allowed) | B (tree only) |
|---|---|---|
| Ops the reader wrote | 171 | 163 |
| Words added to lines | 92, on 67 entries | 106, on 74 entries |
| New entries by the reader | 1 (Khrushchev receives Lodge, Feb. 8, from FRUS) | 1 (the trade unions' Xiangfang survey, Feb. 23) |
| Checks raised by the reader | 2 | 2 |
| Kept by the audit as written | 142 | 148 |
| Corrected by the audit | 21 | 13 |
| Struck by the audit | 8 | 2 |
| Added by the audit | 8, including 2 new entries | 12 |
| Errors of fact the audit found | 11 groups | 5, plus two already in the tree |
| Entries the audit says were missed | 7 | 5 |
| Tokens, reader | about 195,000 | about 238,000 |
| Tokens, audit | about 398,000 | about 310,000 |
| Tokens, both | about 593,000 | about 548,000 |

## What the audits found

**The common ground.** Most of what both readers wrote held up on the page. In both, the largest group of changes put Deng Xiaoping and Peng Zhen into the entries of Yang Shangkun's tour, where their own chronologies place them at the same stops. That includes your example, Feb. 11. Both audits found these right on the page, with a few corrections. A had six; B had Peng's three Wuhan items, which his chronology dates "Feb. 15, 16" together.

**The errors were of one kind in both.** Each reader sometimes wrote a little more than its note said. B wrote "the same flight", and turned a forecast into a record that the event happened. A quoted "negotiated" for the page's "negotiate", gave a stay in India as the whole trip, and dated a renaming too early. Both readers also folded into a line an act that should be an entry of its own. A's audit made two such entries: Macomber's remarks at a separate staff meeting on Feb. 26, and Yang Jisheng's account of deaths from hunger in Guizhou.

**Each found something the other did not.**
- A wrote the Lodge–Khrushchev meeting of Feb. 8 from the FRUS telegram. B listed it as needing that page.
- B wrote the trade unions' survey of Feb. 23 as a new entry, and a Check on the date of Russell's teams. A did neither.
- A raised a Check on two estimates' numbers that was wrong: the note was right, and the audit struck the Check. B's Check on the Symington question was also struck, because the line never says he asked it.
- Both audits found that Peng Zhen was with Deng on Hainan and at Zhanjiang, Jan. 29 to Feb. 4, which neither reader caught.

**The audits were not equally deep.** A's audit read every page A's work rests on. B's audit read the pages behind about three quarters of B's additions and held the rest to the notes. So some of the gap in strikes, 8 against 2, may come from the audits and not the readers.

## What this says about the methods

- Allowing the reader to read made little difference, because it hardly read. The value of reading came from the audits, which read the pages in both trials and found the errors.
- A reader working from the notes alone does most of the work well. About nine in ten of its ops held, or held with a small correction. What it gets wrong is writing past its note, and the audit catches that when it reads the page.
- What a notes-only reader cannot do is make an entry that needs a page. B listed eight of these; under method B, they would need a second, small reading.

## What it would cost

For February 1960 the two runs together came to about 550,000 to 600,000 tokens for 134 entries, or about 4,000 to 4,500 tokens an entry. The reader took about a third of that and the audit two thirds, because a full audit reads the pages.

The whole calendar has about 19,500 such entries. At this month's rate, the full pass would cost about 80 to 90 million tokens. That is three to four times my estimate in the proposal of Nov. 28 (`notes/proposals/notes-pass-comprehensive-2026-11-29.md`), which guessed at runs of 400 to 500 entries and did not count the audit's reading of pages.

## What I would do

Use method B for the readers, as it cost less and did as well: reader from the notes alone, entries that need a page listed. Add one small Sonnet step per batch that reads only the listed pages and writes those entries. Keep the full Opus audit, reading every page the changes rest on, as A's audit did. Tell the readers in the brief, plainly, not to write any word their note does not hold.

The rest is yours to choose:

- Which method, or another.
- Whether to go ahead at this cost, now or after the sequence pass.
- Whether the audit reads every page, as now, or only the pages behind words that go past the note. That would cut the audit's cost, which is the larger part. It is not the full audit you asked for, so I have not taken it as a default.

Neither patch is merged. Both, with their notes and audits, are in `notes/notes-pass/trial-A/` and `notes/notes-pass/trial-B/`. The items both audits found for a first reading go to a Sonnet reader whichever method you choose: Peng Zhen on Hainan and at Zhanjiang, Peng's items of Feb. 28 and 29, and the Lodge, Nashville, Reggane and Woods items.
