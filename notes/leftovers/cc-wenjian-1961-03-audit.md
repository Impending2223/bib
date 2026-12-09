# Zhonggong Zhongyang wenjian xuanji, vol. 36, March 1961: audit note

The audit of the Sonnet reader's patch `inbox/2026-12-03-cc-wenjian-1961-03.yaml` (Opus, Dec. 3, 2026). The patch has been corrected in place. I read every page of the month's documents (printed pp. 315–387) as images, at 105 dpi, and pages with figures again at a higher resolution. The reader's page landmarks match the file (file page = printed page + 24).

## What was read

- The contents (file pp. 21–22) list 10 documents dated in March, at printed pp. 315, 340, 347, 349, 352, 353, 357, 381, 383 and 385. April begins at p. 388. The reader's count of 10 is right; no March document was missed.
- All of pp. 315–387, the Sixty Articles draft (pp. 360–380) among them.
- The calendar's China entries for every day the patch touches, from January 1960 to March 1961; the ledger; and the open patches in `inbox/` (`2026-11-29-sequence-h16.yaml`, `2026-12-03-after-merges-3.yaml`), which do not overlap this one.

## Counts

- The reader's patch: 63 ops: 3 place-keys, 44 adds, 12 cites, 3 add-words, 1 `follows` op; no edits. About 23 `follows` links.
- The patch now: 76 ops: 3 place-keys, 51 adds, 12 cites, 4 add-words, 3 `names` ops, 2 checks, 1 `follows` op; no edits. 30 `follows` links.
- Adds: all 44 of the reader's kept; most of them changed (lines corrected or trimmed, or a date, place, note or tag fixed); none struck; 7 new, each claimed in the ledger.
- Cites: all 12 kept; the Mar. 1 cite's title corrected. Add-words: 3 kept, 2 of them rewritten (the Sixty Articles words cut from about 90 words to about 70, the investigation letter's trimmed); 1 new. New: 3 `names` ops and 2 checks.
- `./bib patch-check`: 0 errors. `./bib fields --patch`: 51 entries, 0 findings. `leaveouts.py`: 0 lines on the reader's note and on this one.

## What the audit corrected

- The Tanzhou body is the Guangdong Tanzhou rectification work team 广东省坦洲整风工作团, a work team, not a "work group"; every note now names it so.
- The brigade at p. 336 is Yongle 永乐, not Yonghe (two lines).
- Wu Fu was the general branch's organization committeeman and clerk and the credit cooperative's director, not its secretary.
- The Tanzhou elections: only the cadres of weak ability had already been replaced by cadres sent down, not all 73 not re-elected. The 43 to be purged are now broken down as the page gives them: 17 landlords, rich peasants, counter-revolutionaries and bad elements, 6 degenerates, 20 grave embezzlers.
- The commune congress: the secretary criticized was rude while the fishnet losses were counted; the cooperative's director was pressed by Hesheng brigade's delegates. The refund line now reads "when the refund from the commune farm comes in".
- The core groups: their head and deputy may sit in on the team committee or serve on it; the brigade's congress of delegates is its highest authority.
- Shenyang in January: "skating" was a misreading. The depot head led workers chipping ice, and they slipped away; the line now gives the depot's state without the story. The 102 early repairs are those "on record".
- Shenyang, early February: the `at:` is now `before 1961-02-01` (the loose-date rule: the first third of February). The reader's odd Check is struck, and the passenger-train figures are cited to the Bureau's comment, p. 341.
- The Ningxia report went to the Center, which acknowledges it; the Check on the addressees is struck.
- The Mar. 1 cite on `cal.1961-03-01.china-leadership-14` now gives the forwarding's own title.
- The machinery report (Mar. 2) gains the overhaul figure (about 10,000), the wear (a few hundred to a thousand hours, against the normal 3,000), and the proposals: plants to stop main units for parts and send mechanics; old drivers, truck drivers and demobilized tankmen drawn in.
- The grain notice (Mar. 30) gains the reserves to be spent in the lean months and the gathering of vegetables and wild herbs. The light-industry directive (Mar. 27) was trimmed.
- The Sixty Articles: the commune is the former township "or large township".
- Lines: every line is now at or under about 110 words. The longest (Mar. 2, Mar. 27, Mar. 30) are mostly figures.

## Entries added

- The Central-South's five provinces: trial communes mostly done, the first batch under way, by Feb. 9 (p. 316), placed at the five provinces. The Bureau's comment now follows it.
- At Tanzhou, by Feb. 9: the county and commune committees' self-criticisms (pp. 328, 330); the brigade and team cadres' resistance (p. 328); the wavering in the work team, and its answer (p. 328); the heart-to-heart and family meetings (p. 331).
- At Shenyang: the depot committee's self-examination, by Feb. 12 (p. 343), split out of the leaders' change; the depot's 1960 task finished over a month early, by Nov. 30, 1960 (p. 342), with "Check: the day".
- Folded into existing adds rather than made new: the state of Tanzhou after the elections (dredging at 50,000 *zhang* a day, houses rethatched, this year expected to beat the last three) into the elections' line; the findings on the work team's arrival into the opening line; the 10 percent of "roots" ill chosen and corrected into the rooting line; "communist education centered on grain" into the Shenyang campaign line.

