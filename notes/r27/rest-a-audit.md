# Audit of R27 rest batch a (Nov. 28, 2026)

The patch is `inbox/2026-11-28-r27-a.yaml`, corrected in place: 19 edits changed, 35 held. It still holds 54 edits, each setting `n` only. `./bib patch-check` ends at 0 errors and 54 warnings; each warning is the standing notice that an edit sets only `n`. Every base was checked against the tree after the corrections, and all 54 are current. Nothing was merged, built or committed.

## What I checked

- Every edit against R27, rulings 14, 19 and 76, and the cards of the works it cites.
- MacFarquhar, *Origins* III. I read the text pages and the notes the entries cite, from the owner's copy on the Drive (printed page = PDF page less 16), together with the book's bibliography for the years of the Chinese works. The reader had worked from the "cited by ... n.X" lines in the entries. Those lines give the first items of every note on a cited page, so they do not show which item supports the act. Eight of the reader's "Made public" works turned out to be cited by MacFarquhar for something else.
- MacFarquhar and Schoenhals, *Mao's Last Revolution*, notes 15 and 21 of ch. 1.
- Copyright pages on the Drive, read from the page images:
  - *Xin Zhongguo biannianshi* (1989): marked 内部发行.
  - *Zhonghua Renmin Gongheguo jingji dashiji* (1984): marked 内部发行.
  - Cong Jin, *Quzhe fazhan de suiyue* (Dec. 1989; the copy is the second printing of June 1990): open, no marking. This bears out the reader.
  - *Mao Zedong he tade mishu Tian Jiaying*: only the second edition of 1990 is on the Drive. It is open. The first edition of 1989 stays "(marking not seen)".
- The findings are in new book-check files: `notes/book-checks/xin-zhongguo-biannianshi-1949.md`, `weizhong-zhonghua-renmin-gongheguo-jingji.md` and `bian-mao-zedong-he-tade.md`. The kind of printing for those three cards is also corrected in `notes/r27/rest-works.tsv`.
- I searched the Drive for the other Chinese works the reader named. None of them is there, so each stays "(marking not seen)".

## Changed

- `cal.1960-10.china-leadership-3`: MacFarquhar (n.25) cites the *Chen Yun wengao* to show that it records no speech of Chen's for that time; it is not a printing of the act. "Made public" is now *Shangye dashiji*, 210 (1990), the work cited for the small group (n.26). The reader's Check is dropped.
- `cal.1960.china-leadership`: *Origins* II, 90 (n.6) is about Mao's hope of 1958, not this remark. "Made public" is now *Origins* III, 11 (1997). MacFarquhar's n.8 gives *Xin Zhongguo biannianshi*, 181 for Mao's words on steel in late 1960, so that work is added behind "To check:" and as "Printed for internal circulation" (1989, marked), with a Check on whether it prints this remark.
- `cal.1960-05-16.china-leadership`: the *Chen Yi nianpu* (1995) prints the report but not Mao's note to Zhou. "Made public" now names each: the report, 1995; the note, the 2023 *Wengao*, XV, 219–220.
- `cal.1960-12.china-leadership-2`: *Gansu sishi nian* gives only Gansu's grain figures (n.12b). "Made public" is now Rong Zihe's account of the investigation, *Womende Zhou Zongli*, 304 (1990).
- `cal.1960-12.china-leadership-3`: n.6 cites *Xinhua yuebao* for Tao Zhu's comments on importing grain, not for the decision. "Made public" now names each part: the decision, *Origins* III (1997); the supplies, *Huainian Zhou Enlai*, 253 (1986). The Check is rewritten to match.
- `cal.1960-12.china-leadership-7`: n.27 cites *Shehuizhuyi jingjizhong jihua yu shichangde guanxi* and the Red Guard *dashiji* on Chen Boda's drafting, not on Deng Zihui's proposal. "Made public" is now Bo Yibo, *Ruogan zhongda juece*, 2, 912–13 (1993; n.28b). The "Circulated in China" sentence is struck. A Check asks whether *Renwuzhuan* 7 (year not found) or the Deng Zihui symposium volume (1989) prints the proposal earlier.
- `cal.1960-12.china-leadership-9`: "Made public" stays 1997. A Check is added on Liu Suinian's article in *Dangshi yanjiu*, No. 6, 1980, which MacFarquhar cites for the procurement figures.
- `cal.1961-01-13.china-leadership`: *Xin Zhongguo biannianshi* is internal, so it moves to "Printed for internal circulation". "Made public" now reads: abroad, *Origins* III (1997); in China, *Mao Zedong wenji*, VIII (1999), cited through *Mao Zedong zhuan*. The two Checks the reader marked settled are answered by these earlier years. The Red Guard collection's year is now June 1967, as MacFarquhar gives it.
- `cal.1961-01-14.china-leadership`: the reader's Check said MacFarquhar cites four works for the plenum. The notes cite them for Lushan, for Xue Muqiao's part in the slogan, and for the bureaux, so the Check is cut down to *Dangdai Zhongguo jingji*. The Red Guard collection's year is now 1967.
- `cal.1961-01-18.china-leadership`: *Mao Zedong sixiang yuanli jianghua* (n.25) is cited for where Mao's motto comes from, not for the speech. "In China" is now Wu Lengxi, 449–451 (1999). "Abroad" stays the *Miscellany* (1974).
- `cal.1961-01-18.china-leadership-2`: Donnithorne (n.10) describes the General Office, not the request. *Jingji dashiji* (1984) is internal. "Made public" is now *Jianguo yilai zhongyao wenxian xuanbian*, XIV (Jan. 1997), which prints the request in full; the 1984 work goes beside it as "Printed for internal circulation".
- `cal.1961-03.china-leadership-2`: Han Suyin (n.122) describes Sichuan opera, not the conference. "Made public" is now the *Zhongguo wenxue yanjiu nianjian*, 1981 (1982) alone.
- `cal.1961-03.china-leadership-5`: n.31 says *Dongfang Hong* of Feb. 18, 1967 is translated in SCMP 3903, not in SCMP Supplement 167, whose year is not shown. *Dangshi yanjiu*, No. 1, 1981 is a speech of Deng Zihui's of 1955. "Made public" is now SCMP 3903 (1967), one year for all, since no Chinese open printing of the act is cited. A Check is added on Mao's acknowledgment of the forty articles.
- `cal.1961-03.china-leadership-12`: *Zhu De fan-dang*, 30 is cited for Zhu's visit home in March 1960, so its "Circulated in China" sentence is struck.
- `cal.1961-04.china-leadership-2`: *Jin jun bao* and *Chedi qingsuan Deng Xiaoping* are cited for Deng's speech at Canton, not for the teams, so "Circulated in China" keeps only *Xin Beida*. The year of SCMP 4014 is inferred from its number, which comes after No. 3903 of 1967, and a Check asks for it.
- `cal.1961-04.china-leadership-6`: MacFarquhar's bibliography dates *Wenxian he yanjiu 1983* to 1984. "Made public" is now *Zhongyao huiyiji*, xia, 153 (1983).
- Form only:
  - `cal.1960.china-leadership-114`: the parenthetical put in the house order.
  - `cal.1960.china-leadership-3`: *Xingxing sese de anjian* now names its compiler from MLR's note (a revolutionary committee of the Beijing Institute of Political Science and Law, 1968) in place of "presumed".
  - `cal.1961-03.china-leadership-3`: JPRS 41,932 is now named as a translation of *Jiaoyu Geming* of May 6, 1967.

