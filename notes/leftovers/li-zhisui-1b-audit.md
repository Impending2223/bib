# Audit of Li Zhisui, part 1b (printed pp. 353–430), Dec. 9, 2026

The audit of `inbox/2026-12-09-li-zhisui-1b.yaml` and of the reader's section of the book's check file, for printed pp. 353–430. Opus auditor; brief `notes/briefs/li-zhisui-audit.md`. The audit of part 1 (pp. 300–353) ran at the same time and is in `li-zhisui-1-audit.md`.

## What I checked

- The English edition, read again from its text layer, every page from printed 353 to 430 (the PDF page is the printed page plus 36 up to p. 368, plus 52 after). Page 365 has no text layer and was read as an image.
- The Chinese edition (Taipei, 1994), read by eye as page images where a name or a post turned on it: printed pp. 380–383.
- Every op of the patch against the pages: dates, `at`, times, places, words, names and tags, cites and their pinpoints and `on:`, Checks, `follows`, and "Made public: 1994."
- Each new entry against the calendar's entries of the same month or year, for duplicates.
- The reader's "Passed over" rows against R18 and R44, and every page for events neither entered nor listed.
- `./bib patch-check` on the corrected patch: 0 errors. The warnings left are all same-month or same-year notices ("one event?", "a duplicate of ...?"); every flagged pair was read, and the true duplicates were taken out of the patch (below).

## Changes to the patch, and why

### The bugging of Mao's train (pp. 365–69)

- The order of events on the pages is: the woman from Yanan at Hangzhou (366); a few days later, the train toward Wuhan, the meeting with Zhang Pinghua and Wang Yanchun on the train, and the discovery (366–67); Wuhan at 4 a.m. and the display that afternoon (367–68); the burn order (368); the dismissals (369). The patch had the Hangzhou entry following the burn order; that link is gone.
- cal.1961-02.china-leadership-26 (the woman at Hangzhou) is now "Feb., before the 11th", because Li puts it before the meeting with Zhang Pinghua, which the calendar has on Feb. 11 at Changsha on a train (cal.1961-02-11.china-leadership-4). "West Lake" is now "the lake", as the page has it. Lin Biao is named on the page and is now in the line and tagged. Li gives no day and names neither the woman nor her husband; the Check says so.
- cal.1961-02.china-leadership-23, -24, -25 are now "Feb., after the 11th", for the same reason (the patch had "after the 12th"). In -23 the train goes "toward Wuhan", as the page says, not toward Guangzhou. The sentence "Mao is told the recordings go to the central secretariat" is struck: the page does not say anyone told Mao that. Wang Dongxing's questioning of Luo and Liu, on p. 367, is now in the line. Li Zhisui is not in these lines, so his name tag is gone from them.
- cal.1961.china-leadership-86 (the dismissals). "He thinks of a plot at the highest level and trusts ... Li less" was Li's reading of Mao's mind. The line now gives what Mao said ("They don't know anything") and what he did (male attendants replaced by women), 369.
- The cite on cal.1961.china-leadership-24 had `on:` its first sentence only; Li bears out both sentences (the "black report", 368), so the `on:` is gone. Its Check is rewritten to give Li's own setting and to ask whether cal.1961.china-leadership-8 is the same event.
- New cite on cal.1961.china-leadership-8, `on:` its first sentence (pp. 366–67).
- The Check on cal.1961-02-11.china-leadership-4 now says the bugging was found the same day, by Li's account.

### Shanghai, January 1960 (p. 370)

- Li's "a year before" refers to the enlarged Politburo at Shanghai, Jan. 7–17, 1960, not March. The entry is re-dated and re-numbered: cal.1960-01.china-leadership-23 (was cal.1960-03.china-leadership-23), "Jan., during the Shanghai meeting", thread china-shanghai-1960, pointing back to cal.1960-01-07.china-leadership.

### Guangzhou, late February 1961 (pp. 353, 370–75)

