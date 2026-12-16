# Audit of run waiting-other-6 (Opus, Dec. 10, 2026)

Patch `inbox/2026-12-10-cuhk-waiting-other-6.yaml`, corrected in place. `patch-check`: 0 errors, 194 warnings. All of them are "one event?" and "a duplicate of ...?" warnings, or polity notes; they are settled under "For the merger". The patch now holds 103 adds (23 of them speeches made subentries), 8 cites, 6 add-words, 5 names ops, 4 place ops and 3 edits.

## What was read

- *Renmin ribao*, Oct. 4, 1963, pp. 1–4, read again whole at cn.govopendata.com.
- The reader's note, its dating file and the patch.
- The tree's entries the patch touches (`./bib show`), and the tree's entries for Sept. 24 to Oct. 3, 1963 and the month of September, for duplicates.
- Run waiting-other-4's patch (merged as f3f19ba6 while this audit ran) and run 5's patch, for the same days. Neither had an op on the reader's entries.
- Ruling 114 as the owner amended it on Dec. 10, 2026, and R8a as changed (speeches at a sitting are subentries).

## Duplicates of the tree, folded in

- Xuân Thủy's cable (`cal.1963-09-28.china-foreign-2`) was the tree's `cal.1963-09-28.china-leadership-7`. The add is dropped and its claim released. The tree entry now takes a cite of Oct. 4, 1963, 3, add-words with the cable's wishes, and Hanoi as its place (the cable's date line, "于河内").
- The tree's `cal.1963-09-30.china-leadership-9` put eleven Foreign Ministers' cables in one line. The paper prints seven of them apart, each with its own date line. An `edit` (kind correct, base 9bb32b74) leaves the tree entry with Romania, Czechoslovakia, Afghanistan and Cambodia. The reader's seven entries (Gromyko, Shtylla, Bashev, Péter, Bolz, Pak Song Chol, Rapacki) each now cite `[[w.chen-yi-nianpu]], 987 (the cable)` as well.
- The tree's `cal.1963-10-01.china-leadership-11` put Roa, Subandrio and Phoumi Vongvichit in one line. An `edit` (base fab37d23) takes Roa out; the reader's Roa entry now cites the book, 987–988.
- Mongolia: the paper prints Dugersuren's cable with no date line, so the reader's Sept. 30 has no ground. His entry is now `cal.1963-09.china-foreign`, dated as the book dates it ("Sept., late, to early Oct.", 9月底10月初, the tree's `at:` copied), with a Check on the day. An `edit` (base 1d1ab091) takes him out of the tree's `cal.1963-09.china-leadership-5`, which keeps "Su Min". The old claim is released.

## Acts run together, now split (R17)

- Anshan: the tour of the steelworks is now its own entry (`cal.1963-10-03.china-foreign-15`), apart from the rally. The return to Shenyang that afternoon is its own entry (`-16`). The words "in from Shenyang that morning" and "back from Anshan that afternoon" left the rally's and the banquet's lines. The rally and the tour follow the arrival at Shenyang; the return follows both; the banquet follows the return.
- Havana: the bomb that went off soon after Castro began is its own entry (`cal.1963-09-28.cuba-2`), following the speech.
- The three Ghanaian guests: their visits in Peking are an entry "By Oct. 2" (`cal.1963-10-02.china-foreign-13`), with a Check on the days. The departure follows it. The visits were the Red Star commune, the No. 2 cotton mill, the knitwear mill, an arts and crafts factory, the Museum of the Revolution, the Palace Museum, the Ming Tombs reservoir, Dingling and the Great Wall.
- The DRV Chamber of Commerce: its arrival in Peking on Oct. 1 is its own entry (`cal.1963-10-01.china-foreign-5`); the luncheon line no longer carries it.
- Zhou's luncheon for the Algerian delegation is its own entry (`cal.1963-10-03.china-zhou-foreign-2`), following the talks. The paper reports the talks and then the luncheon; its photograph is of the luncheon.

## Speeches made subentries (ruling 114 as amended Dec. 10, 2026)

Each sitting stays one parent entry (who, where, when). Each speech is a subentry, `part_of` the sitting, with `follows` in the paper's order.

- Anshan rally (`cal.1963-10-03.china-foreign-2`): Yuan Zhen; Lukman.
- Shenyang banquet (`-3`): Huang Oudong; Lukman ("then", 接着).
- Latin America party (`-7`): Chu Tunan; Pino Santos ("also").
- Zhang Xiruo's banquet for the Somalis (`-12`): Zhang; "Duoli".
- Wu Defeng's farewell banquet (`-13`): Wu, "Sushanduo Dituopuluozuo" and Burhan, whom the paper sums up together; Wirjono, whose own words it gives.
- The airport send-off of Lukman's delegation: Zhu De; Lukman. These are parts of the tree's `cal.1963-10-03.china-leadership-6`, Peng Zhen's departure with the delegation, which now takes add-words for the send-off and Zhang Su. The paper prints the full texts on p. 2, cited on each part.
- The youth reception of Oct. 2 (`cal.1963-10-02.china-foreign-9`): Tan Zhenlin's toast; Liu Xiyuan; the six delegation heads, summed up together, now named in quoted pinyin.
- The Jianzhen reception (`cal.1963-10-03.china-united-front-3`): Zhao Puchu; "Jingang Xiuyi"; "Andeng Gengsheng". The toasts stay in the parent.
- The Moscow exhibition (`cal.1963-09-30.china-propaganda-3`): "Kuziniezuofu", who spoke "first"; Pan Zili.
- The Hong Kong meeting (`cal.1963-10-01.china-united-front`): the four speakers, summed up together; the message of greetings the meeting adopted.
- The Macao meeting (`cal.1963-10-01.china-united-front-3`): the four speakers, summed up together.

## Errors of fact corrected

- The youth reception was in the evening (今晚), not at night.
- The Moscow hall is that of the Academy of Arts (艺术科学院), not of Arts and Sciences.
- At the Jianzhen reception Chu Tunan toasts as well.
- At Liu Changsheng's party a member of the Algerian military delegation read a poem of his own; "Mu Abeide Hamisi" of the Zanzibar People's Party wrote one on the spot; "Na Keqiu", head of the Ghanaian women, led a song. The reader had the whole Algerian delegation reciting.
- At the Shenyang banquet Lukman called the Chinese people the Indonesian people's best friend.
- The Latin America party: the lead says "this afternoon" (今天下午), so the band is afternoon; a later paragraph says "tonight", and the Check on the hour stays. Chu Tunan spoke (致词); he did not toast.
- The Dong Biwu entry with the Indonesia–China Friendship Association now cites p. 4 as well: only the photograph's caption gives the head's full name.
- Castro's speech: the Check on the day is dropped; the dispatch of the 29th says "last night". A Check that the speech's own text was not read stays.
- New Delhi takes its characters, 新德里.
- The eleven receptions of "Sept. 30 or Oct. 1" now carry the dispatch's words, 九月三十日和一日分别 (Oct. 4, 1963, 3).

## Names

Persons with a key, now tagged and named in the tree's form: Leimena, Roeslan Abdulgani, Chaerul Saleh (Jakarta); Nhiek Tioulong (Phnom Penh); Nasser (Cairo); Fierlinger (Prague); Aziz Ahmed, `ahmed-aziz`, Pakistan's Foreign Secretary (Karachi; the reader's `ok:name-untagged` removed); Chiang Kai-shek (the Belgian message; `ok:name-untagged` removed); Pino Santos, `oscar-pino-santos`. Rows added to the register while this audit ran (with run 4's merge) gave keys to Burhan (`burhan-shahidi`), Li Dequan, Zhang Zhixiang, Zhou Erfu, Zhu Ziqi, Chŏng Pong-gyu and Han Su-dong; each is now tagged and named where the patch names him.

Tree forms used in place of the reader's: "Hasang Amuli" 哈桑·阿姆里 (the reader's Hassan al-Amri); Chŏng Pong-gyu 郑凤珪 (Jong Bong-gu); Gen. Gonzaga Leite 莱特 (the reader's "General Laite"), with a Check, since the paper gives the surname only; Okanse 奥坎塞, Ghana's deputy minister of agriculture (`cal.1963-09-29.china-leadership-2`); Benjamin Annan 本贾明·安南·本顿姆 (run 4's form for the Ghanaian union head, with the reader's Check kept).

Latin forms of the reader's own, the tree having none, now quoted pinyin with the characters and a Check (R59.5): "Weilian Gaobolawa" 威廉·高伯拉瓦; "Ali Aihamaide Bopa'er" 阿里·艾哈迈德·波帕尔; "Sha'a Hualihan" 沙阿·华利汗; "Basongdela" 巴松德拉; "Beike'er" 贝克尔; "Abudule Ladifu Deyifala" 阿卜杜勒·拉蒂夫·德伊法拉; "Pandite Sendela'er" 潘迪特·森德拉尔; "Yousufu Xibayi" 优素福·西巴伊; "Falide" 法里德; "Hatibu" 哈提卜; "Faxi" 法西; "Yalishandelu Delejiqi" 亚历山德鲁·德勒吉奇; "Sijiefan Woyijieke" 斯捷凡·沃伊捷克; "Aidehua Mixinqisiku" 爱德华·米辛契斯库; "Qisa'er" 契萨尔; "Kuziniezuofu" 库兹涅佐夫; "Mihayiluofu" 米哈伊洛夫; "Ajimofu" 阿基莫夫; "Jingshang Jing" 井上靖; "Daxi Liangqing" 大西良庆. The three Ghanaian guests are named: Okanse, "Aban" 阿班, "Antewei" 安特威.

Liu Jiping 刘季平, at Zhang Xiruo's banquet, is not the key's Liu Jiping 刘冀平: the characters differ. The reader's Check is dropped and `ok:name-untagged` kept.

Kept as the reader has them, since they match the tree or run 4: "Fang Fengsawan", "Kezhangjiji", Chadli Bendjedid, Saionji Kinkazu, Arudji Kartawinata, Surya Bahadur Thapa, U Thi Han, Behar Shtylla, Avram Bunaciu, Dugersuren, Wirjono, Han Su-dong, "Sushanduo Dituopuluozuo".

## Made public, and the reader's two Checks

- The Algerian talks (`cal.1963-10-03.china-leadership-2`): the paper reports the talks, who took part and the luncheon, not the loan the line records. "Made public: 1993" stays. The cite now reads "(the talks; those taking part)". Add-words give Chen Yi and the Chinese and Algerian participants.
- The Pakistani dinner (`cal.1963-10-03.china-zhou-foreign`): the paper reports the dinner and the toasts, not Zhou's remarks. "Made public: 1993" stays. The cite now reads "(the dinner)".
- The reader's two `check` ops said only this, and verified nothing. Both are dropped; the default is recorded below.

## Other changes on tree entries

- `cal.1963-10-03.china-leadership` (the sports delegation): the cite now reads "(the reception; those present)", since the paper does not print Zhou's remarks. Place Peking (Xinhua, the 3rd, no other dateline; R26a).
- `cal.1963-10-03.china-leadership-7` and `-8` (Chen Yi and the go players): place Peking, on the same ground.
- `cal.1963-10-03.china-leadership-6`: the reader's words on "Malaysia" were not on p. 1. The speeches are now parts (above); the p. 2 cite sits on them.
- Belgian unionists (`cal.1963-10-02.china-foreign-12`): the tree's Oct. 21 entry gives the same characters, so its Latin forms stand, with a reworded Check. The forward "See [[cal.1963-10-21.china-leadership]]" is removed.
- `cal.1963-10-01.china-leadership-13` (Chen Yi and the trade-union delegations): run 4 merged at f3f19ba6, so the cite of Oct. 4, 1963, 4, "(the photograph: Chen Yi receives the delegations)", is in this patch. It is additive and needs no base (the entry's rev is now 3562fed7).

## Confirmed

- The eleven receptions of "Sept. 30 or Oct. 1": the dispatch of Oct. 2 says the envoys held them "on Sept. 30 and the 1st respectively", and none of those paragraphs gives its own day. The form is the house form (R15a).
- The other seventeen messages: each date line is right.
- The days of the other receptions: Sanaa Sept. 29, evening; Algiers Oct. 1, evening; Cairo Oct. 1; Khartoum Sept. 30; Dar es Salaam the 30th; Mogadishu the 1st; Conakry and Bamako Sept. 30; Accra the 1st; Rabat, Kampala, Bucharest and Prague the 1st, evening.
- The Belgian unionists arrived Oct. 2 ("yesterday", in a dispatch of the 3rd).

## Defaults taken (for `notes/minor-rulings.md`)

- "Made public" stays on an act the paper reported the next day where the line records what the paper did not report (the loan; Zhou's remarks). This follows run 4's audit. Applies to `cal.1963-10-03.china-leadership-2` and `cal.1963-10-03.china-zhou-foreign`.
- Where the paper sums up several speeches of one sitting in one passage, they are one subentry naming the speakers, with a Check saying so. A speaker the paper gives words of his own gets a subentry of his own.
- A sitting with a single speech keeps it in its line (the CPPCC party, Liu Changsheng's party).
- The airport speeches of Oct. 3 are parts of the tree's departure entry, not of a new send-off entry, so as not to make a second entry for one departure.

## For the merger

- Run 4 is merged (f3f19ba6). Merge this patch next.
- The three `edit` bases are fresh from `./bib show` after run 4's merge: `cal.1963-09-30.china-leadership-9` 9bb32b74; `cal.1963-10-01.china-leadership-11` fab37d23; `cal.1963-09.china-leadership-5` 1d1ab091.
- Every "a duplicate of ...?" warning is a distinct act: `--take keep` for all. The pairs were read against the tree and run 4: the seven cables and the Roa cable against what the edits leave on the tree's entries; Dugersuren against "Su Min"; Zhou's luncheon against the talks; the Shenyang, Anshan and return entries against Peng Zhen's departure and Chen Yi's go evening; the youth reception (evening) against run 4's afternoon audience (`cal.1963-10-02.china-organization`); the Korean delegation's departure on the 3rd against the farewell party and Lin Feng's audience on the 2nd; the Somali audience and banquet; the Moscow exhibition against the Hoàng Tùng audiences; the *Pravda* and *Krasnaya Zvezda* articles; the Hong Kong and Macao meetings and the cocktail party; the bomb against the speech; the Canada cable against the Sept. 24 work-conference and Deng entries; Sanaa against Chen Yi's audiences of the 29th; each speech subentry against its parent. None is to combine.
- For the session: the tree's `cal.1963-10-01.china-leadership-13` prints the cite "[[w.renmin-ribao]], Oct. 2, 1963, 3" twice in its note since run 4's merge. The tree's `cal.1963-10-01.china-leadership-11` carried two keys for Roa (`roa-raul`, `roa-y-garcia-raul`); the edit takes both off it, and the reader's Roa entry uses `roa-y-garcia-raul`.

## Persons with no name key (for `sources/people.yaml`)

Chinese (polity prc): Zhang Su 张苏; Huang Oudong 黄欧东; Yuan Zhen 袁振; Shi Liang 史良; Di Zicai 狄子才; Song Chuan 宋川; Zhang Xiruo 张奚若; Zhao Boping 赵伯平; Zhang Jie 张杰; Meng Ying 孟英; Wu Qing 吴青; Yang Xiandong 杨显东; Shi Lide 史立德; Gong Dafei 宫达非; Li Menghua 李梦华; Wei Chuantong 魏传统; Wei Zhenwu 魏震五; Chen Weiji 陈维稷; Zhang Zhirang 张志让; Wang Weigang 王维纲; Wu Xinyu 武新宇; Zhang Youyu 张友渔; Shen Zijiu 沈兹九; Zhu Lin 朱霖; Zhou You 周游; Li Bingquan 李炳泉; Yang Ji 杨骥; Yang Hansheng 阳翰笙; Xie Bingxin 谢冰心; Nan Hanchen 南汉宸; Huang Jieran 黄玠然; Awang Jiacuo 阿旺嘉错; Kalazang 噶喇藏; Juzan 巨赞; Zhou Shujia 周叔迦; Xu Guangxiao 徐光霄; the ambassadors and chargés Xie Kexi 谢克西, Hao Ting 郝汀, Zhang Shijie 张世杰, Zhang Yue 张越, He Ying 何英, Gu Xiaobo 谷小波, Lai Yali 赖亚力, Yang Qiliang 杨琪良, Zhong Xidong 仲曦东, Li Qiangfen 李强奋, Chen Zhaoyuan 陈肇沅, Shi Gu 施谷; and `liu-jiping-2: {name: Liu Jiping, chars: 刘季平, polity: prc, apart: [liu-jiping]}`.

Hong Kong and Macao (as they wrote their names; the paper gives characters only): Wang Kuancheng 王宽诚; Liang Weilin 梁威林; Chen Pishi 陈丕士; Ke Zhengping 柯正平; Liang Pei 梁培; Tan Liming 谭立明; Luo Boxin 罗柏心.

Foreign, in the forms the patch now uses: Behar Shtylla 贝哈尔·什图拉 (al); Dugersuren 杜格尔苏伦 (mn); Arudji Kartawinata 阿鲁季·卡塔威纳塔, Wirjono Prodjodikoro 维尔约诺·普罗佐迪科罗, "Sushanduo Dituopuluozuo" 苏山多·蒂托普罗佐 (id); Surya Bahadur Thapa 苏里雅·巴哈杜尔·塔帕 (np); U Thi Han 吴蒂汉 (bu); Avram Bunaciu 阿夫拉姆·布纳丘 (ro); Chadli Bendjedid 本·杰迪德·沙德利 (dz); Saionji Kinkazu 西园寺公一 (jp); Gonzaga Leite 冈萨加·莱特 (br); Okanse 奥坎塞 and Benjamin Annan 本贾明·安南·本顿姆 (gh); "Hasang Amuli" 哈桑·阿姆里 (ye); Camille Gouzée 卡米勒·古塞 and Marcel Demaret 马赛尔·德马特 (be). The quoted-pinyin names listed under "Names" and in the reader's note take rows as written, if the session wants them.

## Works with no card

None. The patch cites `w.renmin-ribao` and `w.chen-yi-nianpu`.

## Waiting for a Sonnet reader

On the Oct. 4, 1963 issue, items the reader did not enter:

- p. 3: the *Izvestia* article of Sept. 30 on the anniversary, which the paper names beside *Pravda*'s.
- p. 1: the founding meeting of the sports delegation for the Games of the New Emerging Forces, with Chen Yi's speech, "By Oct. 3".
- p. 2: the Hong Kong celebrations from late September to past Oct. 4; Macao's other celebrations.
- p. 2: the Korea–China Friendship Association delegation's earlier activities in China (the DPRK anniversary, National Day, visits).
- p. 1: the names of the Algerian delegation's three members, if wanted on the talks' line.

Entries made the old way, to split as the amended ruling 114 asks: the tree's `cal.1963-10-03.china-zhou-foreign` (Zhou's remarks and his exchange with Raza, from the nianpu, and now the toasts) should become a parent for Raza's dinner with each statement a part. This needs the works it cites, which this audit did not read.

Carried forward from the reader's note:

- Oct. 5, 1963, from p. 1, with the items the reader lists there; then Oct. 6 to 31, 1963.
- From run 4's audit list: the rest of Oct. 1 to 3, 1963; the Sept. 25 to Oct. 3, 1964 items; Nov. 16, 1964; the DRV trade unions' communique of Mar. 12, 1964 (try pp. 4 and 5); the *PLA Daily* editorial of Nov. 18, 1964; Nie Rongzhen and the Tirana University delegation, and Chen Pixian's banquet, Mar. 12, 1964, 3.