## Additions to entries in the tree

- `cal.1961-03-01.china-leadership-14`: added words from p. 315 (the provincial committees to print it for the prefectural and county committees and the work teams).
- `cal.1961-03-22.china-sixty-articles`: the added words were cut to the draft's substance (township or large township; private plots 5 percent; commune cadres at least 60 days of labor; no beating or withholding of rations; former landlords and rich peasants of good conduct may join; provinces may add articles). A check names the first open printings: the letter in *Wenxian* XIV, 221–224 (1997), the draft in vol. 36 (2013).
- `cal.1961-03-23.china-leadership-3`: a check that the letter as vol. 36 prints it has no passage on philosophy out of the lecture hall.
- Name tags: Zhuang Jiafu on `cal.1960-01-25.china-leadership-4`, Xu Zhi on `cal.1960-10.china-leadership-24` and `cal.1960-10-06.china-leadership-14` (ruling 130). Both are named in those lines and had no tag.

## The Sixty Articles draft

The draft (pp. 360–380) holds no dated act of its own. It cites Mao's talks at Zhengzhou of March 1959 and his inner-Party letter of April 1959, both before the span (R1), and the Center's emergency letter of November 1960, which is already in the tree. Its figures (the commune's size, the 5 percent private plots, the limits on labor drawn into commune and brigade enterprises, the 60 days of cadres' labor) are now in the added words.

## The day's order

- The Tanzhou report follows its 22 "By Feb. 9" items; the Central-South Bureau's comment follows the report and the five provinces' entry; the Center's Mar. 1 forwarding is the tree's entry.
- Su Jie's report of Feb. 12 follows its six items; the Northeast Bureau's comment of Feb. 19 and the Center's forwarding of Mar. 1 come on later days.
- The fires precede the Public Security Ministry's report of Feb. 28 by days, so no `follows` is needed.

## Places

- The Northeast Bureau's comment of Feb. 19 is now placed at Shenyang, the Bureau's seat, with "Check: the place".
- Ministry reports with no place given (the fires, the machinery) take Peking with "Check: the place" (ruling 126).
- The Center's acts that name provinces only as addressees or subjects keep `ok:fields-place` with no place.
- The reader's three place keys (Tanzhou, Tanghe, Sheng county) stand.

## Duplicates

None of the 51 adds has a twin in the tree, the ledger or the open patches. Every "a duplicate of ...?" flag (46) and every "one event?" warning patch-check prints is a distinct entry: settle all with `--take keep`. They share a day and thread only; the tree's entries on those days are chronology lines on other acts (Zhou, Yang Shangkun, Chen Yun, Zhu De, the Secretariat).

## Texts the reader listed as not printed, and others

- The Ningxia committee's report of Feb. 21: not printed. The Center's reply gives its subject, its three ways and its two points.
- The province table of the Mar. 30 grain notice: not printed.
- Printed in full: the Tanzhou report (pp. 317–339), Su Jie's report (pp. 342–346), the fires report (pp. 347–348), the machinery report (pp. 349–351), the Propaganda Department's report (pp. 353–356).

## "Made public"

*Wenxian* XIV (1997) prints the Tanzhou documents (pp. 188–214), Mao's letter of Mar. 13, the Propaganda report, the Sixty Articles letter (221–224) and the investigation letter. The Tanzhou entries, which rest on that printing, say 1997. It does not print Su Jie, the fires, the machinery report, Ningxia, or the notices of Mar. 27 and Mar. 30, and 2013 stands for them.

## Out under R1

The Propaganda report's examples of 1958 and April 1959 (the *Zhongguo funü* piece and its book, *Xuanjiao dongtai* and the Women's Federation notice, the *Xin guancha* piece, the Guangdong book) and the depot's 1959 task.

## What waits

- The days of the Tanzhou report and of Su Jie's visit (the report is dated only "By Feb. 9").
- The county 红沅 as printed (perhaps Hongyuan 红原), with a Check.
- Whether the Shenyang depot's model-honoring meeting met, and when.
- The places of the central ministries' reports and of the Northeast Bureau's comment.

## Time and R0

The month took from about 13:50 to 14:20 UTC on Dec. 3, 2026, across one break in context. I cannot tell the tokens. Under R0 nothing was disregarded: the brief limits nothing, and nothing was left out on any ground but R1.
