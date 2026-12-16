# Ruling 77, second pass: Japanese and Korean names given in characters (Dec. 10, 2026)

This pass finishes what `notes/leftovers/ruling-77-names.md` left. The rule is ruling 77 as the owner amended it Dec. 10, 2026: a Japanese or Korean person known to the tree only from characters is written in quoted Pinyin with the characters, and a Check asks for the Latin form. A reading stays only where an authority gives it for that person, and the authority is cited. A reading worked out from the characters is no authority.

## What was done

- Patch: `inbox/2026-12-10-ruling-77-names-2.yaml`, 221 `edit` ops, all `kind: correct`; `./bib patch-check` 0 errors. Not merged. It does not touch any entry the first patch (`inbox/2026-12-10-ruling-77-names.yaml`) edits.
- Each changed line has the Latin reading replaced by the quoted Pinyin and the characters at the first mention; a later mention in the line is the quoted Pinyin alone; a surname alone becomes the quoted Pinyin of the surname. The same is done in the note outside a title's English translation (those parentheses after a Chinese title are left as the first pass left them). The `Names:` sentence takes the Pinyin surname (the full Pinyin name where the sentence gave the full name), unquoted. A Check "the Latin form of ..." is added; old Checks that asked for the same name are in `settles`.
- Register: `sources/people.yaml`, 46 `name:` fields changed in place, one row at a time, every key kept. A row with no characters before took them from the tree.
- Code: `tools/bib/lives.py`, `register_problems`: a quoted `name:` is no longer held to "the key is the name's own". Keys are permanent, so a row whose name is now Pinyin keeps its old Latin key. Nothing else in the tool changed. The session may want a test for it in `tests/unit/test_people_register.py`.
- `./bib check` run once at the end: see the report.

## Register rows changed

