# Audit of part 2b: Li Zhisui, *The Private Life of Chairman Mao*, printed pp. 431–530 (Dec. 9, 2026; Opus)

The patch is `inbox/2026-12-09-li-zhisui-2b.yaml`. Its first reading was by a Sonnet reader, in English only. This audit corrected the patch in place. `./bib patch-check` shows 0 errors.

## What was checked

- Pages audited: printed pp. 431–493. Pp. 431–32 are the part title and a blank page. Every op on these pages was checked against the page: date, time, place, words, names and tags, pinpoints, `on:`, Checks, `follows`, and "Made public: 1994".
- Pages not audited: printed pp. 494–530. The ops on these pages stand as the reader left them. A second audit should take them before the patch is merged.
- The Chinese edition (`[[w.zhisui-mao-zedong-siren-yisheng]]`) was read where a name, date or figure turned on it: Chinese pp. 436–37 (English 453–54) and p. 470, notes 3 and 4 (English 483–85).
- Each event on the audited pages was compared with the calendar, to find entries that repeat an event the calendar already holds.
- The rows under "Passed over (Part 2b)" in `notes/book-checks/zhisui-private-life-of-chairman.md` were tested against R18 and R44.
- The patch now holds 192 adds, 48 cites, 12 add-words, 11 checks, 8 names ops and 2 variants. The reader's patch held 188 adds, 61 cites and 9 checks. Every add is claimed in the ledger under this patch, and no claim is left over.

## The two ids part 3c may cite

- `cal.1966.china-mao` is kept. It now holds Mao Yuanxin's letter of apology alone. Mao showing the letter to Jiang Qing is a new entry, `cal.1966.china-mao-14`. Mao urging Li to make his peace with her is a new entry, `cal.1966-05.china-mao`.
- `cal.1966-07.china-mao-2` is kept unchanged.

## Changes, in page order

Unless a line says otherwise, "Li" means the English edition.

**433–34**
- `cal.1965-12.china-leadership-23` (Mao makes Wang Dongxing head of the General Office) is dropped, with its ledger claim. The calendar already has the event as `cal.1965-11.china-leadership-9`. In its place:
  - add-words on `cal.1965-11.china-leadership-9`: Mao calls Hu Qiaomu too pedantic and insists on Wang (Li 434);
  - add-words on `cal.1965-11-10.china-leadership-2`: Wang named in Yang Shangkun's place, keeping the Central Bureau of Guards (Li 433–34);
  - a names op adding Wang Dongxing to that entry.
- `cal.1965-12.china-leadership-27`: the line is tidied to what Wang told Li. `at: before 1965-12-21` is set.

**435**
- `cal.1964-06-16.china-mao` is dropped, with its claim. The calendar has the exercise as `cal.1964-06-16.china-leadership`. Add-words there: the squadron scaling a five-story building, and Mao to Luo Ruiqing that the Soviet Union is a giant but not untouchable. A names op adds Luo Ruiqing and Li Zhisui.
- The cite on `cal.1964-06.china-leadership-8` now carries `on:` for Lin Biao's absence.
- `cal.1964-06.china-mao` becomes `cal.1964.china-mao-4`, "1964, after June", with `at: before 1964-07`. Li gives no month, only that the remark came after the June exercises. The line is cut to Mao's remark on Luo. The reasons the reader gave for the remark were Li's comment, and they are gone.

**436–37**
- The cite on `cal.1965-12.china-leadership-4` becomes add-words: Wu Faxian's charges against Luo, including the pressure on Liu Yalou to have Ye Qun persuade Lin to step down. A names op adds Liu Yalou, Ye Qun and Li Zhisui.
- `cal.1965.china-army` is cut to Luo's outburst when Lin was too ill to see him, and his remark that Ye Qun should look after her husband. Wu's charge moved to the entry above.
- The cite on `cal.1965-12-02.china-leadership-3` carries `on:` for Mao's note on eclecticism.
- `cal.1965-12.china-zhou`: the words "then at Hangzhou with Mao" are dropped, because Li does not say it. Mao's name and tag go with them. `at: before 1965-12-21` is set.
- The cite on `cal.1965-12-17.china-leadership-2` is dropped. `cal.1965-12-08.china-leadership` already cites Li 436 and 440 for Luo's removal.

