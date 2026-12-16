# Audit of the run waiting-jin-2

Auditor: Claude (Opus), Dec. 10, 2026. Brief: `notes/briefs/cuhk-history-audit.md`. Ruling named: 114.

The run is the patch `inbox/2026-12-10-cuhk-waiting-jin-2.yaml`, the reader's note `notes/leftovers/cuhk-waiting-jin-2.md`, and the witness file `inbox/witnesses/cuhk-waiting-jin-2.yaml`.

## What I read again

I read again every page the run cites. These were Jin Chongji, *Chen Yun zhuan*, vol. III, pp. 1231–1336, in the scan, with the clean text of the ebook beside it for the words. I checked each note number against the printed page. I also read Bo Yibo, vol. II, pp. 1049–51, and *Chen Yun tongzhi wengao* (1980), pp. 129–57 and 173–76.

The wengao's copyright page reads 内部发行. It gives the first edition as November 1980 and the copy as the second printing, March 1981. The book's text ends at p. 216, so the pages "177–226" in the assignment run past its end.

I made no first reading. Every page I used was a page the reader cites or read.

## The patch after the audit

`./bib patch-check` now shows 0 errors and 3 warnings. The warnings say that three edits set only `n`. Those edits remove Checks and rewrite a "Made public:" sentence, and no additive op can do either, so the edits stand.

The patch now has no same-day warnings. The reader's new entry is gone (below), so the merger has nothing to keep with `--take keep` and nothing to combine.

The four edits come first in the file. In a merge, an edit must come before the additive ops on the same entry.

## Changes, entry by entry

**Ruling 114 (a rich record takes about 100 words).** Many of the reader's add-words ran from 150 to 500 words on lines that already had about 100. I cut them down to the decisions and the main reasons, and dropped the color and the asides. This touched Dec. 6, 1961; Apr. 4, 1961; May 30, 1961; the coal forum of Oct.–Nov. 1961; the metallurgy forum of Nov.–Dec. 1961; Feb. 8 and Feb. 26, 1962; and Mar. 7, 1962. Nothing the reader added from a page was changed in substance, except as listed below.

**Dec. 30, 1960.** I removed the reader's Check. On Jin 1234 and 1236, Mao lists the points as Chen Yun's and says he agrees with them. The page bears out the line.