- `suzuki-kazuo`: "Lingmu Yixiong" 铃木一雄 (was Suzuki Kazuo).
- `shukuya-eiichi`: "Sugu Rongyi" 宿谷荣一 (was Shukuya Eiichi).
- `hirano-yoshitaro`: "Pingye Yitailang" 平野义太郎 (was Hirano Yoshitarō).
- `saionji-kinkazu`: "Xiyuansi Gongyi" 西园寺公一 (was Saionji Kinkazu).
- `anzai-kuji`: "Anzhai Kuzhi" 安斋库治 (was Anzai Kuji).
- `hakamada-satomi`: "Kutian Lijian" 袴田里见 (was Hakamada Satomi).
- `kuroda-hisao`: "Heitian Shounan" 黑田寿男 (was Kuroda Hisao).
- `suzuki-mosaburo`: "Lingmu Maosanlang" 铃木茂三郎 (was Suzuki Mosaburo).
- `takano-minoru`: "Gaoye Shi" 高野实 (was Takano Minoru).
- `takenaka-tsunesaburo`: "Zhuzhong Hengsanlang" 竹中恒三郎; chars added (was Takenaka Tsunesaburo).
- `hiratsuka-tsunejiro`: "Pingzhong Changcilang" 平塚常次郎; chars added (was Hiratsuka Tsunejiro).
- `nosaka`: "Yeban Cansan" 野坂参三; chars added (was Nosaka).
- `fuwa-tetsuzo`: "Bupo Zhesan" 不破哲三 (was Fuwa Tetsuzo).
- `takeuchi-shichiro`: "Zhunei Qilang" 竹内七郎 (was Takeuchi Shichiro).
- `miyazaki-seimin`: "Gongqi Shimin" 宫崎世民 (was Miyazaki Seimin).
- `nakajima-kenzo`: "Zhongdao Jiancang" 中岛健藏 (was Nakajima Kenzō).
- `yoshida-hosei`: "Jitian Faqing" 吉田法晴 (was Yoshida Hōsei).
- `matsumoto-jiichiro`: "Songben Zhiyilang" 松本治一郎 (was Matsumoto Jiichirō).
- `han-su-dong`: "Han Xiudong" 韩秀东 (was Han Su-dong).
- `chong-pong-gyu`: "Zheng Fenggui" 郑凤珪 (was Chŏng Pong-gyu).
- `akamatsu-isamu`: "Chisong Yong" 赤松勇 (was Akamatsu Isamu).
- `hatanaka-masaharu`: "Tianzhong Zhengchun" 畑中政春 (was Hatanaka Masaharu).
- `iwama-masao`: "Yanjian Zhengnan" 岩间正男 (was Iwama Masao).
- `fukatani-susumu`: "Shengu Jin" 深谷进 (was Fukatani Susumu).
- `hirai-nobuyuki`: "Pingwei Xinxing" 平苇信行 (was Hirai Nobuyuki).
- `kikunami-katsumi`: "Tingtao Keji" 听涛克己 (was Kikunami Katsumi).
- `kim-chang-man`: "Jin Changman" 金昌满 (was Kim Chang-man).
- `kitamura-tokutaro`: "Beicun Detailang" 北村德太郎; chars added (was Kitamura Tokutarō).
- `kawasaki-hideji`: "Chuanqi Xiu'er" 川崎秀二; chars added (was Kawasaki Hideji).
- `kurahara-korehito`: "Cangyuan Weiren" 藏原惟人 (was Kurahara Korehito).
- `matsumura-kenzo`: "Songcun Qiansan" 松村谦三; chars added (was Matsumura Kenzō).
- `matsuyama-mikiko`: "Songshan Shuzi" 松山树子 (was Matsuyama Mikiko).
- `nishiyakata-hitoshi`: "Xiguan Ren" 西馆仁 (was Nishiyakata Hitoshi).
- `noma-hiroshi`: "Yejian Hong" 野间宏 (was Noma Hiroshi).
- `okamoto-hiroyuki`: "Gangben Bozhi" 冈本博之 (was Okamoto Hiroyuki).
- `pak-kum-chol`: "Piao Jinzhe" 朴金哲 (was Pak Kum-chol).
- `ri-hyo-sun`: "Li Xiaochun" 李孝淳 (was Ri Hyo-sun).
- `shiga-yoshio`: "Zhihe Yixiong" 志贺义雄; chars added (was Shiga Yoshio).
- `shimizu-masao`: "Qingshui Zhengfu" 清水正夫; chars added (was Shimizu Masao).
- `sugano-wataro`: "Jianye Hetailang" 菅野和太郎 (was Sugano Watarō).
- `yonehara-itaru`: "Miyuan Chang" 米原昶 (was Yonehara Itaru).
- `han-ik-su`: "Han Yizhu" 韩益洙; chars added (was Han Ik Su).
- `ii-yashiro`: "Yijing Misilang" 伊井弥四郎; chars added (was Ii Yashiro).
- `pak-se-chang`: "Piao Shichang" 朴世昌; chars added (was Pak Se-chang).
- `yasui-kaoru`: "Anjing Yu" 安井郁 (was Yasui Kaoru).
- `kim-il`: "Jin Yi" 金一 (was Kim Il).

## Names changed in the calendar (Latin reading to quoted Pinyin)

