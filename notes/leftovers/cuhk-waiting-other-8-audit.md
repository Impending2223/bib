# Audit of run waiting-other-8 (Opus, Dec. 10, 2026)

Patch `inbox/2026-12-10-cuhk-waiting-other-8.yaml`, corrected in place. `patch-check`: 0 errors, 285 warnings. The warnings are "one event?", "a duplicate of ...?", two notices on the `edit` ops, and polity-tag notices; they are settled under "For the merger". The patch now holds 159 new entries (21 of them subentries, `part_of` a sitting), 10 `cite`, 8 `add-words`, 5 `names`, 2 `place`, 2 `edit` and 4 `place-key`.

## What was read

- Every *Renmin ribao* page the patch cites, read again at cn.govopendata.com: Oct. 5, 1963, pp. 1 to 6.
- The tree's entries the patch touches (`./bib show`), and the tree's and the ledger's entries of the same days (`./bib ledger find`), for duplicates.
- Runs waiting-other-4 to -7, -9 and -10, for the same days. Run 4 is merged (`Merge 2026-12-10-cuhk-waiting-other-4`); runs 5, 6 and 7 are queued, not merged.
- The reader's note and its dating file.
- Rulings 114 as amended on Dec. 10, 156 and 172.

## No op on the queued runs' entries

No op in this patch takes a base on, or names, an entry that runs 5, 6 or 7 add or edit. The two `edit` ops are on tree entries no other run touches (`cal.1963-10-04.china-leadership-6`, base 66567762; `cal.1963-10-04.china-leadership-7`, base 74011105). Three facts of the page that bear on run 6's entries are held for the merger (below, "Held until run 6 merges").

## Duplicates of the tree, folded in

- Kofi Baako's cable of Sept. 27 (`cal.1963-09-27.china-foreign`) is the tree's `cal.1963-09-27.china-leadership-10`. The add is dropped and its claim released. The tree entry now takes a cite of Oct. 5, 1963, 4, `add-words` (he conveys the congratulations of Nkrumah, the government and the people), and `names` for Kofi Baako and Nkrumah.
- The Chinese Academy of Sciences' honor to Aidit (`cal.1963-09-29.china-foreign-2`, "By Sept. 29") is the tree's `cal.1963-09-06.china-leadership-3`, the conferring itself. The add is dropped and its claim released. The paper reports it only through Hutapoa's speech, which is now its own part (below) and points back to the tree entry.
- "Su Min"'s cable (`cal.1963-10-05.china-foreign-4`) is the cable that the tree's `cal.1963-09.china-leadership-5` holds; run 6 edits that entry to leave Su Min alone in it. The add is dropped and its claim released. The cite waits for run 6's merge (below).
- The tree's `cal.1963-09-30.china-leadership-9`, after run 6's edit, holds the cables of the Romanian, Czechoslovak, Afghan and Cambodian Foreign Ministers. The paper prints each apart with its own date line, and this run adds each as its own entry. Each of the four now also cites `[[w.chen-yi-nianpu]], 987 (the cable)`, as run 6 did for the other seven. The tree entry is then empty of anything not held elsewhere; the merger folds it in after run 6 merges (below).
- Subandrio's cable (`cal.1963-10-01.china-foreign-30`) is one of the cables in the tree's `cal.1963-10-01.china-leadership-11`, which run 6 edits. The add stays and now also cites `[[w.chen-yi-nianpu]], 987–988 (the cable)`. The merger takes Subandrio out of the tree entry after run 6 merges (below).
- Laos: the paper's acting Foreign Minister, signed 方·丰萨万, cables on Oct. 1 from Vientiane. The tree's `cal.1963-10-01.china-leadership-11` gives the acting Foreign Minister's cable of the same day to Phoumi Vongvichit, from the nianpu. These may be one cable. The add (`cal.1963-10-01.china-foreign-31`) stays, with a Check asking.

## The 278 warnings, settled

- Every "a duplicate of ...?" flag left is a distinct event: a different place, sender or act of the same day and thread. The pairs that share a name or characters with the tree or with runs 4 to 7, 9 and 10 were read one by one; apart from the five above, none is the same act. Among them: Ben Bella's nationalizations and decrees against run 6's embassy receptions; Zbiri's appointment and Ben Bella's land decree against run 6's Algiers reception; the Helsinki, Amsterdam, Hague and Tirana receptions against run 6's receptions elsewhere; the Hanoi luncheon and rally against the tree's Oct. 1 entries; the Lima banquet against run 6's Peruvian Party cable; the Bucharest cocktail party against run 10's Popescu audience; the Oct. 5 editorial, Nan Hanchen's article and the page-6 pieces against run 10's speeches at the exhibition's opening; the new 1961 entry against the tree's `cal.1961-07.china-leadership-10` (Chen Yun and Mao at Hangzhou).
- Every "one event?" flag is the paper's many receptions and rallies of one day in one thread; each is its own event at its own place.
- Within the run, the telegrams and the articles of the same Japanese senders (Nosaka, Nakajima, Kawakami) are distinct acts, a telegram and an article each.

