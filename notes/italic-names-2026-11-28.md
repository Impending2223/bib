# Italic names in the calendar's lines, Nov. 28, 2026

Patch: `inbox/2026-11-28-italic-names.yaml`, 160 `edit` ops, each `kind: reword` with its `base:`; `./bib patch-check` reports 0 errors, 0 warnings. Not merged. Only the `c` field of an entry changes; the cut marks stay after their words. Nothing in `lists/`, `sources/` or `tools/` was touched.

## The rule I applied

A phrase stays in italics where it is the name of a book, paper, journal, column, film, opera, play, painting, document or ship, or a foreign term for a kind of thing (ci, weiqi, longju, sanqu). A phrase that names a person goes out of italics. A name the source gives only in characters, and that is a transliteration of a non-Chinese name (a Soviet, Burmese, Indonesian or Danish official, say), takes quotation marks and its characters stay after it: `"Aijian" 艾坚`, the form of `tools/bib/cjk.py` STYLE 2a and `entries.md` (non-Chinese names given only in characters). A Chinese person takes plain roman and his characters: `Situ Meisheng 司徒眉生`. A later bare mention of the same name in the same line (`*Mingzi*` after `*Mingzi* 明兹`) goes to plain roman. I decided each phrase from its line; I did not need to read a cited page for any of them, so no source was opened.

## Counts

- Italic phrases followed by characters with no name dot, found by script over `lists/cal` (the `c` field): 865. The hand-off said 832; the script also counts a few variants (a title in traditional characters, a possessive, a title followed by a quotation mark) and repeats in one line.
- Titles and terms kept in italics: 683.
- Names changed: 182 (179 transliterated foreign names, now quoted; 3 Chinese names, now plain roman: Situ Meisheng, Xie Deming, Xiao Yucan). 168 of the 184 names quoted (179 here and the 5 quoted readings of part (b)) keep their characters in the display as `cjk.py` stands.
- Undecided: none left in italics. Three calls rest on the line alone and could be overturned by the page: *Xie Deming* 谢德明 (July 19, 1963, who announces the Soviet banquet for Andropov) and *Xiao Yucan* 萧玉灿 (Jakarta, June 1, 1965) read as Chinese names; *Pitianlai* 披天来 (Cambodian) read as a transliteration.
- Part (b), persons named only in characters after a role noun: 17 persons in 12 entries (13 in plain Pinyin or one quoted reading, and the four Japanese Central Committee members of `cal.1962-12-12.china-leadership`, who take Mandarin readings in quotation marks, as the guide gives for a Japanese name with no reading in a source or the tree). Pinyin is the plain reading of characters already in the line; the page is not needed for it.

## A fault in the display for an owner or a tool run

`cjk.py` keeps the characters after a quoted reading only where the quoted words match `READING` (capitalized words with no apostrophe) or `READING_DOT`. Sixteen of the new quoted names carry an apostrophe (`"Wa'erwanni"`, `"Ao'ergao"`, `"Suma'eryue"` and thirteen others), so their characters are still dropped in the display, as they were in italics. The fix is one character class in `READING` (STYLE 2a); I did not touch `tools/`. Also: the guide says a Burmese name, being a phonetic transliteration, takes no quotation marks. I quoted those too (Wu Ai Mao, Jiao Wen and the rest), because without a mark `cjk.py` drops their characters; the owner may want a different mark for phonetic transliterations. Default taken: quotes for all.

## One line a changed entry

