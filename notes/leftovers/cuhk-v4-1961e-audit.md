# Audit of v4-1961e (Lin Yunhui, *Wutuobang yundong*, vol. 4)

The Opus audit of `inbox/2026-12-09-cuhk-v4-1961e.yaml`, the Sonnet reader's run on the items the audit of v4-1961d left for a first reading. Every op was checked against the reader's own pages, read again as page images: 713, 714, 715, 718 and 747, footnotes included (PDF page = printed page + 15; the offset held on every page). No page outside the run was read, and no record the book cites. The patch now passes `./bib patch-check` with 0 errors and 14 warnings, all of them "one event?" or "duplicate?" flags on distinct entries (below).

Rules applied: R0, R5, R15, R15a, R17, R18, R19b, R25c, R32, R33a, R33b, R34, R35, R41, R59 of the reader's brief; ruling 114; the owner's rule of Nov. 21, 2026 on authors' figures (`notes/guide/entries.md`, *Estimates*). Run v4-1961d's patch is taken as merged first, as queued.

## Figures as entries: decided

- The 1961 grain procurement, 80.94 billion *jin* (713). Kept as an entry, `cal.1961.china-famine-8`. Lin gives the cut in procurement as a measure of 1961, and the figure is the state's total for a dated year, not Lin's own estimate; the audit of v4-1961d ruled the same way on the investment share of the same pages. The tree has no entry for a decision fixing the 1961 procurement that could take the figure instead. The line was reworded to the act: "set at" was the reader's word, not Lin's; Lin gives the year's total and calls it a cut to lighten the peasants' burden.
- The January price rises (714). Dropped as an entry and its ledger claim released. Lin's own note (714 n.1) cites the Grain Price Small Group's report as the Center forwarded it on Jan. 15, 1961, which is `cal.1961-01-15.china-leadership-9`; that entry already cites Lin 714 for the grain rise of 20 percent. Lin's other averages (oil crops 13, hogs 26, poultry and eggs 37 percent; tobacco, hemp and tea 30 to 50 percent in some areas) are his totals, and the report puts those rises off by steps within two years. So they go, as the owner's rule of Nov. 21 says, to an *Estimates* gloss on the Jan. 15 entry (an `edit`, base 2883c944), with a Check on the disagreement.
- The reward rates on Apr. 3 (714 n.2). Kept in the line, as the reader had them, by `add-words`. They are the terms of the directive itself (35 *jin* of grain a picul of cotton; 20 a picul of peanut kernels, sesame or flue-cured tobacco), so they are the entry's act (R8a, R33a), not an author's figure. The 1986 economic chronology the note cites with them (`w.zhonghua-renmin-gongheguo-jingji-1986`, 157) was added behind "To check:".
- The 1957 tax rate on June 23 (713). The reader's `add-words` ("Lin Yunhui puts the rate ... at 11.6 percent in 1957 and 10 percent after the cut") put an author's comparison into the line. The rate of 1957 is not the act of June 23, 1961. It is now an *Estimates* gloss on `cal.1961-06-23.china-leadership-10` (an `edit`, base 524e4f15). The cite of 713 stays on the clause of the 10 percent, with a plainer parenthetical, and the Check on "rate" against "burden" stays, reworded.

## The arts entries (747)

Lin's paragraph tells several acts in a row: Zhou Yang, Lin Mohan and others decide early in 1961 to draft regulations; then they hold survey meetings in Peking, send survey groups out over the country, organize the drafting and prepare a national conference; the drafting team is named; the first draft goes to the ministers' office meetings. Each act is done by different people or at different places, so each stays its own entry (R17); the paragraph is a narrative of acts, not one record of one sitting, so ruling 114 does not join them. But the tree already holds two of them, so the entries were checked against it:

