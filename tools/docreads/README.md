# Reading the AAPD and DDF, a run at a time

The scripts with which the fourth reading session ran batches W2 and W3. All take their working folder from the environment: `export READS=<a folder outside the repository>`. It holds `src/` (the copies, each named by its Drive id), `txt/` (their text, `<id>.txt`, pages divided by form feeds), `runs/`, `readers/`, `bywork/` and `tags.txt` (the calendar's `name:` tags, one a line). None of it goes into the repository.

- `lists.sh`: the Drive id of each volume, and how the lists in `notes/aapd-reading/` and `notes/ddf-reading/` were made.
- `mkddf.py`, `mkaapd.py`: a run's list and its text (`mkrun.py`), then its tree and sheet (`./bib assign`), the documents of `notes/aapd-reading/put-by.tsv` left out. `ORD=2` takes only order 2; the default is all.
- `runs/persons-<volume>.txt` in the working folder: the volume's index of persons, taken from its text; it is copied beside each run's text as `persons.txt`.
- `draftorph.py NAME`: a draft's entries of one document and day with no parent; `people.py NAME`: its new people rows against keys in use.
- `premerge.sh NAME BYWORK.yaml`: brings a reader's patch into the tree; `edges.py`, `deadedges.py`, `dedupwit.py` serve it.
- The merger's sheet: `./bib assign merger`. After the merge, `orphans.py -v` lists the entries of one document and day with no parent.

- `pages_opened.py TRANSCRIPT TEXT`: the pages an agent opened, how many at a time, and which it never opened again after the first reading (its STYLE says what it cannot see); looked at before a report is taken.
- `massign1.py NAME SOURCE PAGES`: the merger's assignment, with `$READS/merge-notes/NAME.md` and `merge-notes/standing.md`.
- `verify.py`: after a merge, that nothing is gone and every added entry stands; `sample.py`, `orphans.py`: to look at it.
- `finishx.sh MESSAGEFILE NAME...`: folds the witnesses, commits and pushes; run under `tools/withlock.sh`, after `tools/claims/renew_hash.py --write` and `tidy2.py`. `EXCL` names what stays out of the commit.
