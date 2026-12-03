# Audit: Zhonggong Zhongyang wenjian xuanji, vol. XXXV, September 1960

This is the Opus audit of the Sonnet reader's patch `inbox/2026-12-03-cc-wenjian-1960-09.yaml`, corrected in place on Thursday, Dec. 3, 2026. Nothing was merged, built or committed. `./bib patch-check` ends with 0 errors and 221 warnings: the warnings are "one event?" notes, duplicate flags (settled below) and tag notices. `./bib fields --patch` finds nothing in 137 entries. `tools/daybook/leaveouts.py` finds no leave-out line without a ground, on the reader's note and on this one.

## What was read

- The copy: the Drive PDF of vol. XXXV (606 pages, scanned, no text layer). It was fetched into a scratch directory and deleted afterward. The printed page is the file's page less 26, as the reader said, and every folio checked agreed. The contents run from file p. 13 to p. 23.
- Every page from 1 to 179, read as page images two at a time at 105 dpi. Some pages were read again at 115 to 200 dpi to settle a figure or a name, among them pp. 68–71 and 148–149. No OCR was used.
- The calendar's China entries for every day the patch touches, with `./bib show` on each entry the patch edits, cites or points to; `./bib find` for the April industrial secretaries' conference, the Hubei measures, the Secretariat of Sept. 4, Tan Zhenlin in Henan and the 1961 control figures; the ledger; and the patches open in `inbox/`.

## Verdict

The reader covered all 34 documents and kept each report apart from the Center's forwarding of it. Most figures held. The faults were these:

- Some figures and words were misread.
- Two adds duplicated entries already in the tree.
- Many rich lines ran 125 to 200 words.
- A number of acts and states at named places were left inside other lines.
- 27 entries had no place where the record names one.
- Nearly every "By" entry pointed forward to the report that tells it.
- The day's order was set in only two places.

Figures and words corrected:

- Doc. 13: the Pucheng mess hall serves ten dishes, not "over ten".
- Doc. 6: Guangxi's ration is one *qian* of oil, not an ounce.
- Doc. 17: the posts listed for Yunxiao add to 293, not 313. This is left as a "Check:" on the page's own sum.
- Docs. 11–12: the line now says what the page says, that Shanghai does best of all places at digging out scrap iron and steel.
- Doc. 23, the People's Bank: money in circulation at the end of July is 900 million yuan above the end of 1959, not above a year before. Lanzhou's cash is 1.3 times *over* its ceilings.
- Doc. 25, edible oil: county seats and market towns go from 4 *liang* a head to 3, not from 4.4.
- Doc. 31, Zhaogezhuang:
  - 12,974 workers heard the report, not 12,794.
  - The forty groups are of the no. 41 district (四一区), not "no. 4".
  - The ten best workers demonstrated at 98 groups' faces; they did not give "98 shows".
  - The shift leader criticized is named: Bian Zhu 边助.
- Doc. 34, wood oil: 牛犁山 is ox-plowing of the oil-tea hills, not a "Niulishan plow".
- Doc. 8: the Reply's five proposals are printed from *Renmin ribao* of Sept. 6, 1963. The reader's "Made public: 2013" was wrong.
- Doc. 10: Xi Zhongxun's report is printed from *Jianguo yilai zhongyao wenxian xuanbian* (1996), not from the Central Archives.
- Doc. 29: the Light Industry Ministry's telephone conference is dated Sept. 16 on the page. The reader's "Check: the day" is struck.
- Doc. 32: the Henan entry now tells Henan's own plan, at the four places named, dated "By Sept. 9". The *Neibu cankao* issue number moved out of the line and into the note.

## The ops

The reader handed in 153 ops: 126 adds, 14 cites, 8 edits, 2 add-words, 2 follows and 1 names. The patch now holds 197: 137 adds, 14 cites, 9 edits, 3 add-words, 27 follows, 1 names and 6 place-keys.

- Checked: all 153, each against its page.
- Changed: 88 adds, 6 edits and 1 add-words. The changes reworded, corrected, trimmed, placed or re-noted them.
- Held as they were: 52 ops, mostly cites and short "By" lines whose page bears them word for word.
- Lines brought to about 100 words (R8a, ruling 114): 22 adds and 7 edits were trimmed from 115–300 words. Some lines are still longer than that, for these reasons:
  - The edits on tree lines run 114–128 words. An expand edit keeps the tree's words, and the tree's words are long: the Center's titles in characters, and the Xi, oil and labor sentences.
  - Five adds on long records run 115–123 words: doc. 1's report, the urban grain directive, the National Day notice, the Agriculture Ministry's seed report, and the Economic Commission's report on technical innovation. Each is an eight- to twelve-page record whose figures are the substance.
