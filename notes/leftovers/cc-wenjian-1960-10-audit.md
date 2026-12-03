# Zhonggong Zhongyang wenjian xuanji, vol. 35, October 1960: the audit

This is the Opus audit of the Sonnet reader's patch `inbox/2026-12-03-cc-wenjian-1960-10.yaml`, corrected in place on Thursday, Dec. 3, 2026. Nothing was merged, built or committed. `./bib patch-check` ends with 0 errors and 211 warnings. The warnings are "one event?" notes, duplicate flags (settled below), two notices that an edit sets only `n`, and tag notices. `./bib fields --patch` finds nothing in 121 entries. `tools/daybook/leaveouts.py` finds no leave-out line without a ground, on the reader's note and on this one.

## What was read

- The contents pages (file pp. 13–23). The printed page is the file page less 26, as the reader said. October holds 30 documents, printed pp. 179–332. The Anhui document at p. 333 is dated Nov. 1 and belongs to November.
- Every page of the 30 documents, as page images at 105 dpi, and the tables and dense figures at 110–140 dpi (pp. 183–186, 195, 225–226, 313–316, 321–322, 327–328).
- The calendar's China entries for every day the patch touches, with `./bib show` on each entry the patch edits, cites, adds words to or orders against; the ledger; and the patches open in `inbox/`. No open patch touches an entry this patch touches.

## The verdict

The reader read the month whole and entered nearly every act. Its main faults were these:

- Lines too long. Many lines ran 125–200 words.
- Places on the Center's own lines.
- Forward pointers: 71 notes said "See" a later entry.
- Three adds that are no entries: one duplicate and two whose figures fall before 1960.
- A few misread words and figures.
- Wrong "Made public" years where *Jianguo yilai zhongyao wenxian xuanbian* XIII (1996) printed the text first.

## Corrections of fact

- Doc. 1, the Heilongjiang report: the committee stressed its five points at the plant's on-site meeting of June 13. They did not come after it.
- Doc. 1, the plant's costs: the plant's own material gives February's fall as 2.7 percent (p. 195). The Heilongjiang report gives 4.27 (p. 183). The plant's line now gives 2.7, with a "Check:" naming both.
- Doc. 1, Wu Guangming's group: the file was traced by the group's tool keeper, not the tool room's.
- Doc. 3: three of the place entries rest on p. 220, not p. 221. The 1.5 million construction staff are the cut the Center requires this year, to be sent back to support farming.
- Doc. 5: the Center's approval of Tan Zhenlin's report was first printed openly in this volume (2013), not in 2023. Its old "To check:" is answered and its Check narrowed.
- Doc. 6: the minutes do not say "only unfinished and matching works, none new". They lower supply standards from the prefecture up, the Center's offices included, and ban "back-door" special supply. They also say communes as a rule draw no accumulation fund from the teams.
- Doc. 18:
  - "Transport Ministry" is the Communications Ministry.
  - At Tianjin a through train must be unloaded in three lots. The reader had "only three lots can be unloaded".
- Doc. 19: "every province, county and commune" is the minutes' wording. The Center's own words are that every region carry out the five-point policy and every committee put it first.
- Doc. 20:
  - Nie Rongzhen says some of the accidents were political sabotage.
  - The Swiss watch firms are given in Pinyin from the characters, *Luoma* 罗马 and *Yingnage* 英纳格. The reader had guessed brand names.
- Doc. 24: the Education Ministry's rules were first printed openly in *Wenxian* XIII (1996), 652–654, not in 2013.
- Doc. 28:
  - The reader's report line gave Shanxi's 4.1 million field workers of 5.6 million (73 percent) as this year's. The page gives them as 1957's, so they are out (R1).
  - April–May's 2.4 million (48 percent) was missing. It is now an entry.
  - The table's 15,000 are in management-district industry (0.3 percent).
