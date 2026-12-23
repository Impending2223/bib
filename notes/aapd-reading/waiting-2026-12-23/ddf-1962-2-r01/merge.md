# Assignment: merge ddf-1962-2-r01

- **Patches**, in `/home/user/bib`, in merge order: `inbox/2026-12-23-ddf-1962-2-r01-sonnet.yaml`. Their notes: `notes/book-checks/ddf-1962-2-r01-sonnet.md`.
- **Readers**: one Sonnet reader.
- **Others at work**: readers of the neighbouring runs, in trees of their own; nobody else writes in this tree. Hold the lock for each merge (`tools/withlock.sh`).

How it goes, from earlier runs:
- Entries on Tunisia (Bizerte among them), Morocco, East Germany and the other countries with a thread of their own (`lists/cal/th.yaml`) were filed by the readers before those threads were in their trees: give each new entry its own country's thread as `thread:` by `edit`, keeping its id, before or after the merge.
- A possible-duplicate flag is yours to settle: compare the two entries whole, combine them where they tell one unit, `./bib resolve ID --take keep` by name where they tell two. Never clear flags in bulk without reading each pair.
- `name:von-hase` or `name:hase`, where it is the Federal press chief, is `name:karl-gunther-von-hase`.
- Give each new entry its `place` where the source gives it (`./bib fields`); a place goes in `place:` alone, never as a tag `place:moscow`.
- Denmark, Congo (Brazzaville), Dahomey, Mali, Mauritania, Niger, Senegal and Togo have threads now (`denmark`, `congo-brazzaville`, `dahomey`, `mali`, `mauritania`, `niger`, `senegal`, `togo`): file their own business there, with `africa` or `europe-and-the-alliance` in `also:`.
- An entry with `part_of:` may name in `follows:` only its siblings, the parts of the same sitting; for anything else write "See [[id]]" in the note.
- Vietnamese names take their marks and Chinese names pinyin (with characters in the note), as in the standing entries, whatever the volume prints.
- Compare the new entries with those of the other volume (AAPD or DDF) and of the neighbouring runs already merged for the same event; where two tell one unit, combine.
- Copy the run's leads into `notes/leads.md`. Fold the run's witnesses: `tools/witnesses/fold.py`, for this run's witness file alone (run bare it folds every pending file of other runs too: read its help first) (an edge's `at:` is always `PAGE n.NOTE`, never a bare page; its rows' ids must not repeat one in the registry; use the standing row where it is the same record).
- `./bib conflicts` to 0. No commit, no push, no `./bib check`, no build. Never use `pkill` or `killall`.
- Adenauer's visit of July 3-5 is told from the German record too, in AAPD run 11 (nos. 271-277): whichever run is merged second, its merger compares sitting by sitting; one parent entry per sitting, the parts of both records under it.
- Any sovereign state may have a thread (the owner, Dec. 23): where a new entry is chiefly about a state that has none in `lists/cal/th.yaml`, make the row there and file the entry under it, and name the thread in your report. Slugs: Europe, East Asia and the Pacific at the top level by plain name (netherlands, switzerland, norway, ireland, luxembourg); Africa by plain name under `africa` (sudan, rwanda, burundi, cameroon), the French-speaking states already at the top staying there; Latin America `latin-america-NAME` under `latin-america`; South Asia by plain name under `south-asia` (ceylon); the Middle East by plain name under `middle-east` (lebanon, jordan). `c:` one sentence: "STATE's government, economy and dealings abroad." Copy the form of a neighboring row.
- "Already entered" or "already in the tree" is no ground for passing a unit over (C5, C10). For each row of the run's "Passed over" list that gives it, print the page's text from the run's text file, then give the standing entry this source's cite, with `add-words` for anything it dates or tells that the entry lacks; a row that lumps several units is worked out one by one. A bare cross-reference that dates and says nothing stays passed over, with that as its ground. Report how many cites and additions this made.
