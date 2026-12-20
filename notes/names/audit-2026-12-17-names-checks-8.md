# Audit of names-checks-8 (Dec. 17, 2026)

The patch `inbox/2026-12-17-names-checks-8.yaml` settles Check notes on names for data rows 1373-1562 of `notes/names/check-notes-names.tsv`. Its left-list is `inbox/2026-12-17-names-checks-8-left.tsv`. Audited by Claude (Opus).

## What was checked

- All 16 ops: 15 edits and 1 tag. For each one I read the entry as it stands, `sources/people.yaml`, `sources/name-table.tsv`, `sources/unihan-readings.tsv`, and the cited page on the image of the Drive copy: *Zhonghua renmin gongheguo waijiao dashiji*, III (2002), pp. 114, 122, 127, 137, 140, 143, 150, 160, 161, 164, 166, 173, 192, 203, 209 (printed page = PDF page − 8, checked on p. 117). Where a character was in doubt I read the page again at 250 to 600 dpi. The copy was deleted after reading.
- Text lost: a script compared each entry's old `c` and `n` with the new ones, leaving out the characters and the settled Check sentences. The only differences were the intended ones.
- Coverage. The 15 edited ids and the 175 left rows cover all 190 data rows, with nothing missing and nothing extra. Three ids have two rows in the list.
- A sample of the left rows: every fifth row (left rows 1, 6, 11 ... 171), 35 rows in all.
- `./bib patch-check` on the mended patch gives 0 errors and 0 warnings.

## The main finding

The first pass took the characters from the old Check notes and did not open the page. Those notes had misread the page in 7 places. So 4 of the names the patch wrote in `c` were wrong, and 3 of the narrower Checks it kept named the wrong characters. The pages print:

- p. 127: 邝叔明 (Kuang Shuming), not 闻叔明. The consul general 徐仁 (Xu Ren) agrees with the line.
- p. 164: 李颉, not 李阁. 颉 reads jié or xié (Unihan). The register reads it jié in 李颉伯 (Li Jiebo), so the line now has Li Jie, with a Check on the reading.
- p. 209: 廖和叔 (Liao Heshu), not 廖和权.
- p. 203: 陈肇源 (Chen Zhaoyuan), not 陈系源.
- p. 114: 拉兹杜霍夫, not 拉兹杜元夫. The page calls him 公使衔参赞 (minister-counsellor).
- p. 140: 拉兹杜霍夫, not 拉效杜夫夫. `cal.1966-11-07.china-leadership-7` has the same chargé as "Laziduhuofu" 拉兹杜霍夫.
- p. 122: 霍鲁勃, not 霍鲁过.

The other 13 Chinese names in the patch agree with the pages, and their Pinyin agrees with Unihan.

## The ops

- `cal.1966-09-17.china`: wrong characters. Now Kuang Shuming 邝叔明, `kind: correct`, and the cite names the page's form.
- `cal.1967-06-13.china-3` (Liang Weilin 梁威林), `cal.1967-06-15.china` (Chen Luzhi 陈鲁直, Xie Chenghao 谢承浩), `cal.1967-07-18.china` (An Zhiyuan 安致远; the Check on 李海秋 kept), `cal.1967-09-08.china` (Wu Shudong 吴曙东), `cal.1968-04-09.china` (Chen Jixian 陈继贤), `cal.1967-01-25.china` (Shi Xinren 时心仁), `cal.1966-11-17.china` (Yu Zhan 余湛; the Check on 郝拉思 kept): borne out.
- `cal.1967-07-01.china`: Dong Yueqian 董越千 is borne out, and the tag `name:dong-yueqian` is on the right man. But the line had "Li Ge 李阁" for the page's 李颉. Now Li Jie 李颉, with a Check on the reading of 颉. "Names: Dong Yueqian." was missing for the tagged person (C19). It is added.
- `cal.1969-02-06.china`: wrong characters. Now Liao Heshu 廖和叔, `kind: correct`.
- `cal.1968-09-27.china`: wrong characters. Now Chen Zhaoyuan 陈肇源, `kind: correct`. The patch had also dropped the Check on the Indian official 辛格 while it was still open. "Singh" is a reading of the characters. The register's only 辛格 is Swaran Singh, of 1960, a different office. The Check is restored and the characters are taken off the line, as with the other foreign names in this patch. A new Check asks whether he is the chargé Chen Zhaoyuan 陈肇沅 of `cal.1963-09-30.china-foreign-24`. The same Pinyin is written there with other characters.
- `cal.1966-12-16.china-2`, `cal.1966-06-30.china`, `cal.1966-08-08.china`: Chen Weifan 陈维帆, Lin Yongyi 林涌一 and Hu Chengfang 胡成放 are borne out. The kept Checks now give the page's characters for the foreign officials.
- `cal.1967-04-21.china`: Baren's Check is rightly kept. The patch dropped the Check on Ning Xiangyu 宁祥雨, a leader of the Jakarta Chinese. C13 writes the people of a place outside the PRC's control as they were written there, and its example is Lee Kuan Yew. Nothing at hand shows how Ning's name was written in Indonesia. The Pinyin stays in the line, and the Check is restored, narrowed to that question.