- "Anjing Yu" 安井郁 (was Yasui Kaoru): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree. The register row is changed too.
- "Anyong Yi" 安永一 (was Yasunaga Hajime): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Beicun Detailang" 北村德太郎 (was Kitamura Tokutaro / Kitamura Tokutarō): quoted Pinyin in 3 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree. The register row is changed too.
- "Cangyuan Weiren" 藏原惟人 (was Kurahara Korehito): quoted Pinyin in 7 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree. The register row is changed too.
- "Chengtian Zhisi" 成田知巳 (was Narita Tomomi): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Chitian Liangyi" 池田亮一 (was Ikeda Ryoichi / Ikeda Ryōichi): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Chuanqi Xiu'er" 川崎秀二 (was Kawasaki Hideji): quoted Pinyin in 2 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree. The register row is changed too.
- "Chuanshang Che" 川上彻 (was Kawakami Toru / Kawakami Tōru): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Cui Yuanze" 崔元泽 (was Choe Won Taek / Choe Won taek / Choe Won-taek): quoted Pinyin in 2 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Cunshan Zhiyi" 村山知义 (was Murayama Tomoyoshi): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Dahetian Youci" 大和田佑次 (was Owada Yūji): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Daocun Junhong" 岛村俊宏 (was Shimamura Toshihiro): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Dashan Liuzi" 大山柳子 (was Oyama Yanagiko / Ōyama Yanagiko): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Dayuan Zongyilang" 大原总一郎 (was Ohara Soichiro / Ōhara Sōichirō): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Dazhong Youzhang" 大塚有章 (was Otsuka Yusho / Ōtsuka Yūshō): quoted Pinyin in 2 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Dianzhi Yuanwen" 槙枝元文 (was Makieda Motofumi): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Diyuan Dingsi" 荻原定司 (was Hagiwara Teiji): quoted Pinyin in 2 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Dunjian Cilang" 楯兼次郎 (was Tate Kanejiro / Tate Kanejirō): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Fang Yuanzhi" 方元植 (was Pang Won Sik / Pang Won sik / Pang Won-sik): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Fengtian Silang" 丰田四郎 (was Toyoda Shiro / Toyoda Shirō): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Fengtian Zhengzi" 丰田正子 (was Toyoda Masako): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Fengzao Bashi'er" 风早八十二 (was Kazahaya Yasoji): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Gang Zhengfang" 冈正芳 (was Oka Masayoshi / Okano Masayoshi): quoted Pinyin in 4 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Gangben Bozhi" 冈本博之 (was Okamoto Hiroshige / Okamoto Hiroyuki): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree. The register row is changed too.
- "Gangqi Jiapingtai" 冈崎嘉平太 (was Okazaki Kaheita): quoted Pinyin in 5 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Gaofeng Xiuzi" 高峰秀子 (was Takamine Hideko): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Gaoqiao Zhuangwulang" 高桥庄五郎 (was Takahashi Shogoro): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Gongnei Yu" 宫内裕 (was Miyauchi Yutaka): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Guijing Shengyilang" 龟井胜一郎 (was Kamei Katsuichiro / Kamei Katsuichirō): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Gujing Xishi" 古井喜实 (was Furui Yoshimi): quoted Pinyin in 4 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Han Xueye" 韩雪野 (was Han Sorya): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Han Yizhu" 韩益洙 (was Han Ik Su / Han Ik su / Han Ik-su): quoted Pinyin in 11 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree. The register row is changed too.
- "Hehe Liangcheng" 河合良成 (was Kawai Yoshinari): quoted Pinyin in 2 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Hetian Yifu" 和田一夫 (was Wada Kazuo): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Heye Qiansan" 河野谦三 (was Kono Kenzo / Kōno Kenzō): quoted Pinyin in 2 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Heyuanqi Changshilang" 河原崎长十郎 (was Kawarasaki Chojuro / Kawarasaki Chōjūrō): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Hualiu Shouying" 花柳寿应 (was Hanayagi Juo / Hanayagi Juō): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Jiang Xiyuan" 姜希源 (was Kang Hui Won / Kang Hui won / Kang Hui-won): quoted Pinyin in 4 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Jiangma Xiu" 江马修 (was Ema Mitsuru): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Jianye Hetailang" 菅野和太郎 (was Sugano Wataro / Sugano Watarō): quoted Pinyin in 2 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree. The register row is changed too.
- "Jin Changman" 金昌满 (was Kim Chang Man / Kim Chang man / Kim Chang-man): quoted Pinyin in 3 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree. The register row is changed too.
- "Jin Chenggen" 金成根 (was Kim Song Gun / Kim Song gun / Kim Song-gun): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Jin Daowan" 金道万 (was Kim To Man / Kim To man / Kim To-man): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Jin Shengjie" 金声杰 (was Kim Song Gol / Kim Song gol / Kim Song-gol): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Jin Shun'ai" 金顺爱 (was Kim Sun Ae / Kim Sun ae / Kim Sun-ae): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Jin Xueren" 金学仁 (was Kim Hak In / Kim Hak in / Kim Hak-in): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Jin Yi" 金一 (was Kim Il): quoted Pinyin in 7 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree. The register row is changed too.
- "Jin Yingxiu" 金英秀 (was Kim Yong-su / Kim Yŏng Su / Kim Yŏng su / Kim Yŏng-su): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Jin Zaishu" 金在淑 (was Kim Jae Suk / Kim Jae suk / Kim Jae-suk): quoted Pinyin in 3 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Jin Zhenshun" 金贞顺 (was Kim Jong Sun / Kim Jong sun / Kim Jong-sun): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Jiuye Zhongzhi" 久野忠治 (was Kuno Chuji / Kuno Chūji): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Kang Jiuyong" 康久永 (was Kang Ku Yong / Kang Ku yong / Kang Ku-yong): quoted Pinyin in 2 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Kang Liangyu" 康良煜 (was Kang Ryang Uk / Kang Ryang uk / Kang Ryang-uk / Kang Yang Uk / Kang Yang uk / Kang Yang-uk): quoted Pinyin in 4 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Laiyue Xianzuo" 濑越宪作 (was Segoe Kensaku): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Li Xiaochun" 李孝淳 (was Ri Hyo Sun / Ri Hyo sun / Ri Hyo-sun / Yi Hyo Sun / Yi Hyo sun / Yi Hyo-sun): quoted Pinyin in 3 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree. The register row is changed too.
- "Li Yiqing" 李一卿 (was Yi Il Gyong / Yi Il gyong / Yi Il-gyong): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Li Yonggao" 李永镐 (was Ri Yong Ho / Ri Yong ho / Ri Yong-ho): quoted Pinyin in 2 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Li Zaiyun" 李载允 (was Ri Jae Yun / Ri Jae yun / Ri Jae-yun): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Li Zhouyuan" 李周渊 (was Yi Chu Yŏn / Yi Chu yŏn / Yi Chu-yon / Yi Chu-yŏn): quoted Pinyin in 13 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Longze Xiu" 泷泽修 (was Takizawa Osamu): quoted Pinyin in 2 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Lutian Rangzhi" 芦田让治 (was Ashida Joji / Ashida Jōji): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Ma Dongshan" 马东山 (was Ma Dong San / Ma Dong san / Ma Dong-san): quoted Pinyin in 2 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Miyuan Chang" 米原昶 (was Yonehara Itaru): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree. The register row is changed too.
- "Mucun Wuxiong" 木村武雄 (was Kimura Takeo): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Mucun Yisan" 木村一三 (was Kimura Ichizo / Kimura Ichizō): quoted Pinyin in 2 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Piao Jinzhe" 朴金哲 (was Pak Kum Chol / Pak Kum chol / Pak Kum-chol): quoted Pinyin in 18 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree. The register row is changed too.
- "Piao Shichang" 朴世昌 (was Pak Se Chang / Pak Se chang / Pak Se-chang): quoted Pinyin in 11 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree. The register row is changed too.
- "Pingwei Xinxing" 平苇信行 (was Hirai Nobuyuki): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree. The register row is changed too.
- "Pingzhong Leiniao" 平塚雷鸟 (was Hiratsuka Raicho / Hiratsuka Raichō): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Qiantian Shiye" 千田是也 (was Senda Koreya): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Qingshui Zhengfu" 清水正夫 (was Shimizu Masao): quoted Pinyin in 2 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree. The register row is changed too.
- "Quan Songgen" 全松根 (was Chon Song Gun / Chon Song gun / Chon Song-gun): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Shanben Anying" 山本安英 (was Yamamoto Yasue): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Shanben Xiongyi" 山本熊一 (was Yamamoto Kumaichi): quoted Pinyin in 2 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Shanben Yongtailang" 山本勇太郎 (was Yamamoto Yutaro / Yamamoto Yūtarō): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Shanben Zhongcang" 杉本重藏 (was Sugimoto Shigezo): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Shancun Chunzi" 杉村春子 (was Sugimura Haruko): quoted Pinyin in 2 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Shannei Yanan" 杉内雅男 (was Sugiuchi Masao): quoted Pinyin in 3 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Shantian Xingcilang" 山田幸次郎 (was Yamada Kojiro / Yamada Kōjirō): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Shanye Miji" 山野米吉 (was Yamano Yonekichi): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Shengu Jin" 深谷进 (was Fukatani Susumu): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree. The register row is changed too.
- "Shentian Chaonai" 神田朝乃 (was Kanda Asano): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Shimao Jiajiufu" 石毛嘉久夫 (was Ishige Kazuo): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Shitian Jingyi" 石田精一 (was Ishida Seiichi): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Shiye Jiunan" 石野久男 (was Ishino Hisao): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Siben Guanglang" 寺本光朗 (was Teramoto Mitsuo): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Sitian Xiongxiong" 寺田熊雄 (was Terada Kumao): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Songcun Qiansan" 松村谦三 (was Matsumura Kenzo / Matsumura Kenzō): quoted Pinyin in 31 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree. The register row is changed too.
- "Songshan Shansan" 松山善三 (was Matsuyama Zenzo / Matsuyama Zenzō): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Songshan Shuzi" 松山树子 (was Matsuyama Mikiko): quoted Pinyin in 2 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree. The register row is changed too.
- "Tengchuan Xiazi" 藤川夏子 (was Fujikawa Natsuko): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Tengyuan Daozi" 藤原道子 (was Fujiwara Michiko): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Tianchuan Chengyi" 田川诚一 (was Tagawa Seiichi): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Tiantian Zhengzhi" 田畑政治 (was Tabata Masaji): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Tianzhong Congjie" 田中聪介 (was Tanaka Satosuke): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Tingtao Keji" 听涛克己 (was Kikunami Katsumi): quoted Pinyin in 4 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree. The register row is changed too.
- "Tuqi Shanmi" 土岐善麿 (was Toki Zenmaro): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Xiangma Changmin" 相马常敏 (was Soma Tsuneshige): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Xiaoban Shantailang" 小坂善太郎 (was Kosaka Zentaro / Kosaka Zentarō): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Xiaoku Zhizi" 小堀治子 (was Kobori Haruko): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Xiaoye Ming" 小野明 (was Ono Akira): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Xiguan Ren" 西馆仁 (was Nishiyakata Hitoshi): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree. The register row is changed too.
- "Yanqi Chang" 岩崎昶 (was Iwasaki Akira): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Yantian Daming" 岩田达明 (was Iwata Tatsuaki): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Yejian Hong" 野间宏 (was Noma Hiroshi): quoted Pinyin in 2 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree. The register row is changed too.
- "Yijing Misilang" 伊井弥四郎 (was Ii Yashiro / Ii Yashirō): quoted Pinyin in 2 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree. The register row is changed too.
- "Youguang Cilang" 有光次郎 (was Arimitsu Jiro / Arimitsu Jirō): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Yuan Dingsi" 原定司 (was Harada Tsukasa): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Yuanteng Sanlang" 远藤三郎 (was Endo Saburo / Endō Saburō): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Yudugong Dema" 宇都宫德马 (was Utsunomiya Tokuma): quoted Pinyin in 7 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Zhaiteng Maozhu" 斋藤卯助 (was Saito Usuke / Saito Uzuke / Saitō Usuke / Saitō Uzuke): quoted Pinyin in 2 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Zhaiteng Xizuo" 斋滕喜作 (was Saito Kisaku / Saitō Kisaku): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Zheng Fengqiu" 郑风球 (was Chong Pung Gu / Chong Pung gu / Chong Pung-gu): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Zheng Zhongji" 郑钟基 (was Jong Jong Gi / Jong Jong gi / Jong Jong-gi): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Zhicun Yaozuo" 枝村要作 (was Edamura Yosaku / Edamura Yōsaku): quoted Pinyin in 2 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Zhihe Yixiong" 志贺义雄 (was Shiga Yoshio): quoted Pinyin in 6 entries, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree. The register row is changed too.
- "Zhongdao Qiandai" 中岛千代 (was Nakajima Chiyo): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Zhushan Youtailang" 竹山祐太郎 (was Takeyama Yutaro / Takeyama Yūtarō): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Zhushang Zhengzi" 竹上正子 (was Takegami Masako): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Zhuyu Haosan" 猪俣浩三 (was Inomata Kozo / Inomata Kōzō): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Zuojiu Jiancheng" 佐久间澄 (was Sakuma Kiyoshi): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.
- "Zuozuomu Yisi" 佐佐木一司 (was Sasaki Kazushi): quoted Pinyin in 1 entry, a Check asking for the Latin form; no Latin, kana or hangul authority in the tree.