## Held as the reader wrote them (35 edits)

- The Yang Jisheng entries: `cal.1960.china-leadership-16`, `-48`, `-49`, `-65`, `-66`, `-70`, `-72`, `-103`; `cal.1960-12.china-leadership-27`; `cal.1961-03.china-leadership-19`.
- The Dikötter entries, with their *Neibu cankao* sentences: `cal.1960.china-leadership-78`, `-79`, `-80`, `-108`; `cal.1960-12.china-2`.
- `cal.1960.china-leadership-2`.
- `cal.1960-05-16.china-leadership-5`.
- `cal.1960-12.china-leadership-4`, `-6`, `-8` and `-11`.
- The science entries: `cal.1961-01-03.china-leadership-2`, `cal.1961-01-05.china-leadership`, `cal.1961-02-22.china-leadership`, `cal.1961-03.china-leadership`.
- The three Zhu De entries (ruling 14(c)): `cal.1961-01-05.china-leadership-18`, `cal.1961-02-22.china-leadership-7` and `-8`.
- `cal.1961-03.china-leadership-6`, `-11`, `-14`, `-15` and `-16`.
- `cal.1961-04.china-leadership` and `-3`.

In `-6` I tried the card for *Zhanduan* (ziliao huibian 5) in place of its title. `patch-check` refuses a card with no pinpoint outside "To check:", and MacFarquhar cites it only "passim", so the reader's title stays.

## The eight entries left unchanged

All eight are held. Under R27's own words none is "done in private": the warnings and the CPSU plenum were public; the temple crowd, the march home, the queue, the open complaint and the stumps were done in the open; the dormitories are a state that those who lived there saw.

## What waits

- A class question for the owner. Several Yang Jisheng and Dikötter entries record acts done before villagers: beatings at the threshing floor or the reservoir (`cal.1960.china-leadership-48`, `-65`, `-66`), the "washing of taro" done by a ring of members (`-70`), a team killing its herd (`-72`), parades and mock executions (`-108`), and a county's death toll (`-114`). Ruling 46 and ruling 76(3) read such acts as open, which would take "Made public" away. The owner's reason of Nov. 21 (what a citizen of the PRC could reach) and the visibility model, which reads "Made public" as the date the act became known to the country, keep it. The default taken here is the tree's practice: "Made public" kept on those, and none on the eight above. Either way the rule reaches far beyond this batch.
- Hong Kong printings. Yang Jisheng's *Mubei* (2008) was printed in Hong Kong. Where no mainland printing is cited, one year serves, as R27 says. Whether a Hong Kong printing counts as "abroad" is for the owner.
- Years not found: the volumes 7, 31 and 44 of *Zhonggong dangshi renwuzhuan* (the series from 1980), SCMP 4014, SCMM 640 and SCMP Supplement 167. The *Ningde* chronology has no card yet, and its title stands as text, as it did before.
- "(marking not seen)" stays on every other Chinese work named, because none is on the Drive. The two internal printings found here suggest that other chronologies of the 1980s may be internal too.
- Outside this batch: `notes/r27/rest-works.tsv` lists 2 entries whose "Made public" rests on each of the two internal works, and 23 and 8 batch entries that cite them. Those entries should be looked at by rule.