- Doc. 29:
  - Liaoning's floor space (1949, 1952, end of 1958) is all before 1960.
  - Nanjing's 800,000 and Guangzhou's 510,000 square meters held by commune factories are 1958 figures.
  - All of these are out (R1, ruling 121).
  - The housing report is printed in *Wenxian* XIII (1996), 656–659. Its six place entries now say "Made public: 1996".
  - The Center's comment says that the shortage tells on the workers' zeal and health. It says that the offices and guest houses tell on the Party's ties with the workers. The reader's added words had merged the two.
- Doc. 30: the half *jin* a head is what cotton growers may keep.

## The ops

The reader handed in 171 ops: 105 adds, 20 follows, 19 place-keys, 13 cites, 8 add-words, 5 edits and 1 check. The patch now holds 196 ops: 121 adds, 26 follows, 23 place-keys, 12 cites, 7 add-words, 5 edits, 1 check and 1 names.

- Checked: all 171, each against its page.
- Changed: 101 adds, 3 edits, 6 add-words, 7 follows and the check.
  - The line itself changed in 29 adds.
  - The place changed in 27 adds.
  - The rest lost forward pointers or a doubled phrase in the note.
- Held as they were: 46 ops (19 place-keys, 13 follows, 11 cites, 2 edits, 1 add-words). The two edits that settle the old Checks on `cal.1960-10-07.china-famine` and `cal.1960-09-20.china-famine` stand. Each keeps "Check: the first open printing", since this volume (2013) may not be the first.
- Lines brought to about 100 words (R8a, ruling 114): 33 lines and added words were cut from 120–200 words. Some are still longer than 110 words, for these reasons:
  - The Shanxi labor report (`cal.1960-10-12.china-agriculture-3`, about 125) is a 14-page record of figures and measures.
  - Four Center lines (the steel notice of Oct. 8, the shipments notice of Oct. 11, the autumn procurement directive, the cotton directive) run 115–125. Their figures or their list of addressees are the substance.
  - The Heilongjiang edit and the Shenyang, Nie and appended-paper lines run 110–125, partly for the Chinese titles they keep.
- Struck:
  - Four adds, their ledger claims released:
    - `cal.1960-09-30.china-economy-18`, the Center's approval of the truck report. It duplicates `cal.1960-06-27.china-economy`. It is now a cite there: XXXV, 281, the four ministries' report recalling the approval.
    - `cal.1960-10-04.china-economy-11`, a West German plant, from the inspections of 1957–59 (R1).
    - `cal.1960-10-15.china-center`, Liaoning's floor space of 1949–58 (R1).
    - `cal.1960-09-10.china-agriculture-2`, the Hubei conference. It moved to `cal.1960-08-28.china-agriculture-2`, "By Aug. 28", since the conference agreed the ten measures dated Aug. 28.
  - The add-words on `cal.1960-10-07.china-famine`. They repeated the tree's line.
  - The cite of XXXV, 304–305 on `cal.1960-10-24.china-leadership-5`. The volume does not print the Guizhou material, nor Zunyi or the 4 million yuan, so it cannot be cited for that line. Its Check now points back to the Oct. 22 entry.
  - The cite on `cal.1960-10-07.china-leadership-5`. It was folded into that entry's edit, as the first source read, to avoid a conflict on `n` at the merge.
- Forward pointers: 71 notes said "See" a later entry or a report that follows them on the day. These were struck, as in the August and September audits; a note points back.
- Places (R25a, ruling 126 as amended):
  - The Center's and the Secretariat's own lines keep no place, as in July to September. That covers 23 lines; their "Check: the place" went with it.
  - Tan Zhenlin's and Nie Rongzhen's reports and the blue-asbestos group's meeting lost Peking too, since none is a ministry's report.
  - Eight of these lines name places only as their subject, so they now carry `ok:fields-place`.
  - Ministry and Party-group reports keep Peking, with "Check: the place".
  - Jiangsu's housing entry drops Nanjing.
