# cuhk-waiting-jin: the audit

Auditor: Opus. Patch: `inbox/2026-12-10-cuhk-waiting-jin.yaml`, corrected in place; `./bib patch-check` gives 0 errors. Not merged, built, committed or pushed. The audit brief, `notes/briefs/cuhk-history-audit.md`, opens with R0, and I set nothing aside under it.

## What I checked

- Every op in the patch, against its page in the Drive scan of Jin, *Chen Yun zhuan*, III, and against the EPUB.
- Bo Yibo, *Ruogan zhongda juece*, II, 1051–52, on the page images.
- The page offsets. Jin's printed page is the PDF page plus 1001 on every page I opened. Bo's is the PDF page plus 566 (PDF 485 is p. 1051, PDF 486 is p. 1052).
- The entries the patch touches, as they stand in the tree today.
- The Wang Gengjin row at the end of `sources/people.yaml`. It is sound.

## How the cites now read

- The reader cited a page and then the chapter's note number, as "1322 (ch. 32 n.30)". The note number is the EPUB's. It is not printed in the book, whose notes start again at ① on each page.
- Under R35a a page, the page's note, and both are three different cites. So every cite now names the page and the printed note: "1322 and n.1", or "1236–37 and 1237 n.1" where the text runs over pages.
- I took every "ch. N n.X" out of the parentheticals. R26a keeps locators out of them.
- I also took out "the book gives no note" from a parenthetical, for the same reason.

## Errors in the reader's cites, now put right

- The Apr. 4 Hangzhou entry: the words to Wang Daohan are dated Apr. 10 in 1304 n.2, not Apr. 4. The cite came off that entry. The words now go in by add-words, with the day.
- The Feb. 8, 1962 entry: the reader cited 1306 for the buying power. The buying power is on 1307, and the record behind it is 1308 n.1. The cite is now "1306–8 and 1308 n.1".
- The Apr. 19, 1962 entry: the Center's notice is in the body of 1321, not 1322. Xue Muqiao's words are on 1322 and belong to the Liu Shaoqi entry. They came off the Apr. 19 line.
- The Mar. 7, 1962 entry: Chen Yun's heart trouble is on 1327. The page is added.
- The Jan. 18, 1961 entry: the passage begins on 1234.
- The Jan. 19, May 31 and June 16, 1961 entries: the page spans were short. They now give every page the text runs over.
- The Fuyang trip: the reader wrote that they found few people. The book says they found no one. The line now says so.
- Bo II, 1052: the reader wrote that Bo does not give Chen Yun's report. Bo gives its gist: farming hurt and slow to recover, and "争取快，准备慢". That is now in the line, by add-words.
- The reader's page range, 1231–1342, runs into chapter 33. Chapter 33 begins before p. 1341. Chapter 32 ends about p. 1336.

## Entries changed or added

- The Fuyang trip had id `cal.1960-10.china-famine-2`, at "Oct., after the 28th". Jin 1233 and n.3 gives the trip as Oct. 28 to Nov. 2. I dropped that claim and claimed `cal.1960-10-28.china-famine`, Oct. 28–Nov. 2, at Fuyang. It follows Chen Yun's move into Anhui that day (`cal.1960-10-28.china-leadership-7`). Its forward See to Nov. 2 is gone; the Nov. 2 entry is reached from the report entry instead.
- `cal.1961-02-07.china-famine`, Feb. 7–11, 1961: Chen Yun at the Xingang docks, Tianjin (1236).
- `cal.1961-02-12.china-famine`: Zhou Enlai forwards Chen Yun's letter of the 11th to Liu Shaoqi, Peng Zhen and Tan Zhenlin, and notes that Chen Guodong has been told of the canvas grabs (1237).
- `cal.1961-04-04.china-industry-chemicals`: Chen Yun at Hangzhou phones Lin Haiyun on how long imports take, and says to try for small imports from August (1258 and n.2). It follows the forum entry of the same span.
- `cal.1962-01-07.china-economy`: the Finance and Trade Office's report to the enlarged work conference (1309).
- `cal.1962-01.china-economy`: the State Planning Commission's draft plan for 1962, 6.07 billion yuan of capital construction (1309).
- `cal.1962-02.china-agriculture-8`, Feb., after the 8th: the group on how fast farming can recover is formed (1309).
- `cal.1962-03.china-economy-2`, Mar., after the 18th: the State Planning Commission revises the 1962 draft; most heavy-industry targets 5 to 20 percent lower; construction from 6.07 to 4.6 billion yuan (1327).
- `cal.1962-08-25.china-retreat-1962`: Chen Yun writes to Yang Shangkun asking leave from the Tenth Plenum (1335 and n.1).
- Words added on entries already in the tree, each with its page:
  - Jan. 8, 1961: small investment in textiles and light industry (1238 and n.2).
  - Feb. 11, 1961: the iron grabs, the Czech ship, the canvas grabs (1236–37).
  - June 15, 1961: the cotton figures (1238–39).
  - Apr. 22, 1961: the Nanjing and Hangzhou meetings, the soda works, his weaker heart (1259–60).
  - Nov. 24, 1961: the people at the forum (1292).
  - Feb. 8, 1962: Liu Shaoqi's idea of owing wages, Chen Yun's answer, the Tan Zhenlin and Liao Luyan group (1307–8 and 1308 n.1).
  - Feb. 23, 1962: Chen Yun agrees to the State Council meeting and asks that the ministries' Party groups attend (Bo II, 1052).
  - Feb. 26, 1962: the gist of Chen Yun's report (Bo II, 1052).