## Ids

- `cal.1963-10-01.china-leadership-3` is an alias in the tree (`lists/cal/196310.yaml`), so the reader was right to skip it. `-26` was never claimed; the gap is harmless. `-27` (Shenyang) and `-28` (Guangzhou) are claimed for this patch and right.
- `cal.1963-10-02.china-foreign-50` (London) is claimed for this patch. `-28` to `-49` were free when the reader wrote; the reader jumped past them, and this audit has now claimed `-28` and `-29` for the Kathmandu speeches. The id is valid; the gap is harmless.

## Speeches split out (ruling 114 as amended)

Each sitting stays one parent entry (who, where, when). Each speech the paper reports words of is a subentry, `part_of` the sitting, with `follows` in the paper's order.

- The PKI meeting at Jakarta, Sept. 29 (`cal.1963-09-29.indonesia`): the parent is the meeting. Njoto spoke first (约多首先讲话, `-2`); Aidit (`-3`) and Hutapoa (`-4`) each follow Njoto; the paper does not give their order. The reader's line said "Aidit welcomes home the party delegation"; the meeting welcomed Aidit and the delegation home, and the parent now says so. *Harian Rakjat*'s printing of excerpts on Sept. 30 is its own entry (`cal.1963-09-30.indonesia`). Njoto is the tree's form; the reader's Check on 约多 is gone.
- Nan Hanchen's reception, Oct. 4 (the tree's `cal.1963-10-04.china-leadership-9`): Nan spoke first (`cal.1963-10-04.china-foreign-22`), then Ishibashi, with the toast (`-23`). The words "Nan and Ishibashi speak. Ishibashi proposes a toast ..." left the `add-words`. A `place` op sets Peking (the banquet hall of the Great Hall of the People).
- Kathmandu, Oct. 2 (`cal.1963-10-02.china-foreign-18`): Purna Bahadur (`-28`), then Zhang Shijie (`-29`).
- Oslo, Sept. 28 (`cal.1963-09-28.china-foreign`): the association's chairman (`-2`), then Qin Lizhen (接着, `-3`).
- The reader's twelve parts (the founding congress, the PLA rally, the Hanoi rally) stand. At the Hanoi rally Trần Duy Hưng's speech, with no words given, stays in the parent, with the opening by Wu Lianzhi and the report by Zhuang Yong.

## Other splits

- The Indian dead (`cal.1963-10-03.china-india-war`): the three press reports the statement answers are each an entry: the Press Trust of India, Sept. 18 (`cal.1963-09-18.china-india-war`); the *Times of India*, Sept. 19 (`cal.1963-09-19.china-india-war`); *Blitz*, Sept. 21 (`cal.1963-09-21.china-india-war`). The statement points back to them. Its `when` is now "By Oct. 3": the paper gives only the date of the Xinhua dispatch.
- Peng Zhen's audience at Shenyang (the tree's `cal.1963-10-04.china-leadership-6`): the July 1961 start of the mass technical cooperation by Wu Jiazhu, Lin Haisheng and Wu Dayou is its own entry (`cal.1961-07.china-economy`, Shenyang, Check on the day). The reader's second `add-words` now says only that the movement takes in industry, construction, transport and trade.

## Errors corrected

