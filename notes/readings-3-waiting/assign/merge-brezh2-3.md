## Assignment

- Patches, in merge order: `inbox/2026-12-2N-brezh2e-sonnet.yaml`, then `inbox/2026-12-2N-brezh2f-sonnet.yaml` (1967; N is 3 or 4, as the file has it). Both read `w.brezhnev-rabochie-i-dnevnikovye`, vol. II, the log Brezhnev's secretaries kept.
- The other parts: the ten spans are merged two by two, in the order of their letters; those before yours are committed, those after come later.
- Readers: one Sonnet reader to a span. Vol. I of the work (Brezhnev's own workbooks) is merged already: one meeting, talk or call has one entry, with both cites.
- The copy, to settle a difference: `/tmp/claude-0/s/102884999494/scratchpad/copies/a1-brezh/vx.pdf` (printed page = PDF page plus 3). An hour is read on the page image, never in the text layer.
- Others at work: none in this tree; readers work in their own trees.

What the readers leave you:
- A day of the log is told in parts, each a unit or a run of calls; parts are not duplicates of each other. The log's hour stands over an older entry's garbled one.
- "Made public" for the log is the volume's year only where the act was private (C28); an act open when it was done has none.
- A bare surname that could be several men stays untagged; a job after the merges settles these by the volume's index.
- Pszczółkowski has two register rows from readers, `pszczo-kowski` and `edmund-pszczo-kowski`: one row, the name's own.
- A `part_of` never names an entry of another date.
- One cite of b's aims at `cal.1964-09.soviet-union-culture`, which is in c's patch, still to come: it waits in `inbox/deferred.yaml`.
- Many "possible duplicate" flags are parts of one sitting: `--take keep` unless two tell one act.
- An event of another country or subject goes on that country's or subject's thread; `soviet-union-leadership` or `soviet-union` only as `also`, and only where the Soviet side is in it. Look at each entry told from the editors' notes with this in mind.
- An entry dated outside Jan. 1, 1960, to Jan. 19, 1970 is not entered: a line in the note, "outside the span (C3)".
- A person has one key, and it is the name's own; no second row for a man the register, the Executive roster or Part III holds. A line that gives a man's opinion names the man.
- One cite of a work in a note, with all its pages. No line the merge touches stands over 100 words, old lines among them: `python3 /tmp/claude-0/s/102884999494/scratchpad/tools/longchg.py` prints nothing when you are done (split into parts under C8, losing no fact).
- In by-work edge files every `at:` is `PAGE n.NOTE`. A witness's `open:` is only one of: closed archive, none known, not found, not held, not recorded; its `made:` only `contemporaneous` or `later`.
- `./bib patch-check` runs in the foreground with a 600000 ms timeout. Do not run `./bib check`, `./bib lives` or a build. `./bib find -t name:...` can run very long: use `grep` in `lists/cal/`.
- Other agents work on this machine: stop only a process you started, by its own pid. `inbox/` holds other sessions' patches (`frus-*`, `cq-*`): touch only this run's.
- Fold the merged patches' witnesses as your brief says. Do not commit.
- Before you report, `grep -rl "^    cuts:$" lists` prints nothing.
- `./bib fields` on the entries the merge touched: mend what it flags.
