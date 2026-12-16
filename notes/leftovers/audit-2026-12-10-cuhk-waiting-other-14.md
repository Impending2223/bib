# Audit of run waiting-other-14 (*Renmin ribao*, the items other-11's audit left waiting, and Sept. 29, 1963)

Opus audit of `inbox/2026-12-10-cuhk-waiting-other-14.yaml` and its held file `inbox/held/2026-12-10-cuhk-waiting-other-14-held.yaml`, against the reader's note `notes/leftovers/cuhk-waiting-other-14.md`, the dating file `notes/nyt/dating-2026-12-10-cuhk-waiting-other-14.tsv` and the passed-over rows in `notes/nyt/passed-over-rmrb-1963-09.tsv`. Not merged, not committed.

## What was read

- The copies, every page the reader cites, read whole: *Renmin ribao* Sept. 8, 1963, 3 (the Kunming rally); Sept. 10, 3; Sept. 11, 4, 5 and 6; Sept. 29, 1–6.
- For two ops on American acts: the American Presidency Project's text of Kennedy's Huntley–Brinkley interview of Sept. 9, 1963, and of his statement of Sept. 24, 1963 after the Senate vote (1963 Pub. Papers 704).
- Ops checked: all 119 of the patch (104 add, 7 cite, 4 place-key, 2 add-words, 1 names, 1 follows) and the held op.

## The patch now

138 ops: 118 add, 5 add-words, 4 cite, 3 names, 1 check, 1 follows, 6 place-key. The ledger holds 118 claims for the patch: 19 new claims, 2 released (`cal.1963-09-04.south-asia-2`, `cal.1963-09-28.japan-3`). `patch-check`: 0 errors, 158 warnings, every one a "one event?" or day-duplicate notice among the patch's own entries of a day (they are distinct acts) or with entries of the other runs listed under "For the merger".

## Faults, by kind

### C12: ids and name tags (4 faults)

- Ids reused (1). The reader gave three Indonesian entries of By Sept. 27 (Sept. 29, 5: Yogyakarta, Gowa, Surabaya) the ids it had already used for three Indian entries of Sept. 11, 5 (`cal.1963-09-04.south-asia-2`, `cal.1963.south-asia`, `cal.1963-09-04.south-asia-3`), on thread south-asia. They are now `cal.1963-09-27.indonesia`, `-2` and `-3`, on thread indonesia, claimed in the ledger. This collision caused the conflict and duplicate warnings and the stray `polity:my` warnings in the first patch-check. The reader's note said that patch-check gave "160 warnings, all 'one event?' or duplicate notes". It also gave 21 name-untagged and 8 polity-tag warnings.
- A duplicate people row (1). The reader added `pino-santos`, but the register already holds `oscar-pino-santos` (桑托斯). The row is removed. Both party entries now carry `name:oscar-pino-santos`, and the Check on the given name is gone.
- Named persons whose rows exist, left untagged (1 fault, 18 entries). Tags and Names lines are added in these entries:
  - `cal.1963-09-28.china-foreign-17` (Yang Lin);
  - `black-nationalism` (Wang Mingyuan);
  - `china-foreign-20` (Huang Zhong);
  - `africa` (Cao Mengjun);
  - `china-propaganda-2` (Hou Debang);
  - `japan-4` (Zhao Puchu, "Pingye Yitailang");
  - `indonesia-5` (Zhu Guang, Sa Kongliao);
  - `africa-2` and `africa-3` (Zhu Guang, Zhang Tiesheng);
  - `japan-5` and `africa-4` (Wang Zhaohua, Qian Liren);
  - `china-foreign-22` (Lu Xuzhang, Chai Shufan, Wu Heng, Liu Wenhui);
  - `cal.1963-09-29.malaya` (Michelmore);
  - `cal.1963-09-23.africa-algeria-morocco` (Sandys);
  - `cal.1963-09-27.united-nations-2` (Shtylla). This entry also takes `ok:name-untagged`: "Chiang Kai-shek's group" is an eponym.
