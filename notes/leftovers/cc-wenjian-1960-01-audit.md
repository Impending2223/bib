# Audit: Zhonggong Zhongyang wenjian xuanji, vol. XXXIII, January 1960

Opus audit of the Sonnet reader's patch `inbox/2026-12-02-cc-wenjian-1960-01.yaml`, corrected in place. Wednesday, Dec. 2, 2026, about 6:51 to 7:15 a.m. UTC (10:51 to 11:15 p.m. Pacific, Dec. 1). Nothing merged, built or committed.

## What was read

- The copy: the Drive PDF of vol. XXXIII (619 pages, a scan with no text layer), fetched fresh into a scratch directory and deleted after. The printed page is the file's page less 11, checked on pp. 1, 2 and on every page read (each image shows its folio). The copyright page (Renmin chubanshe, June 2013, priced at 124 yuan) has no marking for internal circulation, so "Made public: 2013" stands.
- The contents, pp. 1–4 of the front matter: 24 documents dated January 1960, printed pp. 1–50, as the reader listed.
- Every page from 1 to 50, read as an image. No OCR was used, so nothing was affected when another agent stopped tesseract.
- The calendar's China entries for every day the patch touches, and for the whole of January and early February, searched by subject in English and Chinese. Also the ledger, and the two other open patches (the agricultural documents start in April 1960; the Wuhan *wansui* has only Jan. 9, Jan. 17 and a month-dated item, none the same).

## Verdict

The reader read the documents closely. The figures, dates, addressees and gist of every line hold on the page, with one error of sense (Jan. 24: landlords, rich peasants, counterrevolutionaries and bad elements are "all expelled" outside the 1 percent, not just set "apart"). The faults were of scope and length:

- Four reports printed with dates of their own were folded into the Center's later acts. This breaks R17 and the binding ruling of the vol. 13 audit (`notes/book-checks/jianguo-yilai-zhongyao-wenxian.md`, doubt 2 as overruled): a forwarded report the volume prints with its own date is a paper of its own (R8) and an act of its own. The four: Li Xiannian's of Jan. 13, Public Security's of Jan. 14, Agriculture's of Jan. 15 and Finance's of Jan. 16.
- Events the texts date, or that are dated by their report under R15a, were left in a line or left out: Li Xiannian's study meeting before the Jan. 11 conference; the Ministry's call to the localities on Jan. 14; the Tongren fire; the Heilongjiang conference; Zhejiang's report and meetings; and the telephone conference set for Feb. 2. That last one was put off "for the February run", which R5 does not allow.
- Lines of 150 to 250 words. They are now about 100 to 125. The longest are Li Xiannian's report (about 140; it covers both grain and cotton), the Tibet reply (about 130; a policy in three tiers plus the death-sentence rule) and the Finance report (about 125; its figures).
- No `follows` was written. Ten are now added.

## Ops

The reader's patch: 21 adds, 1 edit, 6 add-words, 4 cites, 1 src (33 ops). As it now stands: 31 adds, 1 edit, 6 add-words, 4 cites, 1 src and 10 follows (53 ops). `./bib patch-check`: 0 errors, 29 warnings, all duplicate flags or the edit's "sets only n" note.

