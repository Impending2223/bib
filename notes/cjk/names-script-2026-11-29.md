# Italic phrases with characters: the script's sort, Nov. 29, 2026

Queue item 4, done by script under rulings 92 and 93. The script is `tools/cjk/italic_names.py` (its STYLE gives every rule); its tests are `tests/unit/test_cjk_italic_names.py`. It reads the tree and writes two files. The patch, `inbox/2026-11-29-cjk-names-script.yaml`, passes `./bib patch-check` with 0 errors and 0 warnings. The hand list is `notes/cjk/names-hand-2026-11-29.tsv`. Nothing was merged or committed. Nothing in `lists/` or `sources/` changed.

## The result in one line

The script found no name left in italics. The patch holds no edits. The italic-names pass of Nov. 28 and its audit had already taken all 185 names out of italics (`notes/italic-names-2026-11-28.md`, `notes/italic-names-audit-2026-11-28.md`). The script agrees with them: none of the phrases left has evidence for a name.

## Counts

The hand-off's 832 was counted on Nov. 25, before the Nov. 28 pass. Today the calendar's lines (`c`) hold 1,077 italic phrases followed by characters with no name dot. In 397 of them the characters stand in a book's marks (《》 or 〈〉). The other 680 are what the Nov. 28 reader's own count of 865 leaves once its 185 names are out (that count and the 832 were made by two scripts that count a little differently).

- Titles, kept in italics: 1,033.
- Foreign words for a kind of thing, in lower case, kept in italics: 7 (*ci* twice, *weiqi*, *go*, *xiangqi*, *longju*, *sanqu*).
- Ships, kept in italics: 7 (*Yuejin*, *Youyi*, *Guanghua*, *Jiangping*, *Kunlun* twice).
- Names: 0.
- Unsettled, sent to the hand list: 30. In 28 the tree gives no evidence either way. In 2 it gives evidence both ways.

## What each kind rested on

The script reads the line itself first, then the rest of the tree. Each phrase is sorted on the first rule that settles it.

- A book's marks around the characters: 397 titles.
- A newspaper or bulletin by its own name: 434 titles. Here the characters end in 报 or 報 (*Renmin ribao* 人民日报, *Qingkuang jianbao* 情况简报), or the last word is *Shimbun*, *gazeta* or *Daily*.
- A word for a work beside the phrase in the same line: 115 titles. The word is a noun or verb such as "film", "editorial", "journal", "prints" or "masthead", or an issue number or date follows the characters.
- The same characters printed inside 《》 somewhere else in the tree (a note, a card, another list): 60 titles.
- A calendar note that cites the italic words as a work, with a date, number or year after them: 15 titles.
- A work's card whose characters or title match: 5 titles (*The East Is Red* 东方红, *Yanshan yehua* 燕山夜话, *Beijing wenyi* 北京文艺 and two more).
- The same words sorted as a title in another line, every such line agreeing: 7 titles and 1 ship.
- Lower case: 7 terms. A ship's word before the phrase or 号 after it: 6 ships.

The evidence for a name was looked for in every phrase and found in none. A name would rest on one of these:

