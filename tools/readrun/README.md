# A reading run: the session's helpers

Set `READRUN` to the session's scratchpad folder first. They hold `copies/`, `readers/` and `work/` there.

- `fetch.sh DIR ID NAME`: a Drive file, by its id, into `copies/DIR/NAME`, with its text beside it.
- The sheets: `./bib assign reader` (`tools/bib/assign.py`). For several spans of one source in one tree: `./bib readers setup SOURCE --one --dir $READRUN/readers`, then `./bib assign reader SOURCEa --tree $READRUN/readers/SOURCE-sonnet ...` for each span (`SOURCEa`, `SOURCEb`), the names `bringin.py` looks for.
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
- `reid.py [--write] TREE PATCH...`: new entries whose id bears another date than their `date:` get the right id, with every link to them; before `bringin.py`.
- `unionedges.py BYWORK TREEFILE`: appends the edges of a tree's by-work file that the main one lacks (when a later part of a book is brought in).
- `rehash.py`: claim maps whose hash an agent made of the line with its `{n}` marks get the right one; maps stale here and not on `main` are listed. Run after each merge.
- `splitlong.py SPEC.yaml`: splits over-long lines into parts (C8) at the sentences a reader has chosen and written in the spec; moves their cuts, claim rows, cites and name tags with them.
- `setmap.py ID...`: sets the hash of a claim map whose rows have been read beside the changed line.

## Joining the reading sessions' branches

How the ten branches of Dec. 22 to 24, 2026, were joined. Run in a worktree of its own, detached, one branch at a time.

- `join.sh BRANCH...`: merges, settles by script, commits, and says what the tree has lost; it stops where something is left for the session.
- `bothlines.py`: for each entry left with two versions of its line, the sentences only one side has (O ours, T theirs, B- those a side took out). Settle them with `tools/settle_lines.py --choices FILE`; `srcunion.py` joins the claim maps `settle_fields.py` leaves open.
- `swapped.py M^1 M^2`: ids both sides gave to different entries. `totwin.py M ID=TWIN ...`: moves the entries of a swapped id to their right one; every entry of the section must have valid cuts first.
- `lost.py OURS THEIRS`: ids gone without an alias, and lines unlike what a side had. `trunc.py REV`: lines new since REV that end in the middle or say a thing twice. `outcheck.py CARD ID...`: a cite that fell into a "Check:" sentence, moved out.
- Then `idsame.py origin/main` (no published id may change its entry), `python3 -I tools/witnesses/fold.py`, `./bib check`.
- Joined again: `renumber.py` before a branch's first join, where both sides gave an id to different events; `oldnumbers.py HEAD REF`, then `joinas.py OLD REF 'words'`, for its later commits, which still have the old numbers. Then `notes3.py --write` and `srcrows.py BASE --write` settle most of the notes and claim maps. Set `TRAILER` to the commit's last lines.
- `toldtwice.py`: meetings of 1960 to 1963 told once from FRUS and once from the AAPD or DDF, 12 of them printed.
- `memwatch.sh OUT PATTERN`: the free memory and each Python process's share, every 5 seconds, while a command runs.
