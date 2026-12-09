# Audit of Li Zhisui, part 1c (printed pp. 331–353), Dec. 9, 2026

The audit of `inbox/2026-12-09-li-zhisui-1c.yaml` and of the reader's two sections of the book's check file (its account and its list of rows set aside), for printed pp. 331–353 of the English edition and pp. 320–339 of the Chinese. Opus auditor; brief `notes/briefs/li-zhisui-audit.md`.

## What I checked

- The English edition, read again from its text layer, every page from printed 331 to 354 (the PDF page is the printed page plus 36).
- The Chinese edition (Taipei, 1994), read as page images, every page from printed 320 to 339 (two printed pages to an image). The reader's range began at 322; pages 320–21 hold the opening of the Shanghai meeting and are now read and cited.
- Every op of the patch against the pages: dates, `at`, times, places, words, names and tags, cites and their pinpoints and `on:`, Checks, `follows`, and "Made public: 1994."
- Each new entry against the calendar's entries of the same day, month or year, for duplicates.
- Part 1b's merged entries for late February 1961 (`cal.1961-02.china-leadership-28`, `-33`, `-27`, `-34`, `-22`), against both editions.
- The reader's "Passed over" rows against R18 and R44, and every page for events neither entered nor listed.
- `./bib patch-check` on the corrected patch: 0 errors. The warnings left are all "one event?" and "a duplicate of ...?" notices for entries of one month or one year. Each flagged pair was read; none is a duplicate (below).

## Changes to the patch, and why

### Late February 1961: the doctors' report (English 352–53; Chinese 337–39)

