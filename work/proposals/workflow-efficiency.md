# Workflow efficiency: advice to the owner

The session's advice on your note of Dec. 16, 2026 ("# workflow efficiency" and "# Laos/Hammarskjold entries", `rules/owner-words/2026-12.md`), and on your last note there, on the *Renmin ribao* and *Cankao xiaoxi* items. Nothing here changes a rule. Every figure can be run again with `python3 tools/workflow/measure.py`, or comes from a file named beside it.

## In short

Your diagnosis is half right. The duplicate search is a real and needless cost, and tagging by hand does feed it. But the records do not show that runs grow costlier as the calendar grows denser. They show that cost follows four other things: how many page images a run reads, how many rounds a source goes through, reading done outside the span, and the choice of source (a day of the Chinese press gives 55 to 195 new entries).

The fix for the duplicate search is not to narrow it to threads. A quarter of the real duplicates were filed in different threads. The fix is a script that gives each new entry a short list of possible matches. On the duplicates found so far, such a list caught 148 of 151, and it is a fifth the size of a full day.

Of your five points, I would adopt the fourth (tag, thread and fill by script) and the fifth (bounded runs) first, because the others depend on them. I would adopt the third (free additions to the registers) with a second look by eye. I would carry out the first (splitting threads) by script, with no hard cap. I would not adopt the second as you put it: a person's or a province's entries are better shown as pages built from tags than filed as threads.

## 1. What the evidence shows

**How dense the calendar is.** The calendar has 76,595 entries. On Nov. 1 it had about 9,300; on Nov. 22, 58,300. 1960 alone grew from 6,400 entries (Nov. 22) to 21,600 (Dec. 10). The 67,405 entries dated to a day fall on 3,683 days: a median of 15 entries a day, 32 at the 90th percentile, 253 at most (Jan. 6, 1960). Under C7, a new entry is compared with every entry of its day: a median of 22 entries, and 75 at the 90th percentile. Within one thread, a day has a median of one entry and 3 at the 90th percentile.

**The duplicate flags.** `patch-check` and the merge flag a new entry whenever its day and thread already have an entry. That is 55% of all entries. At the merge each flag is written into the entry as a conflict, and `./bib check` fails until someone settles it by hand. Commit messages record about 7,300 flags settled "as distinct", in 44 messages. Commit messages also record about 314 real duplicates found and joined, many of them by readers and auditors rather than by the flag. One audit: "The 200 warnings... I checked every pair... The two found... were struck" (`notes/leftovers/frus-1960-09-4-audit.md`, 183-190). The Chinese press trial: "30 to 150 a day. The audits read every pair. All but a few were distinct" (`notes/proposals/cn-press-trial-1960-01.md`, 43).

**Where real duplicates are.** The calendar keeps each joined duplicate's old id as an alias. For 151 joined pairs whose two original entries are still in the merged patches, both on the same day:
- 38 (25%) were filed in different threads. A search inside the thread would have missed them.
- 148 (98%) shared a thread, a name tag or a place, or had much the same words.
- 60 more joined pairs were dated to different days. The C7 search of one day misses these whatever its scope.

A list of same-day entries that share a thread, a name or a place averages 6.6 entries (median 3), against 33 (median 21) for the whole day.

**What runs cost.** No log of costs is kept; these figures come from the old hand-off (`archive/handoff/handoff-2026-11-10-to-2026-12-08.md`) and trial notes.
- A Sonnet reader costs 250,000 to 420,000 tokens a run; its Opus audit 340,000 to 640,000. An audit costs as much as its reading or more.
- Reading the page images is the largest single cost. In the second notes trial, a pass that read the pages cost 22,000 to 24,000 tokens an entry; one that did not cost about 3,100 (`notes/proposals/notes-trial-2-comparison-2026-11-28.md`, 80-84). An audit of the Center's documents: "most of the tokens went on page images" (`notes/leftovers/cc-wenjian-1960-09-audit.md`, 132).
- The sequence pass, which read no pages, cost about 900 tokens an entry, reader and audit together (`notes/sequence/report-2026-11-25.md`).
- *Cankao xiaoxi*, Jan. 13 and 14, 1960: 312,000 and 421,000 tokens to read, 382,000 and 343,000 to audit, for 66 and 55 entries: 10,000 to 14,000 tokens an entry. Both readers also read all eight *Renmin ribao* pages first, which were then left out.
- The records do not show whether a run of the same kind costs more now than a month ago. FRUS readers went from 246,000-320,000 tokens (July lists) to 342,000-404,000 (August lists), but the lists differ in size.