- Held as written (8): the Nanzhao fire (Jan. 11), the Yangxin fire (Jan. 12), and the cites on Jan. 12, Jan. 14 (the report's figures, p. 21), Jan. 16 (two) and Jan. 26. Also the src row on Jan. 26.
- Corrected (26):
  - All 21 adds. Seventeen were trimmed or reworded. Four were cut down to the Center's own act, now that the reports they forwarded are entries of their own: Jan. 21, 22 (fires), 22 (tax) and 23 (jute).
  - Jan. 11: "on Mao's instruction" moved to the study meeting, where the report puts it; Mao's tag goes with it.
  - Jan. 24: the expulsion clause fixed.
  - Jan. 13: the "cooking for more" method (做饭增量法, not to be publicized), which the reader left out of the eight standards, is now in the line.
  - The Jan. 26 edit: the volume's cite given a parenthetical, and the settling sentence written out.
  - Three add-words trimmed: Jan. 15, Jan. 16 (science plan), Jan. 30 (Taiyuan).
- Struck: none.
- Added (10 entries):
  - `cal.1960-01-11.china-famine-2`: Li Xiannian's study meeting, by Jan. 11.
  - `cal.1960-01-13.china-famine`: Li's report.
  - `cal.1960-01-14.china-political-legal-2`: the Ministry's call to the localities.
  - `cal.1960-01-14.china-political-legal`: its report.
  - `cal.1960-01-14.china-agriculture`: the Tongren fire, 175 dead, by Jan. 14.
  - `cal.1960-01-15.china-agriculture`: the jute report.
  - `cal.1960-01-16.china-economy`: the tax report.
  - `cal.1960-01-19.china-famine-2`: the Heilongjiang conference and report, by Jan. 19.
  - `cal.1960-01-27.china-agriculture-2`: Zhejiang's report and its cadres' meetings, by Jan. 27.
  - `cal.1960-02-02.china-agriculture`: the Secretariat's telephone conference, with "Check: that it took place as announced".
  - All ten are claimed in the ledger.
- Added (10 follows):
  - Four rest on the records' words: the conference after the study; the report after the day's call; the Center's forwardings on Jan. 19 and Jan. 27 after the reports they forward.
  - Six rest on the printed order alone, the volume being in date order: Jan. 15, 22, 23, 25, 26 and 30.

## Duplicates

None of the 21 adds, and none of the 10 new entries, is an entry already in the tree, the ledger or the other open patches. Every duplicate flag patch-check raises is a distinct event and should be settled with `--take keep`. The flags fall on: Jan. 1, 7, 11 (three adds), 12, 14, 19 (two), 21, 27 (two) and Feb. 2. The tree entries they name are newspaper items, Yang Shangkun's travels, Zhu De's inspections, Jintang's and Tangshan's reports, and the Agriculture Ministry's report of Feb. 2. The close relations, which are not duplicates:

- Jan. 14, Mao's comment on Li's report: another act. Its line repeats the report's first figures, now cited to p. 21.
- Jan. 17, the Shanghai meeting's approval of the plan: another act from the Center's instruction of Jan. 30, which points back to it.
- Jan. 23, Peng Zhen's sending of the grain-stocks forwarding: another act from the forwarding of Jan. 26.
- Feb. 12, Tan Zhenlin at the national finance-trade secretaries' conference: that is the conference the Jan. 25 approval names for February. It is in the tree, so no entry was added for the plan.

## What was left, and why

- Acts before Jan. 1, 1960 are outside the span (R1, R18; ruling 121). Each stays named in the January entry that tells of it: the Inner Mongolia telegram of Nov. 7 and the Tibet Work Committee's telegram of Nov. 9, 1959 (both under "To check:"); the finance department heads' meeting of November 1959 (the Jan. 16 note); the Center's conferences of Dec. 8 and 18, 1959 (the Jan. 13 note); the export drive "after last November" (Jan. 25 directive).
- The Agriculture Ministry's earlier proposal of 3.5 million mu "at the agricultural secretaries' meeting" is named in the Jan. 15 line, not entered. The report gives it no date. The likeliest meeting is the telephone conference of Dec. 18, 1959 (p. 24), which is outside the span. The owner can rule it in as an entry dated "By Jan. 15".
- Ten forwarded reports and papers the volume does not print, and gives no date of their own, are named in the Center's entries and stand under "To check:": Beijing's report on Party-member experts, the trade unions' report, the Statistical Bureau's survey, the Central Organs' request, the Transport Work Department's key points, the Foreign Trade Ministry's report, the Finance and Trade Work Department's report, the Grain Ministry's report, the Taiyuan resolution, and the Planning Commission's report. This is the default taken: an unprinted, undated report is told in the line of the act that forwards it, and is not made a "By" entry with nothing of its own to say. Where the Center's text tells of a dated event or a meeting, as in Heilongjiang and Zhejiang, that event has been entered. To overrule: each becomes an entry dated "By" the forwarding's day.
- `cal.1960-01-15.china-leadership-5` (Yang Jisheng's line, about 200 words before this patch) still runs long. Its text is Yang's, not this volume's. A later pass on Yang Jisheng should trim it, or split the classing standards from the counts.
- Place: the Ministry entries (Public Security, Finance) take `place: peking` as the Ministry's seat, each with "Check: the place". The Center's documents take none, as in the vol. 13 audit. The Agriculture Ministry's report asks to go "to the comrades at the meeting", which may put its writers at Shanghai, so it takes none.

## The cost of the month

About 25 minutes of wall time for the audit, from fetching the copy to patch-check (the clock read 6:51 a.m. UTC at the start and 7:11 at the last patch-check); each patch-check run takes about 25 seconds. The 50 page images and 5 front-matter images were read directly. Tokens: I cannot count them exactly. The context used was roughly 230,000 tokens in all, with the page images (about 1,000 to 1,500 tokens each) at about 70,000 of it.
