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

# Second audit: printed pp. 494–530 (Dec. 9, 2026; Opus)

The first audit's work on pp. 431–493 is left as it was. This audit took every op on printed pp. 494–530 and corrected the patch in place. `./bib patch-check` shows 0 errors.

## What was checked

- Every op on pp. 494–530 was read against the English page: date, time, place, words, names and tags, pinpoints, `on:`, Checks, `follows`, and "Made public: 1994". This covers the adds, cites and checks on those pages, and the cites and adds the reader placed at the end of the patch (pp. 499, 490, 504–14).
- The Chinese edition (`[[w.zhisui-mao-zedong-siren-yisheng]]`) was read where a name, a date or a figure turned on it: Chinese pp. 476–79, 492, 496 and 500–08.
- Mao's dates in the *Mao Zedong nianpu* were used to test the 1970 events and the trip of 1969.
- Each event was compared with the calendar, to find entries that repeat an event it already holds, and entries that hold more than one act.
- The patch now holds 180 adds, 50 cites, 17 add-words, 16 checks, 8 names ops, 2 variants and 2 follows ops. Every add is claimed in the ledger under this patch, and no claim is left over.

## Changes by page

**494–98**
- `cal.1968.china-leadership-122`: "1968, spring", `at: before 1968-03`. The Chinese (476) adds that Kang Sheng raised Lillian's case at the Cultural Revolution liaison meeting and asked that a case be opened. The place is unset: no scene is given.
- `cal.1968.china-leadership-123` is split. It keeps Jiang Qing's demand and the case handed to Wang. New `cal.1968.china-leadership-124` takes Wang's assurance to Kang and Jiang: both histories were examined by the Bureau of Guards (Chinese 476).
- `cal.1968-07-01.china-leadership-3`: the Chinese (476) has her preside over a *Shajiabang* performance in the Great Hall, then tell Wang her teeth have ached for days. "Suspects a trap" is cut as comment, with the Zhou tag. The invented hour gives way to a night time range.
- `cal.1968-07-01.china-leadership-4` is cut to Wang's order and Li's consent. New `cal.1968-07.china-leadership-28` takes the dentists' move into Diaoyutai: Directors Hong and Zhu of the 301 Hospital's oral department (Chinese 476).
- `cal.1968-07.china-leadership-23` follows the tree's `-17`. A Check gives the Chinese name of the factory, the Beijing General Knitting Mill (478).
- `cal.1968-07.china-leadership-24` (Ye Qun's call) follows `-21`. A follows op on the tree's `-20` takes out its link to `-21` and puts `-24` in its place (497).
- `cal.1968-07.china-leadership-25` is split. It keeps Jiang's demand to Zhou and Zhou's answer, and follows `-22`. "Waffles" is cut. New `cal.1968-07.china-leadership-29` takes Zhou's call to Wang and Wang's advice (Chinese 479).
- `cal.1968-07.china-leadership-26` is dropped with its claim. It repeats the tree's `-19`. Zhou's defense of Li goes into `-19` as add-words (498). A Check on `-19`: the Chinese (479) has Zhou see Mao that night and Mao agree then; the English has "some two weeks after".
- `cal.1968-07.china-leadership-27` is rewritten to Li's visit to Wang about two weeks on, Wang's order to stay at the factory, and Li's stay. It is "July, after the 20th" and follows `-19`.

**499–503**
- The cite on `cal.1968-07-27.china-leadership` is dropped. The tree already cites 499–500 for Li's account.
- `cal.1968-07-28.china-mao`: the time is Li's "about four", approximate; a Check gives the basis.
- The mango entries are put in order with `follows`, one act each: Wang hands out the mangoes; the first ceremony; the rot and the boiling; the wax replica (new `cal.1968-08.china-class-ranks-4`); Li tells Mao, who laughs (new `cal.1968-08.china-mao`). The first carries the Check on the factory's name.
- `cal.1968.china-class-ranks` is cut to the student leaders sent down. The millions who follow, and the peasants' reeducation, are a cite of 503 and 514 on the tree's `cal.1968-12-21.china-leadership-3`.
- The 1967 cites at the end of the patch: `cal.1967-04-10.china-leadership-2` takes the parenthetical "(April 1967, no day; Kuai Dafu leading)" and add-words on the qipao and the Ping-Pong balls; `cal.1963-04-13.china-leadership-9` a shorter parenthetical; `cal.1963-04-12.china-leadership-3` the pinpoint 490, 511, not 510.

**504–08**
- `cal.1968-10.china-mao` is cut to Mao's recall of Li over the toothache. The lodging, the duty office taken by Mao Yuanxin and Li Na, and the staff's dispersal are one condition, `cal.1968-10.china-mao-2`. A Check: Li has Xie Jingyi made deputy director "soon", not by October.
- `cal.1968.china-leadership-118` is split. New `cal.1968.china-leadership-125` takes Jiang's charge against Wu Xujun and the order to investigate her. `-119` follows it.
- `cal.1968.china-mao-2`, `cal.1969.china-mao-8` and `cal.1969.china-leadership-82`: reworded from "Li describes" to the condition itself.
- The cite on `cal.1968-10-31.china-leadership` carries `on:` the expulsion clause.
- The cite on `cal.1969.china-leadership-9` is dropped: Li does not bear the refused drugs. Li 508 is cited instead on `cal.1969-10-17.china-leadership-2` (Kaifeng, October, no day) and `cal.1969-11-12.china-leadership` (the death, no day).
- `cal.1969.china-zhou` takes `-zhou-2` and `-zhou-3` (ruling 114: one sitting, one entry of about 100 words). Both are dropped with their claims. Mao's order for a rally of ten thousand is left for a reader (below).

**509–13**
- `cal.1969.china-leadership-77` is split. It keeps the ulcer (duodenal: Chinese 492). New `cal.1969.china-leadership-87` takes Zhou's earlier assurance to Wang.
- `cal.1969.china-mao-4`: Li's reading of Mao's remark is cut. The Chinese (492) names the nurse Liu.
- `cal.1969.china-leadership-79` is split. It keeps Jiang and Kang winning Zhou. New `cal.1969.china-leadership-88` takes Zhou asking Wang to withdraw.
- `cal.1969.china-leadership-80` is dropped with its claim and joined to `-78`: the Chinese (492) has one hospital talk, after Zhou's request. A Check says so.
- A `follows` chain: `-87`, `-77`, `cal.1969.china-mao-3`, `-mao-4`; `-79`, `-88`, `-78`.
- The Ninth Congress cites are moved to the days they name. Wang as alternate: `cal.1969-04-28.china-leadership`, with `on:`, add-words on Lin's backing and Jiang's objection, and a Check that the Chinese (492) has Huang Yongsheng speak for Wang. Lin named successor: `cal.1969-04-14.china-leadership`.
- `cal.1969-10.china-leadership-10`: the cite is labeled for the operations post (Li's "War Department" is 作戰部). Its Check is cut to the timing.
- `cal.1969.china-army`: a Check that the Chinese (492) has the speeches reach Mao through one of his women friends.
- `cal.1969.china-leadership-83` (Lin calls Zhou a servant, "once") is struck with its claim. It has no date: a lead.
- `cal.1969.china-leadership-84` is reworded as a condition.
- `cal.1969.china-border-war-3` takes the evacuation from the borders from `-86`.
- `cal.1969.china-leadership-85` is dropped with its claim. Its words go as add-words on the tree's `cal.1968.china-leadership-5` (513–14).
- `cal.1969.china-leadership-86` is dropped with its claim. It repeats the tree's Dec. 21 entry; see 503 above.

**514–19**
- `cal.1969-08.china-leadership-8` is dropped with its claim. It repeats the tree's `cal.1969.china-border-war-2`, which takes a cite, add-words on the Peking tunnels, and a Check that Li has the residents mobilized in August.
- `cal.1969.china-mao-5` and `-6`: `at: after 1969-03-02`; place unset; "no answer after a day" moved to `-6`; "Wang aghast" cut; `-6` follows `-5`.
- The cites on `cal.1969-08.china` and `cal.1969-08-02.china` are cut to the channel. A Check gives Li's version of Nixon's message.
- `cal.1969-08.china-mao` is split. New `cal.1969-08.china-mao-2` takes the remark on the bombs.
- `cal.1969-12.china-mao` takes Mao showing Li the Warsaw cable: the Chinese (496) has it on the same occasion as the journals. Place unset on both December entries: Mao was in Wuhan. `-2` follows it.
- `cal.1969-05.china-mao` repeated the departure, which the tree holds as `cal.1969-05-31.china-leadership-2`; that entry takes a cite of 517. The add is rewritten as the attendants on the trip, `at: after 1969-05-30`. `-mao-2` and `cal.1969-05.china-leadership-7` follow it. Li's reading of Mao's mood is cut from `-7`.
- The cite on `cal.1969-10-14.china-leadership-3` is cut to "mid-October"; the one on `cal.1969-10-14.china-leadership` is dropped as a repeat.

**519–22**
- `cal.1969.china-may-sixteenth` is dropped with its claim and replaced by `cal.1969.china-leadership-89`: it is the Ministry of Public Health's own quarrel, not the May 16 thread. The Chinese (501) has the ministers' drivers cut the water and heat, and the other faction take the accounting office's keys.
- `cal.1969.china-mao-7` follows the Chinese (501): Mao had Li tell Wang to move both Li's and Wu Xujun's files and quarters.
- `cal.1969.china-leadership-81`: a Check that the Chinese (501) names the county, 肇遠縣.

**526–30**
- `cal.1970-11-06.china-mao`: two hours of searching and Political Commissar Zhang (Chinese 505). The place is unset: Ningan county has no key.
- `cal.1970-11-06.china-mao-2` is cut to the arrival. New `cal.1970-11-06.china-mao-4` takes the banquet; `-3` follows it.
- `cal.1970-11-07.china-mao-2` takes the Chinese (506): Ningan is the old Ningguta, and Mao recalls Gu Zhenguan's line.
- `cal.1970-11-07.china-army-2` is rewritten as Wu Xujun's news to Li on Nov. 7: "President Li", the order issued, and the split with Lin Biao (Chinese 506). `cal.1970-11-07.china-army` is dropped with its claim and folded in.
- `cal.1970-11-07.china-leadership-3` is replaced by `cal.1970-11.china-leadership-4`, "Nov., after the 7th", with a Check that it may fall later.

## Passed over (second audit)

Under R1 the span takes in 1970 for Jan. 1–19 and for November. These were struck and their claims released:

- `cal.1970.china-mao` to `-5` and `cal.1970.china-leadership` (519–22): the staff meeting, the complaint, Mao's rebuke on the train, the choice of Heilongjiang, and the 305 Hospital plan. The Chinese (500, 502) has the meeting at Hangzhou in April 1970 and the rest before Li left on June 29. The nianpu has Mao at Hangzhou in April. R1.
- `cal.1970.china-mao-6` (528): Mao will not again be head of state. The nianpu has his word on it on Mar. 7–8, 1970, at Wuchang. R1.
- `cal.1970-11-07.china-leadership`, `-2`, `cal.1970-11-07.china-mao-3`, `-4`, `-5`, `-6` (530): Wang's suspension, the new heads of the Guards and the General Office, Wu Xujun's duties, the troupe dismissed, Zhang Yufeng's arrival, and Wang Hairong and Tang Wensheng's rise. The Chinese (507–08) puts them "in this period", after Lushan and before Li's return. R1.
- `cal.1969.china-leadership-83` (509): "once", no date. A lead.
- Mao's later remark that the troupe's women "are all unreliable" (530): no date. A lead.

Question and default: does a condition that began before Nov. 1, 1970 and lasted into November (Wang's suspension, Zhang Yufeng's service, the two women's power) take an entry in November? Default taken: no; the act is dated to its start, outside the span. Where it applies: the six struck entries of p. 530 above. Overruled, they would come back as month-dated November entries "by the 7th".

## What the merger must do

- `patch-check` warns of possible duplicates for nearly every add in 1968–70, because Li's entries share months and threads. Within pp. 494–530, every warning that remains is a separate act; keep each with `./bib resolve ID --take keep`. Each real repeat found was turned into a cite or add-words on the calendar's entry.
- Two follows ops change the tree's `cal.1968-07.china-leadership-20`: one removes `-21`, one adds `-24`. Apply both.
- The ledger is in order: 180 adds, 180 claims.

## What waits for a Sonnet reader (pp. 494–530)

- 476 (Chinese): Wang tells Li that Jiang Qing is making trouble for him, spring 1968.
- 509: Mao's order that the Group state at a rally of ten thousand that they do not oppose Zhou, and Jiang, Kang and Chen Boda's wish for a few dozen.
- 508 (Chinese only): Wu Xujun told to expose Wang Dongxing; Wu Jianhua and Chi Qun tip Wang off. The month needs testing against R1.
- 528: any of the "early 1970" talk that falls in Jan. 1–19, 1970.

## Persons named with no name key (pp. 494–530)

Wu Xujun 吴旭君; Zhang Yufeng 张玉凤; Lin Liguo 林立果; Zhang Zhengji; Sun Yi; Xie Jingyi; Wu Jieping; Bian Zhiqiang; Wang Liangen; Chi Qun; Wu Jianhua; Commander Zhong; Political Commissar Zhang; Dr. Niu; the nurse Liu (護士劉); Directors Hong 洪 and Zhu 朱 of the 301 Hospital; Lillian, Li's wife. This audit changed nothing in `sources/`.

## R0

The brief opened with R0. The task's words gave R1's span in 1970 as November only. R1 itself also takes in Jan. 1–19, 1970, and under R0 that narrower reading was set aside: each 1970 event was tested against the whole of R1. None of those struck falls in Jan. 1–19. The grounds used to strike are R1 alone, and the lack of a date for the two leads.