- Struck: 4 adds and 1 names op. Their ledger claims were released.
  - Doc. 1: Shanghai's proposal (`cal.1960-05-07.china-economy-8`) was the report's own clause, so it was folded into the report.
  - Doc. 8: the Reply (`cal.1960-09-10.china-moscow-1960`) duplicated the Politburo's adoption of it, `cal.1960-09-10.china-leadership-2`. Its five proposals became add-words there.
  - Doc. 33: the Planning Commission's control-figure report (`cal.1960-09-27.china-economy-6`) duplicated `cal.1960-09-30.china-leadership-2`, the tree's entry of the same report dated Sept. 27. Its figures became an expand edit there (base 5eed03b0), with a names op for Mao.
  - The report's proposal on the steel combines (`-7`) was the same report's text, not a separate act. It was folded into that expand.
  - The names op on Xi's report went with Tan Zhenlin's removal from that line. Tan's departments' cut is now an entry of its own.
- Added: 15 entries, 2 add-words, 1 edit, 1 names, 25 follows and 6 place-keys (Xinle, Pucheng (Shaanxi), Liaocheng, Yunxiao, Shashi, Nanbu). Every new id was claimed in the ledger first.
  - Acts the Center or a ministry took, told inside other records (ruling 128):
    - The Center's decision that the textile departments manage man-made fibers, By Aug. 23 (doc. 2).
    - The streamlining of July, early (doc. 10).
    - The Center's decision stopping national exhibitions (doc. 10).
    - The Textile Ministry's big-character posters, the Foreign Trade Ministry's cuts, the Academy of Sciences' growth and soldiers, the two agriculture ministries' 39 institutes, the twelve largest departments, and Tan Zhenlin's departments' cut (doc. 10, all By Sept. 3).
    - The Fujian provincial and prefectural committees' instruction on cadres' style, By Aug. 29 (doc. 17).
  - Happenings and states at named places (ruling 128):
    - Hunan spreads a year's grain over 13 months, By Sept. 7 (doc. 5).
    - Pucheng's gathering of 10,500 *jin*, Aug. 1–4 (doc. 13).
    - The county committee's call of Aug. 13 for 0.2 *mu* more (doc. 13).
    - The branch's forum of old peasants (doc. 13).
    - The Donghuashi silk-bird factory's fall in output and its return in three days, By July 10 (doc. 18).
  - Add-words:
    - The Reply's five proposals on `cal.1960-09-10.china-leadership-2`.
    - The 203 new techniques the April industrial secretaries' conference fixed, on `cal.1960-04-24.china-leadership-14` (doc. 22, p. 87).
  - The two add-words the reader put on `cal.1960-09-07.china-leadership-8` were made one, of 100 words.
  - Follows (R25c): each "By" item now follows nothing and is followed by the report that tells it. Each report or forwarding follows the "By" items its record tells, all on the same day: July 10, Aug. 13, 27, 29 and 31, and Sept. 2, 3, 5, 7, 8, 9, 11, 12, 14, 18, 19 and 27. One cross-day pair (Sept. 16 after Aug. 29) was dropped, since R25c orders a day only.
- Forward pointers: 16 earlier-dated adds carried "See [[later report]]". These were struck, since a note points back, never forward, as in the August audit.

## Places (R25a)

- All 27 entries the reader tagged `ok:fields-place` were checked. Every one whose record names its place now has it, and the tag is gone. That covers the Chongwen wage reform's eight Peking items, the cash survey's six provinces, Shashi and Wuhan, and the Hunan, Heilongjiang and Shanghai–Tianjin items.
- Others were placed where the record names the place: the Yunxiao and Fujian entries, the Guangxi policies, Liaocheng, the four provinces of the Sept. 2 and Sept. 7 famine items, the eleven provinces of the mechanization count, Nanbu, and the four Henan places of the iron plan.
- Ruling 126 as amended: 16 ministry or Party-group reports with no place on the page take Peking, the seat, with "Check: the place".
- The Center's own lines keep no place, as in July and August. Two of them name cities only as their subject, and those two carry `ok:fields-place`.

## People (ruling 130)