## Names kept, with the authority

- Asanuma Inejirō 浅沼稻次郎, Fujiyama Aiichirō 藤山爱一郎, Kōno Ichirō 河野一郎, Ishibashi Tanzan 石桥湛山, Takasaki Tatsunosuke 高碕达之助: FRUS gives each in Latin letters (the index of persons, `sources/frus-names/persons.json`: "Asanuma, Inejiro", "Fujiyama, Aiichiro", "Kono, Ichiro", "Ishibashi, Tanzan", "Takasaki, Tatsunosuke"). Chen Jian's *Zhou Enlai: A Life* gives "Tatsunosuke Takasaki" for the 1955 talk (`sources/witnesses/1955.yaml`).
- Choi Kyu-hah 崔奎哈 (`cal.1960-01-06.korea-4`): FRUS gives "Choi Kyu Hah". The entry's Latin form is the Cankao xiaoxi's, with the old Check "the name"; left as it is.
- Kanba Michiko 桦美智子: the New York Times and FRUS 1958–60 name her in the entries `cal.1960-06-15.japan-and-korea` and `cal.1960-07-05.japan-2`. Left.
- Miyamoto Kenji 宫本显治: Latin works the tree cites name him (Kojima's record of the talks, Khoo, Crankshaw, Guan). Left, as the first pass left him.
- Kim Il Sung 金日成, Choe Yong-gon 崔庸健, Pak Song-chol 朴成哲 (and Pak Seong-cheol), Kim Gwang-hyeop 金光侠, Kim Chang-bong 金昌凤: Latin authorities named in the first note (the Wilson Center minutes of Apr. 19, 1965; Macfarquhar; the Vietnamese Party volume). Left.
- Ikeda Hayato 池田勇人 and Satō Eisaku 佐藤榮作 (the registers and `sources/name-forms.yaml`): Latin forms in the tree from FRUS. Left.
- Kosaka Zentarō 小坂善太郎: FRUS's index has "Kosaka, Zantaro", a different reading from the line's. I took it as no authority for "Zentarō" and wrote quoted Pinyin; if the owner takes FRUS's spelling, the line would read "Kosaka Zantaro".

## Names with no authority that I could not settle by Pinyin alone

- Kim Il 金一: the Soviet-meeting entries of Nov. 14, 1960 write "Kim Il" in Latin with no characters. The Latin there comes from the Chinese books the entries cite (Wu Lengxi, Yang Shangkun's diary), not from a Latin source, so I treated it as no authority and changed it with the others.
- Pak Kum-chol 朴金哲, Han Ik-su 韩益洙: the spellings "Pak Kum Chol" and "Han Ik Su" (no hyphens) were in some entries; all forms became the same Pinyin. `sources/name-forms.yaml` lists "Pak Kum Chol" as a form of "Pak Kum-chol"; that file is left as it is, because it does not print in the lines.

## For the merger: entries the first patch edits that still need a surname in `Names:` changed

The first patch edits these entries and leaves their `Names:` sentence with the old surname. After the first patch is merged, change the surname in the sentence by an `edit` (the surname to change, then its new Pinyin):

- cal.1960-10-22.china-leadership-5: Hakamada to Kutian, Yonehara to Miyuan
- cal.1960-11-10.china-leadership-5: Hakamada to Kutian, Yonehara to Miyuan
- cal.1960-11-22.soviet-union: Hakamada to Kutian
- cal.1960-11-27.soviet-union: Hakamada to Kutian, Kim to Jin, Kim to Jin
- cal.1960-12-13.china-leadership-8: Hakamada to Kutian
- cal.1961-01-24.china-leadership: Kuroda to Heitian
- cal.1961-01-26.china-leadership: Kuroda to Heitian
- cal.1961-10-04.china-leadership: Kuroda to Heitian
- cal.1961-11-04.china-leadership-2: Anzai to Anzhai
- cal.1961-11-22.china-leadership: Anzai to Anzhai
- cal.1961-11-23.china-leadership: Anzai to Anzhai
- cal.1962-01-11.china-leadership-3: Suzuki to Lingmu
- cal.1962-01-12.china-leadership: Suzuki to Lingmu
- cal.1962-01-13.china-leadership-6: Suzuki to Lingmu
- cal.1962-03-28.china-leadership-3: Nosaka to Yeban
- cal.1963-01-04.china-leadership-5: Hakamada to Kutian, Ii to Yijing
- cal.1963-01-06.china-leadership: Hakamada to Kutian
- cal.1963-01-23.china-leadership: Hiratsuka to Pingzhong, Matsumura to Songcun
- cal.1963-09-20.china-leadership-3: Takenaka to Zhuzhong
- cal.1963-09-22.china-leadership: Takenaka to Zhuzhong
- cal.1963-09-25.china-leadership-7: Takenaka to Zhuzhong
- cal.1963-12-17.china-leadership-9: Nosaka to Yeban
- cal.1964-03-21.china-leadership: Hakamada to Kutian
- cal.1964-03-23.china-leadership: Hakamada to Kutian
- cal.1964-03-23.china-mao-foreign: Hakamada to Kutian
- cal.1964-03-27.china-leadership-6: Hakamada to Kutian
- cal.1964-04-09.china-leadership-2: Hakamada to Kutian
- cal.1964-04-09.china-leadership-5: Hakamada to Kutian
- cal.1964-04-10.china-leadership-4: Hakamada to Kutian
- cal.1964-07-19.china-leadership-3: Kuroda to Heitian
- cal.1964-11-25.china-leadership-3: Kuroda to Heitian
- cal.1965-05-22.china-leadership-7: Hakamada to Kutian
- cal.1965-08-14.china-leadership-10: Hakamada to Kutian
- cal.1965-08-28.china-leadership-3: Hakamada to Kutian
- cal.1965-09-13.china-leadership: Hakamada to Kutian
- cal.1965-09-17.china-leadership-2: Hakamada to Kutian
- cal.1965-09-29.china-leadership-7: Anzai to Anzhai
- cal.1965-10-02.china-leadership-5: Hakamada to Kutian
- cal.1966-10-09.china-leadership-4: Kuroda to Heitian
- cal.1967-06-26.china-leadership-2: Takano to Gaoye
- cal.1967-11-27.china-leadership: Anzai to Anzhai
- cal.1967-12-01.china-leadership-3: Anzai to Anzhai
- cal.1968-09-29.china-leadership-4: Kuroda to Heitian
- cal.1968-10-08.china-leadership-2: Kuroda to Heitian
- cal.1969-11-21.china-leadership-2: Kuroda to Heitian

## Not swept

- Latin names of Japanese and Korean people with no characters beside them in the line, whose source is Chinese: for example Daimatsu Hirobumi, Deguchi Eiji, Hasegawa Kitarō, Iwamoto Kiyoshi, Katsumata Seiichi, Kazami Akira, Kinoshita Junji, Komiya Taro, Matsuda Kiichi, Matsuda Mitsuo, Matsuoka Nobuo, Murakami Shōjirō, Nakagawa Kazumasa, Nishikawa Keibun, Ogasawara Sadako, Otani Eijun, Sasaki Kōzō, Shibata Hyakumon, Shirado Waremi, Shiraishi Bon, Saitō Yoshio (the Japanese); Kim Hong-il, Kim Sŏk-hyŏng, Pak Sin-dŏk, Ryu Yŏng-gu, Ri Ju Yon (the Korean). Their characters are in no sentence next to them, so the reading's source cannot be told from the line. A reader with the page can settle them. `cal.1967-02-01.china-leadership-5` has a Check on 白石凡, 白土吾夫 and 大孤有章 for the Latin readings Shiraishi Bon and Shirato Kimio; left as it is.
- Other Latin forms in the tree that FRUS or the other Latin works also give (Kishi, Satō, Ikeda, Miki, Funada) are not touched.
- The witness records in `sources/witnesses/` and the `name-forms.yaml` variants are left as they are.
- Western names read from characters are not part of this task.