- `-6` (the decision, early 1961): kept. The tree's May entry, `cal.1961-05.china-leadership-4`, has the drafting itself and, from v4-1961c, the words "after Zhou Enlai's talks and on the model of Nie Rongzhen's Fourteen Articles"; the decision to draft is a separate act. Its `at:` was `before 1961-05`; "1961, early" takes `before 1961-01` (`notes/guide/entries.md`, loose dates). Its link to the May entry went from "See" into the Check (a note points back, not forward), and the Check now also names the Fourteen Articles' own dates in the tree (worked over at Hangzhou in April, issued July 19), which weigh on Lin's "early 1961".
- `-7` (the survey meetings in Peking) and `-8` (the survey groups): kept. The page's grammar carries Zhou Yang, Lin Mohan and others as the subject of both, so they are named and tagged (R33b). The Check on `-7` that MacFarquhar's six meetings may be these stays.
- `-9`: the reader had the drafting organized, led by Zhou Yang and Lin Mohan with Lin in charge, and the conference prepared. The drafting and its leaders are already in the May entry, cited to Lin 747 by run v4-1961c. So `-9` is now the preparation of the national conference alone (R18 makes the preparation of a meeting an entry), with a Check on whether the conference is the forum of June 1961, `cal.1961-06-19.china-leadership-5`.
- `-10` (Deng Xiaoping, Peng Zhen, Chen Yun and Chen Yi give special attention to the arts): kept. R18 does not take it out: it is not private, not art without a trace in politics, and not a covering note. Lin reports it as the leaders' conduct, dated "entering 1961", not as a later judgment, so it is not gloss either. Its date is now "1961, early", `at: before 1961-01`, from those words; its Check asks for the acts.
- The dating against MacFarquhar (May) and run d's `cal.1961.china-propaganda-5` (the ministers' meetings): left as Checks. No page read settles it.
- The reader's `follows` were not written for these, and the audit tried one (`-7`, `-8`, `-9` after `-6`, on Lin's "then"); patch-check refuses a link between year-dated entries ("another day"), so there is none.

## The trades mobilized (714)

`cal.1961.china-economy-2` is Lin's summary of a line of policy in 1961, with no body named and no day. That is no ground under R18; it is dated by its report to 1961 (R15a). But it is the same paragraph of Lin's, and the same matter, as run v4-1961d's pending `cal.1961.china-economy` (the share of investment for farm-support industry, 714 n.4). One report summed up is one entry (R59, 4). So the add was dropped and its ledger claim released, and its words now go into the pending entry by `add-words`, cited to Lin 714. The op waits in the deferred file until v4-1961d lands.

## Other changes, by page