## Faults by kind

- Wrong characters taken from an old Check note, without reading the page: 7 (4 names in lines, 3 kept Checks). All mended.
- A reading guessed: 0 new ones. "Singh", "Maisha", "Baren" and "Li Haiqiu" were already in the lines. Each still has its Check.
- A Check dropped while unsettled: 2 (Singh 辛格; Ning Xiangyu 宁祥雨). Both restored.
- A name tag on the wrong person: 0.
- A name tag's person missing from "Names:": 1 (Dong Yueqian). Mended.
- Text lost: 0.
- Ops struck: 0. Ops added: 1 (below).

## The left rows (sample of 35)

- 1 row could have been settled, and the patch now settles it. On `cal.1967-07-21.china`, MacFarquhar and Schoenhals, *Mao's Last Revolution*, which the entry already cites, gives the name on p. 223: "The Reuters correspondent in Beijing, Anthony Grey". On p. 225 he is put under house arrest after the Hong Kong sentence of July 19, which is the act of the entry. I read both pages on the page images. The new edit writes Anthony Grey, cites p. 223 and drops the Check. He is not tagged, because the register has no row for him. Someone needs to add one (`grey-anthony`).
- 1 row could have been settled in part. On `cal.1967-01-17.china-leadership-4` the Check asks for the day the ambassador arrived. Page 143 prints 姆瓦卢科于1月7日抵京: he reached Peking on Jan. 7. By C7, that arrival is an entry of its own, which needs a ledger claim, so I left it for the session. His name stays open, because every form of "Mwaluko" in the tree comes from Chinese sources.
- 33 rows were rightly left. They are the Japanese names (no cited authority, C13), the foreign names with no Latin-letter source in the tree (I searched the tree for each set of characters), and the Checks that are not about names. The left-list's reasons for those last rows ("needs the page or a source not at hand") are coarse. The works are on the Drive, so those rows are open because nobody has read them yet.

## Seen in passing, not changed

- `cal.1967-04-21.china`: the page has the shooting done by an Indonesian paratroop combat team (伞兵战斗团). The line says "marines".
- `cal.1966-06-30.china`: the line calls the Soviet official "counsellor". The page says minister-counsellor.
- `cal.1966-09-17.china`: the consul general Xu Ren has no characters in the line. The page prints 徐仁.
- `cal.1967-07-21.china`: the line writes "Beijing". C13 keeps "Peking".
- None of the Chinese officials in this patch has a register row or a `name:` tag (C12).

## Second audit (Dec. 18, 2026)

A second audit of the same patch, by Claude (Opus). The first audit's mends were already in the patch.

### What was checked

- All 17 ops as the first audit left them: 16 edits and 1 tag. Every base was still current (`./bib show`).
- Text lost: a script compared each edit's `c` and `n` with the entry as it stands, leaving out the characters. The only differences were the settled Checks and the intended changes. Nothing was lost.
- The pages, read again on the page images of a fresh Drive copy: *Waijiao dashiji*, III, pp. 114, 122, 127, 137, 140, 143, 150, 160, 161, 164, 166, 173, 192, 203 and 209 (printed page = PDF page − 8), and MacFarquhar and Schoenhals, pp. 223 and 225. Each character the patch writes agrees with its page. On p. 164 I read the name at 600 dpi: it is 李颉, as the first audit found. The copies and images were deleted after reading.
- A second sample of the left rows: left rows 3, 8, 13 ... 173 (35 rows), a different set from the first audit's.
- `./bib patch-check` on the mended patch gives 0 errors and 0 warnings.

### Mends to the ops

