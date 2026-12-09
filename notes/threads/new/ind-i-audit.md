# China's industry threads, batch i: the audit

This audit covers one placing file, `ind-i.tsv`, in `notes/threads/new/`. Its batch is `ind-i-ids.tsv`: 24 entries of 1960 to 1962 that the audits of batches A to D and E to H found and named. The brief is `notes/briefs/threads-new-audit-ind-i.md`.

## What I read

- CLAUDE.md, the threads part of `notes/guide/brief.md`, rulings 58 to 60, 62, 132 and 137, and the new threads and their parents in `lists/cal/th.yaml`.
- The reader's brief, `notes/briefs/threads-new-ind-i.md`, and the reader's tsv and note.
- The audits of the earlier batches, `ind-1-audit.md` and `ind-2-audit.md`, and the earlier tsvs' rows on like works (fiber, pharmaceutical, glass, electron tube and instrument works), to make like entries alike.
- All 24 entries whole, line and note, with `./bib show`. Ten of them were placed already by the audit of batches A to D, and the calendar holds those placings now. The reader's rows for those ten match the calendar but for the one mend below.
- Two entries outside the batch that settle the fibers: cal.1960-08-23.china-economy (the Center gives man-made fibers to the textile departments and leaves synthetic fibers with the chemical industry) and cal.1962-11-05.china-leadership-10 (Zhu De at the Peking synthetic fiber works, in Chemicals).

## Checks by script

- The tsv has one row for every id of the list, 24 rows, and no id twice. Every id is found.
- Every slug is in `th.yaml`. No `also` has a space or a slug twice.
- No row puts a thread beside a thread above it, parent or grandparent.
- No `also` holds the row's primary.
- `tools/threads/apply_new.py --dry-run` on the tsv refuses nothing once this audit is written.

## Counts after the audit

- In a new thread as primary: 20. Light industry and textiles 6, Chemicals 5, Machine building 3, Railways and transport 2, Defense industry 2, Iron and steel 1, Coal 1.
- In a new thread as secondary only: 4 (two under Liu Shaoqi's thread, one under China leadership, one under China's famine).
- In no new thread: 0.
- New threads in `also`: Chemicals 3, Industry 1, Railways and transport 1, Coal 1, Light industry and textiles 1, Machine building 1.

## The mend

I mended one row. Its `basis` begins `AUDIT:`.

- cal.1960-04-28.china-leadership-18, Zhu De at the Peking pharmaceutical plant and the Peking synthetic fiber experimental plant. The reader kept Light industry in `also` for the fiber plant. Ruling 137 cuts the sectors as the State's departments cut them. In 1960 the Center gave man-made fibers to the textile departments and left synthetic fibers with the chemical industry. The same works in 1962 is in Chemicals alone. So both plants are Chemicals, and Light industry goes.

## The reader's undecided cases

- The fiber entries. The reader thought cal.1960-04-28.china-leadership-18 and cal.1961-05-05.china-leadership-12 unlike. By the Center's division they now follow one rule. A synthetic fiber works goes in Chemicals. A man-made fiber works (rayon, viscose) goes in Light industry and textiles. So the Baoding man-made fiber works (cal.1961-05-05.china-leadership-12) and the Baoding rayon works (cal.1961-04-25.china-leadership-6) stay in Light industry, and the Peking synthetic fiber plant goes in Chemicals.
- cal.1961-04.china-leadership-24, the Peking Electron Tube Works: Defense industry stands. Its statement names radio and electronics. The audit of batches E to H put the same works in Defense industry three times in 1963.
- cal.1961-04-25.china-leadership-6 and cal.1962-02-12.china-leadership-7, works of two sectors: the readers' primaries stand. The rayon works is the larger part of the first. Two of the three works in the second (the paper-box cooperative and the essence works) are light industry; the pharmaceutical works takes Chemicals in `also`. A knitting mill and a pharmaceutical works were placed the same way in 1963.
- cal.1961-02.china-leadership-18, the imported wheat unloaded at Xingang: the famine stays primary and Railways and transport stays in `also`. The audit of batches A to D settled grain shipping this way.
- cal.1960-05-14.china-leadership-4 and cal.1961-07-26.china-leadership-3: Liu Shaoqi's thread stays primary, the sectors in `also`. Ruling 59 puts the person before the system, and the audit of batches E to H did the same for Liu's and Zhou's visits.
- cal.1960-09.china-leadership-10, Chen Yun at Tianjin University and an ammonia works: China leadership stays primary, with Propaganda and Chemicals in `also`. The two visits are equal parts of the line, so the works is not plainly its chief business. The audit of batches A to D kept China leadership primary for Zhu De's oil well on his home tour in the same way. Finance and economy leaves `also`, because Chemicals sits under it.

## Other rows checked and left as the reader had them

- Glass works are building materials, which ruling 137 puts in Industry. Where the entry has a sector already, Industry does not go in beside it (cal.1960-10-26.china-leadership-4). Where the entry's other part is a wharf, Industry goes in `also` beside Railways and transport, which is not above it (cal.1960-08-07.china-leadership-5). The like entries of 1962, 1963 and 1965 are placed the same way.
- Pharmaceutical works go in Chemicals, as in every earlier batch.
- The 212 instrument works at Baoji (cal.1961-05-02.china-leadership-8) stays in Machine building. The line gives no defense use. Earlier batches put instrument plants in Machine building.
- The holding places replaced as primary (Finance and economy in eleven rows, Foreign affairs in one, the Center's daily work in one) do not fit inspections of works. The East German design of the Baoding rayon works is a detail of the works, not foreign business. The Center's daily work never sits in `also` (ruling 59).

## Rows elsewhere that differ

These are not in this batch, and I did not change them. Two rows of `ind-f.tsv` put man-made fiber works in Chemicals: cal.1964-01-11.china-leadership-8 (the Shanghai artificial fiber plant) and cal.1964-04-06.china-leadership-8 (the Baoding chemical fiber works, the same works as the Baoding rows here). By the Center's division of 1960 they belong in Light industry and textiles. A later pass may make them alike.

## Is the tsv fit to apply?

`ind-i.tsv` is fit to apply: 24 rows, one for each id of its list, with one row mended.

## What I disregarded under R0

Nothing. The brief gave sources and the assignment only, and nothing in it narrowed what is an entry.
