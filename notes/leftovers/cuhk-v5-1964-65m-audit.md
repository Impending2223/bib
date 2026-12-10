# Audit of run v5-1964-65m of Qian Xiangli, *Lishi de bianju* (vol. 5), Dec. 9, 2026

Patch: `inbox/2026-12-09-cuhk-v5-1964-65m.yaml`. The reader ran on Sonnet; this audit ran on Opus. It reread the reader's pages (430, 485, 489, 490, 491) from the page images, footnotes included. The PDF page is the printed page plus 10 on every page. The patch was corrected in place. After the corrections `./bib patch-check` shows 0 errors and 4 warnings.

## What was checked

Each new entry was checked for its date, its loose-date position, its words, names, tags and place. The cite was checked for its page, its parenthetical and the part of the line it names. The gloss was checked against the page and against the owner's ruling of Nov. 21, 2026 on estimates. The "Passed over" rows were tested against R1 and R18, and the lead against R50. Every touched entry was read with `./bib show`. The tree, the ledger, runs g to l in `inbox/` and the merged runs in `inbox/merged/` were searched for the same events (the *Yulu*, Dazhai, the science plan).

## Changes, by page

### P. 430, the *Yulu*

- `cal.1964-05.china-propaganda-2` stays an entry. Qian dates the stir in the localities and Mao's interest by the issue: "after the Yulu was issued" (《語錄》下發後). That is a date the page gives, however loose (R15, R50). The issue is 1964 on the page and May 1 in the tree, so "May, after the 1st" holds.
- The line now follows the page more closely: the localities are stirred and seek copies on all sides; Mao takes great interest. It now also gives the next sentence, entered by this audit's correction: "from then on" (從此) the *Yulu* goes out over the whole country and abroad. That is the same process, dated by the same issue, so it joins the line and is not a separate entry.
- The Check now asks for the month, not the day, and says the month comes from the tree's entry for the issue.
- "Every man in the army has a copy" (全軍人手一冊), on the same page, is the outcome of the issue. It went into `cal.1964-05.china-leadership-4` by add-words, cited to 430 (R33b). That entry already cites 430 for its second sentence.
- The Estimates gloss moved. The reader put it on `cal.1964-05.china-leadership-4`, the army's first edition of May 1964. But Qian's figures (over 500 editions, over 50 languages, over 5 billion copies, 1.5 copies a head) count "the few years of the Cultural Revolution alone." The owner's ruling of Nov. 21, 2026 sends a figure to the gloss of the most appropriate entry. The most appropriate entry is the one that opens the printing the figures count: `cal.1966-08.china-leadership-47`, early August 1966, when the provinces set two to three hundred printing works to print the *Quotations* at once. The gloss is now set there (base `5913caeb`). The edit on `cal.1964-05.china-leadership-4` was dropped. The wording keeps "by press report" (據報載).

### P. 485, the science plan

- The page reads: in 1963 a new ten-year plan for science and technology (1963–72) was drawn up ahead of time (提前). The cite on `cal.1963-11-21.china-leadership` holds for the plan only. Its parenthetical was shortened to "(the 1963–72 plan only)"; the reader's longer one explained the reading, which belongs in this note.
- Confirmed in run h's patch: the plan's drawing up in 1963 is `cal.1963.china-propaganda-2`; the "two bombs" decision of 1961 is h's add-words on `cal.1961.china-leadership-20`; the Fifteen-Man Committee of Nov. 1962 is h's add-words on `cal.1962-11-17.china`; the twelve-year plan's targets met by 1965 is `cal.1965.china-propaganda`; the wheat varieties are `cal.1965.china-agriculture-3`; the railways, roads, ports and sea routes are `cal.1965.china-transport-2`, `-3` and `-4`; the 1965 output ranks are h's Estimates glosses. The insulin is h's cite on `cal.1965-09-19.china-propaganda`, and the test of Oct. 16, 1964 is run k's cite.

### Pp. 489–490, Dazhai's gully works

- The two rows passed over hold, out of R1's span. Qian dates the work: from 1953, in five years, five winters and springs (p. 489), then the sum of it (p. 490). That is 1953–58, before Jan. 6, 1960, so out of R1's span. The note that no money came from the state is about the same work. The *Renmin ribao* article that speaks of eleven years of work is in the tree (`cal.1964-02-10.china`, which cites 490 and n.16).

### P. 490, the campaign to learn from Dazhai

- `cal.1964-12.china-models` stays an entry. "From then on" (從此) dates the campaign by Zhou's report of December 1964; R15 dates a stretch by its start. "Dec., after the 21st" holds, the 21st being the report's first day in the tree.
- The line now says the campaign "gets under way across the country" (在全國開展起來), not "spreads over." The Check asks for the month and the places, since Qian names neither. `ok:fields-place` holds: Dazhai is the model, not the scene.
- No double was found in the tree, the ledger or runs g to l. Zhou's later calls on Dazhai (Jan. 1 and 17, Feb. 23–24, 1965) are separate acts.

### P. 490, Mao's endorsement of Dazhai's spirit (the lead)

- Decision: it is an entry, not a lead, and it is not the Handan talk.
- Why not a lead: the page places the endorsement in a dated narrative, though without its own date. It comes after the *Renmin ribao* article of Feb. 10, 1964 (n.16) and directly before Zhou's report, "1964年12月." R25a counts a date the source gives in the narrative. The coarsest date the page allows is "1964, by December" (`date: '1964'`, `at: before 1964-12`). Want of a day is no ground under R18.
- Why not `cal.1964-03-28.china-leadership-5`: at Handan Mao hears Chen Yonggui's name for the first time, and his words there are against those who would learn from Dazhai in place of the four cleanups. That is not an endorsement of Dazhai's fighting spirit.
- The tree's nearest act is `cal.1964-05-10.china-leadership`, May 10–13, 1964, where Mao says "learn from Dazhai" and praises Dazhai's self-reliance (the line's part 6). Qian does not name that occasion, so the page does not bear out that it is the same act.
- This audit makes no first reading, so the entry waits for a reader (below).

## What the merger must do

- The four warnings are distinct events: keep each (`./bib resolve ID --take keep`). `cal.1964-05.china-propaganda-2` is not `cal.1964-05.china-propaganda` (Jiang Qing and the Propaganda Department's draft report). `cal.1964-12.china-models` is not `cal.1964-12.china-leadership-4` (Zhou has Dazhai's achievements checked again).
- No duplicate to combine. No double with runs g to l or the merged runs was found.
- The ledger claims stand as the reader made them; no id changed.

## Persons for `sources/people.yaml`

None. Mao Zedong and Zhou Enlai have keys.

## Works with no card

None new. Luo Diandian, *Hongse jiazu dangan*, 181 (430 n.32), is already behind `cal.1965-11-26.china-leadership-7`.

## Waiting for a Sonnet reader

- P. 490: Mao endorses (首肯) the Dazhai peasants' fighting spirit. Enter it as `date: '1964'`, `when: 1964, by December`, `at: before 1964-12`, thread `china-models`, from Qian 490, with `name:mao-zedong`. Its Check should ask the day and whether it is Mao's word at `cal.1964-05-10.china-leadership` ("learn from Dazhai"). If the reader finds a source that ties the two, cite Qian 490 on that entry instead.

## Leads

None. The reader's lead on Mao's endorsement was struck: it is an entry waiting for a reader.