- Li has Mao reach Guangzhou in late February (part 1's cal.1961-02.china-leadership-22 holds this, with the Chinese edition's "end of February"). The security meeting is "immediately after our arrival" (370), and the quarrel over the bath comes in the middle of Li's health meeting the same day (371). So the security meeting, the quarrel and the Foshan visit move from "Mar., early" to "Feb., late" (`at: before 1961-02-19`, the house rule for February), with new ids: cal.1961-02.china-leadership-29 (security and health meetings), -30 (the quarrel), -31 (Foshan). The old ids cal.1961-03.china-leadership-34, -35, -36 are released from the ledger.
- The old -36 held two acts: the Foshan visit, and Jiang Qing making peace with Li "the day after their return" (374). They are now -31 and -32. -32 tags `ok:fields-time` for "last night".
- `follows`: -30 after -29 (Li was called from the meeting), -31 after -30, -32 after -31.
- The Check on -30 notes that Li, 374, calls the examination "several months" before, against his own late-February date.
- The doctors' report (p. 353). The old cal.1961-02.china-leadership-27 repeated part 1's -28 (the written report asked for, Mao told nothing) and held four acts. It is now three entries in the same slot as part 1's -22 and -28: -33 (Wang Dongxing against any report calling her ill), -27 (Jiang Qing reads the report, returns it, dismisses the doctors), -34 (Tao Zhu's banquet). `follows`: -33 after part 1's -28, -27 after -33, -34 after -27. Ji Suhua and Li are not in these lines and are no longer in "Names:".

### The Guangzhou conference, March 1961 (pp. 375–77)

- cal.1961-03.china-leadership-37 (Deng's cat). The Check now says that Li dates the saying to March 1961, that the calendar has it on July 7, 1962 (cal.1962-07-07.china-leadership-4), and that Li gives Mao's words on socialism without a day or place (377).
- cal.1961-03.china-leadership-38. "Mao's 60-point draft approved as a draft" is already in cal.1961-03-15.china-leadership-2's line; it becomes a cite there (`on:` the clause on the draft regulations, 376–77). The entry keeps the leaders leaving for the countryside and the plan to meet in May, and takes `place: canton`.

### May–June 1961 (p. 378)

- cal.1961-05.china-leadership-12 restated the conference (cal.1961-05-21.china-leadership). It now holds Chen Yun's words only, with a Check against his speeches of May 25 and May 31, which do not have them. The rest becomes a cite on cal.1961-05-21.china-leadership (`on:` "Twenty million fewer in the towns ...") and a Check that Li has the dining halls "officially dismantled". `ok:name-untagged` for Chiang Kai-shek in the peasants' words.

### Lushan, August–September 1961 (pp. 379–84)

- -15: tagged `ok:fields-time-habitual` (Mao reads the reports each evening).
- -16: Li also has Wang Renzhong backing Mao and Zhou Enlai and Zhu De silent (379); they are now in the line and tagged. New Check: Li names Peng Dehuai at the conference, where the calendar lists Peng Zhen.
- -17: the poem Mao wrote on Jiang Qing's photograph is cal.1961-09-09.china-leadership-3 and is struck from this line; so is "her photographs are good" (a judgment). The line keeps the villa, the nightly dances, the morning swims and Jiujiang. `ok:name-untagged` (the villa's name).
- New cal.1961-09.china-leadership-9: Jiang Qing writes "On Self" after Mao's poem (382).
- -18 held three acts. He Zizhen's letter (spring or early summer 1961) and Mao's reply (383) are now cal.1961.china-leadership-88 and -89 (`follows`), tagged for Wang Ming. -18 keeps the visit at Lushan and is tagged for Mao Anqing.
- The cite on cal.1961-09-09.china-leadership-3 now says only what the page bears out (the photograph is Jiang Qing's; Li's translation). Li's reading of why Mao wrote it is struck.

### Wuxi, 1961, and 1962 (pp. 362–63, 384–93)