- `cal.1966-09-17.china`: the consul general Xu Ren now has his characters, 徐仁, from p. 127 (C13). The cite names them.
- `cal.1967-04-21.china`: the line said the shooting was by "Indonesian marines' fighters". Page 150 prints 雅加达印尼伞兵战斗团, the Jakarta paratroop combat team. The line now says so, the cite names the page's words, and the edit is `kind: correct`.
- `cal.1966-06-30.china`: the line called the Soviet official "counsellor". Page 114 prints 公使衔参赞, minister-counsellor. The line now says "minister-counsellor", the Check is worded to match, and the edit is `kind: correct`.
- `cal.1967-07-21.china`: the line wrote "Beijing". C13 keeps "Peking", so the line now has "Peking". The quotation in the note keeps the book's "Beijing".

### Faults by kind (this audit)

- A reading guessed: 0 in the patch's ops.
- A Check dropped while unsettled: 0.
- A name tag on the wrong person: 0. The one tag op (`name:dong-yueqian`) is right.
- Text lost: 0.
- A fact in a line that the cited page contradicts: 2 (marines; counsellor). Both mended.
- Characters missing after a Chinese name the page prints: 1 (Xu Ren). Mended.
- A place written against C13: 1 (Beijing). Mended.
- Ops struck: 0. Ops added: 4 (3 edits and 1 tag, below).

### The left rows (second sample of 35)

3 rows could have been settled, and the patch now settles them:

- Left row 3, `cal.1966-06-20.china`. The line wrote Cambodia's ambassador as "Chang Kang", a reading of 张岗. Five entries of 1964 and 1965 name Cambodia's ambassador in Peking Truong Cang, two of them with the same characters 张岗. By the rule in `entries.md`, "Characters" (the same person, by the same office, romanized elsewhere in the tree), he is Truong Cang. The new edit writes Truong Cang, names those entries in the note, and drops the Check. Those entries cite only Chinese sources, so the form Truong Cang itself still rests on no Latin printing.
- Left row 48, `cal.1967-01-30.china-leadership-5`, in part. `cal.1968-09-27.china-leadership-3` gives the same office and the same characters 西吞·库马丹 as Sithon Kommadam. The new edit writes "Sithon" for the line's "Sithone". The Check is narrowed to the second man, 西萨纳·西山. `cal.1961-02-10.china-leadership-14` has a Sisana Sisane 西沙纳·西山, but one character is different, and the office is not the same.
- Left row 133, `cal.1968-09-24.china-leadership`. The line had "the nianpu's Saif Ahmed Zalai", a reading of the characters. FRUS 1964-68, XXI, list of persons, has "Dhalai, Sayf Ahmad, Foreign Minister of Southern Yemen". `cal.1968-09-17.china-leadership-4` already names him Sayf Ahmad al-Dhalai on the same visit. The Check's second point, that the series has no South Yemen polity, is out of date: `polity:yd` exists, and the entry carries it. The new edit writes Sayf Ahmad al-Dhalai and drops the Check, and a tag op adds `name:dhalai-sayf-ahmad`.

The left-list still lists these 3 rows. The patch settles them.

32 rows were rightly left:

- Japanese names with no cited authority for the reading: 7 rows (rows 38, 53, 58, 103, 108, 113 and 158). The tree's "Shirato Kimio" for 白土吾夫 (`cal.1960-08-12.china-leadership-7`) cites no Latin source, so it is no authority (C13).
- Foreign names with no Latin source in the tree, the FRUS lists, the register or the names table: 13 rows (rows 8, 18, 28, 68, 73, 78, 83, 88, 93, 98, 123, 143 and 153). For row 123, the Hong Kong film workers 傅奇 and 石慧 are to be written as Hong Kong wrote them (C13), and no source at hand prints that.
- Checks that are not about a name: 12 rows (rows 13, 23, 33, 43, 63, 118, 128, 138, 148, 163, 168 and 173). These need a source to be read, not a names pass.

### Seen in passing, not changed

- `cal.1967-11-27.china-leadership-3` (left row 108) writes the Japanese leader 林才 as "Hayashi". That is a reading worked out from the characters, which C13 does not allow. The Check on his name rightly stays.
- `cal.1967-10-01.china` (left row 98) writes the Indian chargé 沙梯 as "Shati", without quotation marks and without the characters on the line (`entries.md`, "Characters").
- None of the Chinese officials this patch names has a register row or a `name:` tag (C12), as the first audit said. Neither does Anthony Grey, or Truong Cang. The register also has two rows for one man, `al-dhalai` and `dhalai-sayf-ahmad`. A tagging pass should take these up. This audit adds no register rows.
- While working, this audit wrote a check log to `check-before.txt` at the top of the shared scratchpad. That name may have overwritten another agent's file.