Page 1:
- Peng Zhen's audience: the tree's note said "Made public: 2012" and carried `vis:only:prc`. The paper printed the audience on Oct. 5, 1963. An `edit` takes both out. Wang Fengen 王凤恩, an engineer of the Shenyang transformer plant, reported with Wu Jiazhu; he is now in the `add-words`.
- The Algerian talks (`cal.1963-10-04.china-leadership-7`): "Made public: 1995" and `vis:only:prc+dz` go by `edit`, for the same reason. The `add-words` lost "cordial and friendly atmosphere" (color).
- The Guinean audience: "Danba Lamin" and "Kamala Mamadi" are quoted Pinyin with their characters in the line.
- Suzuki Kazuo is vice president of the Japan–China Friendship Association (日中友协副会长); his title Check is gone. Miyazaki Seimin is its director (理事长).
- The monk at the founding congress is "Daxi Liangqing" 大西良庆, quoted, with a Check: the tree does not hold him, and the page gives characters only. His words that the United States and the Soviet Union draw close to contain China were missing and are added. "The monk" had a stray capital.
- The Japanese telegrams (`cal.1963-10-04.china-12` to `-19`): the paper counts them among those received by the evening of Oct. 4; it does not date their sending. Each is now "By Oct. 4" with a Check, and the `follows` on the founding is gone. Kawakami's name is not in the tree: it is now "Heshang Zhangtailang" 河上丈太郎, quoted, with a Check, here and in his article. The Fukuoka governor is "Tiqi Duoyi" 鹈崎多一, the tree's form, in the line. Nosaka Sanzō, Nakajima Kenzō, Yoshida Hōsei and Matsumoto Jiichirō take the tree's macrons. `-17` opened with a small letter.
- The count of telegrams: 123 "by the time the congress met" (到大会举行时为止), not "during".
- The Albanian delegation's departure: `place` Peking.
- Ishibashi's visit to the Great Wall: the vice president is "Pingye Sanlang" 平野三郎, the tree's form.
- The exhibition's opening (the tree's `cal.1963-10-05.china-leadership-5`): the `add-words` now give the facts alone (600 firms, 100,000 exhibits, the Peking Exhibition Hall, three weeks, then Shanghai). The `check` op on the paper's announcement is cut: an announcement is not the act.
- Bouteflika's cable (the tree's `cal.1963-10-02.china-leadership-9`): a `place` op sets Algiers, from the cable's date line.

Page 2:
- Shenyang: the city "produced" the farm tools; the page does not say it supplied them.

Page 3:
- The PKI meeting: above. "Hutapoa" is quoted Pinyin with a Check in every line.

Page 4:
- Song Qingling 宋庆龄 is the tree's form, not "Soong Ching-ling". The Check that "the printed text breaks off" is false and gone.
- Hoàng Quốc Việt, Xuân Thủy, Trần Duy Hưng and Nguyễn Hữu Thọ take the tree's diacritics; the Checks asking for them are gone.
- The Hanoi rally: Wu Lianzhi 吴连致 and Zhuang Yong 庄雍 are Chinese and take plain Pinyin. Ulan Bator: the counselors Sai Zishuang 赛自爽 and Liu Runsheng 刘润生.
- Tokyo, Sept. 30: "of the Japanese Communist Party" is not on the page; the paper names Hakamada with six other figures.
- Tokyo, Oct. 1: Kuroda Hisao is vice president of the Japan–China Friendship Association; Nakajima Kenzō is director of the Japan–China Cultural Exchange Association; the representative of the national conference is "Daoji Qilang" 稻积七郎, with a Check (it may be a misprint of 穗积七郎, whom the paper names on Sept. 30). The Politburo alternate is Anzai Kuji 安斋库治, who has a key. The Chongryon chairman is "Han Dezhu" 韩德铢, quoted, not "Han Deok-su".
- London: the former dean is Hewlett Johnson, the tree's person; MacDonald 麦克唐纳, Britain's governor of Kenya, was missing.
- Bern: Roger Bonvin 罗歇·邦万. Copenhagen: "Siwen Hainier" 斯文·海尼尔. Helsinki: the event is a film show (电影晚会); the paper gives no hour, and the hour Check is gone with the word "evening".

Page 5:
- The Algerian military delegation: its leader is Maj. Chadli Bendjedid 本·杰迪德·沙德利, the tree's form, in all four lines. "Cao Liqiu" is Cao Lihuai 曹里怀. Ben Bella is named only in the major's speech, so his tag left the rally's parent.
- Algeria: Sept. 29, "Algiers." left the line (the paper gives no place for the dismissal). Oct. 1: Zbiri's appointment was made in a statement datelined Algiers (R26a), so `place` Algiers and the place Check goes; "Abid is to take up the post at Tizi Ouzou that day"; Hadj's full name, as the statement prints it, is in the Check.
- Departures: the Pakistani is "Ha Padi'er" 哈·帕蒂尔 and the Belgian "Geligui" 格里圭.
- Colombo: the guest is Mrs. "Tejia Gunawadana" 特加·古纳瓦达纳, president of the Ceylon Afro-Asian Solidarity Association, not "Tissa Gunawardena's wife".
- Wirjono's departure: the visit's summary is given as the paper's; the Indonesian chargé, "Sufulei Youshufu" 苏弗雷·尤淑夫, is in the line.
- Melbourne: a Check on the president's name, printed 费兹吉兹德.