- Du Jinzhi's characters were read from the page of doc. 17: 杜进智.
- New register rows at the end of `sources/people.yaml`:
  - From doc. 17: Liu Jinghe 刘景和, Zhao Dingliang 赵顶良, Ye Yang 叶养 and Zhang Shunqian 张顺前.
  - From doc. 31: Bian Zhu 边助.
- Every name in an add's Names list has its `name:` tag, and every tag its Names entry.
- Tan Zhenlin was taken off the Xi edit and tagged on his own entries. Mao is added by names op to the control-figure entry.

## The unprinted items

- The 1961 control-figure tables are not printed. The volume prints the Center's forwarding (p. 156) and the Planning Commission's report (pp. 156–171). The report ends by sending its reader to the attached tables, and no table follows.
- The State Economic Commission's report on emergency measures for steel (doc. 21) is not printed. The volume prints only the Center's directive approving it (pp. 79–81). That directive gives the ten-day steel figures and the six requirements.
- Neither the situation briefing nor the Commerce Ministry Party group's report on tobacco, tea and hemp (doc. 20) is printed. Only the Center's directive is (pp. 77–78).
- The *Neibu cankao* item (doc. 32) is not printed. The Center's instruction to Henan (p. 154) gives its issue, no. 3107 of Sept. 9, and its substance.

## Duplicate flags at the merge

Every flag patch-check now raises is for an entry distinct from the one it is flagged against, so each should be settled `--take keep`:

- The patch's own siblings: the "By" items of one report flagged against each other and against the report.
- Tree entries of the same day that are other events:
  - `cal.1960-05-07.china-economy`, `-2` and `-3`: cotton cloth, Sichuan fibers, Anshan.
  - The May entries: Deng on plant sites, petroleum, Baotou, cotton purchase.
  - `cal.1960-07.china-propaganda`: the Health Ministry's Shanghai conference.
  - `cal.1960-08-01.china-leadership-14`: non-staple foods for senior cadres.
  - `cal.1960-08-23.china-leadership-7` and `-8`: Chen Yun's ECG and the Textile request.
  - `cal.1960-08-27.china-economy`: Chongqing's labor.
  - `cal.1960-08-31.china-leadership-6` and `-8`: a meeting at Yangfengjiadao, and Tianshui.
  - `cal.1960-09-01.china-leadership-10`: the textile course.
  - `cal.1960-09-06.china-leadership`: the Secretariat on rations.
  - `cal.1960-09-03.china-leadership-7`, `cal.1960-09-07.china-leadership-8` and `cal.1960-09-08.china-agriculture`: the reports the "By" items come from, which they now precede by follows.

No true duplicate is left in the patch. The three found were made into a cite, add-words or an edit, as set out above.

## What waits, and on what

- The tree's lines for the Guangxi policies (`cal.1960-09-08.china-agriculture`) and the Hubei measures (`cal.1960-08-28.china-agriculture`, `cal.1960-09-24.china-agriculture`) each carry "Check: the first open printing". This volume (2013) prints all three. Whether an open printing came before it is unknown, so the checks stay.
- `cal.1960-09-11.china-economy-3`: whether the Secretariat's "recent meeting" on cadres' pay is the sitting of Sept. 4, `cal.1960-09-04.china-leadership`. The Yang Shangkun diary has that sitting on labor and wages, but the report does not name the day. The entry stays separate, with a "Check:" pointing back.
- `cal.1960-05-07.china-economy-4`: Bo Yibo's marking may fall before 1960 (ruling 121). It is kept with "Check:".
- `cal.1960-09-19.china-economy-6`: Heilongjiang's 9,000 sugar-factory staff are given in brackets as an example. Whether this was already done stays a "Check:".
- `cal.1960-08-31.china-famine`: which of the two *Neibu cankao* reports gives which part.
- The 16 Peking places taken by ruling 126 each wait on a record that names the place.
- Unprinted records stand behind "To check:" in their entries: the reports of docs. 20, 21 and 32, the Tibet telegram, the August United Front forum's record, and *People's Pictorial*, 1960, no. 14.

## Time and tokens

The month took about 40 minutes of working time, from about 05:06 to 05:45 UTC on Dec. 3. The token count is not shown to me. The work filled one context window and went on in a second, after a summary; most of the tokens went on page images, about 90 of them.

## R0

Nothing in the brief narrowed what is an entry, and nothing was disregarded. The brief's list of unprinted items was taken as a question to answer, not as a limit.
