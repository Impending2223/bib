# Audit of run waiting-other-11 (Opus, Dec. 10, 2026)

Patch `inbox/2026-12-10-cuhk-waiting-other-11.yaml`, corrected in place. `patch-check`: 0 errors, 148 warnings. The warnings are "one event?" and "a duplicate of ...?" notices on the same thread and day, and polity-tag notices; they are settled under "For the merger". The patch now holds 95 new entries (13 of them subentries, `part_of` a sitting), 3 `cite`, 1 `add-words`, 1 `names`, 1 `check` and 2 `place-key`. The held op in `inbox/held/2026-12-10-cuhk-waiting-other-11-held.yaml` is unchanged; what the merger does with it is under "After the merges".

## What was read

- Every *Renmin ribao* page the patch cites, read again at cn.govopendata.com: Sept. 10, 1963, 3; Sept. 11, 1963, 1, 2, 3, 4, 5 and 6.
- The two tree entries the patch touches (`./bib show`), and the tree's entries of the same days and threads, for duplicates.
- Runs waiting-other-6, -7, -8, -9, -10 and -12 and the two ruling-77 patches, for the same days and the same events.
- The reader's note, its dating file, the held op, and the passed-over rows for September 1963.
- Rulings 77 (as amended Dec. 10), 114 (as amended Dec. 10), 156 and 172.

## Merge state of the other runs

- Run waiting-other-5 is already merged (`Merge 2026-12-10-cuhk-waiting-other-5`), as are runs 2, 3 and 4. Runs 6, 7, 8, 9, 10 and 12 are not merged.
- No op in this patch takes a `base:`. The only ops on existing entries are additive: a `cite`, an `add-words`, a `names` and a `check` on `cal.1963-09-10.china-leadership-2`, and two `cite`s on `cal.1963-09-09.vietnam`. None of runs 6 to 10 or 12 adds or edits either entry.
- No entry of this patch names an id that only runs 6 to 10 or 12 add. The links the reader took out for that reason are listed under "After the merges".

## Duplicates

