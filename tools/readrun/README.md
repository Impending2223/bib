# A reading run: the session's helpers

Set `READRUN` to the session's scratchpad folder first. They hold `copies/`, `readers/`, `assign/` and `work/` there.

- `fetch.sh DIR ID NAME`: a Drive file, by its id, into `copies/DIR/NAME`, with its text beside it.
- `assign.py RUNS.json`: a reader's assignment in the brief's form for each run (`name`, `src`, `card`, `others`, and as needed `hist`, `date`, `day`, `extra`, and `shared`, the source whose one tree several spans use).
- `bringin.py SOURCE BYWORK LETTERS`: brings the finished spans of a shared readers' tree into the main tree while the others are still read; joins their by-work edges.
- `joinbywork.sh RUN`: joins a whole run's edges, before `./bib readers merge RUN`.
- `holdedges.py BYWORK PATCH...`: holds back the edges whose witnesses do not stand yet; `--restore BYWORK` puts back those that now do.
- `longchg.py`: the changed entries with a line over 100 words. `after.py PATTERN [N]`: what became of a merged patch's entries, and N of them to read.
- `pagemap.py COPY.txt [CARD]`: a copy's offset from its running heads, where the span's years fall in it, and with a card the pages that no cite and no book-check file names.
- `madefix.py WITNESSES.yaml...`: a witness row's `made:` set to one of its two words; `bringin.py` runs it.
- `dropseen.py WITNESSES.yaml...`: takes out the rows another witness file already holds (the same work cited by two runs).
- `pairs.py TRANSCRIPT...`: each entry a merger's run flagged as a possible duplicate, above the entries it was matched to; `NEAR=.15` keeps the pairs that share that much of their rarer words.
- `idsame.py REF [REV]`: after a join, the calendar ids of REF that are gone, or whose line now tells something else.
- `reword.py EDITS.yaml`: small changes of words in standing calendar entries, each `old` found once, the `src` hash made anew.
- `postmerge.sh PATTERN [BYWORK]`: the quick checks after a merger, before the commit; it finds most of what the full check would call an error.
- `fixjoin.py [--fix]`: the claim rows that lost their card when a note's cites were joined, and mends them.
- `rehash.py`: claim maps whose hash an agent made of the line with its `{n}` marks get the right one; maps stale here and not on `main` are listed. Run after each merge.
