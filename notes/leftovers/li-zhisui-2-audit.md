# Audit of Li Zhisui, part 2 (printed pp. 431–530), Dec. 9, 2026

The audit of `inbox/2026-12-09-li-zhisui-2.yaml` and of the reader's Part 2 section of `notes/book-checks/zhisui-private-life-of-chairman.md`, for printed pp. 431–530. Opus auditor; brief `notes/briefs/li-zhisui-audit.md`; ruling 114.

## What I checked

- The English edition, read again from its text layer, every page from printed 431 to 530, the printed page checked against the running heads.
- The Chinese edition (Taipei, 1994), read as page images where a date, a time, a name or a figure turned on it: printed pp. 424, 431, 476–77, 484, 490–92 and 498. Its pages have no text layer, and the OCR installed here has no traditional-Chinese model, so the pages were read by eye.
- Every op of the patch against the pages: the dates, the times, the places, the words, the names and tags, each cite's pinpoint and `on:`, the Checks, the variants (R35–R43), `follows` (R25c) and "Made public: 1994".
- The "Passed over" list against R18 and R44, and every page for events the reader neither entered nor listed.
- `./bib patch-check` on the corrected patch: 0 errors, 23 warnings, all same-month or same-day warnings (below).

## Changes to the patch, and why

New entries:

- cal.1966-01-01.china-mao (p. 437). The reader made one entry of Jan. 1–2: the call at 3 a.m., the drive, the night visit to Mao, the treatment and the next day. Those are acts at different hours and on two days, so they are split (R25b, R17) into three entries. This one is the 3 a.m. call to the Shangrao public security and the jeep to Wang Dongxing's village; time 3 a.m. China time; places Nanchang and Shangrao. The reader's "Shixi village" is not on the page as the place they left from; the line now says Wang's village.
- cal.1966-01-02.china-mao (new id, pp. 438–39; Chinese edition, 424). The arrival at midnight, Fang Zhichun's word that Mao has been there two weeks and ill two days, the Binjiang guesthouse, the fever and bronchitis, the shot, the return at 5 a.m. The time is the arrival's, marked approximate. The Chinese edition gives the fever as 39.6 degrees and the return at five in the morning. Fang Zhichun has a name key; tagged.
- cal.1966-01-02.china-mao-2 (new id, p. 439; Chinese edition, 424). The next day: Mao wants three more days of treatment, keeps Li and Wu Xujun, sends Wang back. `follows` the night entry. A Check on the day: the book says only "the next day".
- cal.1966-08.china-leadership-94 (p. 453). Checked; no change.
- cal.1966-11-10.china-leadership-7 (pp. 509–10; Chinese edition, 490–91). "By Li Zhisui's account" added. A "See" to the review entry cal.1966-11-10.china-leadership, which has the review of Nov. 10–11 in open cars along Chang'an Avenue. The Check is reworded: the Chinese edition dates the seventh review itself Nov. 10, and has the route along Chang'an Avenue and the Second Ring Road; the English dates the planning Nov. 10. The Chinese edition cited.
- cal.1966-12.china-leadership-33 (p. 510; Chinese edition, 491). The room named, the Jiangsu Room of the Great Hall, from the Chinese edition; the cadre school named as the General Office's May 7 school. The Chinese edition cited.
- The July 1968 chain (pp. 494–98; Chinese edition, 476–77). The reader's four entries are now six, one act each, in order by `follows`:
  - -17 (pp. 494–96): the shot and the charge of poisoning. The Chinese edition adds the two dentists' names (Directors Hong and Zhu) and puts the shot in the afternoon; cited. `ok:fields-time`, since the day is unknown. The page range written 494–96. A Check on the day.
  - -18 (p. 496): now only the joint statement signed just after Li leaves.
  - -21 (new id, pp. 496–97): that night Lin Biao and Ye Qun visit; Jiang Qing gives Ye Qun the medicine. The reader had folded this into -18.
  - -20 (p. 497): the Academy's report and Jiang Qing's anger; Ye Qun leaves both with Wang Dongxing. Now `follows` -21.
  - -22 (new id, pp. 497–98): Wu Jieping and Bian Zhiqiang decline to sign; Wang advises them. The reader had folded this into -20.
  - -19 (p. 498): Mao to Zhou, about two weeks after. `at:` after 1968-07-20 instead of `follows`, since the book sets it two weeks later; a Check on the day.