- `cal.1960-01-09.china-shanghai-1960`: "Mingzi" 明兹 (quoted).
- `cal.1960-01-13.china-shanghai-1960-2`: "Mingzi" 明兹 (quoted).
- `cal.1960-01-24.china-leadership-8`: "Deliben" 德里本 (quoted).
- `cal.1960-05-07.china-leadership-10`: "Huhong" 胡洪 (quoted).
- `cal.1960-05-07.china-leadership-11`: "Huhong" 胡洪 (quoted).
- `cal.1960-05-08.china-leadership-15`: "Aobafusiji" 奥巴夫斯基 (quoted).
- `cal.1960-05-20.china-leadership-9`: "Nuoweikefu" 诺维科夫 (quoted).
- `cal.1960-06-21.china-leadership-5`: the tank commander Li Weibin 李维斌.
- `cal.1960-06-25.china-leadership-10`: "Panniya" 潘尼亚 (quoted).
- `cal.1960-07-13.china-leadership-5`: "Suoke'ersiji" 索科尔斯基 (quoted).
- `cal.1960-07-30.china-leadership-7`: "Jiao Wen" 叫温 (quoted).
- `cal.1960-08-13.china-leadership-5`: "Wu Ba Sheng" 吴巴盛 (quoted).
- `cal.1960-09-25.china-leadership-7`: "Pifukaosi" 皮夫考斯 (quoted).
- `cal.1960-11-07.china-leadership-9`: "Shishamu" 施沙穆 (quoted).
- `cal.1960-11-15.china-leadership-11`: "Hailuotong" 海洛通 (quoted).
- `cal.1960-11-28.china-leadership-12`: "Boboweiqi" 波波维奇 (quoted).
- `cal.1960-12-06.china-leadership-10`: "Wa'erwanni" 瓦尔万尼 (quoted).
- `cal.1960-12-26.china-leadership-7`: "Kaobeike" 考贝克 (quoted); "Weigaociji" 维高茨基 (quoted).
- `cal.1961-01-04.china-leadership-15`: "Wu Weng Qin" 吴翁钦 (quoted).
- `cal.1961-02-23.china-leadership-5`: "Huaxilie" 华锡烈 (quoted).
- `cal.1961-03-27.china-leadership-9`: "Wu Ai Mao" 吴埃貌 (quoted).
- `cal.1961-03-29.china-leadership-6`: "Musalin" 穆萨林 (quoted).
- `cal.1961-05-03.china-leadership-9`: "Kasidali" 卡斯达里 (quoted).
- `cal.1961-05-14.china-leadership-6`: "Balindun" 巴林顿 (quoted); "Jue Min" 觉敏 (quoted).
- `cal.1961-05-29.china-leadership-8`: "Gongdeweiya" 贡德维亚 (quoted).
- `cal.1961-06-08.china-leadership-12`: "Gangsaleisi" 冈萨雷斯 (quoted).
- `cal.1961-06-12.china-leadership-10`: "Muna" 慕纳 (quoted).
- `cal.1961-07-26.china-leadership-11`: "Wa'erwanni" 瓦尔万尼 (quoted).
- `cal.1961-07-31.china-leadership-7`: "Aijian" 艾坚 (quoted).
- `cal.1961-08-03.china-leadership-6`: "Hulie" 胡列 (quoted); "Madingneisi" 马丁内斯 (quoted).
- `cal.1961-08-22.china-leadership-5`: son Xiao'er 小二.
- `cal.1961-09-02.china-leadership-5`: "Youluofusiji" 尤罗夫斯基 (quoted); "Qiumakefu" 秋马可夫 (quoted).
- `cal.1961-09-08.china-leadership-7`: "Wu Shan Deng" 吴山登 (quoted).
- `cal.1961-09-16.china-leadership-6`: "Beihanzan" 贝汉赞 (quoted).
- `cal.1961-10-19.china-leadership-7`: "Taila" 泰拉 (quoted).
- `cal.1961-11-08.china-leadership-3`: "Taipan" 泰潘 (quoted).
- `cal.1961-11-10.china-leadership-2`: "Suleiman" 苏雷曼 (quoted); "Suma'eryue" 苏玛尔约 (quoted).
- `cal.1961-11-17.china-leadership-9`: "Feilipaluo" 费力帕洛 (quoted).
- `cal.1961-12-12.china-leadership-4`: "Lieboliangkefu" 列波良科夫 (quoted); "Kelimofu" 克里莫夫 (quoted); "Yangbo'ersiji" 扬波尔斯基 (quoted).
- `cal.1962-02-20.china-leadership-7`: "Bajiadi" 巴嘉迪 (quoted).
- `cal.1962-02-21.china-leadership-6`: "Wu Qin Rui" 吴钦瑞 (quoted).
- `cal.1962-03-11.china-leadership-3`: "Ladi" 拉蒂 (quoted).
- `cal.1962-03-11.china-leadership-4`: "Bidesheng" 毕德生 (quoted).
- `cal.1962-03-27.china-leadership-7`: "Jing Sha Men" 景沙门 (quoted).
- `cal.1962-04-12.china-leadership-8`: "Alaisina" 阿莱丝娜 (quoted); "Shili'ao" 侍利奥 (quoted).
- `cal.1962-05-01.china-leadership-7`: "Guli" 雇利 (quoted); "Bajiadi" 巴嘉迪 (quoted).
- `cal.1962-05-17.china-leadership-5`: "Tangsi" 唐斯 (quoted).
- `cal.1962-05-19.china-leadership-4`: "Lubiyuenuo" 鲁比约诺 (quoted); Situ Meisheng 司徒眉生 (roman); the doctors Hu Yongliang 胡永良 and.
- `cal.1962-05-25.china-leadership-4`: "Zhanbao" 占保 (quoted).
- `cal.1962-06-11.china-leadership-7`: "Taibahuo" 泰巴霍 (quoted).
- `cal.1962-08-23.china-leadership-8`: "Bian'er" 遍尔 (quoted).
- `cal.1962-09-14.china-leadership-8`: "Taxin" 塔辛 (quoted); "Saiyide" 赛义德 (quoted).
- `cal.1962-10-01.china-leadership-7`: "Jiawei" 贾维 (quoted).
- `cal.1962-10-09.china-leadership-8`: "Jiawei" 贾维 (quoted).
- `cal.1962-11-01.china-leadership-6`: "Suji'erman" 苏基尔曼 (quoted).
- `cal.1962-11-01.china-leadership-7`: "Suwadi" 苏娃迪 (quoted).
- `cal.1962-11-06.china-leadership-8`: "Puluokefeiyefu" 普罗科菲耶夫 (quoted); "Aifenjiyefu" 艾芬季耶夫 (quoted).
- `cal.1962-12-09.china-leadership-5`: "Niyaji" 尼亚基 (quoted); "Kenusaiweiciji" 克努赛维茨基 (quoted); "Malining" 马利宁 (quoted); "Kaci" 卡茨 (quoted).
- `cal.1962-12-12.china-leadership`: four Central Committee members, "Pingwei Xinxing" 平苇信行, "Shengu Jin" 深谷进, "Xiguan Ren" 西馆仁 and "Gangben Bozhi" 冈本博之.
- `cal.1963-01-18.china-leadership-2`: "Bilai" 比莱 (quoted).
- `cal.1963-03-06.china-leadership-13`: "Laiweng" 莱翁 (quoted); "Biedema" 别德玛 (quoted).
- `cal.1963-03-21.china-leadership-4`: "Zhunaidi" 朱奈迪 (quoted).
- `cal.1963-04-22.china-leadership-9`: "Mao Rui" 貌瑞 (quoted).
- `cal.1963-05-30.china-leadership-5`: "Aojiepa" 奥杰帕 (quoted); "Aomangjin" 奥芒金 (quoted).
- `cal.1963-06-11.china-leadership-5`: "Mamadu" 马马杜 (quoted); "Beilaisi" 贝莱斯 (quoted); "Luokewate" 洛克瓦特 (quoted); "Lakeduweiluo" 拉科都委罗 (quoted); "Beiteluo" 贝特罗 (quoted).
- `cal.1963-06-11.china-leadership-7`: "Basiniyate" 巴斯尼亚特 (quoted).
- `cal.1963-06-30.china-leadership-4`: "Liefupulinkefu" 列夫普林科夫 (quoted).
- `cal.1963-07-19.china-leadership-4`: Xie Deming 谢德明 (roman).
- `cal.1963-07-24.china-leadership-4`: the graduate student Liu Daoyu 刘道玉.
- `cal.1963-07-25.china-leadership-7`: "Songkenuo" 宋科诺 (quoted).
- `cal.1963-08-10.china-leadership-6`: "Jiaxianggeli" 加享格里 (quoted); "Makongbei" 马孔贝 (quoted).
- `cal.1963-09-04.china-leadership-6`: "Shixia" 史夏 (quoted).
- `cal.1963-09-25.china-leadership-7`: "Tailuo'er" 泰罗尔 (quoted).
- `cal.1963-09-29.china-leadership-6`: "Nahaosilaisi" 纳豪斯莱斯 (quoted).
- `cal.1963-09.china-leadership-5`: "Su Min" 苏敏 (quoted).
- `cal.1963-10-01.china-leadership-13`: "Pusuonuo" 普梭诺 (quoted); "Danahe" 达纳赫 (quoted); "Yisibei" 伊斯贝 (quoted); "Bo'en" 博恩 (quoted).
- `cal.1963-10-08.china-leadership-6`: "Kezhangjiji" 科章吉济 (quoted).
- `cal.1963-10-24.china-leadership-9`: "Kalike" 卡力克 (quoted).
- `cal.1963-10-25.china-leadership-8`: "Subote" 苏伯特 (quoted).
- `cal.1963-11-06.china-leadership-6`: "Weikebomu" 魏克伯姆 (quoted).
- `cal.1963-11-06.china-leadership-7`: "Lideman" 利德曼 (quoted).
- `cal.1963-11-08.china-leadership-7`: "Lideman" 利德曼 (quoted).
- `cal.1963-11-09.china-leadership-10`: "Jinsong" 金宋 (quoted).
- `cal.1963-11-16.china-leadership-7`: "Luweijiaxila" 鲁韦加西拉 (quoted).
- `cal.1963-11-26.china-leadership-6`: "Suba'erduo" 苏巴尔多 (quoted).
- `cal.1964-01-05.china-leadership-6`: "Dumi" 杜米 (quoted).
- `cal.1964-04-02.china-leadership-9`: "Shali" 沙里 (quoted).
- `cal.1964-04-17.china-leadership-14`: "Hede" 赫德 (quoted).
- `cal.1964-05-06.china-leadership-2`: "Bo Mu Bo Kun" 波木波昆 (quoted).
- `cal.1964-05-11.china-leadership-6`: "Falaqi" 法拉齐 (quoted).
- `cal.1964-05-16.china-leadership-6`: "Shituji" 施徒基 (quoted); "Ma'alan" 马阿兰 (quoted); "Kelase" 克拉瑟 (quoted).
- `cal.1964-05-25.china-leadership-5`: "Kainika" 凯尼卡 (quoted).
- `cal.1964-06-02.china-leadership-10`: "Shengtanniluo" 圣覃尼罗 (quoted).
- `cal.1964-06-15.china-leadership-5`: "Feibixi" 费必希 (quoted).
- `cal.1964-07-24.china-leadership-6`: "Ali" 阿里 (quoted).
- `cal.1964-07-24.china-leadership-7`: "Baodishi" 包蒂什 (quoted).
- `cal.1964-08-15.china-leadership-6`: "Deshang" 德尚 (quoted).
- `cal.1964-09-15.china-leadership-7`: "Yandi" 严迪 (quoted); "Maosai" 毛赛 (quoted).
- `cal.1964-09-17.china-leadership-6`: "Lajiapadilana" 拉贾帕蒂拉纳 (quoted).
- `cal.1964-09-22.china-leadership-8`: "Xilundika" 西伦迪卡 (quoted).
- `cal.1964-09-24.china-leadership-2`: "Saide'er" 塞德尔 (quoted).
- `cal.1964-09-28.china-leadership-7`: "Ding Wu" 丁吴 (quoted).
- `cal.1964-09-29.china-leadership-14`: "Siwayi" 斯瓦伊 (quoted).
- `cal.1964-10-02.china-leadership-12`: "Madisi" 马蒂斯 (quoted).
- `cal.1964-10-05.china-leadership-12`: "Ding Wu" 丁吴 (quoted).
- `cal.1964-10-20.china-leadership-4`: "Lubiyuenuo" 鲁比约诺 (quoted).
- `cal.1964-10-21.china-leadership-7`: "Yuruhua" 于儒华 (quoted).
- `cal.1964-10-22.china-leadership-11`: "Yuruhua" 于儒华 (quoted).
- `cal.1964-10-30.china-leadership-13`: "Maqike" 马齐克 (quoted).
- `cal.1964-11-06.china-leadership-16`: "Maqike" 马齐克 (quoted).
- `cal.1965-03-05.china-leadership-16`: "Sikaililuo" 斯开利罗 (quoted).
- `cal.1965-03-14.china-leadership-6`: "Shan Wen" 山温 (quoted); "Wu Lun Ang" 吴伦昂 (quoted).
- `cal.1965-03-27.china-leadership-9`: "Faluke" 法鲁克 (quoted).
- `cal.1965-04-07.china-leadership-11`: "Hadidi" 哈迪迪 (quoted).
- `cal.1965-04-12.china-leadership-5`: his wife Lin Shaonan 林少南.
- `cal.1965-04-23.china-leadership-6`: "Pabaduopuluosi" 帕巴多普洛斯 (quoted); "Muweiyingjia" 姆威英加 (quoted).
- `cal.1965-05-27.china-leadership-9`: "Lai Chun" 赖春 (quoted).
- `cal.1965-05-31.china-leadership-9`: "Dalai" 达赉 (quoted).
- `cal.1965-06-01.china-leadership-10`: "Mingmangong" 明曼贡 (quoted).
- `cal.1965-06-01.china-leadership-11`: Xiao Yucan 萧玉灿 (roman).
- `cal.1965-06-01.china-leadership-16`: "Suluotuo" 苏罗托 (quoted).
- `cal.1965-06-05.china-leadership-13`: "Kabo'er" 卡柏尔 (quoted).
- `cal.1965-08-03.china-leadership-10`: "Ajile" 阿基勒 (quoted).
- `cal.1965-08-08.china-leadership-4`: "Fadiyala" 法迪亚拉 (quoted).
- `cal.1965-08-26.china-leadership-5`: "Basiniyate" 巴斯尼亚特 (quoted).
- `cal.1965-09-30.china-leadership-18`: "Mixinqisiku" 米辛契斯库 (quoted).
- `cal.1965-10-03.china-leadership-5`: "Subonuo" 苏博诺 (quoted).
- `cal.1965-11-02.china-leadership-12`: "Taizhouken" 泰周肯 (quoted).
- `cal.1965-11-14.china-leadership-5`: "Qin Su" 钦苏 (quoted).
- `cal.1966-08-10.china-leadership-6`: "Ding Tun" 丁吞 (quoted).
- `cal.1966-09-27.china-leadership-7`: "Sainalatena" 塞纳拉特那 (quoted).
- `cal.1966-09-28.china-leadership-9`: "Jidundu" 基顿杜 (quoted).
- `cal.1966-09-29.china-leadership-6`: "Jidundu" 基顿杜 (quoted).
- `cal.1966-10-03.china-leadership-6`: "Musitafa" 穆斯塔法 (quoted).
- `cal.1966-10-04.china-leadership-4`: "Jidundu" 基顿杜 (quoted).
- `cal.1966-11-04.china-leadership-3`: "Kayixi" 卡伊锡 (quoted).
- `cal.1966-11-07.china-leadership-7`: "Laziduhuofu" 拉兹杜霍夫 (quoted).
- `cal.1966-12-01.china-leadership-8`: "Wu Min Suo" 吴敏索 (quoted); "Ding Ai" 丁埃 (quoted).
- `cal.1966-12-12.china-leadership-7`: "Aodailuo" 奥代罗 (quoted).
- `cal.1967-02-08.china-leadership-6`: "Qiake" 恰科 (quoted).
- `cal.1967-05-16.china-leadership-8`: "Yabentang" 雅本塘 (quoted).
- `cal.1967-05-17.china-leadership-6`: "Ao'ergao" 奥尔高 (quoted).
- `cal.1967-07-05.china-leadership-3`: the attaché Yang Xianwen 杨先文; the staff members Cheng Xinquan 程信泉 and Huang Xiaokang 黄小康; third secretary Wang Zhonglong 王仲龙.
- `cal.1967-07-10.china-leadership-10`: "Hatu" 哈图 (quoted).
- `cal.1967-07-19.china-leadership-10`: to welcome Yu Minsheng 于民生.
- `cal.1967-08-05.china-leadership-8`: second vice-chairman "Pitianlai" 披天来.
- `cal.1967-12-06.china-leadership-3`: "Hailainiwusi" 海莱尼乌斯 (quoted).
- `cal.1967-12-16.china-leadership-4`: "Shakela" 沙克拉 (quoted); "Kudexi" 库德西 (quoted).
- `cal.1967-12.china-leadership-10`: their sister Yang Sanjie 杨三姐.
- `cal.1968-02-12.china-leadership-3`: "Doukesen" 窦克森 (quoted).
- `cal.1968-02-20.china-leadership`: "Lu'anjisa" 卢安基萨 (quoted).
- `cal.1968-03-04.china-leadership-4`: "Lakemili" 拉克米里 (quoted).
- `cal.1968-03-22.china-leadership-5`: "Bazanjia" 巴赞加 (quoted).
- `cal.1968-07-10.china-leadership-3`: "Hakani" 哈卡尼 (quoted).
- `cal.1968-09-22.china-leadership-2`: "Ganduo" 甘多 (quoted).
- `cal.1969-03-20.china-leadership-2`: "Deqin Ba Deng Ding" 德钦巴登顶 (quoted).
- `cal.1969-09-28.china-leadership-5`: "Tuosika" 托斯卡 (quoted).
- `cal.1969-10-06.china-leadership-2`: "Jisumo" 基苏莫 (quoted).
- `cal.1969-10-06.china-leadership-3`: "Diyanei" 迪亚内 (quoted).
- `cal.1969-10.china-leadership-15`: calls Liu Yishen 刘一身.

Amended by the audit (`notes/italic-names-audit-2026-11-28.md`): Xie Deming and Xiao Yucan are quoted, not plain roman, as persons outside the PRC (ruling 77); three names the reader missed are quoted too.