- Named persons with no row (1 fault, 20 persons). New rows in `sources/people.yaml`, each with the characters the page gives:
  - Kunming: cun-shusheng, zhang-tianfang, wang-shaoyan, li-wei, xu-jiarui, jing-zhuru, wang-qiming;
  - Tianjin: wang-kangzhi;
  - Peking: li-zhaobing, wei-zhenwu, chen-weiji, meng-ying, li-shouci, wu-qing, liu-simu, zhao-fusan, wang-chuanbin;
  - Rome: peng-yan;
  - New York: u-thi-han, behar-shtylla. The tree names Shtylla untagged in 1960 and 1961.
  - No key is held by another person; patch-check's register rule passes.
- The reader's rows that hold: qiu-chuangcheng, fang-qiang, mohamed-khemisti, zhao-jianmin, wu-zuomin, liu-linyuan, zhang-weizhong, yuecang, lajos-czinege.

### C7: one act, one entry (7 faults)

- Duplicate of run other-11 (1). `cal.1963-09-04.south-asia-2` ("Sha'a" to the Rajya Sabha, Sept. 11, 5) is other-11's `cal.1963-09-04.south-asia`. It is struck and its claim released. The trade agreement (`cal.1963.south-asia`) and the Moscow exhibition (`cal.1963-09-04.south-asia-3`) stay as their own acts, now with `also: soviet-union`.
- Duplicate of run other-13 (1). `cal.1963-09-28.japan-3` ("Sugu Rongyi"'s press conference, Sept. 29, 3) is other-13's `cal.1963-09-28.china-economy`, `-2` and `-3`. It is struck and its claim released.
- Speech not made a part (1). Lukman's speech at Peking University ran the sitting's line to about 155 words. It is now the part `cal.1963-09-28.indonesia-6`. The page has "freed" West Irian (解放了西伊里安), not "taken" it.
- Two acts in one entry (3):
  - The meeting before the China–Indonesia arts evening, at which Peng Zhen spoke, is now `cal.1963-09-28.indonesia-7`. The evening follows it.
  - Tan Zhenlin's reception and the banquet after it (接见后，…设宴): the banquet is now `cal.1963-09-28.china-foreign-34`, which follows the reception.
  - Guo Moruo's talk with "Aerfen" before the dinner: now `cal.1963-09-28.china-propaganda-3`, which the dinner follows.
- Sitting and speech (1). Liao Chengzhi's speech at his banquet was set to follow the banquet. It is now its part (`part_of: cal.1963-09-28.china-united-front`). The banquet follows the reception before it (`china-united-front-2`). The `follows` op on the tree's `cal.1963-09-28.china-leadership-6` (Chen Yi's speech) now points to the banquet: a tree entry cannot follow a part. Its basis gives Liao's speech at the start.

### C6, C14: dates, times, places from the record only (8 faults)

- `cal.1963-05.africa-algeria-morocco`: "early May" is `at: before 1963-05-01` (the guide's form), not before the 11th.
- The Kunming rally and its two speeches (`cal.1963-09-06.china-foreign-3`, `-4`, `-5`): the page gives 今天下午. They now carry the afternoon, not `ok:fields-time`.
- `cal.1963-09-28.china-united-front-2`: the reception "before the banquet" had the banquet's evening hours. Now it has no time.
- `cal.1963-09-27.united-nations`: "morning and afternoon" is not on the page. Only the afternoon meeting is named.
- `cal.1963-08-25.africa` and `-26`: Accra is not in the passage. The place, the polity tag and "Accra." are removed, and the Check stays.
- `cal.1963-09-25.korea`: the editorial does not place the DPRK statement. Pyongyang is removed, and a Check is added.
- `cal.1963-09-27.indonesia-3`: the line gives Malang too. Now `place: [surabaya, malang]`.
- Place keys the patch used without a row: yogyakarta and malang, now added by `place-key` ops.

### C8: the line gives the record's substance (8 faults)

- Kunming: the reader put the officials, the general and the consul in a Check. The line now names them as the page does, and names the two members of the Front delegation in quoted Pinyin.
- Tianjin: Wang Kangzhi 王亢之 met Liu with Lin Tie and Liu Zihou.
- Tan Zhenlin's four sitters now have their offices.
- `cal.1963-09-25.united-nations`: the parent called Huot Sambath a foreign minister. He is Secretary of State for Foreign Affairs (外交国务秘书), as the part says.
- `-2`: the page says "a policy of genocide against" those of Cambodian blood (种族灭绝政策), not only persecution.
- `cal.1963-09-27.united-nations-6`: "Bala" charges Britain with a *neo*colonial policy (新殖民主义).
- Three heads the page names, now named in the lines in quoted Pinyin:
  - Ceylon: the association's president, "Sujiatadasa" 苏加塔达萨;
  - the Albanian News Agency's director, "Ayete Ximijiwu" 阿耶特·西米季乌;
  - the Cuban sports delegation's leader, "Hesusi Beitankeerte" 赫苏斯·贝坦科尔特.
- The El Moudjahid comment names the Colonial Secretary, Duncan Sandys 邓肯·桑迪斯.

### C13: names (6 faults)

- Saionji is "Xiyuansi Gongyi" 西园寺公一, as his row gives it, in `japan-2` and `japan-4`.
- Nosaka is "Yeban Cansan" 野坂参三 in the lines of `cal.1963-09-26.japan` and `-27.japan`. The Names lines already had it.
- The Albanian paper is *Zëri i Popullit* 《人民之声报》, the tree's form, and its Check is gone.
- The Jakarta meet had Latin forms made up from characters:
  - "Usman Effendi" is now "Wusiman Aifendi" 乌斯曼·艾芬迪;
  - "Patiasina" is now "Padiyaxina" 帕蒂亚西纳;
  - "Senayan" is now "Pengjianuo" 朋加诺 (perhaps Bung Karno), with a Check.
- The Balinese dance "Panyembrama" is now "Bannei" 《班内》, with a Check.
- The headline's translation said "General Leite". It is now "Laite", as the line has it.

### C17: words drawn from the item cited (4 faults)

- The reader cited Sept. 29, 1, on tree `cal.1963-09-28.china-leadership-6` without moving its words. The cite is now an add-words, with a `names` op for Zhu De and Zhou Enlai. The words:
  - Chen welcomes the guests also for Zhu De and Zhou Enlai;
  - he praises the Overseas Chinese for their contribution to construction;
  - the motherland, relying on its own people, has overcome the disasters;
  - self-reliance will bring greater victories, and what foreigners reach in science, the Chinese can reach;
  - his toasts.
- The same for tree `cal.1963-09-28.china-leadership-8` (Sept. 29, 1): the session also approved appointments and removals (会议还通过了任免事项).
- The same for tree `cal.1963-09-28.china-leadership-5` (Sept. 29, 2): a friendly talk; Nan Hanchen, Lu Xuzhang and Wu Heng were present. A `names` op adds them.
- The add-words on `cal.1963-09-09.vietnam` cited only *Renmin ribao* but held "since June" and an English quotation, which are not on that page. It now gives only what the page gives.
  - The reader's note says the CIA question is not in the transcript. It is: asked what the CIA was up to, Kennedy answers "No." to giving any enlightenment, as the paper says he avoided it. That is now in the words.

### C20: the primary record first (1 fault)

- `cal.1963-09-24.testing-2`: Kennedy's statement now cites the Public Papers first and quotes them: "a welcome culmination of this effort to lead the world once again to the path of peace". It had a paraphrase in quotation marks and a Check, which is gone.

### C27: Made public (1)

- A `check` op on the tree's `cal.1962-08-25.china` ("Made public: 1998"). The "Malaiya zhenyan" article (Sept. 11, 1963, 5) gives the notice's terms in 1963, citing the Chinese statement of Aug. 15, 1963.

### C9, C30: passed over (3 faults)

- Clause (g) misapplied (1). The reader logged both Sept. 29, p. 6 reports under R26b(g) whole. Clause (g) takes out only one workshop's, worker's or commune's output. The rest are city-wide or national facts and firsts, now entered, dated by Xinhua's report of the 28th:
  - `cal.1963-09-28.china-economy-4` (Peking market supply double last year's);
  - `china-opera` (Peking's holiday plays and the visiting troupes);
  - `china-economy-5` (Nanjing Road's tram tracks gone);
  - `cal.1963-09-27.china-industry` (the No. 3 Pharmaceutical Factory, China's first antibiotics maker, marks ten years of penicillin);
  - `cal.1963-09-28.china-industry-light` (mooncakes up 30 percent);
  - `china-opera-2` (Shanghai's forty modern plays);
  - `china-industry` (Anshan's pressure-vessel plate ends imports; 140 new steels since 1961);
  - `china-industry-2` (the Sanmenxia crane);
  - `china-industry-light-2` (Peking textiles' 1,000 varieties);
  - `china-industry-light-3` (Tianjin's 2,000);
  - `china-industry-3` (anti-resistant penicillin, made in only a few countries);
  - `china-industry-light-4` (Shanghai's 2,000 light-industry products).
  - The Peking suburbs' drought and floods are added to the harvest entry.
- Blanket rows (1). The two rows that passed whole reports over are replaced by seven rows, one per single plant, store or commune item.
- Outside-the-span rows missing (1). There are now nine:
  - Eisenhower's proposal of Apr. 13, 1959;
  - Khrushchev's reply of Apr. 23, 1959;
  - the Soviet act of June 20, 1959;
  - the agreement of Oct. 15, 1957;
  - Du Bois's passport ruling and his letter to Soong Ching-ling, 1958;
  - his acts of 1900–1909;
  - his visits of 1936 and Feb. 1959.

### Checks added (not counted as faults)

- `cal.1963-09-11.china-afro-asian`: Shirley Graham's act at the All-African People's Conference at Accra. If that is the session of Dec. 1958, it falls before the span.
- `cal.1961-09-03.testing-2`: the article dates Khrushchev's answer Sept. 3, 1961; it is usually dated Sept. 9.
- `cal.1963-09-28.china-propaganda` and `-3`: "Aerfen", perhaps Hannes Alfvén.

### Counts

C12: 4 (reused ids; a duplicate row; untagged persons, 18 entries; rowless persons, 20). C7: 7. C6/C14: 8. C8: 8. C13: 6. C17: 4. C20: 1. C27: 1. C9/C30: 3. Total 42.

## Defaults taken

- A foreign name known only from characters is quoted Pinyin with a Check. Such a foreigner gets no row (the -12 and -13 audits' practice). This applies to the Kunming consul and the Front's members, "Sujiatadasa", "Ayete Ximijiwu", "Hesusi Beitankeerte", "Xiaoye Ming", "Daichuan Runyilang" and "Baojing Zhengjun".
- A meeting or reception before an evening, banquet or dinner is its own entry, which the later act follows, and it carries no time but what its words give.
- The C9(g) line: one plant's, store's or commune's output stays out. A city's or the nation's total, and a first of its kind in China (no longer imported; made in only a few countries; China's first antibiotics maker), is an entry.

## Waiting for a Sonnet reader

Items on pages the reader read that it neither entered nor logged. They are a first reading (S11), not an audit's:

- Sept. 29, 1963, p. 4, the Albanian article: Tito at Velenje, Aug. 30 (the economic cooperation agreement); Khrushchev at Rakovica (workers' councils; he will send cadres to study them); Yugoslavia's observer seat in Comecon; Tito's banquet remark of Aug. 21; *Pravda*, Aug. 23; the *Washington Post*, Aug. 24; Reuters, Aug. 18; London radio, Aug. 30; Khrushchev's speech at Velenje and his visit to Titograd and the Albanian border; Ponomarev and Andropov in *Kommunist*, no. 8, May 1960; Tito's airport speech; the *New York Times* and AFP comment.
- Sept. 29, p. 5, the "Observer" article on Malaysia: the UN team's report of Sept. 14 and the UK–Malaya announcement of Aug. 29, each its own act (the reader entered only the article); the memorandum of Sarawak's 22 unions; Malaya's break with Indonesia; Indonesia's taking over British firms; the PKI Central Committee's statement; the American threat to cut aid.
- Sept. 11, p. 5, the "Malaiya zhenyan" article: two American underground tests within a week of the treaty.
- Sept. 29, p. 2: the Chinese welcomers of Ishibashi Tanzan by name (Mao Dun and eighteen others), the exhibition officers who came earlier, and the Academy's hosts at Guo Moruo's dinner (Wu Youxun, Du Runsheng, Zhao Jiuzhang, Gu Zhenchao). Name the persons in the lines with rows, if the reader judges them worth it.

## For the merger

- Merge after runs other-11 and other-13. The held op on other-11's `cal.1963-08-27.africa` holds (Sept. 11, 6: 二十七日晚上病况恶化，呼吸渐弱) and goes in once other-11 is merged.
- Other-11's `cal.1963-09-04.south-asia` also tells the trade agreement and the exhibition in its line. This patch keeps them as their own entries (C7). The merger may trim other-11's line to a "See".
- `sources/people.yaml` is edited in place: one row removed, 20 rows added after `lajos-czinege`.