- cal.1969-10.china-leadership-19 is withdrawn and its claim dropped from the ledger; the entry is now cal.1969-11.china-leadership-15 (p. 518; Chinese edition, 498). The English page sets the incident in November 1969, and the Chinese edition puts it in mid-November, with Wang Dongxing in hospital in Peking. `when` "Nov., mid-", `at` before 1969-11-11, the place Wuhan. Wang Dongxing added to the line and the tags. A Check notes the English's cold wave of late October.

Ops on existing entries:

- cal.1965-11.china-leadership-9: pinpoint 434.
- cal.1965-11-10.china-leadership-2: pinpoint 433; the parenthetical now names the act only (Yang Shangkun dismissed, Wang Dongxing in his place).
- cal.1965-12-01.china-leadership: pinpoint 435–36; parenthetical cut to the act. A date variant: Li puts Ye Qun's flight in November 1965. The Check kept and reworded. Mao's remark on the navy documents, which the reader put in the parenthetical, is a separate act and waits (below).
- cal.1965-12-08.china-leadership: the cite now on unit 1 only, at 440, with no parenthetical; a second cite on unit 6 (Luo removed, Yang Chengwu acting), at 436 and 440.
- cal.1966-02-08.china-leadership: the cite on unit 1, at 447–48. A variant and a Check: Li names Peng Zhen, Lu Dingyi and Kang Sheng, with Xu Liqun and Hu Sheng, but not Wu Lengxi among those who came (the Chinese edition, 431, the same). The reader's Check is replaced by this one. New words at the end: Li present, Kang Sheng's charge against the play, Peng and Lu holding it academic, Mao's "You people work it out." Li Zhisui named and tagged.
- cal.1966-06-17.china-leadership-9: cite on the place, 459–60. A date variant: Li has the party reach Shaoshan June 18 (459). The Check kept.
- cal.1966-06-28.china-leadership-4: the pinpoint is 461, not 460.
- cal.1966-07-18.china-leadership: cite on the date, 463. A variant and a reworded Check on unit 2: Li has Mao in the Chrysanthemum Fragrance Study two days after his return, then at Yuquan, Diaoyutai and Room 118, and at the pool only toward the end of 1966 (468, 478–79).
- cal.1966-07-29.china-leadership-2: cite on unit 1, 469–70; a variant on it (Li gives the phrase about old revolutionaries to Liu Shaoqi's self-criticism, 470); a cite on unit 3 at 470; new words after unit 2: Mao turns back to say the masses must be supported. Li Zhisui named and tagged.
- cal.1966-09-03.china-leadership: the Check trimmed to the letter of Fu Lianzhang's at Shaoshan in June 1966 and whether it is the same letter. Fu's seizure late in 1966 is a separate event and waits.
- cal.1968-07-27.china-leadership: cite on unit 1, 499–500. A time variant: the Textile Factory's men leave at four in the afternoon. A variant and a Check on unit 3: Wang Dongxing's report to Mao has three hit and one killed (501). New words: Yang Dezhong in command; 150 men of the Textile Factory under Sun Yi, Li among them; the barricades, the bomb, the stones (500). Yang Dezhong and Li Zhisui named and tagged.
- cal.1968-07-28.china-leadership: cite on unit 1, 501–02. New words: Li fetched at about 4 a.m. and present; Han Aijing's question and Mao's answer. Li Zhisui named and tagged.
- cal.1968-08-05.china-leadership-9: cite at 502. A variant and a Check: Li has Wang Dongxing send one mango each to Peking factories, Tsinghua not named (503). New words: the minister's name, Mian Arshad Hussain (502; Chinese edition, 484).
- cal.1969.china-leadership-40: cite 517–18. A date variant and a Check: Li sets the complaints on the trip south of May 1969.
- cal.1969-12-12.china-leadership: cite at 515, the parenthetical limited to Zhou passing Mao the Warsaw cable, which Li dates by month only. Mao's remark to Li waits.

## What the merger must do

- Keep every new entry against its same-month or same-day warning; none is a duplicate:
  - `./bib resolve cal.1966-01-02.china-mao-2 --take keep` (the next day's talk, after the night visit).
  - `./bib resolve cal.1966-08.china-leadership-94 --take keep` (against -54, Zhang Yunsheng made Lin Biao's secretary).
  - `./bib resolve cal.1966-11-10.china-leadership-7 --take keep` (the planning, against the review and the Anting entries).
  - `./bib resolve cal.1966-12.china-leadership-33 --take keep` (the Cheng Yuangong affair; none of December's other entries is it).
  - `./bib resolve cal.1968-07.china-leadership-17 --take keep`, and the same for -18, -19, -20, -21 and -22 (six acts in order; -3 is Liu Shaoqi's bronchopneumonia).
  - `./bib resolve cal.1969-11.china-leadership-15 --take keep` (against -11, Liu Shaoqi's cremation, and -13, Chen Yun's lodging).
- No edits, so no bases.
- Persons named in the patch with no name key, for `sources/people.yaml`, then a `name:` tag on each entry that names them: Wu Xujun (the head nurse; cal.1966-01-01.china-mao, cal.1966-01-02.china-mao, cal.1966-01-02.china-mao-2, cal.1968-07.china-leadership-17), Cheng Yuangong (Zhou Enlai's chief bodyguard; cal.1966-12.china-leadership-33), Xu Dianyi and Wu Jieping (doctors; cal.1966-08.china-leadership-94, and Wu Jieping on cal.1968-07.china-leadership-22), Bian Zhiqiang (doctor; cal.1968-07.china-leadership-22), Sun Yi (the Textile Factory's man; cal.1968-07-27.china-leadership), Mian Arshad Hussain (Pakistan's foreign minister; cal.1968-08-05.china-leadership-9). The series' form, as `xu-dianyi: {name: Xu Dianyi, polity: prc}`; characters were not taken except 胡珊 for Hussain (Chinese edition, 484). Named only in the waiting items and also without keys: Zhang Yufeng, Qu Qiyu, Li Wenpu, Dong Bian, Yu Gang, Gu Yuanxin, Lin Liguo, Wang Liangen, Liao Mosha, Zhang Zhengji, Zeng Zhi. The session should look for a name entry first for each.
- The reader's list of persons without keys was wrong in part. Huang Yongsheng, Xie Fuzhi and Wu Faxian have name entries. Walter Stoessel's key is `stoessel-walter-j-jr`. Zhang Yaoci, Fang Zhichun, Yang Dezhong, Zhou Fuming, Pang Xianzhi, Lin Ke, Shi Shuhan, Xu Yefu, Qian Xinzhong, Li Na and Mao Yuanxin have keys.
- Ledger: claims added for cal.1966-01-02.china-mao, cal.1966-01-02.china-mao-2, cal.1968-07.china-leadership-21, cal.1968-07.china-leadership-22 and cal.1969-11.china-leadership-15; the claim for cal.1969-10.china-leadership-19 dropped.

## What waits for a Sonnet reader (pp. 431–530)

The reader's "Passed over" rows give no ground R18 allows: "no act that left a trace", "already in the calendar", "dates thin", "Li gives no date". The want of a day is not a ground; the book dates each item at least by its place in the narrative. The reader also took the span as ending Jan. 19, 1970 and skipped November 1970, which is in the span. Their "leads" for the Hangzhou and Shanghai meetings of March and April 1966 are dated by the book and are entries. Each item below is an event not entered: it goes to a Sonnet reader first, then to an Opus audit. Pages are the English edition's.

- pp. 433–34: Wang Dongxing summoned to Peking early in November 1965; his return at the end of December; he tells Li.
- p. 435: June 1964, the exercise at the Ming tombs; Mao's remark to Luo Ruiqing.
- pp. 435–36: the navy documents; Mao's comment on them; mid-December 1965, Luo stripped of his posts; Zhou urges Wang's return.
- p. 438: Dec. 26, 1965, Mao's birthday: his walk and his quarrel with Zhang Yufeng.
- pp. 440–45: about Jan. 8–9, 1966: Mao's talk on Yao Wenyuan's article; the placebo plan; the order to move to Wuhan; Li's call to Shi Shuhan; the train to Wuhan; five days later Mao refuses Li's return to the village.
- p. 449: the Outline Report circulated Feb. 12, 1966; Mao to Li that night.
- pp. 450–52: the Wuhan wildcats and the move to Hangzhou; Ye Qun's three-hour meeting with Mao; Mao's remarks at dinner on Deng's secretariat; Jiang Qing's two visits; the Forum Summary.
- pp. 452–54: March 1966 at Shanghai: Lin Biao's three hours with Jiang Qing; Li Wenpu; the visit of Yao, Qi Benyu and Guan Feng; Li tells Mao of Lin's illness.
- pp. 454–57: the arrival of Mar. 15, the meeting of Mar. 17 and the meetings at the end of March; early April to Hangzhou; the meeting of Apr. 16–20; the night at the Xiling Hotel with Zhou and Wang; Li's report to Mao; Apr. 24; May 4–26; May 16; Mao shows Li the list of the Cultural Revolution Group; Mao Yuanxin's letter; and, late in 1966, the guard's letter to Kang Sheng.
- p. 459: Mao's "take a rest"; Liu and Deng at Hangzhou early in June; Mao's remark after.
- p. 460: Fu Lianzhang seized late in 1966.
- pp. 461–62: the letter of July 8 and its recall; early July, Mao sends Li to Peking; Mao's remark on deaths; the swim of July 16.
- pp. 464–68: Tian Jiaying's suicide (May 1966) and how Li heard of it; Tao Zhu met at the airport; the visit to the Chinese Medical University with Qian Xinzhong; Comrade Xu's letter, which Mao shows Li; July 21 at Peking University with Li Na; Mao's "Right"; Tao Zhu purged in December.
- pp. 471–72: Aug. 1; "Bombard the Headquarters"; Aug. 10; the reviews; Mao's remarks at the Eleventh Plenum.
- pp. 473–77: the searches at Gongxian Lane; Li's reading assignment; Zhou and Mao on the Wu Hao notice, at the pool; the study class under Yu Gang; Dong Bian and Pang Xianzhi accuse Li; Wang keeps the letters; the rebels' posters against Wang; the letters to Zhou; Mao stops the attacks; Mao to Zhang Zhengji; the ad hoc policy group.
- pp. 478–81: Mao's moves of residence; the dancing parties ended late in August 1966; Mao's remark on it; Zhang Yufeng's visit early in November 1966; Liu of the air force troupe; Mao's word to Ye Qun; Wu Faxian appoints Liu; Jiang Qing barred without leave; Liu's son in 1969.
- pp. 482–87: late January 1967, the army sent to support the left; spring 1967, troops into the factories; Yang Dezhong's office; Gu Yuanxin and Sun Yi; Li at the factory early in July 1967; September 1967, the revolutionary committee and Mao's note; six factories by spring 1968; the women soldiers; Jiang Qing's protest; the visit of Ye Qun and Huang Yongsheng; August 1966, Wang's private visit to Lin Biao and their pact.
- pp. 488–93: July 13, 1967, Li left off the trip; Mao at Wuhan July 14; the siege of Zhongnanhai; July 18, the struggle sessions against Liu Shaoqi and Wang Guangmei, Deng Xiaoping and Zhuo Lin, Tao Zhu and Zeng Zhi; July 21, Li flown to Shanghai; Mao's bronchitis and herpes; Mao's remarks; the swimmers at Wuhan; Zhou urges Mao to leave; the return to Wuhan in August 1967 and the jeep ride; Wang Li and Guan Feng purged; Qi Benyu arrested in January 1968; Mao's remark about A Jin.
- p. 494: spring 1968: Kang Sheng's list and Lillian; Jiang Qing wants Li investigated; the evening of July 1 (the Chinese edition, 476, has Jiang Qing at *Shajiabang* in the Great Hall).
- pp. 497–98: Ye Qun's call to Wang Dongxing; Jiang Qing asks Zhou for an order of arrest; Zhou consults Wang.
- pp. 503–06: the mango ceremonies; October 1968, Mao's toothache and Li's recall; Wu Xujun's case; the Shanghai dentist; Mao's outburst; a month's treatment.
- pp. 508–12: Liu Shaoqi expelled in October 1968; Kaifeng, October 1969, and his death; Zhou's private talk with Li before the Ninth Congress; Wang's ulcer, his tears before Mao, and Zhou's request that he withdraw (the Chinese edition, 492, puts it during the Congress); the elections at the Ninth Congress, Apr. 1–24, 1969; Lin Liguo's appointment.
- pp. 513–16: Zhenbao; the tunnels of August 1969; Mao's riddle to Li; Nixon's approaches and Mao's remarks; Mao shows Li the Warsaw cable; the request for the journals, sent to Zhou and Kang.
- pp. 517–19: the trip of May 1969; the return late in September; out to Wuhan in mid-October; late November, Mao's bronchitis; the medical report Mao asks Li to write.
- pp. 520–22, early 1970 (some may fall on Jan. 6–19, 1970, and so in the span): the staff's criticism meeting at Wuhan; the rebuke on the train from Wuhan to Hangzhou; the transfers of Li's family; the plan for the 305 Hospital.
- pp. 526–30, November 1970 (in the span; the reader did not mention these pages): Nov. 6, Li recalled from Ningan, reaching Mudanjiang about 9 p.m. and the airport about 11 p.m., Xiyuan just after 2 a.m. on Nov. 7; Mao ill, the X-ray; Li's appointment to the 305 Hospital, announced by Huang Yongsheng; Wang Dongxing relieved of Mao's guard; Yang Dezhong and Wang Liangen; Wang's talk with Li; Wu Xujun relieved; the women dismissed; Zhang Yufeng moves; Wang Hairong and Tang Wensheng; and, set in early 1970, Mao to the Standing Committee on not being head of state.

Existing to-checks for this book in these pages that the reader did not take up (R3, step 1); they wait for the same reader: cal.1964-06.china-leadership-8 (p. 435), cal.1965-11-26.china-leadership-3 (440–41), cal.1966-07-29.china-leadership (469–70), cal.1967-11-15.china-leadership-2 (483–87), cal.1969-10-14.china-leadership and cal.1969-10-14.china-leadership-3 (518), cal.1969-10-19.china-leadership (518).

Rightly left out under R1: the stay at Harbin, Mudanjiang and Ningan, from about July to early November 1970; the meeting of Aug. 25, 1970; the Lushan plenum of August and September 1970. Li's judgments of persons on these pages are not events.

## Under R0

Nothing in the audit's brief narrowed what is an entry. The reader's grounds for passing over (no trace, already in the calendar, thin dates, no date given) and their span ending January 1970 were disregarded; the items they covered are listed above as waiting.