- Added: 20 entries, 7 follows, 4 place-keys (Xiangyang, Suixian, Xiaogan, Leipzig), 1 cite and 1 names op (Mao on the Hubei–Fujian directive's added words). Every new id was claimed in the ledger first.
  - Heilongjiang report of July 9 (doc. 1), all "By July 9", made public 1996:
    - the Fifth Bureau's group tests Wu Guangming's group;
    - the Mudanjiang Rubber Plant's "four-two-two" system;
    - Hua'an and Qinghua rotate workers and cadres;
    - Qiqihar's single-machine cooperation;
    - Qinghua's three-combination designs, 45 percent of the first five months' design work.
  - Qinghua material of June 10 (doc. 1), all "By June 10":
    - the first quarter's new products;
    - Zhao Rui's cadre labor group in Workshop 3;
    - the planning section's study of Mao's writings;
    - the production section's 6,217 problems;
    - Workshop 5's 336 worker-managers.
  - The Geology Ministry Party group's report, "By Oct. 4" (doc. 2).
  - Hubei, all "By Sept. 10" except the conference (doc. 4):
    - the committee's separate report on the situation;
    - Xiangyang's grain shipments;
    - Suixian's and Xiaogan's water works and rice;
    - the conference, "By Aug. 28", as above.
  - Writers asking of their own accord for lower fees, "By Sept. 24" (doc. 12).
  - The Chinese delegation's report from the Leipzig fair, "By Oct. 4" (doc. 20).
  - Shanxi (doc. 28):
    - the April–May field labor;
    - the provincial cadre who found a landlord or rich peasant as a district's accountant, "By Oct. 12".
  - Added to the lines:
    - Hubei's spring famine and summer grain (doc. 4);
    - the 1.5 million staff (doc. 3);
    - the secrecy the Shenyang directive asks (doc. 7);
    - the sabotage (doc. 20);
    - Shanxi's two stages, 460,000 and 640,000 (doc. 28);
    - the Chairman, named as Mao, on the capital construction report (doc. 3; ruling 130 as amended).
  - Follows (R25c): each report follows the "By" items it tells, and each forwarding the report it forwards, on the same day. New links:
    - Heilongjiang's report after its five items;
    - the Qinghua material after its five new items;
    - the Hubei report after its four;
    - the Geology report after the group's meeting, and the Center after both;
    - the writers' request after their own;
    - Nie's report after the appended paper, and the paper after the Leipzig report;
    - Shanxi's report after the accountant item;
    - the Center's forwarding of Shanxi's report after Zhou Enlai's approval of the comment, `cal.1960-10-27.china-leadership-4`.

## People (ruling 130)

- New register row at the end of `sources/people.yaml`: Zhao Rui 赵瑞 (`zhao-rui`).
- The reader's six rows (wu-guangming, wang-yuzhen, mei-bai, li-ping, mao-qihua, zhi-shichang) were checked against the pages.
- Every name in an add's "Names:" has its `name:` tag, and every tag its name. Mao is named and tagged on:
  - the capital construction report (to "the Center and the Chairman");
  - the Shanxi report;
  - the Qinghua study item;
  - the Hubei–Fujian directive's added words.

## The unprinted items

The brief's list (the 1961 control-figure tables, the State Economic Commission's report, the Commerce Ministry's briefings, the *Neibu cankao* item) is September's, and so are its figures: "34 documents, printed pp. 1–178", "about 130 entries and 153 ops", "27 ok:fields-place", "9 register rows", Du Jinzhi. October's texts that the volume does not print are these. Each stands behind "To check:" in its entry.

- The Geology Ministry Party group's report and the group's decisions and members (doc. 2).
- The Shenyang outline (doc. 7).
- Mao Qihua's paper (doc. 10).
- The former First Machine-Building Ministry's report on defense quality (doc. 16).
- The Peking committee's report of Oct. 6 (doc. 21).
- The Public Security Ministry's outline (doc. 23).
- The Guizhou material (doc. 25).
- Shaanxi's request (doc. 26).
- The Commerce and Textile Ministries' cotton report (doc. 30).
- The Leipzig delegation's report and the Hubei committee's report on the situation, which the volume only mentions.

## Duplicate flags at the merge

Every flag patch-check now raises is for an entry distinct from the one it is flagged against, so each should be settled `--take keep`:

- The patch's own siblings: the "By" items of one report flagged against each other and against the report and its forwarding.
- Tree entries of the same day that are other events:
  - `cal.1960-02.china-economy`, `-2`; `cal.1960-03.china-economy` to `-3`; the April China entries; `cal.1960-05.china-agriculture`, `-2`; `cal.1960-06.china-agriculture`; `cal.1960-06.china-leadership-13`.
  - `cal.1960-06-10.china-leadership-5` (Peng Zhen); `cal.1960-06-13.china-leadership-5` and `-8` (Shanghai).
  - `cal.1960-07-09.china-economy` (the nine provinces' meeting) and `cal.1960-07-09.china-leadership-6` (the Heilongjiang report the items precede).
  - `cal.1960-08-28.china-agriculture` (the ten measures the conference precedes).
  - `cal.1960-09-17.china-economy` (Chongwen wages); `cal.1960-09-30.china-leadership-11` (control figures).
  - `cal.1960-10-04.china-leadership-10`, `-12` and `-13` (Chen Yun, and the two-participations directive).
  - `cal.1960-10-07.china-leadership-5` (Tan's report, against the Hubei forwarding); `cal.1960-10-10.china-leadership-7` (the finance minutes); `cal.1960-10-12.china-leadership-10` (Laiwu); `cal.1960-10-18.china-leadership-12` (Chen Yun at Zhengzhou).
  - `cal.1960-10-22.china-leadership-6`, `-7` and `-12` (Bishan, Hunan, the key-schools decision the rules follow); `cal.1960-10-29.china-leadership-4` (Zhou at the Politburo).

One pair needs a judgment at the merge. `cal.1960-10-27.china-agriculture` (the Center forwards Shanxi's report) is not flagged against `cal.1960-10-27.china-leadership-4` (Zhou Enlai approves the comment). Both are kept as two acts, the approval and the issue (R17), and the first is ordered after the second. If the owner takes Zhou's "approval" to be the issue itself, the add becomes a cite there.

No true duplicate is left in the patch. The one found, the truck approval, was made a cite.

## What waits, and on what

- `cal.1960-10-24.china-leadership-5`: whether the Center's document of Oct. 22 on Guizhou (`cal.1960-10-22.china-famine`) is the Zhongfa [60] 865 of Oct. 24 that Dikötter cites. It waits on the document's number, which the volume does not print.
- The Heilongjiang report's February cost figure (4.27 percent) against the plant's own (2.7). It waits on a second copy.
- The pre-1960 doubts: Zhao Rui's trial and the writers' request for lower fees each carry "Check: whether it falls before 1960".
- The Leipzig fair: spring or autumn.
- `cal.1960-10-12.china-famine-3`: whether the Yongding ration and levy figures are the report's or the Center's.
- The Hua'an plant's place.
- The places taken by ruling 126 each wait on a record that names the place.
- The tree's "Check: the first open printing" on the two five-province entries stays, as in September.

## Items before 1960 (R1)

- R1 (before Jan. 1, 1960; ruling 121):
  - Liaoning's floor space, 1949–58;
  - Nanjing's and Guangzhou's houses held by commune factories in 1958;
  - the 1957–59 foreign inspections and the West German plant;
  - Shanxi's 1957 labor and sown area;
  - the outflow of 700,000 laborers from 1958 to mid-1960, which cannot be split at Jan. 1, 1960;
  - Hubei's 1956–59 comparisons of Xiangyang, Jingzhou and Xiaogan;
  - Qinghua's four designs of 1959.
- Nothing was left out under R18 or R18a.

## Time and tokens

By the session clock, the audit ran on Dec. 3, 2026 from about 06:36 to 07:15 UTC, across one context reset. The tokens used cannot be seen from inside the session.

## R0

Nothing was narrowed. The brief's figures and its list of unprinted items were September's. They were treated as errors of fact, not as limits, and October was read whole.