- The Chinese edition, 338, gives the order. The doctors rework an earlier report and show the draft to Wang Dongxing, who rejects it. Li at last quarrels with them and urges a frank report. They rewrite it. Jiang Qing reads the rewritten report and returns it the same day, and the doctors go home. Tao Zhu gives them a dinner (339).
- So the chain is -28, then -33 (Wang rejects the draft), then the new `cal.1961-02.china-mao` (Li and the doctors), then -27 (Jiang Qing reads the report), then -34 (Tao Zhu's dinner).
- `cal.1961-02.china-mao` is moved into the same slot as the others: "Feb., late", `at: before 1961-02-19`, Guangzhou. It follows -33, on the Chinese 338. Its line now says the doctors rewrite the report.
- Two `follows` ops on -27: remove -33 (with the reason), and add `cal.1961-02.china-mao` (basis: the Chinese 338). The merger should confirm -27 then follows only the new entry.
- The reader's one cite and its "four acts" Check on the old -27 are replaced by three cites, one on each entry that now holds an act: -33 (the Chinese 338, the draft and Wang's rejection), -27 (the Chinese 338, the report returned the same day), -34 (the Chinese 339, Tao Zhu's dinner). The "four acts" Check is dropped: 1b's audit already split them.
- An add-words on -33 says Wang has read their draft, an earlier report reworded (the Chinese 338).
- A new Check on -27: the Chinese gives the report's terms (radiotherapy, neurasthenia, films, dancing, music) to the draft Wang rejected; the English gives them to the report Jiang Qing read.
- The old Check also said Li was present and agreed when the Bureau told the doctors to take her seriously. That is now in the line of `cal.1961-01.china-mao-3`, the doctors' dispatch, with the English 353 and the Chinese 338 as cites.

### Whether cal.1961.china-leadership-8 and -24 are one event

- The pages show one event. Li's English 365–69, MacFarquhar's *Origins*, vol. III, 417 and 447, and *Mao's Last Revolution* 36–37 each tell of one discovery of the bugging in early 1961: the technician's remark, Mao's anger, the staff sent away, the tapes destroyed.
- Both -8 and -24 tell that one discovery. Both also overlap 1b's February chain (-23 the discovery, -25 the burning, -86 the dismissals).
- My recommendation: `./bib combine cal.1961.china-leadership-8 cal.1961.china-leadership-24`, keeping -8, which holds the Yang Shangkun diary's April warnings to the Secretariat. Whether to fold them further into the February entries is the session's call. These entries are not in this patch, so I did not change them.

### Shanghai, January 1960 (English 332–34; Chinese 320–22)

- `cal.1960-01.china-mao`: the Chinese 320 has Mao live on his train at Longhua station. The line says so. Its Check keeps Mao's arrival at dawn on Jan. 5, from the tree.
- `cal.1960.china-mao`: the Chinese pinpoint was 321; it is 320.
- New entry `cal.1960.china-mao-14` (the Chinese 320): Li Yinqiao tells Mao and Jiang Qing of Ye Zilong's misdeeds; Mao says nothing; Jiang Qing abuses Ye to others. `cal.1960.china-mao` follows it, on the same page.
- `cal.1960-01.china-leadership-22` (Ke Qingshi raises the staff's conduct): the words "In the Chinese edition" are out of the line. The place is Shanghai, and the `ok:fields-place` tag is gone. Its `follows` basis is now the Chinese 322 (Ke, there at the time, is alarmed).
- `cal.1960-01.china-shanghai-1960` and `-2`: the Chinese 320 cites added (the troupes named, the goods along the hotel's street).

### Ye Zilong's fall, 1960 (English 335–36; Chinese 322)

- `cal.1960.china-mao-4` keeps Ye's complaint to Li, with place Peking (the Chinese 322: after the return to Peking). The `ok:fields-place` tag is gone.
- New entry `cal.1960.china-mao-12`: Mao begins to criticize Ye before other staff (English 335). The reader had it inside -4, a second act.
- `cal.1960.china-mao-5` also gets place Peking.
- `cal.1960.china-mao-7`: the line now says Mao calls Wang back to deal with the conduct of Group One's staff. The parenthetical is now the Chinese 322 (Mao has to act).
- `cal.1960-10.china-mao-2`: the Chinese 323 cite added; the line adds that Wang will do only as Mao says.
- `cal.1960.china-mao-2`: Li's loss of faith (English 333–34) is now a gloss, "Commentary", not in the line. Its `follows` basis is Ye's complaint answering the transfer (333).
- `cal.1960-10.china-mao`: Li's reading of Wang's motives (English 339) is now a gloss.

### The famine at Zhongnanhai, 1960 (English 339–41; Chinese 324–26)

- `cal.1960.china-famine`: dated "1960, by October", `at: before 1960-10`. The ration is fifteen catties 斤, as the Chinese has it. The reader's Check on 16 pounds against 15 jin is dropped: it is only a change of unit. The Chinese 324 has central bodies and army units send hunting parties to Inner Mongolia; that is in the line. The Check says both editions tie it to Wang's return.
- `cal.1960.china-mao-8`: the Chinese 325 cite added.
- `cal.1960.china-famine-2`: the line now has Yang Shangkun speak to the bodies directly under the Center and tell them to prepare for three years of hunger. The Check notes the Chinese "年前" (before the New Year), with no year named.
- `cal.1960.china-famine-3` (the tiger and deer meat): the Chinese 326 has it come one morning, just after Wang has Li sound Mao out. The note says so and points back to -4. The reader's `follows` between the two is dropped: two year-dated entries can follow one another only at one `at:` point, and the page gives none.
- `cal.1960.china-famine-4`: the Chinese 326 cite added; a Check says the Chinese has Liu and Zhou tell Wang, and Wang ask Li. "See" now stands before "Names".
- The reader's `cal.1960.china-mao-10` held two acts. It is split. -10 is now "1960, summer" (`at: before 1960-06-21`): Mao takes again to his bed (English 339; Chinese 325). New entry -13, the same date: Li tells Mao of edema and hepatitis; Mao's answer; the *Internal Reference* article (English 339–40; Chinese 325).
- The Oct. 1960 entry `cal.1960-10.china-leadership-11` (Mao stops eating meat): the reader's cite is kept with its parenthetical now saying what the English 340 bears out (the stop and Mao's reason, no month, nothing of sale abroad). A Chinese 326 cite is added. The reader's Check is dropped; the two cites say what it said.

### December 1960: Wang's purge of Group One (English 341–44; Chinese 327–29)

- `cal.1960-12.china-mao` (Wang a hero): the parenthetical is now the Chinese 327 (Zhou and Liu praise him highly). The Check says the Chinese has the praise come at once, the campaign having opened at the end of October.
- `cal.1960-12-26.china-mao` (the birthday dinner): place Peking (English 348 has Mao at Peking that day); the `ok:fields-place` tag is gone. The Check is rewritten: the English 343 has Mao choose Xinyang at the table; the Chinese 328 has him name Shandong at the table and send a note the next day; the letter in the tree is dated Dec. 26. The reader's "one occasion?" Check is dropped.
- A new `follows` puts the tree's `cal.1960-12-26.china-leadership-2` (the letter) after the dinner, on the English 343.
- `cal.1960-12.china-mao-3` (Luo Daorang): place Peking, from the Chinese 329 (the road from the Zhengshitang to the South Building).
- `cal.1961.china-mao`: the characters for Zhang Xianpeng are struck; no page prints them, and the Chinese 329 does not name him. "With Mao's consent" added (Chinese 329).
- `cal.1961.china-leadership-87`: the Chinese pinpoint is 330. The line adds that nearly all the company guarding Mao is changed. A Check notes the Chinese 330 has Zhang Yaoci raised to standing deputy director of the Guards Bureau.

### Changsha, early 1961 (English 344–45; Chinese 330)

- `cal.1961.china-mao-3` is rewritten: Mao asks Liu and Zhou to come to Hunan and meets them on his train; Zhang Pinghua and the security chief Li Xiang 李祥 guard the three. Two Checks: several days (English 344) against one day at Heishipu 黑石铺 (Chinese 330); and the calendar's Feb. 11–12 entries, which have Mao on a train at Changsha with Zhang Pinghua and Hu Qiaomu, and Liu and Zhou at Peking on Feb. 10 and 12.
- The reader's cite on `cal.1961-02-12.china-leadership-4` is dropped: Li's stop may not be that one. Its Check is rewritten to point back to `cal.1961.china-mao-3`.
- `cal.1961.china-mao-4` (the chickens): Li Xiang named; the railway, the airfield and three counties added. A Check notes the English 345 has Wang approve the bill, the Chinese 330 has him refuse to charge it to Mao. Its `follows` basis is the English 344 ("just as we were leaving").

### Dances and the Great Hall, 1961 (English 345–46; Chinese 331)

- `cal.1961.china-mao-5`: "with Mao's consent" added (Chinese 331).
- `cal.1961.china-mao-6`: the line adds that Mao no longer needs go-betweens and makes his own arrangements (English 346; Chinese 331). Li's remark on Mao's appetite is now a gloss.

### Guangzhou, December 1960 to January 1961 (English 346–51; Chinese 332–36)

- `cal.1960-12.china-mao-5`: "sarcastically" is struck, as Li's reading. Its `follows` basis is the Chinese 332.
- `cal.1960-12.china-mao-6`: the line now holds the plane Mao sent and the staff's complaints, and names Sun Yong 孙勇 of the Guards Department, a guard and two nurses (Chinese 332). The sentence on Tao Zhu's dances is struck; it is -7.
- New entry `cal.1960-12.china-mao-8`: Li sees Jiang Qing; she insists she is ill; he says he will examine her and go back; she says nothing (English 348; Chinese 333). It follows -6.
- New entry `cal.1960-12.china-mao-9`: the next morning a nurse tells Li of her anger the evening before; Li drops the examination and his return (English 348; Chinese 333). It follows -8.
- `cal.1960-12.china-mao-7` and `cal.1960-12-26.china-mao-2`: "Guangdong party secretary", as the pages have it, not "first secretary". The banquet is given by Tao Zhu and his wife Zeng Zhi 曾志 (Chinese 333). Ye Zilong and Li Yinqiao, tagged, are now in its Names.
- `cal.1961-01-10.china-mao-2`: its `follows` basis is the Chinese 336 ("that night").
- `cal.1961-01.china-mao-2`: the parenthetical is the Chinese 336 (Li puts off seeing Mao; the plenum set for Jan. 14). Li's verdict on Mao and the Leap (English 351) is a gloss.
- `cal.1961-02-15.china-famine`: the Check is reworded; the Chinese 336 names the Spring Festival of 1961.

### The Cultural Revolution entries (English 345, 353; Chinese 331, 339)

- `cal.1966.china-mao-2` (Ji Suhua): the line now has him held for years in a small wooden hut in his hospital and beaten until he loses his mind (Chinese 339).
- `cal.1966.china-mao-3` (Xue Bangqi): his death after the Cultural Revolution is outside the span and moves from the line to the note.
- `cal.1966.china-mao-10`: the line now has Mao send Unit 8341, the Central Garrison Corps, into key factories and universities under military control, with Wang running it (Chinese 331). "Wang's power grows" is struck as a judgment. A Check asks for the year.

### Other cites on tree entries

- `cal.1960-01-07.china-leadership`: the reader's add-words is kept. A Chinese 320 cite is added `on:` those words. The reader's Check on steel is dropped: the Chinese has 18.4 million tons, as the line does.
- The cites on `cal.1960-01-24.china-mao` and `cal.1961-01-14.china-leadership` are kept.

## Ledger

New claims under this patch, made with `./bib ledger add`: `cal.1960.china-mao-12`, `cal.1960.china-mao-13`, `cal.1960.china-mao-14`, `cal.1960-12.china-mao-8`, `cal.1960-12.china-mao-9`. The ledger's words for `cal.1960.china-mao-10` still describe both halves of the old entry; the entry itself now holds only the first.

## What the merger must do

- Every "a duplicate of ...?" warning is a distinct event: take `--take keep` on each. I read each flagged pair; none tells the same act. The exact-day pairs are `cal.1960-12-26.china-mao` and `-2` (Peking dinner, Guangzhou banquet), `cal.1961-01-10.china-mao` and `-2` (the morning talk, the call that night), and `cal.1961-02-15.china-famine` against the tree's -6, -7, -8 of that day (other events).
- Confirm that `cal.1961-02.china-leadership-27` follows only `cal.1961-02.china-mao` after the merge.
- The combine of `cal.1961.china-leadership-8` and `-24` is the session's call (above).
- Script: the Chinese edition is in traditional characters. The reader and the earlier audits wrote names in simplified forms. I kept simplified, to match. I note it for the session and changed nothing else.

## Persons named with no name key, for sources/people.yaml at the merge

- Wu Xujun 吴旭君, Mao's head nurse, wife of Xu Tao.
- Xu Tao 徐涛, physician, Mao's former doctor.
- Xue Bangqi 薛邦祺, president of the East China Hospital, Shanghai.
- Su Zonghua 粟宗华, president of the Shanghai Psychiatric Hospital.
- Zeng Zhi 曾志, wife of Tao Zhu.
- Wu Jianhua 武建华, head of the office of the Central Bureau of Guards from 1961.
- Li Xiang 李祥, Hunan's provincial public security chief.
- Sun Yong 孙勇, section chief of the Guards Department, with Jiang Qing.
- Xiao Tian, Mao's bodyguard (English 341), named in the tree's `cal.1960-10.china-leadership-26`.
- Tao Zhu and Ke Qingshi are tagged in the tree but have no row in `sources/people.yaml`.

## What waits for a Sonnet reader (pp. 320–354)

These are events, not taken out by R18. Each waits for a Sonnet reader.

- The privileges of Group One, among them watches and cameras sold to them by public security officials (English 340–41).
- Jiang Qing's routine with Li at the Islet: daily films, walks, photographs, weekend dances (English 348; Chinese 333).
- The staff's unhappiness with Jiang Qing and Li's mediation (English 347).
- Tian Jiaying's remark at the Shanghai meeting that the targets are too far left (Chinese 320).
- Wang Dongxing tells Li why he spares Ye Zilong (English 341; Chinese 326).
- The Central Garrison Corps expands (English 345).
- The Corps' cadres moved into the Guards Bureau, and the plan to merge the Public Security Ministry's Eighth Bureau into it (Chinese 331).
- The doctors' plea to Li, and Jiang Qing's retort that they put on airs (English 352; Chinese 337).
- Su Zonghua's suicide in prison and Li's letter to the hospital (English 354; Chinese 339; these are part 1b's pages, so they may belong to that reader).

## The reader's passed-over rows, tested against R18

- The 1959 hospital stay (English 332), 1957–58 (333–34), the penicillin request (335) and the 1952 story (338–39) are before the span. R1 takes them out.
- Li's loss of faith (334–35), his reading of Wang's motives (337, 339), his remark on Mao's appetite (346) and his verdict on the Leap (351–52) are the author's judgments. R18 takes them out of the lines. They are now glosses on the entries they bear on. Wang's stated rule, that he will do only as Mao says, is an act and is in the line of `cal.1960-10.china-mao-2`.
- Mao making his own arrangements with women (346) is an event. It is now in the line of `cal.1961.china-mao-6`.
- The Group One privileges, Jiang Qing's routine and the staff's unhappiness are events R18 does not take out. They wait for a Sonnet reader (above).

## Under R0

I limited nothing by any ground but R0, the reader's brief and the owner's words. I set nothing aside as of less use. Each ground the reader gave for passing a row over was tested against R18 above.