- 713, `cal.1960-11-30.china-leadership-9` (29.13 million to the farm front): the reader cited 713 for the line with a parenthetical giving another date. A source that gives another date for the unit is a variant, not support (R35, R41). The cite became a `variant` op (Lin 713: "by the spring of 1961", from the autumn of 1960); the Check stays, reworded.
- 718, `cal.1961-01-18.china-leadership-2` (the Finance and Trade Office's opinion of 4 million tonnes): the reader's cite was struck. Lin says the Center decided on 4 million tons, after Feb. 7–11; he says nothing of the office's opinion of Jan. 18, so the page does not bear out the line (R32). The disagreement is already set out in run v4-1961d's pending `cal.1961-01.china-famine-2`, whose Check names the Jan. 18 request, the Center's approval of Feb. 7 and Zhou's rise to 5 million on Feb. 22.
- 715, `cal.1961-03-04.china-industry-chemicals` (Chen Yun turns to large ammonia works): checked and kept. Its forward-looking "See [[cal.1961-03-04.china-leadership-9]]" was dropped from the note, since the entry is linked to it by `follows` and the Check names it. The `follows` op on the Mar. 4 talk stands (Lin's order on 715).
- 714, `cal.1961-04-03.china-leadership-16`: the cite of 714 and the `on:` were checked and kept; the reward rates (above).

## The disagreements kept as Checks

- 29.13 million: the end of November 1960 (722) against the spring of 1961 (713). Kept, now as a variant and a Check on the Nov. 30 entry.
- The price rises: Lin's January 1961 for the rises other than grain against the Jan. 15 report, which puts them off by steps within two years. Kept, as a Check on the Jan. 15 entry beside the gloss.
- The 4-million step: Lin puts it after Feb. 7–11; the records have the request on Jan. 18 and the approval on Feb. 7. Kept on run d's pending entry; the reader's cite on Jan. 18 struck (above).
- The start of the arts drafting: early 1961 (Lin) against May (MacFarquhar). Kept on `-6` and `-7`.
- The tax: Lin's "rate" against the report's "burden" as a share of farm income. Kept on June 23.

## The events of p. 718 the reader did not search

The reader left them "to a reader of 718". That is no ground under R18. The audit looked in the tree for each, and the tree has every one, each already citing Lin 718:

- The airport agreement on 1.5 million tons: `cal.1960-12-30.china-leadership-2` (Dec. 30, 1960) and `cal.1960-12.china-leadership-4` (MacFarquhar's "Dec., late"). Lin sets it before the visit he dates Jan. 2–9, 1961; the chronologies have Zhou leave Peking on Dec. 30.
- The telephone call at Kunming: `cal.1960-12-31.china-leadership-7`, which already has a Check on Lin's placing.
- Lei Renmin sent to Hong Kong: `cal.1961-01-08.china-leadership-2`.
- The working group for imported grain under Li Xiannian: `cal.1961-01.china-leadership-30`.
- The first Australian ship at Tianjin in February: `cal.1961-02.china-leadership-2`.

Nothing from p. 718 waits for a reader. One thing for the session: `cal.1960-12.china-leadership-4` holds the airport agreement and the Kunming call together, which the Dec. 30 and Dec. 31 entries hold apart. That looks like a duplicate pair from earlier runs, outside this patch; it is noted here, not changed.

## The passed-over rows

The reader passed nothing over from the five items. The one row ("other events on p. 718 ... not searched here") gave no R18 ground; it is settled above, every event found in the tree.

## Waiting for a Sonnet reader (not entered; an audit makes no first reading)

- Nothing from pp. 713, 714, 715, 718 or 747.
- The works the notes cite, behind "To check:" on their entries: the 1986 economic chronology, 157 (for the reward rates); the Chen Yun chronology, III, 68–69 (for the March talk); Li Zhi in *Yi Zhou Yang*, 288–89 (for the arts drafting). The Jan. 15, 1961 report (*Jianguo yilai zhongyao wenxian xuanbian*, XIV, 59–66) is already read and cited on its entry; the Check there on Lin's other price rises stands until a source gives the rises of 1961 by product.

## What the merger must do

- Merge run v4-1961d first. This patch's `add-words` on `cal.1961.china-economy` waits in `inbox/deferred.yaml` until that entry lands.
- The "duplicate?" and "one event?" warnings: every one is a distinct entry; `./bib resolve ID --take keep` for each of `cal.1961.china-famine-8`, `cal.1961-03-04.china-industry-chemicals` and `cal.1961.china-propaganda-6` to `-10`. The chemicals entry is the turn of attention before the talk of Mar. 4, not the talk; the arts entries are separate acts, and none repeats run d's `-5`.
- The ledger: the claims on `cal.1961-01.china-economy-7` and `cal.1961.china-economy-2` were released.

## The day's order (R25c)

Mar. 4, 1961: `cal.1961-03-04.china-leadership-9` follows `cal.1961-03-04.china-industry-chemicals` (Lin 715). No other day the patch touches has two entries whose order the pages give; the year-dated arts entries cannot be linked (above).

## Persons with no name key

None. Every person named in the patch has a key.

## Works the book cites with no card

None new. The 1986 chronology of note 2 has its card (`w.zhonghua-renmin-gongheguo-jingji-1986`). Liu Suinian and Wu Qungan's *Zhongguo shehuizhuyi jingji jianshi* (714 n.4) is run d's, already listed there.
