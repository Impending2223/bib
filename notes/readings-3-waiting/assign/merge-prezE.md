## Assignment

- Patches, in merge order: `inbox/2026-12-2N-prez-2X-sonnet.yaml` for X = f (vol. III, 422-599, late 1962 to autumn 1963), then g (vol. III, from p. 600, to Oct. 1964) (N is 3 or 4, as the file has it). All read `w.prezidium-tsk-kpss-1954`, the records of the CPSU Presidium: vol. I Malin's notes and the stenograms, vol. III the resolutions and the papers attached.
- The other parts: all others are merged and committed: with these two the volumes are done.
- Readers: one Sonnet reader to a span, each its pages' only reader in this run. The by-work edges of your patches are joined already; the session holds back those of later parts.
- The copy, to settle a difference: `/tmp/claude-0/s/102884999494/scratchpad/copies/a1-prez/v1.pdf` (vol. I: printed page = PDF page less 1) and `v3.pdf` (vol. III: printed page = PDF page less 2; born digital).
- Others at work: none in this tree; readers work in their own trees.

What the readers leave you:
- Look whether anything in `inbox/deferred.yaml` waits for these patches: bring it in.
- f asks that III, 1034 n.5 be added to the July 25-26, 1963 Warsaw Pact entry.
- c and g may both tell the pensions law, the French party congress and the Italian visit: one act, one entry.
- `cal.1964-09-25.soviet-union-2` said that nothing was recorded; vol. I, 859-60 records Nkrumah's refusal and the missile decisions: settle the Check against the page.
- a `part_of` never names an entry of another date.
- Vol. I (what was said) and vol. III (what was resolved) record the same sittings: a sitting's speech and its resolution are units of their own, but the calendar has many of both already (from vol. I read by its headings, Fursenko, FRUS and others). One act, one entry; what each adds goes into the line or a part.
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
- "Made public: 2003" belongs only to an act done in private that nothing printed before the volume told (C28). An act open when it was done (a visit, an election, a decree in the *Vedomosti*, a printed speech, an appointment announced) has none. Look at it in every entry of these patches.

- `./bib fields` on the entries the merge touched: mend what it flags.