- the entry's own `name:` tag;
- a word for an office or for kin set off after the characters ("the Soviet chargé", "his wife"), or just before the phrase ("its deputy leader");
- a verb of meeting just before it ("receives"), or "led by";
- a person's characters in a name entry or the register (`sources/people.yaml`);
- a place in the gazetteer (`sources/places.yaml` by name; the China map's gazetteer, `sources/china/places.json` and `counties.json`, by characters);
- the same words and characters written in roman in another calendar line.

## A test on the names of Nov. 28

To check the rules, I put the 200 quoted readings of the Nov. 28 pass back into italics in memory and ran the script over them.

- The script sorted 125 of them as names and left 75 unsettled. It sorted none of them as a title.
- It would have written 117 edits. In 108 the new line is word for word the line the reader and the audit wrote. The other 9 differ only in leaving a second name of the line in italics, unsettled.
- The test found two faults, now mended. "An article by *Shanxia Longsan*" had counted as a title because of the word "article". *Zhanbao* 占保, a man, had counted as a newspaper because of the Pinyin "bao". Now "by" just before a phrase cancels a work noun. "bao" in Pinyin no longer counts, since it can stand for 保 or 宝 as well as 报.
- Every name it found took quotation marks, as 179 of the 182 names of Nov. 28 did.

The test also shows the limit of the evidence. The tree has no name entry and no `name:` tag for these foreign persons. So the script finds them only by the words around them in the line.

## A sample of 20 changes

The real patch has no changes, so these 20 come from the test above. In each, the script's line is the line now in the tree. The rule that settled it is in brackets.

- `cal.1960-01-24.china-leadership-8`: *Deliben* 德里本 to "Deliben" 德里本 (office after it: secretary-general).
- `cal.1960-07-30.china-leadership-7`: *Jiao Wen* 叫温 to "Jiao Wen" 叫温 (office after it: Ambassador).
- `cal.1960-11-07.china-leadership-9`: *Shishamu* 施沙穆 to "Shishamu" 施沙穆 (office after it: director).
- `cal.1961-03-27.china-leadership-9`: *Wu Ai Mao* 吴埃貌 to "Wu Ai Mao" 吴埃貌 (office after it: Minister).
- `cal.1961-07-26.china-leadership-11`: *Wa'erwanni* 瓦尔万尼 to "Wa'erwanni" 瓦尔万尼 (office after it: Ambassador).
- `cal.1961-10-19.china-leadership-7`: *Taila* 泰拉 to "Taila" 泰拉 (office after it: chairman).
- `cal.1962-03-11.china-leadership-3`: *Ladi* 拉蒂 to "Ladi" 拉蒂 (office after it: head).
- `cal.1962-05-19.china-leadership-4`: *Lubiyuenuo* 鲁比约诺 to "Lubiyuenuo" 鲁比约诺 ("receives" before it).
- `cal.1963-03-21.china-leadership-4`: *Zhunaidi* 朱奈迪 to "Zhunaidi" 朱奈迪 ("receives" before it).
- `cal.1963-09-04.china-leadership-6`: *Shixia* 史夏 to "Shixia" 史夏 ("receives" before it).
- `cal.1964-04-02.china-leadership-9`: *Shali* 沙里 to "Shali" 沙里 ("receives" before it).
- `cal.1964-07-24.china-leadership-7`: *Baodishi* 包蒂什 to "Baodishi" 包蒂什 ("receives" before it).
- `cal.1964-09-28.china-leadership-7`: *Ding Wu* 丁吴 to "Ding Wu" 丁吴 (rank before it: Colonel).
- `cal.1964-10-30.china-leadership-13`: *Maqike* 马齐克 to "Maqike" 马齐克 (office after it: Minister).
- `cal.1965-05-27.china-leadership-9`: *Lai Chun* 赖春 to "Lai Chun" 赖春 ("led by" before it).
- `cal.1965-08-08.china-leadership-4`: *Fadiyala* 法迪亚拉 to "Fadiyala" 法迪亚拉 (kin after it: wife).
- `cal.1966-08-10.china-leadership-6`: *Ding Tun* 丁吞 to "Ding Tun" 丁吞 (office after it: secretary).
- `cal.1966-11-04.china-leadership-3`: *Kayixi* 卡伊锡 to "Kayixi" 卡伊锡 (office after it: chairman).
- `cal.1967-07-10.china-leadership-10`: *Hatu* 哈图 to "Hatu" 哈图 (office after it: attaché).
- `cal.1968-02-20.china-leadership`: *Lu'anjisa* 卢安基萨 to "Lu'anjisa" 卢安基萨 (office after it: chargé).

## The hand list

The hand list has 30 rows, each giving the entry, the phrase, its characters and the evidence found. As far as the line shows, all 30 look like titles: old books (*Shiji*, *Sanguozhi*, *Huainanzi*, *Daodejing*, *Qian Han shu*, *Yutai xinyong*, *Water Margin*), films and plays (*Eryue*, *Nifeng qianli*, *Nuchao*, *Qinggong mishi*, *Lijiang chunyu*, *Caoyuan fenghuo*), journals and bulletins (*Xin jianshe*, *Xinwen tiandi*, *Yangzijiang pinglun*, *Zhibu shenghuo*, *Ertong shidai*), a poem's tune (*He xinlang*), and *Hongqi* 紅旗 twice. The tree gives none of them a card or a mark that settles it. The two *Hongqi* rows have evidence both ways. Notes cite *Hongqi* as a journal, but one line names a commune Hongqi 紅旗 in roman. A reader can settle all 30 from the line alone.

## Questions the rules did not settle, and the default I took

- Phrases with a book's marks after them. The 832 left these out. The brief counts them as titles by their marks, so the script reads them and counts them as titles (397). They need no reader.
- Newspapers and bulletins by their characters. The brief lists cards, marks and citations as evidence for a title. It does not list a newspaper's own name. The default: characters ending in 报 or 報 make the phrase a newspaper's or a bulletin's title, since no person's or place's name ends so. This settled 434 phrases. The office or company of a paper (*Renmin ribao* 人民日报社, *Denpa Shimbun* 日本电波新闻社) stays in italics under the paper's name, as the Nov. 28 pass kept it.
- Terms in lower case and ships' names. Neither is a title nor a name. The default: both stay in italics, as the house style and the audit of Nov. 28 kept them.
- Evidence both ways. The default: the hand list, not a guess. A word for a work beside the phrase in its own line does outweigh evidence from elsewhere in the tree, since a film can be named for a man.
- The form of a name found by its office or by a verb of meeting. The tree does not say what country such a person is from. The default: quotation marks (ruling 77), since nearly all such persons in these lines are foreign. A person of the People's Republic, by the register's `polity: prc`, would take plain roman.
- Four lines give a bulletin's title in roman with no italics (the General Office's *Qingkuang jianbao* 情况简报 and *Qunzhong fanying* 群众反映: `cal.1965-06-07.china-leadership-3`, `cal.1965-08-01.china-leadership-2`, `cal.1965-08-24.china-leadership-2`, `cal.1965-10-30.china-leadership-2`). The script counts them as evidence for a title. The default: they are not changed here, since the task is the italic phrases only. A later pass could set them in italics.

I did not record these defaults in `notes/owner-rulings.md`. Each is the house style applied to a case, not a new question for the owner.