**438–39**
- `cal.1964.china-mao`: "1964, late", with `at: before 1964-09`.
- `cal.1965-12-26.china-mao` held two acts, so it is split:
  - the afternoon, the wine, the walk by the Gan River and the quarrel with Zhang Yufeng. It takes an afternoon time range, not an exact hour. "By the Chinese count" is dropped;
  - new `cal.1965-12-26.china-mao-2`: the cold, the fever by evening, and Mao refusing local doctors. It takes an evening time range and `follows` the first.
- The cite on `cal.1966-01-05.china-leadership` is dropped. The reader's Check on that entry says the same thing.

**440–44**
- `cal.1966-01-09.china-mao-cr` absorbs `cal.1966-01-09.china-mao` and `cal.1966-01-09.china-mao-2`, both dropped with their claims. All three record one talk at about midnight: the Hai Rui pamphlet, the sleeping-pill plan, "the guesthouse is poisonous", and the order to Zhang Yaoci to get ready for Wuhan. A single sitting is not split by speaker (ruling 114). The entry takes `also: [china-mao]` and the Zhang Yaoci tag.
- The cite on `cal.1965-11-26.china-leadership-3` becomes a Check. Li (442) has Mao say that the Peking papers reprinted the article only after he sent word, and Li does not name Zhou Enlai.
- `cal.1966-01-09.china-leadership-5` now follows the midnight talk. It adds that Beijing Hospital's pharmacy is to make the capsules (443). The words "other end not placed" are dropped from its Check.
- `cal.1966-01-09.china-mao-3` takes a night time range.

**449–52**
- The cite on `cal.1966-02-12.china-leadership-2` carries `on:` for its first sentence.
- `cal.1966-02-12.china-mao-cr` takes a night time range and `follows` that entry.
- `cal.1966-02.china-mao` is split:
  - the wildcats in the attic, which stays;
  - new `cal.1966-02.china-mao-4`: Mao leaving Wuhan for Hangzhou within hours. The Check on the calendar's Wuchang and Changsha dates moved here.
- `cal.1966-02.china-mao-2` is split:
  - Ye Qun's call from Suzhou, which stays;
  - new `cal.1966-02.china-mao-5`: her flight the next day and three hours alone with Mao.
  - "Neither says what was said" and the Lin Biao tag are dropped.
- `cal.1966-02.china-mao-cr` is rewritten to Mao's words at dinner (451). The words "a spy since the bugging" were Li's own comment, so they are dropped.
- The February entries, from `cal.1966-02.china-mao` through `cal.1966-02.china-mao-cr-2`, take `at: before 1966-02-19`. A `follows` chain puts them in Li's order.
- `cal.1966-03.china-mao` and `cal.1966-03.china-leadership-21` are "Mar., early", with `at: before 1966-03-01`. The second follows the first.

**453–54**
- The cite on `cal.1966-08.china-leadership-94` becomes add-words: what Ye Qun told Li while they waited (opium, later morphine, the cure of 1949, the fear of wind, light and water). A Check is added: the Chinese edition (436) has the visit in mid-August.
- `cal.1966-03.china-leadership-22` is "Mar., before the 15th". The Chinese edition (437) has Yao Wenyuan, Qi Benyu and Guan Feng come together, and Zhang Chunqiao almost every day. Zhang is added with the Chinese cite. A Check notes that the English has the three come one after another.