Page 6:
- Wang Li's brigade is "Daciluo" 大次洛, not "Dacidong".

## Names

Every person in a line with a key is tagged and named. The eight `name-untagged` warnings (Zhou Erfu, Saionji Kinkazu, Nan Hanchen, Pan Zhenwu, Zhang Nansheng) are settled by tags. Existing keys used: suzuki-kazuo, saionji-kinkazu, zhou-erfu, nan-hanchen, pan-zhenwu, zhang-nansheng, zhang-xiruo, burhan-shahidi, wirjono-prodjodikoro, raza-nawabzada-agha-mohammad, anzai-kuji, wang-qimei, wang-xinggang, jia-ruoyu, huang-oudong, wu-xinyu, chadli-bendjedid, manescu-corneliu, david-vaclav, yusuf-mohammed, heath-edward-r-g, erroll-frederick-j, caccia-harold-a, macdonald-malcolm-john, hewlett-johnson, toska, nkrumah-kwame, chiang-kai-shek.

Ruling 172: rows added at the end of `sources/people.yaml` for Awang Jiacuo, Cao Daiwen, Cao Lihuai, Cao Ying, Chen Linhu, Chen Shixiang, Chen Wenbin, Chen Xian, Ding Benchun, Dong Yueqian, Du Zhanchao, Fu Baoshi, Hong Rongsheng, Huang Zhentang, Li Enqiu, Li Fanshan, Li Qingquan, Li Wenlan, Li Yannian, Li Zhanwu, Lin Bin, Lin Haisheng, Liu Daosheng, Liu Runsheng, Pei Zhigeng, Qin Lizhen, Sai Zishuang, Shen Yingda, Shen Zijiu, Shi Shaohua, Tao Shufan, Wang Fengen, Wang Weigang, Wu Dayou, Wu Jiazhu, Xia Furen, Xie Kexi, Xie Nanguang, Xu Mengshan, Xu Qinwen, Yang Huaizhu, Yuan Lulin, Zhang Bochuan, Zhang Canming, Zhang Hanying, Zhang Shijie, Zhang Xianyue, Zhang Yingwu, Zhang Zhirang, Zhao Jie, Zhong Renfang, Wu Lianzhi, Zhuang Yong; Wang Li 王立 (`wang-li-2`, apart from `wang-li`, 王力) and Xu Ming 徐明 (`xu-ming-2`, apart from `xu-ming`, 许明); Miyazaki Seimin, Nakajima Kenzō, Yoshida Hōsei, Matsumoto Jiichirō; Tahar Zbiri, Said Abid, Ait Ahmed, Trần Duy Hưng, Kofi Baako, Norodom Phurissara, Roger Bonvin, Manush Myftiu, Wilmot Perera, Jahan Ara Shahnawaz, Purna Bahadur, Maurício Grabois, Lincoln Oeste, Luis Enrique Délano, Hagberg, Rubinstein and Jawara. A row "Erroll" was tried and taken out: he is FRUS's Frederick J. Erroll, whose key is used instead. Names the paper gives only in characters stay in quotes with a Check and without a key.

## Defaults taken (for the owner)

- A sitting with one reported speech keeps it in the sitting's line (the run-7 audit's default): the rallies at Guangzhou (Chen Yu), Yining ("Yierhali") and Lhasa ("Cuike Dunzhucairen"), the Taiwanese compatriots' party (Xu Mengshan), the Lahore rally (Shahnawaz). Where it applies: every sitting with a single speech.
- Ruling 156's citation form is not applied here. The patch cites the paper by card and page, as runs 6, 7 and 9 do; queue item 33a will convert those cites by script. Where it applies: every *Renmin ribao* cite in runs waiting-other-1 to -10.
- A Japanese name the tree does not hold, given only in characters, is quoted Pinyin with a Check even where the office makes the person plain (Kawakami, chairman of the Japan Socialist Party; the monk 大西良庆). The reader's brief (item 5 of the audit list in R59) bars a guessed Hepburn form. Where it applies: every Japanese name read from a Chinese source.
- Latin forms the reader gave for well-known foreigners the page names in characters (Heath, Hewlett Johnson, MacDonald, Bonvin, Grabois, Oeste, Délano, Myftiu, Wilmot Perera, Shahnawaz, Purna Bahadur, Zbiri, Abid, Ait Ahmed) are kept, and rows made for them, because each is named with an office that fixes him. The owner may rule that these too be quoted.
- The tree's grouped cable entry of Sept. 30 is folded into the Romanian cable's entry, not deleted, so its id stays as an alias.