- None. Every "a duplicate of ...?" warning names a distinct act. The tree entries named are other acts of the same day (Chen Yi's cables and receptions, the Kenya delegation, the Phnom Penh police chief, Lodge's and Bundy's cables, the Senate's test-ban debate, the Soviet border incident, Deng Xiaoping's talks with Balluku, Peng Zhen at the Korean reception, Gò Công). The entries of this patch they name are separate acts of one page: separate speeches, separate statements, separate visits.
- Runs 6 to 10 and 12 hold no entry for any event of this patch. Run 9's `cal.1963-09-08.china-foreign-15` (the Chinese delegation reaches Nicosia) and run 7's Laos entries of Sept. 9 and 10 (the shooting, Souphanouvong's cable, the Foreign Ministry spokesman) are other acts.

## Sittings (ruling 114 as amended)

- Rangoon, Sept. 9: `cal.1963-09-09.korea-8` is now the sitting alone (who met, where, when, who chaired). Its parts: "Deqin Bamao"'s speech (`cal.1963-09-09.korea-10`, new), the resolution (`cal.1963-09-09.korea-11`, new, after the speech in printed order), and the 28 parties' joint statement (`cal.1963-09-09.testing-4`, now `part_of` the sitting: the page says it was read at the meeting).
- Kunming, Hanoi, Tokyo and Peking University keep the reader's parents and parts. The order of the speeches is now in `follows`: Kunming's four in printed order, after the reception "before the meeting" (大会前); Hanoi's "Ma Dongshan" after Nguyễn Văn Hưởng (接着, "next", now in the line); Tokyo's two and Peking University's two in printed order.
- Pyongyang, Sept. 8: one entry, as ruling 114 says for a sitting with one speech reported. Choe Yong-gon's report was cut toward 100 words: the Seven-Year Plan's details, the list of struggles backed and the list of new diplomatic relations went; the figures, the demands on the United States and the camp, and the Koreans in Japan stayed.

## Other splits (R17: one act an entry)

- Vientiane: the Associated Press's "diplomatic observers" are a separate act from General "Benle"'s announcement (`cal.1963-09-09.laos-11`, new).
- Guangzhou: Xu Tingze's address to over 1,000 people and his forum with the Guangdong CPPCC heads, the generals who came over and Nationalist families (`cal.1963-09-09.china-army-6`, new).
- Tokyo: the celebrations in 46 prefectures (`cal.1963-09-09.korea-9`, new).
- Nicosia: the evening press conference that announced the agenda (`cal.1963-09-09.cyprus-2`, new, evening, after the afternoon meeting).
- Kunming: the NLF delegation's visits to schools, factories and sights (`cal.1963-09-10.china-foreign-5`, new) apart from its departure, which now follows its three By-dated acts.
- New Delhi: the weekly 《闪电报》's remark (`cal.1963-09-08.south-asia`, new) apart from the minister's statement in the Rajya Sabha.

## Errors corrected

- Cite form (ruling 156): every new entry's note now opens with the item's title in Pinyin, characters and English, after the true author where there is one (Commentator 本报评论员; Tôn Quang Phiệt; Shi Licheng; Zhou Erfu; "Zheng Fang"), then `[[w.renmin-ribao]]` and the linked page. The parentheticals that held the dateline and "Xinhua" were taken out (R26a); the dating file keeps them. A source the dispatch relays now stands in the line ("by Western agencies' reports", "by the Voice of Laos", "by the Liberation News Agency's report of Sept. 7", "by the Vietnam News Agency", "by the Indian Information Service", "by Vientiane sources", "by Xinhua's report").
- The four `cite` and `add-words` items on tree entries keep the card first (`[[w.renmin-ribao]], [Sept. 11, 1963, N](link)`), with no title and no parenthetical: `patch-check` refuses an item that does not open with the card.
- The Akahata article is now `cal.1963-09-10.japan-3`, `when: By Sept. 10`, `date: 1963-09-10`; "By Sept. 10" is out of the line (R15a). Its claim `cal.1963-09-11.japan` was dropped from the ledger.
- Zhou's lunch of Sept. 10: the page does not name Xihuating, so the cite is now `on:` the words "Zhou Enlai receives … its delegation."; the add-words gives Zhang Zhixiang's office; the four members of the delegation have rows and tags. The reader's Check said run waiting-other-9 cites Sept. 11, 1963, 4 for this entry; it does not, and that part of the Check is gone.
- Kennedy's NBC interview: the two cites keep their `on:` parts; the long parenthetical is gone.
- Livestock (Sept. 11, 1): "nineteen provinces and regions" is not on p. 1 (it is the Commentator's, on p. 2) and went; 母畜 is "female stock", not "mares", in the three livestock entries; the Commentator's piece is "it", not "he".
- Opera: the plays "long stopped ... staged again", the bad praised and the good neglected are the editor's note's words, now in the note's entry; the forums keep the conservative tendency the forum found. "A ban on crude handling" is now "opposing crude handling is no excuse for refusing reform".
- Xu Tingze: "on June 1" is not on the page and went; the entry points to `cal.1963-06-22.china-leadership-7`. His remark on the Overseas Chinese in Taiwan is placed at the Overseas Chinese new village, where the page puts it, and Chiang Kai-shek is tagged. The two scientists are named: Fan Gongju 樊恭矩 and Liu Xuegao 刘学高.
- Vientiane: Vongvichit "is now staying at" Souphanouvong's residence (现在住在), not "moves to" it. The rightists' communiqué lost "apparently prepared beforehand" and the paper's answer to it, which are Xinhua's comment (R19b). The plain-words pointer "the Laos entry of Sept. 9 (run other-7)" went from the note.
- Saigon: "paralyzed" is not quoted on the page; the quotation marks went. The NLF statement speaks of the Saigon army's and government's men, not "the puppet army".
- Kenyatta: "Prime Minister of self-governing Kenya" (肯尼亚自治政府总理). The "Made public" sentence now gives Xinhua, Sept. 10, and the paper's printing in full.
- Cuba: the Brasil mill is on the north coast of Camagüey Province, not in the city of Camagüey; `place` went, with `ok:fields-place`. Santiago's firing now has the page's clock times, 9 to 10:30 p.m. Havana time, as `time_range` 02:00Z to 03:30Z of Sept. 9 with no band. The communiqué's last sentence, that the aircraft reached neither target, is now in both entries with its words. The AP statement follows the raid ("a few hours after").
- Hanoi: "the Americans' and their servants' crimes".
- Tokyo: the guests "attend and give greetings" (出席...并致贺词); Gan Wenfang 甘文芳 is in the line.
- Nicosia: the session's chairman is elected "chairman of the session".
- Periodicals known only from characters are now written as quoted Pinyin with a Check: "Malaiya zhenyan" 《马来亚箴言》 (perhaps *Malayan Monitor*), "Shandian bao" 《闪电报》 (perhaps *Blitz*). *Harian Rakjat* 《人民日报》 stays, as the tree writes it; the words "the Indonesian Communist Party's" are not on the page and went.
- Korea: "Samjiyon" and "Sambang" were guesses for 三防; the line now writes "Sanfang" with a Check.
- Du Bois: the death entry lost the sentence on Xinhua's dispatch and gains "To check: [[w.renmin-ribao]], Aug. 29, 1963", the issue Zhou Erfu says carried it. His call of October 1962 names Shirley Graham, who opened the door. The September 1962 entry says "again", not "a second time" (the article also gives 1936 and 1959), and lost the house and the History Museum, which belong to the October call; it is placed in China, not Peking. `polity:gh` went from the article's entry, which does not name Ghana.
- "Zhong Wanrong" is Chinese and now plain roman; his Check went. The jail 诺冈 is "Nuogang", quoted, with a Check.
- The Vietnamese artist 郑房 is "Zheng Fang", quoted, with a Check; "Trịnh Phòng" was a reading from the characters. The image is "a picture", as the page captions it, not "a woodcut".

## Names (rulings 77 and 172)

- Rows added to `sources/people.yaml`: han-dezhu, ma-dongshan, li-tingtan, fan-yuchun, deqin-bamao, lisalidisi, wu-dingmao, benle, kabuya, sha-a, zheng-fang, pan-wenzhang, fan-hong, ruan-shibiyu, yan-wenyong (each a quoted Pinyin name with its characters), and gan-wenfang, fan-gongju, liu-xuegao, fei-kuangli and shirley-graham (plain names). Each person is tagged and named in the entries that name him.
- The five Japanese rows the reader added (akamatsu-isamu, hatanaka-masaharu, takeuchi-shichiro, iwama-masao, fuwa-tetsuzo) now hold quoted Pinyin names, changed by the second ruling-77 pass. Their keys stay, as that pass kept every key; `register_problems` accepts a quoted name under an older key. The lines already wrote the quoted Pinyin; the `Names:` sentences still gave the Japanese readings, and now give the Pinyin (Yeban, Chisong Yong, Tianzhong Zhengchun, Zhunei Qilang, Yanjian Zhengnan, Bupo Zhesan), as that pass does.
- Every person in a line now has a row. No one is left without a name key.

## Defaults taken (for `notes/minor-rulings.md`; the owner may overrule)

- A periodical known only from characters takes quoted Pinyin and a Check, as a person does under ruling 77 ("Malaiya zhenyan", "Shandian bao"). Where it applies: this patch.
- A part of a sitting whose order the page shows only by printing follows the part printed before it ("the printed order alone"), as run waiting-other-7's audit did.
- Xu Tingze's week of visits at Guangzhou stays one entry (the Shamian quarter, the new village, Jinan University): the page gives no day for any of them, and they are one tour. Where it applies: `cal.1963-09-09.china-army-2`.
- The four Peking colleges' evenings for the Korean anniversary stay one entry, as run waiting-other-7's audit kept its four cities.

## For the merger

- Merge runs waiting-other-7 and -9 before this patch; nothing here fails without them, but the links below can only be made once they are in.
- Every "a duplicate of ...?" warning: `--take keep`. None is a true duplicate.
- The "one event?" notices are the same pairs: keep.

## After the merges

- After run waiting-other-7 merges, add "See [[cal.1963-09-09.laos]]" to the notes of `cal.1963-09-09.laos-3` through `cal.1963-09-09.laos-11` and of `cal.1963-09-10.laos-2` and `cal.1963-09-10.laos-4`, and "See [[cal.1963-09-10.laos]]" to `cal.1963-09-10.laos-3` (Liu Chun's call, on the same concern the spokesman voiced).
- After run waiting-other-9 merges, add "See [[cal.1963-09-08.china-foreign-15]]" to the notes of `cal.1963-09-09.cyprus` and `cal.1963-09-09.cyprus-2`.
- The held op (`inbox/held/2026-12-10-cuhk-waiting-other-11-held.yaml`): an `add-words` on run 7's `cal.1963-09-09.laos`, after the end of the line, from Sept. 11, 1963, 1. The page bears it out: United Press International's report of the 9th from Vientiane that armed rightist troops with tank support filled the streets, surrounded the Front's headquarters and held the crossroads outside it, and a reliable source's word that they would try to disarm the Front's troops and that "if they resist, anything can happen." After run 7 merges, the merger applies it as written with `./bib merge --auto inbox/held/2026-12-10-cuhk-waiting-other-11-held.yaml`. If run 7's line has changed so that "after: end" no longer reads, the merger puts the words at the end of the line by hand with the same item.

## Works with no card

- None. Every cite is `[[w.renmin-ribao]]`.

## Waiting for a Sonnet reader

- Sept. 10, 1963, p. 3, items run waiting-other-7's audit left waiting and no run has entered: the shooting of Mohamed Khemisti in April 1963 and his death in early May; the Chinese Table Tennis Association's statement of Aug. 27, 1963; the ITTF congress at Prague, Apr. 29, 1963.
- Sept. 11, 1963, p. 4: Kennedy's remarks of Sept. 9 as the paper gives them beyond the line's two parts (his worry that the repression of the Buddhists makes the situation worse, above all at Saigon; that the United States will not withdraw); for a reader of the Public Papers' transcript (R33b).
- Sept. 11, 1963, p. 5: the events the "Malaiya zhenyan" article dates (Khrushchev's statement of Sept. 3, 1961; the Soviet notice to China of Aug. 25, 1962; the American and British draft treaties of Aug. 27, 1962; the American–Canadian agreement on nuclear warheads of Aug. 16, 1963), to be cited under the tree's entries where they exist and entered where they do not; the anti-American demonstration of Sept. 1, 1963, which the Akahata editorial puts at 230,000; the Defense Department's plan of Aug. 24, 1963 for more underground tests, which the JCP letter names; the Indian–Soviet long-term trade agreement of 1963 and the Indian exhibition at Moscow.
- Sept. 11, 1963, p. 5: the meeting of the people of Yunnan and Kunming in support of South Vietnam, which the NLF delegation attended; no run has entered it. Its own report is in an earlier issue.
- Sept. 11, 1963, p. 6, Zhou Erfu's article: Du Bois's operation of early 1962; his illness of Aug. 25–26, 1963; Shirley Graham's protest against "two Chinas" at the All-African People's Conference at Accra; his visits to China of 1936 and February 1959.
- The reader's own list of issues not reached (its note, "Where the next reader starts"): Sept. 29, 1963, whole, then Sept. 30, Oct. 2–3, Dec. 17–19 with Dec. 20, p. 3, then Mar. 12–13, Apr. 19, the CPPCC May Day meeting, May 11, June 13 p. 3, July 15, Sept. 29–Oct. 3, Nov. 15–18 and Dec. 21, 1964.