**Jan. 1961, the dear sweets.** I struck the add-words. It put later accounts (the sale over three years, Xue Muqiao's 5 billion yuan) into the line, and later accounts go in a gloss (R19b). The entry's gloss already has them. I also struck the cite of Jin 1244 on "walk on two legs". The reckoning on 1244 is from the speech of Jan. 19, which is already cited on its own entry. The two-legs words are on 1243.

**Jan. 15, 1961; Jan. 27, 1962 (two entries); Feb. 3, Feb. 21, Feb. 23, Mar. 7, Apr. (two entries), July 6, July 25 and Aug. (two entries), 1962.** Each cite had a page number of another work inside its parenthetical, such as "Liu Xuanji II, 421–22". Parentheticals carry no locators (R26a). I took them out. For each record that has a card, I added a "To check:" with "cited by" Jin's note.

**Mar. 6, 1961.** The record of Mar. 6 is Jin 1256 n.1, not 1255 n.1. 1255 n.1 is the record of Mar. 4.

**Apr. 4, 1961, the Hangzhou forum.** Jin 1256–57 bears out the forum, its six half-days and who reported. It does not bear out the plan for 1962–64, which is the report of May 16 (1261). I narrowed the cite to say so. The buying group is under Jin 1258 n.1, the record of Apr. 5, not 1257 n.1. I fixed both pinpoints. I added Peng Tao's name tag.

**Apr. 16, 1961.** I reworded the end of the add-words so it reads plainly.

**May 16, 1961, the fertilizer report.** The reader left a Check that the line's "finished in each of 1962–64" did not match the report. The report itself (wengao 132–33) settles it. On p. 132 it says four or five works a year over the three years. On p. 133 it gives the steps: four begun in 1962 and finished in 1963, five begun in 1963 and finished in 1964, five more begun in 1964. I made an `edit` (`kind: correct`) that puts the steps in the line. The same edit adds the wengao, pp. 129–38, as a source read, and adds "Printed for internal circulation: [[w.chen-yun-tongzhi-wengao]] (1980)." I removed the reader's Check and pointed the Jin 1261 cite at the clause it bears out.

**May 30, 1961.** The cite of Jin "1237, 1240 and n.2" was wrong to include 1237. The words on 1237 are from the speech of Jan. 19. I made it "1240 and n.2". The line already carried two Checks: the wengao's year, and whether it was printed for internal circulation. The copy settles both. The year is 1980, and the copy is the second printing of 1981. It is marked 内部发行. I made an `edit` (`kind: correct`, with `settles:`) that follows the second Check's own instruction. "Made public:" becomes Lardy, 1983, abroad, and the *Wenxuan*, 1986, in China. "Printed for internal circulation:" names the wengao, 1980. The edit also adds the wengao, pp. 139–43, as read. It leaves a new Check: the copy prints the speech at 139–43, but MacFarquhar cites 117–18.

**May 31, 1961.** The edit is the same in kind. It settles the two Checks the line already carried. "Made public:" becomes the *Wenxuan*, 1986, with the wengao, 1980, noted as printed for internal circulation. A new Check says that the copy prints the speech at 145–54, where MacFarquhar cites 120–21 and 128. The reader's cites of the wengao (145, 146–47, 153–54) and of Jin (1248–52) hold.

**June 27, 1961, Qingpu.** The evening at the Sanguan Bridge and the next day's words ("I am one") come from Lu Kaiti's recollection of 2000 (Jin 1270 n.2). I put "By Lu Kaiti's later account" at the head of the add-words. The reader spelled the name "Lu Kaixi". It is 陆恺悌, Lu Kaiti.

**Aug. 8, 1961.** I made an `edit` of `n`. It adds the wengao, pp. 156–57 (the letter to Deng) and pp. 173–76 (the third report), as read. It adds the sentence on internal circulation. It puts pp. 158–72, the first two reports, behind "To check:", since no one has read them.

**Sept. 1, 1961.** The reader added a new entry, `cal.1961-09-01.china-sixty-articles`, for Chen Yun's speech at Lushan. Jin's notes on 1282, 1284 and 1285 date it to Mao's report meeting of the regional first secretaries on Sept. 1. That meeting is already `cal.1961-09-01.china-leadership`. A single sitting is not split by speaker (ruling 114). I dropped the new entry and its claim in the ledger. In its place I added a short add-words to the existing entry: Chen's main points, and Mao's word that Chen should write on overall balance. I also added the cite of Jin 1281–85 and the records behind "To check:". The reader's Check ("which words are Mao's of the day and which Chen's later article") goes. Jin gives both of Mao's remarks as made at the meeting.

**Oct. 14–Nov. 3, 1961, the coal forum.** Jin 1285 names the six mining bureaus as Yangquan, Kailuan, Pingdingshan, Zibo, Fuxin 阜新 and Jixi. The reader wrote Fushun in the add-words, and wrote in the Check that the two lists were the same. They are not. The nianpu has Fushun 抚顺. I corrected the add-words to Fuxin. The Check now states the real difference.

**The Xiyi guesthouse.** Jin 1285 has Chen sit nine times at a coal work conference at the Xiyi guesthouse, after his rest at Shanghai and before the forum of Oct. 14. That is a separate meeting, so it cannot share the forum's line (R17). I took it out of the forum's add-words and gave it its own entry, `cal.1961.china-industry-coal`, claimed in the ledger. Jin gives no month, so the entry is dated "1961, Sept.–Oct., before the 14th" and carries "Check: the days". Zhou Enlai's request at Lushan that Chen hold the forum is undated in Jin, and I left it out of the line. It waits for a Sonnet reader (below).

**Nov. 24, 1961, metallurgy.** I added name tags for Gao Yangwen, Lü Dong and Liu Bin. The reader's Check stands.

**Dec. 6–11, 1961.** The second add-words had the same anchor as the first. I set it to follow the first, and dated its words to Dec. 8, as Jin 1299 n.2 does.

**Jan. 30, 1962.** Mao's words that Chen does not speak till he has looked into a thing, and asked to speak said "in half a year", come from Mao's speech of Jan. 30 (Jin 1302 n.3). The reader had put them in the Feb. 8 line. I moved them to the Jan. 30 entry.

**Feb. 8, 1962, Shaanxi.** The add-words also carried Chen's words of May 21, 1988, that silence was not his temper and he would not embarrass Mao (Jin 1302–03 and 1303 n.1). Those are later words and belong in a gloss, not in the line (R19b). I struck them. The add-words now holds only the three methods and the words on Mao, from the morning's talk.

**Feb. 21, 1962.** I struck the cite of Jin 1309 n.1 and 1310 n.1 on "the plan before the meeting". Those notes are the report of Mar. 25, 1962, and they give 6.07 billion yuan, not the line's 5.95. A source that does not bear out a claim is no cite for it. The reader's Check stays.

**Feb. 23, 1962, Xilou.**
- I narrowed the cite of Jin to pp. 1310–11, which are about Xilou.
- I struck the cite of 1312–15, which is the report of Feb. 26.
- Bo Yibo 1049–51 bears out the five difficulties, the 80 billion jin, the six measures, the soybeans, the socks and the delicacies. It does not give the 6 to 7 billion yuan of notes or the 40 to 50 million yuan. The cite now says so.
- The words "of the five, the first two are basic" now cite Bo 1049, not Jin 1314, which is the Feb. 26 report.
- Jin 1302 n.4 takes Chen's reason for not speaking from the opening of the Feb. 26 report. I turned that cite into a Check.

**Mar. 7 and Mar. 8, 1962.** The line of `cal.1962-03-07.china-leadership` is Zhou's interjection at Chen's speech of Mar. 7. The reader's add-words gave Zhou's own speech of Mar. 8. That is another day's act, and `cal.1962-03-08.china-leadership` already holds it. I moved the cite of Jin 1322 n.3 and 1325–26 to the Mar. 8 entry. I added only what that entry lacked: Chen's interjections on economic accounting and on building. I removed the reader's Check, which misread the line.

**Mar.–Apr. 1962, Yao Yilin.** The words "contracting output to households is not thorough" are quoted from Chen's letter of July 28, 1967 (Jin 1332 n.1). They are not from Yao's recollection (n.2). The cite now names both notes.

**May–June 1962, Tian Jiaying.** Mao's word to Tian is under Jin 1331 n.3, not n.1.

**July 6 and July 7, 1962.** Zhou Taihe's account is 1333 n.2, so the July 6 cite is "1333 nn.1–2". Bo's p. 1121 (1333 n.4) is Mao's later remark at Beidaihe, not the morning of July 7. I took it out of the July 7 parenthetical.

**Guangzhou, March 1961.** The reader listed Chen's word that Anhui should be let to try household contracting as a lead. A source in hand dates it, so it is not a lead (R50). `cal.1961-03.china-leadership-29` already has the event. I added the cite of Jin 1331 n.1, and Pang Xianzhi's book behind "To check:".

The checks I left standing are: June 2 or 3, 1961; 290 or 300 billion jin; "I am one" at Qingpu or at Nanjing; the figures of Mar. 25, 1962; Yao Yilin's place and time; Zhou and Deng on dividing the fields; and Lin Biao. In each, Jin and the tree's source are two later works that disagree, and the page does not settle which is right.

## The witness file

The file will not load. Every line in it is a comment, and the loader reads only real rows. If the lines were made into rows they would still fail the form. Their `of:` values name calendar entries, not witnesses (`x.`) or cards (`w.`). Their kind is `primary`, which is not one of the edge kinds. The file registers no witnesses at all, though Jin's notes name about forty records (speech records, letters, minutes). Its rows for the wengao's pp. 156–57 and 173–76 point to the Qingpu entry of June 27. Those pages are the letter to Deng and the third report, so they belong to Aug. 8. I may not edit the file. Its rows wait for a Sonnet reader.

## Persons named with no name key

Wang Daohan 汪道涵; Xu Jiatun 许家屯; Gu Xunfang 顾训方; Xu Chi 徐驰; Yu Ruomu 于若木; Lu Kaiti 陆恺悌; Qin Zhongda 秦仲达; Lin Haiyun 林海云; Yang Naizhi (from the reader's list; not in a line of this patch).

## Works Jin cites with no card

*Mianhuai Chen Yun* 《缅怀陈云》 (Zhongyang wenxian chubanshe, 2000), which holds Lu Kaiti's and Yu Ruomu's pieces. Song Jiwen 宋季文, 《陈云同志务实求真二三事》, *Jingji ribao*, Apr. 8, 1996. Wu Lengxi 吴冷西, 《周恩来在四年调整时期的重大贡献》, *Dang de wenxian*, 1998, no. 2. Qin Zhongda's article in *Zhongguo huagong bao*, Apr. 19, 1995. Yao Jin 姚锦, 《姚依林百夕谈》, *Zhuanji wenxue*, 1995, no. 12. The card `w.yao-yilin-baixi-tan` may be this article; the session should check it. Bo Yibo's revised edition of 1997 has a card, `w.yibo-ruogan-zhongda-juece-yu-1997`.

## Leads the reader left

None of them is a lead.
- The 20 million and the 6 billion yuan (Jin 1321 n.1, *Wenxuan* III, 376–77) are Chen's own later words. The 6 billion is already in the sweets entry's gloss. The 20 million belongs in the gloss of the entry on sending townspeople to the villages.
- The Henan items on Jin 1267 are dated events. They are Chen in Henan in October 1960, and his word during the drafting of the Twelve Articles. The tree has the Henan tour (Oct. 18, 1960 and after), so these are cites or add-words on those entries.
- The Guangzhou remark is done (above).

## Waiting for a Sonnet reader

Pages and works no one has read:
- Wengao pp. 158–72 (the first two Qingpu reports) and pp. 177–216. Pages 217–226 do not exist.
- *Chen Yun wenji*, III.
- Bo Yibo's revised edition of 1997 (II, 1085, 1121).
- The records and works behind every "To check:" this patch adds. They are the *Jianguo yilai zhongyao wenxian* XIV, the *Liu Shaoqi xuanji* II, the *Zhu De xuanji*, the *Wenxuan* III, Xue Muqiao's *Huiyilu*, *Chen Yun yu xin Zhongguo jingji jianshe*, Pang Xianzhi's *Tian Jiaying*, the *Jianguo yilai Mao Zedong wengao* X, and Chen's speech record of Sept. 1, 1961.
- The persons above with no name key.

Work that waits:
- The witness rows for the records in Jin's notes, in the right form.
- The gloss for the 20 million, and the Henan items, on their entries.

Dated items on pages the reader read, which the patch does not carry:
- Jin 1268 n.2: the letter to Li Fuchun of June 15, 1961 ("I go to Qingpu tomorrow"). Compare it with the June 15 entry.
- 1278 n.1: Chen's letter to Mao of July 12, 1961, at Hangzhou. The tree has no entry for it.
- 1280 n.1: Chen's talk with the Hebei committee of July 27, 1961. The tree has no entry for it.
- 1304 n.1: Chen's words of Apr. 22, 1961 on a pingtan piece praising the Leap, which Jin places at Nanjing. The tree's entry of that day has him at Peking.
- 1304 n.2: Chen's words to Wang Daohan of Apr. 10, 1961, at the Hangzhou forum.
- 1285: Zhou Enlai's request at Lushan, undated, that Chen hold the coal forum.
- 1333: Mao's talks with the Henan, Shandong and Jiangxi heads some days after July 7, 1962.
- 1272 n.1 (Jan. 24, 1990) and 1280 n.2 (Jan. 16, 1987) are Chen's later recollections. They would go in glosses.

## For the session

`cal.1962-07-28.china-leadership-7` and `cal.1962-07.china-leadership-8` take the same cite and may be one event. So may `cal.1962-04.china-leadership-7` and `cal.1962-04.china-economy`, and `cal.1962-08.china-leadership-12` and `cal.1962-08.china-mao-2`. I did not combine them; that is outside this patch.