**Rounds.** Many sources went through chains of reader, audit, and a new reader for "items the audit left for a reader". Li Zhisui, pp. 300-638: 22 reader runs and 13 audit sections (`notes/book-checks/zhisui-private-life-of-chairman.md`). The CUHK history, 1962: runs a to m. FRUS July 1960 was read three times. The audits are needed: one "corrected 60 of the reader's 91 changes" (`notes/proposals/pace-2026-11-27.md`, 27).

**The Hammarskjöld papers** (the Royal Library's, Stockholm; the small readings Y to Y28). 28 reader runs added 1,306 entries, 1,246 of them in Laos. Ten runs (Y11 to Y16, Y19, Y23, Y24, Y27) read boxes 552 to 554, all of 1959: about 1,100 pages, read and then read again by their audits, for about 28 new entries and 130 ops. Y11 read 600 pages and wrote nothing. One file of 182 pages was read in parts by three runs, and then again whole by a fourth. One run had already fetched every box's text layer on the first morning; a search of it for the years 1960 to 1970 would have shown that these boxes were of 1959. The reading started from a web search for one name and grew run by run; no queue item asked for it. The Y25 audit found 21 misreadings, 19 entries with more than one act, 33 faults of field and order, and 28 missed events.

**The threads.** 374 threads, 370 in use. The median thread has 74 entries; 17 threads have more than 1,000 and together carry 37% of the calendar. There is no cap: your ruling 59 dropped the 3,000 ceiling. The only size rule is a warning in `./bib check` when a thread has more than 150 entries of its own in one part of the calendar (a quarter); it gives 66 warnings today (by my count, in 27 threads), and nobody has acted on them. C4 says nothing of size. The largest thread-quarters: China, seizures of power, Jan.-Mar. 1967 (662); Red Guards, July-Sept. 1966 (632); Congo, July-Sept. 1960 (566).

**Tags by hand.** 61,193 entries carry name tags and 44,222 a place. Most of the places came from a script (`tools/places/fromlines.py`), which set them from the opening words of the line. The tag sweeps by hand were costly to audit: in name-tags list 4, the audit added 79 tags and 41 register rows to the reader's 186 tags (`notes/leftovers/name-tags-4-audit.md`). In the audit trial, the largest group of faults was tags and Names lines that did not match (`notes/proposals/audit-trial-results.md`, 40). Roughly one line in eleven of the audit notes' findings is about a tag, a place or a thread.

**The tools that exist.**
- `tools/bib/nametags.py` finds a person named in `c` with no tag, with good guards against false matches. It only reports.
- `tools/notes/rows.py` writes `names` ops, but only from the parentheses of cites.
- `tools/places/fromlines.py` writes places, but only where a line opens with one. `tools/bib/fields.py` flags other places in `c`. `tools/bib/placepages.py` works out, at each build, the places an entry is about.
- `tools/threads/china/` filed the China threads by rule (episode words, persons, systems). Its audit found 923 of 1,000 right after twelve mends. It is the only threading by rule so far, and it is not general.
- `tools/daybook/frus_survey.py` sorts unread FRUS documents into "likely entered", "likely missing" and "routine" by day, persons and threads. It is the nearest model for a duplicate list and for sorting press items.
- Nothing scores likely duplicates. Nothing sorts the Chinese press before it is read.

**The Chinese press.** 2,373 entries cite *Renmin ribao* or *Cankao xiaoxi*. 1,046 of them fall in January 1960, which is 46% of that month and the reason its days are the densest in the calendar. A day of the two papers (about 12 pages, some 80 items) gave 56 to 194 new entries in the January runs. A day of *Cankao xiaoxi* alone cost about 700,000 tokens to read and audit. At those rates, the two papers for the span would add some 400,000 entries, five times the calendar today, and *Cankao xiaoxi* alone would cost about 2.5 billion tokens. The C5 and C9 limits you kept on Dec. 16 do not change this much: as your note says, the coarse filter catches little of it.

## 2. Your five points

**1. Apply and keep to the thread-capping and thread-splitting rules.** There is no cap to apply, and the split rule is only a warning. Splitting large threads would help in three ways: the thread pages stay readable; the same-thread flag fires less often; and a reader choosing a thread chooses among narrower ones. It would not shorten the duplicate search by itself, since a quarter of real duplicates cross threads. Splitting is cheap only if a script files the entries: the China re-filing shows that rules can do most of it. My advice: make the warning a rule (a split is proposed, you rule, a script files), and set no hard cap.

**2. Allow province and name threads.** Person threads already exist (Mao, Zhou). But an entry has one primary thread, chosen first by episode (C4). If every person and province had a thread, each entry would have many candidates, readers would argue over the primary one, and every such thread would need a statement (C34). The same pages can be built from tags with no filing at all: "every entry tagged `name:liu-shaoqi`", "every entry placed in Sichuan". `placepages.py` already does this for places. My advice: show person and province pages built from tags, by script; keep threads for episodes and matters; add a province or person thread only where it is itself an episode (Wuhan, 1967).

**3. Let names and places be added to the registers freely, by script.** C12 already lets anyone add a person's row without leave. The gazetteer took 2,151 rows by patch. The risk of free addition by script is namesakes and false matches. My advice: yes, with every row a script adds marked as such, and a second look by eye at the marked rows in a later pass, as you asked for places.

**4. Tag, thread and fill in data by script.** Yes, and first. It is also the condition for point 5 and for a shorter duplicate search: a list built from shared names and places is only as good as the tags. The pieces exist (name detection, places from the line, threading by rule, times by script). What is missing is a writer for each that emits ops into a patch, and a rule that readers correct what the script set rather than set it themselves.

**5. Fixed-form, bounded workflows.** The briefs already have a fixed form. What is not bounded is the number of rounds and what a run may read. My advice: one reader and one audit a batch, never a chain; a script checks a source's span before any reader opens it; the audit no longer re-checks what scripts check; and each run's tokens, pages and output are logged, so that the next decision rests on figures.

**What your list leaves out.**
- **The cost of reading page images.** It is the largest single cost, and it is the work itself; it can only be made smaller by reading each page once. Most waste found here came from pages read twice or read for nothing.
- **The duplicate flag in the merge.** Settling thousands of false flags by hand at every merge is pure loss. A scored list removes it.
- **A cost log.** Without one, nobody can tell whether a change helped. Most audits recorded no tokens.
- **The choice of source.** At about 100 entries a day, the daily Chinese press would dwarf the rest of the calendar. This is your decision, not a matter of method (section 3, "For you to decide").
- **Duplicates on different days.** 60 of the joined pairs were dated to different days. A list that also looks a day or two either side, by shared names, would catch these.

## 3. The design I recommend

### The rules, as proposed wording

**C7, its last two sentences, now:** "Before you add an entry, compare it with every entry of its day in every thread, in the tree and in the ledger; where one records the event, add to that one. File a new entry under the thread its matter belongs to, even where that thread already has an entry that day; never change an id or a thread to get around the duplicate flag."

**Proposed:** "Before you add an entry, run `./bib dupes` on it and compare it with every entry the list gives: the entries, in the tree, the ledger and the inbox, of its day and the days either side that share a thread, a name, a place or many words with it. Where one records the event, add to that one. File a new entry under the thread its matter belongs to; never change an id, a thread or a tag to keep an entry off the list."

**C4, a new point:** "A thread with more than 150 entries of its own in one quarter is split: the session proposes subthreads by episode, the owner rules, and a script files the entries by rule; a reader files only what the script cannot. A thread has no cap."

**C12, a new point after `tags`:** "Name tags, places and threads are set first by script, wherever a script can find them. A reader or auditor corrects what the script set and adds what it missed; never sets them all again by hand. A row a script adds to `sources/people.yaml` or the gazetteer is marked as added by script, and checked by eye in a later pass."

**S11, a sentence added:** "An audit checks every op the reader wrote against its page; it does not redo what a script has set or checked (tags, places, form, the duplicate list), and samples it instead."

**A new rule in section C of `rules/running.md` (S13 or after):** "Bounded runs. Each batch has one reader and one audit. What the audit leaves unread goes into the next batch, not to a new reader of its own. A source's span is checked by script before a reader is assigned to it. Every run's tokens, pages read and ops are logged in `notes/runs.tsv`."

C24's last sentence already says what to do with a source whose first pages show nothing within the span; the span check by script makes it a step before reading.

### Scripts to write, in order

1. **The run log** (`tools/workflow/runs.py`, `notes/runs.tsv`): run, role, model, tokens, pages, ops by kind, new entries, audit faults by kind. The session appends a row when an agent reports. A small job; it comes first because every later step is measured by it.
2. **The duplicate list** (`./bib dupes`, in `tools/bib/`): for an entry or a whole patch, the entries of the same day and one day either side, from the tree, the ledger and the inbox, that share a thread, a name tag or a place, or have a word similarity over a set level; ranked. Test it first on the joined pairs (`tools/workflow/measure.py dupes`): it must find at least 95% of them. Then make `patch-check` and the merge flag only the pairs it ranks high, so that the merge no longer writes a conflict for every shared thread-day.
3. **The name tagger** (from `nametags.py`): writes `names` and `tag` ops for every person it finds in `c`, and register rows for persons in the cites with none, marked as added by script.
4. **The place tagger** (from `fromlines.py` and `fields.py`): the place where the act was done, and the hidden `a:` tags for the places a line names. This is the queue's "Places" item; do the two together.
5. **The thread filer** (from `tools/threads/china/`): rules for each thread (words, persons, places) in a data file; it proposes a thread for each new entry in a patch, and refiles a thread's entries when you approve a split. This is the queue's "Threads rebuilt" item; do the two together.
6. **The span check** (`tools/survey/`): for a file, folder or box, the text layer or OCR, a count of the years 1960 to 1970 in it, and the pages where they occur. A reader is assigned only the pages it names. It also searches the text for the 1959 events that January 1960 entries mention, which is where most of the Hammarskjöld ops came from.
7. **The press sorter** (`tools/press/`): for a day of *Renmin ribao* or *Cankao xiaoxi*, from the site's text, a sheet of every item: page, headline, dateline, length, the C9 clause it may fall under, a proposed thread, and the duplicate list's matches. The reader still reads every item (C1), but writes from the sheet instead of searching.

Steps 3 to 5 change many entries, so each runs alone (S13), after the Dec. 10 inbox is merged.

### Person and province pages

Pages built from tags, one a person and one a province, like the place pages. That is a change to the site's layout and needs your approval (S7); I would show you a preview first.

### For you to decide

The daily Chinese press. Under C1 every dated item is an entry. At the present rate, the two papers would add about 400,000 entries over the span. Three choices: (a) read every day, as now, and accept the cost; (b) read only days or weeks you name, with the press sorter's sheet kept for the other days, so that nothing is lost and any day can be read later; (c) a new C9 clause for one more class of routine items. I recommend (b). It leaves C1 untouched: what is read is entered whole, and what is not yet read waits in the queue like any other source.

## 4. A trial before anything is used everywhere

**When:** after the Dec. 10 inbox is merged, and after steps 1 and 2 above (the log and the duplicate list). Steps 3 to 5 are not needed for the trial: the trial tests the list, the bounded run and the press sheet.

**What:** *Cankao xiaoxi*, the next eight days in the queue (from Jan. 17, 1960). They are alike from day to day, and they are the densest work in hand.
- Days 1 to 4, as now: reader and audit on today's briefs.
- Days 5 to 8, the new way: the press sheet and the duplicate list given to the reader; one reader and one audit; the audit told not to redo tags or the duplicate search, and to sample them.
- Then the same duplicate list is run over all eight days' merged entries, and a fresh Opus job compares each day's new entries with every entry of the day, by hand, as C7 asks now. That is the check on what the new way missed.

**What to measure** (from the run log and the audit notes):
- tokens a new entry, reader and audit together;
- audit faults per 100 ops, by kind;
- real duplicates missed, found by the final full comparison;
- flags settled by hand at the merge;
- rounds: any work sent on to another reader.

**Success:** tokens a new entry down by at least 30%; audit faults not higher than in days 1 to 4; no more real duplicates missed than in days 1 to 4; flags settled by hand down by at least 80%; no second round. If tokens fall but missed duplicates rise, the list's level is wrong: lower it and run four more days. If tokens do not fall, the cost is in the reading itself, and the press decision in section 3 matters more than any method.

## 5. The hand-off and the briefs

### The hand-off to a fresh session

> Your task is the queue item "Workflow efficiency", as the owner ruled on `work/proposals/workflow-efficiency.md` (read the owner's ruling first; carry out only what was approved). Read `CLAUDE.md`, `rules/README.md`, `rules/running.md`, `work/queue.md`, `work/questions.md`, then the proposal.
>
> 1. If the owner approved rule changes outright, make them first, in one commit, as `rules/README.md` ("Changing a rule") says: the owner's words, the rules edited in place, `./bib rules stamp`, `./bib rules`. If the owner approved them only after a trial, change nothing yet: the trial's days 5 to 8 run on the brief changes in section 5, given whole in each agent's prompt, on the owner's word for the trial.
> 2. Wait for the Dec. 10 inbox to be merged (`./bib status`; the queue's "Running"). Nothing below runs beside a merge that rewrites many entries.
> 3. Job agent 1: the run log (proposal section 3, script 1). Then log every agent from here on.
> 4. Job agent 2: `./bib dupes` (script 2), with tests. Before wiring it into `patch-check` and the merge, run `python3 tools/workflow/measure.py dupes` and the new command on the joined pairs: it must find at least 95% of them. Report the figure to the owner.
> 5. Job agent 3: the press sorter (script 7), on *Cankao xiaoxi* of Jan. 17-24, 1960.
> 6. The trial (proposal section 4): four days the old way, four days the new way, each a Sonnet reader then an Opus audit, on the briefs below. Then one Opus job for the full comparison of all eight days. Merge in date order. Log every run.
> 7. Write the results in `notes/workflow-trial.md`, a table against the success test in section 4, and tell the owner in plain words. Do not go on to scripts 3 to 6 until the owner has seen the results.
>
> Keep to S1 (working hours), S10 (scripts in `tools/`, with tests), S13 (what runs at once). Add nothing to the queue; the queue is at its limit.

### Job agents (on `rules/briefs/job.md`; the assignment's fields only)

For script 2:
- The job: write `./bib dupes ID|PATCH` in `tools/bib/dupes.py`: for each entry, the entries of the same day and one day either side, from the tree, the ledger and the inbox, that share a thread (primary or `also:`), a `name:` tag or a place, or whose `c` is similar (a ratio over a level you set from the test). Rank them; print id, day, thread, the shared keys and the first 90 characters of `c`. Tests in `tests/`. Do not wire it into `patch-check` or the merge.
- Inputs: `tools/bib/merge.py` (`find_duplicates`), `tools/bib/ledger.py` (`find`), `tools/daybook/frus_survey.py`, `tools/workflow/measure.py` (the joined pairs).
- Output: `tools/bib/dupes.py`, its tests, and a note `notes/dupes-test.md`: how many joined pairs it finds, the average and 90th-percentile length of its lists, and the level chosen.
- Others at work: none on these files.

For script 7:
- The job: write `tools/press/sheet.py`: for a day of *Cankao xiaoxi* (and *Renmin ribao*, if asked), fetch the site's text into the scratchpad, split it into items, and write a sheet: page, headline, dateline, length, a proposed thread, the C9 clause it may fall under (*Renmin ribao* only), and the matches `./bib dupes` gives for its date and the names it finds. The sheet proposes; it decides nothing.
- Inputs: cn.govopendata.com; the reader notes `notes/nyt/read-ckxx-19600115.md` and `-0116.md` for the items' form; `notes/guide/reading.md`, "*Renmin ribao*".
- Output: the script, and sheets `notes/press/ckxx-1960-01-17.md` to `-24.md`.
- Others at work: none.

### The reader, for days 5 to 8 of the trial

The reader's role brief, with the changes below. S12 lets an assignment carry nothing beyond its fields, so these changes need your word. I propose that, for the trial alone, days 5 to 8 run on the briefs with these changes and days 1 to 4 on the briefs as they stand; the changes go into the role briefs, with the rules they follow (C7, C12, the new running rule), only if the trial succeeds and you approve.
- "The work", step 2, last sentence, becomes: "Run `./bib dupes` on each event before you add it, and compare it with every entry the list gives; where one records the event, add to that one."
- A new step after step 2: "Tags, places and threads a script has set are a starting point: correct what is wrong and add what is missing. Do not set them again by hand."
- A new line under "A run is about 100 to 150 pages": "Read each page once. If your first pages show nothing within the span, stop, and say so (C24); do not read on."
- Common fault 3 becomes: "Calling an event 'not found' without running `./bib dupes` on it, and without a search by date, name and thread."

The assignment, filled in for day 5:
- Sources: *Cankao xiaoxi*, Jan. 21, 1960, pp. 1-4 (cn.govopendata.com/cankaoxiaoxi/1960/01/21/), with its sheet `notes/press/ckxx-1960-01-21.md`.
- Patch: `inbox/<date>-ckxx-19600121.yaml`; by: "Claude (reader, *Cankao xiaoxi* of Jan. 21, 1960, from cn.govopendata.com, with the press sheet), <date>".
- Others at work: ckxx-19600122 (Jan. 22), on its own days.

### The auditor, for days 5 to 8 of the trial

The auditor's role brief, with these changes (on the same terms as the reader's):
- "The work", step 1: after "Each field (date, place, time) against the record (C14)", add: "Tags, places and threads a script set: check one entry in five, and all of them if you find two faults."
- A new step: "Run `./bib dupes` on the patch. Check each pair it ranks high. Do not compare the patch with the whole day by hand."
- A new line under "What you deliver": "Your note gives your tokens, the pages you opened, and the faults by kind, as counts; the session logs them."
- A new line under "Pages the reader did not reach": "List them for the next batch. Never ask for a reader of their own."

The assignment, filled in for day 5:
- Patch: `inbox/<date>-ckxx-19600121.yaml`, and the reader's note `notes/nyt/read-ckxx-19600121.md`.
- Sources: *Cankao xiaoxi*, Jan. 21, 1960, pp. 1-4, as above; the sheet `notes/press/ckxx-1960-01-21.md`.
- Others at work: the audit of ckxx-19600122.

Days 1 to 4 run on the role briefs as they stand, with the same assignment fields.