## For the merger

- Merge order: this patch takes no base on, and names no entry of, runs 5, 6 or 7, so it may merge before or after them. The held ops below wait for run 6.
- `./bib resolve ID --take keep` for every "a duplicate of ...?" flag (138): each is a distinct event. No pair is left to combine within the patch.
- The two `edit` warnings ("sets only n, tags") are meant: each edit removes "Made public:" and a `vis:only` tag; an additive op cannot remove.

### Held until run 6 merges

1. The photograph of Oct. 3 (Oct. 5, 1963, 4): Tan Zhenlin with the Ghanaian agricultural union delegation. After run 6 merges, add to its entry `cal.1963-10-03.china-foreign-9`:

```yaml
- cite:
    id: cal.1963-10-03.china-foreign-9
    item: '[[w.renmin-ribao]], [Oct. 5, 1963, 4](https://cn.govopendata.com/renminribao/1963/10/05/4/) (the photograph: Tan Zhenlin shakes hands with the delegation''s leader)'
- add-words:
    id: cal.1963-10-03.china-foreign-9
    after: end
    words: ' The general secretary is also an executive member of the Ghana Trades Union Congress 加纳工会大会.'
    item: '[[w.renmin-ribao]], [Oct. 5, 1963, 4](https://cn.govopendata.com/renminribao/1963/10/05/4/)'
```

2. "Su Min"'s cable. After run 6 merges, `cal.1963-09.china-leadership-5` holds Su Min alone. Add:

```yaml
- cite:
    id: cal.1963-09.china-leadership-5
    item: '[[w.renmin-ribao]], [Oct. 5, 1963, 4](https://cn.govopendata.com/renminribao/1963/10/05/4/) (the cable, printed with no date line)'
```

3. The four cables of Sept. 30. After runs 6 and 8 both merge, `cal.1963-09-30.china-leadership-9` holds only the Romanian, Czechoslovak, Afghan and Cambodian cables, each now its own entry citing the nianpu. Run `./bib combine cal.1963-09-30.china-foreign-10 cal.1963-09-30.china-leadership-9`; settle the conflicts on `c` and `n` with `--take ours` (the Romanian cable's line and note); then `./bib tag cal.1963-09-30.china-foreign-10 -polity:cs -polity:af -polity:kh`.

4. Subandrio. After run 6 merges, `cal.1963-10-01.china-leadership-11` holds Subandrio and Phoumi Vongvichit. An `edit` (kind correct, base from `./bib show` then) takes Subandrio out: `c` "Phoumi Vongvichit, Laos's acting Foreign Minister, cables Chen Yi 陈毅 on the PRC's fourteenth anniversary."; the note keeps run 6's sentence on Roa and adds "The paper prints Subandrio's cable apart, dated Oct. 1, 1963, at Jakarta ([[w.renmin-ribao]], [Oct. 5, 1963, 4](https://cn.govopendata.com/renminribao/1963/10/05/4/)); it is an entry of its own (see [[cal.1963-10-01.china-foreign-30]])."; `polity:id` and `name:subandrio` leave its tags. If the Check on `cal.1963-10-01.china-foreign-31` finds that 方·丰萨万's cable is Phoumi Vongvichit's, combine the two.

## Works with no card

None. The patch cites `w.renmin-ribao`, `w.chen-yi-nianpu` and `w.peng-zhen-nianpu-1902`.

## Waiting for a Sonnet reader

- Oct. 5, 1963, 5: Ben Bella's "recent" public speeches and messages condemning Hadj and Ait Ahmed (本·贝拉在最近发表的几次公开讲话或文告中). The reader did not enter them; they are undated, so "By Oct. 3".
- The cites of Oct. 1 to 3, 1963 on run 4's entries (run 4 has merged).
- May 1964 (the Oct. 1964 items); Sept. 25 to Oct. 3, 1964; Nov. 16, 1964, as the run-7 audit lists them.
- The DRV trade unions' communiqué of Mar. 12, 1964 (try pp. 4 and 5).
- The *PLA Daily* editorial of Nov. 18, 1964.
- Nie Rongzhen and the Tirana University delegation, and Chen Pixian's banquet, Mar. 12, 1964, 3.
- The issues from Oct. 6, 1963 belong to run waiting-other-10.