- -19 (Wuxi): its `at` is struck; the house rule gives none on a plain month.
- cal.1962.china-leadership-71: "Jiang Qing never knew" is not an event and is struck.
- cal.1962-01-27.china-leadership-6 restated Liu's report (cal.1962-01-27.china-leadership-2). Liu's words go into that entry by `add-words` (385–86). The entry keeps Mao's remark to Li "right after the meeting", with `follows` on the report.
- cal.1962-01.china-leadership-11 (Room 118) is the same remark as cal.1962-01.china-leadership-2, which had Li in "To check". It is dropped, with its ledger claim, and replaced by a cite on -2 (386–87).
- cal.1962-01-30.china-leadership-9 (Lin Biao's speech) restated cal.1962-01-29.china-leadership. It is dropped, with its ledger claim. Two cites go on the Jan. 29 entry instead: `on:` Lin's words (387) and `on:` Mao's praise (387–88), with the reader's Check that Li puts the speech after Mao's of Jan. 30.
- cal.1962-01.china-leadership-12 (Hua Guofeng) held three acts. Hua's speech stays. Mao's "honest man" remark, made "after the meetings", is now cal.1962-02.china-leadership-16. Hua's promotion, which the page gives without a date, is taken out of the line and waits for a reader (below). Zhou Xiaozhou and Zhang Pinghua are not in the line and are untagged.
- cal.1962-01.china-leadership-13 (Li Na) held two acts. The illness and Beijing Hospital stay, with Lu Ping now named in the line (424). Mao's later orders on the children (424, "Later") are now cal.1962-01.china-leadership-14, with `follows`.
- cal.1962-03.china-leadership-14 restated Zhou's and Chen Yi's speeches. It keeps Mao's question to Li, dated "Mar." (no day on the page; the conference was "February and March"). New cites: cal.1962-03-02.china-leadership (Zhou's keynote, 389) and cal.1962-03-05.china-leadership-4 (Chen Yi, 389, with his words added by `add-words`).
- cal.1962.china-leadership-72: `at: before 1962-04` for "spring"; the place is struck (the page gives none).
- cal.1962-04.china-leadership-12 held the guidelines, Mao's remark and An Ziwen's answer. The guidelines go into cal.1962-04.china-leadership by `add-words` (391), with a Check whether Li's guidelines are that notification. The entry keeps Mao's remark on An Ziwen. An Ziwen's answer, which Li had from Tian Jiaying, is cal.1962-04.china-leadership-13. Peng Dehuai and Peng Zhen are no longer in -12's line.
- cal.1962.china-leadership-73 held the report, Mao's margin, Tian Jiaying's order and Chen Yun's retreat. It keeps the report and the margin. Tian's order to Lin Ke is cal.1962.china-leadership-74. Chen's retreat to Suzhou is a cite and Check on cal.1962-10-10.china-leadership-6 (392). New Check on -73: whether this is the Chen Yun speech of Mar. 7 that Mao read in April (cal.1962-04.china-leadership-10).
- cal.1964.china-leadership-54 (Lin Ke's apartment searched; Li dates the recovery of the paper to 1964, 393): Chen Yun tagged; Xu Yefu becomes Mao's only confidential secretary (393).

### The Tenth Plenum and after, 1962 (pp. 394–98, 407)

- cal.1962-09.china-leadership-12 (Mao's attacks of Aug.–Sept.). The English edition prints "Wang Jingxian" (396); the Chinese edition, 381, has Wang Jiaxiang 王稼祥, head of the International Liaison Department, which fits the post Li gives. The line now says Wang Jiaxiang and tags him and the Panchen Lama. The dismissals and purges are split off: Li Weihan dismissed (cal.1962.china-leadership-75), Wang Jiaxiang's work passed to Zhao Yimin 赵毅敏 (-76), Ge Man purged and Mao's charge against Ge and Wang Feng (-77). The Chinese edition, 382, makes Ge Man 葛曼 secretary of the Ningxia Hui Autonomous Region, the English "Linxia prefecture, Gansu"; the line follows the English, and this note records the difference for a reader who checks the witnesses (R41). The place is struck (two places) and tagged `ok:fields-place`.
- Zeng Xisheng's purge, "just after the meetings concluded" (396), is not split off: the calendar has his dismissal in February 1962 (cal.1962-02.china-leadership-6). It is a cite there with a Check for Li's date.
- New cite on cal.1962-09-24.china, `on:` Mao's speech on classes (394–95). Part 1 had already cited p. 394 on cal.1962-08-06.china-leadership; nothing is added there.
- cal.1962-09.china-leadership-11 (Xi Zhongxun) restated cal.1962-09-24.china-leadership-3. It becomes a cite there (398). The entry now holds Kang Sheng's investigation implicating over 300, with Jia Tuofu 贾拓夫, Ma Wenrui 马文瑞 and Bai Jian 白坚 (Chinese edition, 383), and Xi sent down to Henan.
- cal.1962-10.china-leadership-9 (Zhang Yufeng): Li is not in the line; "Names:" fixed.

### 1963 (pp. 398–411)

- cal.1963-05.china-leadership-9 (the abscess) ran from the train in May to mid-July. It is now three entries: the train, after the Hangzhou meetings, with the first incision the next day (-9, "May, after the 11th"); the second and third incisions at Peking and the recovery by the end of June (cal.1963-05.china-leadership-10); Li keeping Mao from Beidaihe in mid-July and Mao's rebuke (cal.1963-07.china-leadership-6). The place "hangzhou" is struck from -9: the events are on the train.
- New cite on cal.1963-05-07.china-leadership (398: the draft resolution passed at Hangzhou).
- cal.1963.china-leadership-33 (*Li Huiniang*) moves to thread china-opera and keeps only the performance; Tian Han is not in the line and leaves "Names:"; Wang Dongxing, who arranged it, is named. The *Wen Hui Bao* attacks and Mao's words on the Ministry of Culture already stand in the calendar: they become cites on cal.1963-05-06.china-leadership-3 and cal.1963-11.china-leadership-2 (403).
- cal.1963.china-leadership-34 moves to china-opera. It now holds what the page gives: Wang and Li get Mao to agree on the story of Tian Han's article; Jiang Qing's reaction; her argument with Li on ghosts (403–05).
- Jiang Qing in Shanghai (405). Her meeting Zhang Chunqiao through Ke Qingshi is cal.1963.china-leadership-15; it takes a cite. Her tour of the theaters and her "sentry" words are the new cal.1963.china-leadership-35.
- cal.1963-12-12.china-leadership-16 restated Mao's comment (cal.1963-12-12.china-leadership-2). It now holds Mao giving Li the paper to read, with `follows` on -2. A cite and a Check on -2 give Li's name for the paper.
- Cites on cal.1963-09-06.china-leadership and cal.1962-09-29.china-leadership kept. The latter's pinpoint is 401, not 400.

### 1964 (pp. 400, 405–16)

- cal.1964.china-leadership-55 (the Federation of Literature and Art) restated cal.1964-06-27.china-leadership-5. It is dropped, with its ledger claim, and becomes a cite there (405–06).
- cal.1964.china-leadership-58 (Wang Guangmei at Taoyuan) restated two entries, and its last sentence was Li's reading of Mao's feelings. It is dropped, with its ledger claim. It becomes cites on cal.1963-11.china-leadership-3 (with a Check: Li has 1964) and cal.1964-07-05.china-leadership-4.
- cal.1964-05.china-leadership-6 (the *Quotations*) restated cal.1964-05.china-leadership-4 and held three more acts. The first edition becomes a cite on -4 (412). The rest, dated only to 1964, is three entries: Mao's praise of Lin's "four firsts" (cal.1964.china-leadership-63), Deng Xiaoping's and Lu Dingyi's objection (-60), Luo Ruiqing's question (-61). The old id is released.
- cal.1964.china-leadership-56 restated cal.1964-02.china-leadership-6 (Liu's tuberculosis), which had Li in "To check". That entry takes a cite (413–14) and, by `add-words`, Xu Yunbei bringing the news and Mao's "don't get involved". -56 keeps Mao's orders on the health services (414; "immediately after", 421), at `before 1964-03` for "spring".
- cal.1964.china-leadership-57 keeps the compromise and the appointments. Li's report to Mao and Mao's assent on the hospital's name is cal.1964.china-leadership-62 (415). Li's move to Gongxian Lane is struck (personal, and waiting for a reader with the rest of p. 416).
- cal.1964-12-21.china-leadership-7 restated the NPC report entry (cal.1964-12-21.china-leadership). It is dropped, with its ledger claim. Li's account of Mao's insertions goes there by `add-words` after the "crawling" sentence (417), with a `names` op for Sun Yat-sen.

### 1965 (pp. 416–29)

- cal.1965-01.china-leadership-16 (the work meeting) is the meeting of cal.1964-12-28.china-leadership, where Mao brought the constitution. It is dropped, with its ledger claim. Li's account becomes a cite on that entry (`on:` "one told him not to come ..."), `add-words` for Deng's advice and Liu's interruption (416), and a Check that Li dates it January 1965.
- cal.1965-02.china-leadership-7 (Wuhan) held the quarrel over Zhang Yufeng and Mao's illness. The illness is cal.1965-02.china-leadership-8, with `follows`. Wang Dongxing is not in the line and is untagged.
- cal.1965-05.china-leadership-17 (Jinggangshan) restated cal.1965-05.china-leadership-4. Li's route and company go there by `add-words` (418–19), with a Check: the *Mao Zedong zhuan*, in that entry's note, has Mao go up from Wuhan. The day Li gives, May 29, is a new entry, cal.1965-05-29.china-leadership-12 (Mao leaves Jinggangshan), and Li's reading of the trip as a threat to the Center is its gloss (Commentary, R19b). The return to Peking in mid-June is cal.1965-06.china-leadership-11. The old id is released.
- cal.1965-06-26.china-leadership-12 held Mao's talk, which is cal.1965-06-26.china-leadership-6. The talk's content goes there by `add-words` (419–21) with a Check that Li has it as a talk with him alone. -12 keeps Li's memo, with `follows` on -6, and the "June 26 directive" as its gloss.
- cal.1965-06.china-leadership-10 (Group One sent to the countryside) is cal.1965-06.china-leadership-3, which had Li in "To check". It is dropped, with its ledger claim. -3 takes a cite (422–23), `add-words` for Xu Yefu and Zhou Fuming staying, their tags, and a Check for the end of June. Mao's choice of nurse is the new cal.1965-06.china-leadership-12.
- cal.1965-07.china-leadership-5 keeps the team's departure and Li's group at Shixi; the shed and the labelling are later and wait for a reader.

### Others

- cal.1960.china-leadership-122: place struck (the page gives none).
- "Names:" now comes before "Check:" in every new note, the order the brief sets. Names list only persons in the line (R21). Li Zhisui's tag is taken off lines that do not name him.
- `follows` links between plain-month or plain-year entries are refused by `check` and are not used; the order there is given by "See".

## What the merger must do

- Every "a duplicate of ...?" warning on this patch is to be kept: `./bib resolve ID --take keep` for each of the 59 ids the patch-check names. Each pair was read; none is the same event. The true duplicates were taken out of the patch before the merge (Room 118, Lin Biao's speech, the Federation, Taoyuan, the NPC report, the work meeting of Dec. 1964, Group One's orders).
- cal.1961.china-leadership-8 and cal.1961.china-leadership-24, both already in the tree, look like one event (the bugging found). Both now carry Li's pages. Whether to `combine` them is the session's call; the Check on -24 asks it.
- cal.1964-02.china-leadership-6 and cal.1962-01.china-leadership-2 and cal.1965-06.china-leadership-3 hold Li's book in "To check" and now take a cite of it. The `cite` op takes the card out of "To check:" (addops STYLE 1); confirm it after the merge.
- Part 1's patch (merged) cited p. 387 on cal.1962-01-30.china-leadership and p. 394 on cal.1962-08-06.china-leadership. This patch cites p. 387 on cal.1962-01-29.china-leadership (Lin Biao's speech, which Li puts after Mao's of Jan. 30) and adds nothing at Aug. 6. The Jan. 29 and Jan. 30 entries are the session's to reconcile.
- Part 1's -22 and -28 (the examination; Li tells Jiang Qing) are the start of the chain -33, -27, -34 here, all in the slot "Feb., late".
- `inbox/2026-12-09-li-zhisui-1c.yaml` (a reader on part 1's leftovers, pending) adds cal.1961-02.china-mao (Li urges the doctors to report frankly; they rewrite the report) at "Feb., after the 20th", and a cite and a Check on cal.1961-02.china-leadership-27. That Check says -27 holds four acts; it now holds one (the split above), so the Check is answered. 1c's entry belongs between -33 and -27 by the page, but sits in a later slot; the merger should put the four in one slot and order them.
- `inbox/2026-12-09-li-zhisui-3b.yaml` cites p. 6 on cal.1962-10.china-leadership-9 (Zhang Yufeng at Changsha), with a variant. Nothing to do here; it lands after this patch.
- The Chinese edition's Wang Jiaxiang and Ge Man readings are recorded above for a witness check (R41); the lines follow the English.

## Persons named with no name key, for sources/people.yaml at the merge

Each, once added, takes a `name:` tag and a place in "Names:" on the entries that name it in the line.

- He Zizhen (cal.1961.china-leadership-88, -89; cal.1961-08.china-leadership-18).
- Zhang Yufeng (cal.1962-10.china-leadership-9; cal.1963-05.china-leadership-9; cal.1965-02.china-leadership-7).
- Li Min, Mao's daughter by He Zizhen (cal.1962-01.china-leadership-14).
- Jia Tuofu 贾拓夫 and Bai Jian 白坚, characters from the Chinese edition, 383 (cal.1962-09.china-leadership-11).
- Ge Man 葛曼, characters from the Chinese edition, 382 (cal.1962.china-leadership-77).
- Liu Xiaoyan, nurse (cal.1965-06.china-leadership-12).
- Wang Shengrong (cal.1965-07.china-leadership-5).
- "Luo" (the confidential secretary) and "Liu" (the technician) are surnames only, and take no key.

## What waits for a Sonnet reader (pp. 353–430)

The reader passed these over for want of room, as "folded" into another entry, or as adding nothing. None is a ground R18 allows. Each goes to a Sonnet reader first, then to an Opus audit.

- p. 354, 1961: Jiang Qing tells Li he has changed.
- p. 356, about 1961: the Spring Lotus Chamber refurbished, with a bedroom off the dance floor; the Beijing Room of the Great Hall made Room 118; the dances twice a week.
- p. 358, about 1960–61: Mao's complaints of impotence end; his Daoist practices.
- p. 361: the companion of the Wuxi entry marries, in 1966.
- p. 374: Li watches *High Noon* with Zhu De, while Mao is at Foshan.
- pp. 399–400, May and late September 1963: on the train after the Hangzhou meetings Li questions the socialist education campaign with Wang Dongxing and Lin Ke; Lillian sent to a work team in late September 1963; Wang Dongxing gets the Central Bureau of Health to bring her back. (The reader left pp. 399–400 unentered for want of room.)
- p. 401, September 1962: Liu Shaoqi and Wang Guangmei greet Hartini Sukarno at the airport.
- p. 403, 1963: the government bans plays about ghosts (folded into the *Li Huiniang* entry by the reader; the calendar has the Ministry's report of March, cal.1963-03.china-leadership-5, not the ban).
- pp. 407–08, autumn 1962: Mao at the Xijiao guesthouse and the Jinjiang Club, Shanghai; Jiang Qing in the villa.
- p. 416, 1964: Li's family moves to Gongxian Lane; Mao's call at 3 a.m. and Li's bed in his office.
- p. 421, 1965: Tian Jiaying on Liu Shaoqi's succession, Wang Dongxing agreeing.
- p. 424, 1962: Jiang Qing, angry over Li Na, wants Li fired; Mao refuses.
- pp. 425–29, July 1965 on: Shixi brigade: the team in four groups and the storage shed; the film night; the peasant and the jacket; Wang Dongxing on the village's poverty; Li's suggestion on the landlord's sons, ignored; a villager's warning.

## Also waiting for a Sonnet reader: items the page dates only loosely

A loose date is no ground to pass an event over (R15, R15a, R50); these too go to a Sonnet reader, then to an Opus audit.

- p. 388: Hua Guofeng raised to run the Hunan secretariat after Zhou Xiaozhou's fall (taken out of cal.1962-01.china-leadership-12).
- p. 393: Wang Dongxing to Li: "The Chinese Communist party is united."
- pp. 359–62: the guards' incidents at night not already entered (cal.1960.china-leadership-122 and cal.1964.china-leadership-59 are entered); the guard at the Jinjiang Club.
- pp. 363–64: the infection among Mao's women companions and Mao's refusal of treatment.

## Under R0

- The reader's grounds "no room", "folded", "adds nothing" and "no day" were disregarded; the items are listed above for a reader.
- Li's own judgments of persons (pp. 353–55, his disillusion; his readings of Mao's motives on pp. 369, 387, 400, 419) are not events. Where they bear on an entry they are a gloss (cal.1965-05-29.china-leadership-12, cal.1965-06-26.china-leadership-12) or are struck.