- Names added: Peng Tao, Chai Shufan, Xue Muqiao, Liu Bin, Liu Shaoqi, Tan Zhenlin, Liao Luyan, Li Fuchun, Li Xiannian.
- Times: the Feb. 11, 1961 letter gets the afternoon (Jin 1236). The July 12, 1961 letter gets the morning (Jin 1278).
- The edit on `cal.1961-01.china-leadership` was rebased to efc3e9bf. The tree had changed since the reader's base. It now carries the Yao Yilin card and a gloss.

## Day order (R25c)

- Feb. 11, 1961: the reader's patch made the letter follow the return to Peking. The letter is of the afternoon (Jin 1236). The return is of the evening (the nianpu, III, 73). I reversed it: the return now follows the letter.
- Oct. 28, 1960: the Fuyang trip follows Chen Yun's move into Anhui.
- Apr. 4–10, 1961: the phone call to Lin Haiyun follows the forum entry.

## One default taken (for the owner to pass on)

- The Liu Shaoqi instruction (`cal.1962-02.china-retreat-1962-2`) stays at "Feb., after the 23rd". Xue Muqiao (1322 and n.1) puts it after the Xilou meeting. The book does not give the day. The group first met Mar. 7, and Chen Yun was named its head Apr. 19, so it may fall in March or April. The Check says so. If a reader finds the day, the entry moves.

## Same-day warnings at the merge

- Take keep on each. None is a duplicate.
  - `cal.1960-10-28.china-famine` against `cal.1960-10-28.china-leadership-5`: a different place and act.
  - `cal.1960-10-29.china-famine` against `cal.1960-10-29.china-leadership-6`: Zeng Xisheng's report, not Zhou Enlai's speech. Whether the meeting is the enlarged Politburo of `cal.1960-10-29.china-leadership-4` is in the entry's Check.
  - `cal.1960-11-08.china-famine` against `cal.1960-11-08.china-leadership-10`: the Hebei notice, a different act.
  - `cal.1960-11.china-famine-3` against the month's other entries.
  - `cal.1961-04-04.china-industry-chemicals` against `cal.1961-04-04.china-leadership-11`: the phone call is its own act.
  - `cal.1962-02.china-agriculture-8` against `cal.1962-02.china-agriculture` to `-7`.
  - `cal.1962-02.china-retreat-1962-2` against `cal.1962-02.china-retreat-1962` and the month's leadership entries.
  - `cal.1962-03.china-economy-2` against `cal.1962-03.china-economy`: the plan's revision, not the group's work.
- Combine none.

## For the session

- People named in entries with no name key: Wang Daohan 汪道涵, Lin Haiyun 林海云, Xu Jiatun 许家屯, Xu Chi 徐驰. Qin Zhongda 秦仲达 is named only in a note.
- A work Jin cites with no card: Qin Zhongda's article in *Zhongguo huagong bao*, Apr. 19, 1995 (1258 n.3).
- Jin cites Bo Yibo's revised edition of 1997, vol. II, 1085–86. Its card is `w.yibo-ruogan-zhongda-juece-yu-1997`.

## The reader's list of cites still to give

- Nothing in it breaks R18. Every item it names is an event the tree already has, with the cite still to give.
- Its last item said that a missing entry "is a lead". R50 says an event a source dates is never a lead. I tested both items against the tree. The Mar. 25, 1962 report is entered (`cal.1962-03-25.china-leadership-2`). The early-April hearings are entered (`cal.1962-04-02.china-leadership-2`).
- I tested the rest of chapters 30 to 32 for dated events not yet in the tree. I added the eight new entries listed above. Every other dated event I found is already in the tree.

## Waits for a Sonnet reader

- The Jin cites on the entries the reader listed as still needing a page. I did not read those pages against those lines, and they wait for a Sonnet reader:
  - the Dec. 24–Jan. 13 conference and Mao Zedong's words of Dec. 30;
  - the Jan. 18, 1961 speech, beyond the two notes cited;
  - the Jan. 9, 1961 grain-price report;
  - the sweets, and Yao Yilin's recollection beyond 1245 nn.2–3;
  - the soy supply of Dec. 8, 1961;
  - Liu Shaoqi's May 31, 1961 speech, beyond what is cited;
  - the Mar. 4–8, 1961 chemical hearings;
  - the Apr. 4–10, 1961 Hangzhou forum, beyond 1258 n.2 and 1304 n.2;
  - the Apr. 16–20, 1961 Nanjing visit;
  - the May 16 report and the letters of May 17, 1961;
  - the Qingpu inquiry;
  - the July 26, 1961 Jiangsu talk;
  - the Lushan work conference;
  - the coal forum, beyond 1289 n.2;
  - the metallurgy forum, beyond 1293 nn.1–2;
  - the Seven Thousand Cadres speeches;
  - the Shaanxi meeting of Feb. 8, 1962, in the morning (1303 n.2, 1306 n.1);
  - the Mar. 25, 1962 report (1309 n.1, 1310 n.1) and the April hearings (1327), as Jin tells them;
  - the Finance Group's meetings of Mar. 7–8 and Mar. 12–18, 1962;
  - the Apr. 30, 1962 report;
  - the May 7–11, 1962 conference and Deng Zihui;
  - the July 1962 entries;
  - Zhou Enlai's speech of Mar. 8, 1962 (1322 n.3, 1325–26 n.1).
- The records Jin's notes name, behind "To check:" on each entry: Chen Yun's speeches and letters, the recollections of Xue Muqiao, Yao Yilin and Wang Gengjin, Deng Liqun's interview, the minutes and reports. None was sought in this run, and each waits for a Sonnet reader.
- Bo Yibo II, 1050, where his account of the six measures begins. Not read in either pass. It waits for a Sonnet reader.
- Witness rows for Jin. There is no witness file for the book, and none was made. That waits for a Sonnet reader.