**454–59**
- The cites now carry `on:` as follows:
  - `cal.1966-03-17.china-leadership`: the meeting and who attended;
  - `cal.1966-03-18.china-leadership`: the academic criticism. Its parenthetical now names Li's four men and his placing of the meeting at Shanghai;
  - `cal.1966-03-30.china-leadership`: "dissolve it";
  - `cal.1966-03-28.china-leadership-2`: the first clause;
  - `cal.1966-04-16.china-leadership`: units 2–3;
  - `cal.1966-05-04.china-leadership`: "Mao absent.";
  - `cal.1966-05-16.china-leadership`: unit 2;
  - `cal.1966-06-09.china-leadership`: unit 2.
- `cal.1966-04.china-mao` follows `cal.1966-04.china-zhou`. Both are dated by month only, so neither can take a time range.
- `cal.1966-12.china-may-sixteenth` is split:
  - the guard's letter to Kang Sheng, which stays;
  - new `cal.1966-12.china-mao-2`: Mao hands the letter to Li for Wang. "You told me about the visit."
  - Both take `at: before 1966-12-21`.
- `cal.1966.china-mao` is split three ways, as described above.
- `cal.1966-06.china-mao-cr` is dropped with its claim. It repeats `cal.1966-06.china-mao`, which the tree has from Dikötter quoting Li. A cite of Li 459 replaces it, with add-words ("he needs a rest") and Li's name.
- `cal.1966-06.china-mao-2`: `at: before 1966-06-01`.

**460–63**
- `cal.1966-06-18.china-mao` is dropped with its claim. Fu Lianzhang's letter and Mao's promise to protect him are the calendar's `cal.1966-09-03.china-leadership`. That entry takes:
  - a cite of Li 460;
  - a date variant (Li has the letter at Shaoshan, June 18–28);
  - add-words on Fu's attempt at suicide;
  - Li's name.
- The cite and Check the reader put on `cal.1966-12-28.china-leadership-5` are dropped. That entry is Mao's reply of Dec. 28, and Li does not treat it. Li's account of Fu being taken from his home is a new entry, `cal.1966.china-leadership-129`, "1966, late".
  - `cal.1966.china-leadership-127` was struck by the merge of 3b, so it is not reused.
- The cite on `cal.1968-03.china-leadership-3` is limited to Fu's death, which Li leaves undated. Add-words: his body never recovered.
- `cal.1966-06-28.china-mao` is struck. In it Li receives a letter from his wife, which is the routine of a household (R18, private). It is listed in "Passed over (Part 2b)".
- `cal.1966-07.china-mao-cr` is split:
  - Jiang Qing showing the July 8 letter and wanting it printed, which stays;
  - new `cal.1966-07.china-mao-cr-6`: Mao recalls the copies, and Li copies the letter.
- `cal.1966-07.china-mao-cr-2` is reworded to the page's order: Mao's order first, then Li's protest, then Tao Zhu.
- The July entries Li calls early July take `at: before 1966-07-01`, with a `follows` chain:
  - Mao's order;
  - Li's flight;
  - the news of Tian Jiaying;
  - the divorce talk;
  - Li's talk with Wang;
  - the airport;
  - the Medical University.
- The cite on `cal.1966-07-16.china-leadership` is narrowed to "(that Mao swam that day)". The Check stays.

**464–69**
- `cal.1966-07.china-may-sixteenth-2` is cut to Li being told of Tian Jiaying's death. It takes `place: peking`. The cite on `cal.1966-05-23.china-leadership-3` becomes add-words: Wang's talk with Tian, the seizure of his papers, and the hanging that night, from Li's wife (465). A names op adds Wang Dongxing and Li Zhisui.
- `cal.1966-07.china-may-sixteenth-3` (the divorce talk) is kept. While the audit was still under way it was briefly dropped, and its claim was dropped and then claimed again. Under R18 the talk is not private: it is said in private about Li's danger in the political campaign.
- `cal.1966-07.china-leadership-41` is cut to Li telling Wang and Wang's requests. `cal.1966-07.china-leadership-42` takes the next day: the airport, the drive, Tao's offer, Wang's objection, and Tao's answer.
- `cal.1966-07.china-may-sixteenth-4` loses the Tao Zhu tag.
- `cal.1966-12.china-may-sixteenth-2` is split:
  - Xu's letter to Chen Boda, which stays;
  - new `cal.1966-12.china-mao-3`: Mao shows Li the letter, makes his remark, and wants a poster against Qian Xinzhong.
