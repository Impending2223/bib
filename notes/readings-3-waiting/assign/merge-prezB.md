## Assignment

- Patches, in merge order: `inbox/2026-12-2N-prez-2X-sonnet.yaml` for X = b (vol. I, 535-699, June 1961 to Jan. 1963), then e (vol. III, 233-317, Jan. to Oct. 1962) (N is 3 or 4, as the file has it). All read `w.prezidium-tsk-kpss-1954`, the records of the CPSU Presidium: vol. I Malin's notes and the stenograms, vol. III the resolutions and the papers attached.
- The other parts: a is merged and committed; c, d, f, g, h and i come later.
- Readers: one Sonnet reader to a span, each its pages' only reader in this run. The by-work edges of your patches are joined already; the session holds back those of later parts.
- The copy, to settle a difference: `/tmp/claude-0/s/102884999494/scratchpad/copies/a1-prez/v1.pdf` (vol. I: printed page = PDF page less 1) and `v3.pdf` (vol. III: printed page = PDF page less 2; born digital).
- Others at work: none in this tree; readers work in their own trees.

What the readers leave you:
- One cite of b's aims at `cal.1964-09.soviet-union-culture`, which is in c's patch, still to come: it waits in `inbox/deferred.yaml`.
- e's add-words aim at b's `cal.1962-09-06.soviet-union-2` and `cal.1962-05-03.berlin-and-vienna`: b first.
- b sets no day order beyond the printed one (C15): where a sitting's parts stand, keep the printed order.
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
- "Made public: 2003" belongs only to an act done in private that nothing printed before the volume told (C28). An act open when it was done (a visit, an election, a decree in the *Vedomosti*, a printed speech, an appointment announced) has none. Look at it in b and e, and in the entries a left in the calendar whose note rests on "(the editors)" alone: `grep -n "prezidium-tsk-kpss-1954.*(the editors.*Made public: 2003" lists/cal/196[01]*.yaml` (some thirty); strike it where the act was open, keep it where it was not.
- `./bib fields` flags older lines the merge touched (fields-time): mend those, and the three a left: 1960-02-01 Algeria, 1960-03-23 France, 1961-10-31.
