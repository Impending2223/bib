# Threads filing f17-file-9: the audit

This audit checks `notes/threads/new/f17-file-9.tsv`. That file files data rows 1897-2133 of `notes/leftovers/threads-to-file-2026-12-16.tsv` (lines 1898-2134 of that file, 237 entries). A first filer wrote the file, and a second pass settled its 19 unsure rows. The audit was run on Opus on Dec. 17, 2026. I mended the TSV in place. Nothing in `lists/`, `th.yaml` or `sources/` was changed, and nothing was applied.

## What I read

- `rules/briefs/job.md`, `CLAUDE.md`, the owner's Dec. 16 notes under "# threads" and the answers after them in `rules/owner-words/2026-12.md` (answers 3, 7 and 8 above all), `notes/proposals/regional-threads-2026-11-28.md`, and the STYLE note at the head of `tools/threads/rebuild.py`. I also read the docstring of `tools/threads/apply_new.py`.
- The thread tree in `lists/cal/th.yaml`: every slug and its parent, and the descriptions of `china-shipping`, `communist-parties-abroad`, `overseas-chinese`, `defense` and `foreign-aid`.
- The two earlier reports (the first filer's and the unsure pass's).
- Every one of the 237 entries, read whole with `./bib show` (the line, the place, the thread and `also:`; the note where it bore on the thread). The 19 rows whose basis begins "settled:" were read first. Then came a sample of 47 rows, one in five, drawn with Python's `random.Random(20261217).sample` from row numbers 1-237. The sample held 6 faults, more than two, so I read all the other rows as well.

## Checks by script, over the whole TSV

- One row for each id of the slice: yes. There are 237 rows, with no id missing, none extra and none twice. The order of the rows is unchanged.
- Every primary and every `also:` slug is in `th.yaml`: yes, before and after the mends.
- No `also:` holds its row's primary: none does.
- No thread beside its own parent, child or other ancestor: before the audit, one row failed (`cal.1960-10-07.china-leadership-7`, with `china-moscow-1960` as primary and its grandparent `china-foreign` in `also:`). It is mended. After the mends, no row fails.
- Rows whose basis begins "settled:": 19. Rows whose basis begins "health:": 1 (`cal.1968-10-14.china-leadership-2`, the report on Liu Shaoqi's condition).

## The settled rows

All 19 settled rows stand as the unsure pass left them. The Togliatti articles are filed under `china-polemic`, with `italy` and `communist-parties-abroad` in `also:`. The Chinese leaders draft and print the articles, and the matter is the Sino-Soviet polemic, so that thread fits. `cal.1962-11-30.china-polemic-3` (the Italian leaders act) is filed under `italy`. `cal.1967-06-24.china` (the rescue-at-sea agreement) is filed under `china-foreign`, with `china-shipping` in `also:`. I used that row as the pattern for the protest rows below.

## Faults, by kind

There are 31 faults, in 31 rows. All 31 rows are mended. Each mended row keeps its basis, with "| audit:" and the reason added at the end.

- **A thread beside its own ancestor (1).** `cal.1960-10-07.china-leadership-7`: I dropped `china-foreign` and kept `china-moscow-1960` as primary.
- **The Chinese side's thread dropped (14).** Some rows move a Chinese leader's meeting with a foreign party to the nation's thread, as answer 8 asks. Fourteen of those rows struck `china-foreign`, so the entry would have left every China thread. Other rows of the same kind keep it, for example the Miyamoto rows of Oct. 1961 and the Aidit rows of June and Nov. 1961. I restored `china-foreign` in `also:` in these rows: `cal.1960-10-12.china-leadership-5`, `cal.1961-06-22.china-leadership-4`, `cal.1961-11-16.china-leadership-4`, `cal.1963-03-27.china-leadership-3`, `cal.1963-08-30.china-leadership-7`, `cal.1963-09-18.china-leadership-4`, `cal.1963-09-21.china-leadership-4`, `cal.1964-01-08.china-leadership-6`, `cal.1964-02-17.china-leadership-6`, `cal.1964-03-13.china-leadership-2`, `cal.1964-03-22.china-leadership-5`, `cal.1964-03-25.china-leadership-5`, `cal.1964-04-05.china-leadership-5` and `cal.1964-07-11.china-leadership-10`.
- **A China subthread made primary where it is not the entry's matter (6).** Six Foreign Ministry protests were filed under `china-shipping`: four on U.S. attacks on Chinese freighters in North Vietnam (1967-07-06, 1967-12-02, 1968-01-07 and 1968-02-01), one on a Soviet ship in the Qiongzhou Strait (1966-06-30) and one on a Soviet crew spying in port (1968-04-04). Each entry's matter is the protest. I made `china-foreign` the primary and kept `china-shipping` in `also:`, as in `cal.1967-06-24.china`. `china` itself cannot be the primary beside `china-shipping`, because it is that thread's parent.
- **Inland water filed as shipping (1).** `cal.1968-06-23.china-leadership-2` is a battle at the Nanning wharf, which is a river port. Under the owner's answer 7, rivers go to "railways and inland transport". The row is now `china-class-ranks`, with `china-transport` in `also:`.
- **A thread the entry does not touch (2).** In `cal.1960-03-07.indonesia` (the suspension of parliament), `soviet-union` was added with no reason in the entry, so I struck it. In `cal.1960-12-27.indonesia-2` (Jones on the Soviet arms offers), `defense` was given, which is the thread for U.S. forces and strategy. I replaced it with `soviet-union` and `foreign-aid`.
- **A thread the matter needs was missing, or the wrong primary was chosen (7).**
  - `cal.1960-01-12.indonesia`: added `overseas-chinese`. The PKI editorial takes up the measures against the overseas Chinese.
  - `cal.1963-02-23.china-leadership-8` and `cal.1963-02-27.china-leadership-2`: added `france`. Both are the reply to Thorez, as in the settled row `cal.1963-02-15.china-leadership-9`.
  - `cal.1963-10-01.china-foreign-28`: the primary is now `overseas-chinese`, with `japan` in `also:`. The entry is a rally of the Chinese residents of Tokyo, and the file's other overseas Chinese rows are filed the same way.
  - `cal.1963-10-01.china-foreign-36`: added `communist-parties-abroad`. Members of the Norwegian party's Central Committee attend, and the Stockholm, Lima and London rows carry the thread for the same thing.
  - `cal.1963.soviet-union-2`: added `communist-parties-abroad`. The Algerian party's legal status is one of the Soviet conditions.
  - `cal.1964-10-28.soviet-union-leadership`: added `communist-parties-abroad`. The entry covers the talks with the French party and the word sent to the parties of the capitalist states.

Rows changed: 31 of 237.

## Judgments left as filed, worth the owner's look

- `cal.1960-04-24.china-leadership-8`: Deng sends Mao a digest of Togliatti's line. It is filed under `italy`, because the entry is about the Italian party. The settled Togliatti rows are filed by their Chinese actors under `china-polemic`. Either reading fits answer 8.
- The Chinese delegation at the Italian congress (`cal.1962-12-02.china-polemic-2` and `cal.1962-12-04.china-polemic`) is filed under `italy`, with `china-polemic` in `also:`. The same question applies.
- Several entries that only mention a party were left without `communist-parties-abroad`, for example `cal.1960-01-15.south-asia-5` and `cal.1964-10-27.soviet-union-leadership`. I added it only where a party is the subject or an actor.

## The dry run

`python3 tools/threads/apply_new.py --dry-run notes/threads/new/f17-file-9.tsv` was run after this note was written. Its last lines are in the auditor's report. Nothing was applied.