- `cal.1966-07.china-mao-cr-4` becomes `cal.1966-07-20.china-mao-cr`, dated July 20: "two days after" Mao's return of July 18, with a Check.
- `cal.1966-07.china-may-sixteenth-5` becomes `cal.1966-07-21.china-may-sixteenth`, dated July 21: the Peking University visit. Li's report to Mao ("How could so many students be counterrevolutionaries?" "Right.") is a new entry, `cal.1966-07.china-mao-cr-7`, "July, after the 21st".

**470–81**
- `cal.1966-08.china-mao-cr` is dropped with its claim. Mao privately calling Liu Shaoqi a counterrevolutionary is unit 6 of `cal.1966-07-29.china-leadership-2`, which the reader already cites for 470–71.
- `cal.1966-08.china-may-sixteenth`: the words on Lillian urging Li to stay away are dropped. They are a family remark.
- The cite on `cal.1967-05-19.china-leadership` is dropped. Page 474 does not bear what Zhou Enlai wrote that day.
- `cal.1966-08.china-mao-3` is split:
  - Jiang Qing ending the dancing parties, which stays. The sentence on her dress is dropped as color;
  - new `cal.1966-08.china-mao-4`: "I've become a monk."
- `cal.1966-11.china-mao`, `-2` and `-3`: `at: before 1966-11-01`. `cal.1966-12.china-mao`: `at: before 1966-12-21`.

**482–87**
- `cal.1967-01.china-leadership-51` is reworded as a condition, with Li named.
- The cite on `cal.1967-01-22.china-leadership` is dropped. Mao telling Li why he called in the army is a new entry, `cal.1967-01.china-mao-cr`, "Jan., late".
- The cites on `cal.1967-06-04.china-leadership-3` and `cal.1967-06.china-leadership-4` are dropped. Page 483 does not bear those acts.
- `cal.1967-06.china-mao` becomes `cal.1967-06-26.china-mao`, June 26, from the Chinese edition (470 n.3). A Check is added: the English "Beijing Textile Factory" is the Chinese edition's Beijing General Knitting Mill (北京针织总厂).
- `cal.1967-09.china-mao` becomes `cal.1967-09-19.china-mao`, Sept. 19, from the Chinese edition (470 n.4).
- The cite on `cal.1967-11-15.china-leadership-2` is dropped. Its Check is amended to say that the Chinese edition names the Knitting Mill.
- A Check is added on the tree's `cal.1966.china-mao-10`. Li (483) has the Corps sent into the factories in the spring of 1967. `cal.1967.china-mao-2` is the specific order, and both entries stay.
- `cal.1967-07.china-mao` and `cal.1967-07.china-mao-2`: `at: before 1967-07-01`.
- `cal.1966-08.china-leadership-96` is split:
  - Lin's promise to Wang and Wang's agreement, which stays;
  - new `cal.1966-08.china-leadership-97`: Wang tells Li, Li warns him, and Wang swears to bring Jiang Qing down.

**488–93**
- `cal.1967-07-13.china-mao` and the cite on `cal.1967-07-14.china-leadership` are dropped. In their place `cal.1967-07-14.china-leadership` takes:
  - add-words: Li left behind for the first time, and Lin Biao's proposal of an army doctor and an air force doctor (488);
  - a date variant: Li has July 13;
  - Li Zhisui and Lin Biao in Names.
- `cal.1967-07-13.china-leadership-11` takes Wang's belief that Jiang Qing, through Lin, had Li left behind. Its `follows` is removed and the Lin Biao tag added. It keeps July 13, with a Check.
- The cite on `cal.1967-07-09.china-leadership-4` is dropped. Li (489) does not bear the order of July 9.
- `cal.1967-07-14.china-leadership-11` is kept as a day of the siege (R16). The words "Zhongnanhai has not been besieged before" are dropped as comment.
- The cite on `cal.1967-07-18.china-leadership-2` becomes add-words: what Li saw at the struggle of Liu Shaoqi and Wang Guangmei (489–90).
- `cal.1967-07-18.china-leadership-12` (Deng Xiaoping and Tao Zhu) is dropped with its claim. It becomes add-words on the same entry (490). A names op adds Li Zhisui and Zhuo Lin.
- `cal.1967-07-21.china-mao-3` takes a night time range.
- The cite on `cal.1967-07-20.china-leadership` carries `on:` for unit 1, the seizure of Wang Li.
- `cal.1967-07.china-wuhan-2` is split:
  - Mao opposes the arrests, which stays;
  - new `cal.1967-07.china-wuhan-3`: Zhou urges Mao to leave.
  - `follows` puts the three Wuhan entries in order.
- `cal.1967-09.china-wuhan`, `-2` and `cal.1967-09.china-mao-4`: `at: before 1967-09-11`.

Where an entry is dated only by month, `follows` works only between entries with the same `at:`. Where Li's order could not be given that way, no `follows` was set.

## What the merger must do

- Merge only after a second audit has read pp. 494–530, or by the session's own decision.
- `patch-check` warns of possible duplicates for nearly every add, because Li's entries share months and threads. Within pp. 431–93, every warning that remains is a separate act. Keep each one with `./bib resolve ID --take keep`. Nothing on these pages is left to combine: each real duplicate found was turned into a cite or add-words on the calendar's entry.
- The ledger is in order: 192 adds, 192 claims.

## What waits for a Sonnet reader

These events on pp. 431–93 have no entry. An audit does not make a first reading, so a Sonnet reader should take them, with the Chinese edition beside the English.

- 438: the new Group One staff, Xu Yefu, Qu Qiyu and Zhou Fuming, and "Big Beard" Wang retired.
- 440: Mao raising his sleeping-pill dose from November 1965, as his staff told Li.
- 450: Mao's sleeplessness after Feb. 8, 1966: one meal a day, and the dose raised.
- 454 (Chinese 436): Li tells Mao of Lin Biao's ailments, and Mao is expressionless. August 1966.
- 458: lead: Mao Yuanxin made political commissar of the Shenyang Military Region. Li gives only "within a few years".
- 460: the daily swims in the Shaoshan reservoir and the heat, June 1966.
- 475: the train talk of 1963 in which Li faulted Mao's policy.
- 483: Jiang Qing's charge, in 1967, that Li shut himself up in Zhongnanhai.

## Persons named with no name key

Zhang Yufeng 张玉凤; Wu Xujun 吴旭君; Dong Bian 董边; Gu Yuanxin; Sun Yi; Zeng Zhi 曾志; Li Wenpu 李文普; Qu Qiyu; Yu Gang and Zhang Zhengji (on pages after 493); Lillian, Li's wife; Comrade Xu of the Propaganda Department; Liu of the air force troupe. Each needs a key in `sources/people.yaml` before the Names lines can link them. This audit changed nothing in `sources/`.

## Passed over (Part 2b)

- None of the reader's rows rests on "private routine". All five rest on R1, and they hold: June 29, 1970; July to October 1970; Lushan, August and September 1970; January 1976, after Zhou's death, out on the precedent of the 3b audit; and 1978.
- One row is added: the letter from Li's wife (461), struck under R18 as private.
- Pp. 519–30 hold 1970 events that Li dates "early in 1970" or "by Nov. 7". Some may fall between Jan. 20 and October 1970, outside the span. The second audit should test each one.

## R0

The brief opened with R0, and nothing in it narrowed what is an entry. The only ground used to strike is R18: the household letter. The divorce talk was weighed under the same rule and kept.
