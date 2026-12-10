# Audit of run waiting-other-3 (Opus, Dec. 10, 2026)

Patch `inbox/2026-12-10-cuhk-waiting-other-3.yaml`, corrected in place. `patch-check`: 0 errors. The warnings are of the kinds listed under "For the merger". The patch now holds 36 new entries, 17 `add-words`, 13 `cite`, 12 `edit`, 12 `names`, 9 `follows` and 7 `check`. Ledger: five new ids claimed (`cal.1964-06-11.china-mao`, `cal.1964-06.china-organization-2`, `cal.1964-06.china-organization-3`, `cal.1964-10-30.china-foreign`, `cal.1964-10-30.china-afro-asian-2`); two claims released (`cal.1964-01-02.china-foreign`, `cal.1964-10-30.china-afro-asian`). The dating TSV, `notes/nyt/dating-2026-12-10-cuhk-waiting-other-3.tsv`, was rewritten: one row for each entry the patch adds or touches, and each time-word cell holds only the paper's words and the page.

## What was read

- Every *Renmin ribao* page the patch cites, read again at cn.govopendata.com: Dec. 20, 1963, 3; Jan. 3, 1964, 1 and 3; Jan. 9, 1964, 1; June 14, 1964, 1; June 15, 1964, 3; July 7, 1964, 1 and 2, where the paper reports the Youth League congress; Nov. 1, 1964, 1, 2 and 3. Pages 1 to 6 of June 15, 1964 were read to find the museum visit. Every article the patch enters or cites was checked against its op.
- The tree's entries the patch touches (`./bib show`), and the tree's entries of the same days, to look for duplicates.
- The day order of the touched days (`tools/times/day_order.py`), read together with the patch's new entries.
- No page or record the reader did not read was read to settle anything.

## The two disagreements

- **Jan. 8, 1964: how many conferences.** The paper says Mao received the delegates of eight national conferences meeting in Peking. Yang Shangkun's diary names five. Peng Zhen's chronology, in its own note, lists seven. The patch keeps the paper's eight in the line and the Check, which now gives all three counts. The reader's wording of two conferences was wrong and is corrected: "Public Security Forces", not "People's Armed Police"; "workers' spare-time education", not "vocational education". The paper reported the reception the next day, so "Made public: 2001" is taken out of the note. The paper's time words, 今天下午 (Jan. 9, 1964, 1), are added by an `edit`.
- **Jan. 2, 1964: afternoon or evening.** Xinhua's dispatch on page 1 says the Cuban embassy's reception was held 今晚, this evening. The ambassador's speech, printed on page 3, says 今天下午, this afternoon, but in the same speech it greets "tonight's" reception. The tree's entry keeps the evening, with a Check that names both readings.
- The reader made the ambassador's speech a new entry and set it after the reception. Ruling 114 says a single sitting is not split by speaker. The speech was given at the reception, so the new entry is dropped and its words go into the reception's line as `add-words`, with the page. The guests the paper names are added the same way. Chen Yi was in Albania that day; he is not named.

## Month-dated entries

- **Tan Zhenlin, Lu Dingyi and Bo Yibo's reports to the Youth League congress.** The paper names the three reports together and says only that they were given 大会期间, during the congress. It names no day for any of them, and each is entered under the month. So the month stays. Each report is one act, and the reader had all three in one entry. They are now three entries, `cal.1964-06.china-organization`, `-2` and `-3`, each with a Check for the day.
- **The greetings to the congress** (`cal.1964-06.china-organization-4`). The paper says the trade unions, the women's federation and other bodies sent greetings during the congress, and the item is entered under the month, the paper naming no day. It is kept as one entry, since the paper reports them as one item. This is a default, recorded below.

## The time words

The form is the one run 2's audit set. Each existing entry the paper times takes an `edit` with its `base` that sets `n` with a "The words:" sentence before "Names:". Where the paper gives an hour or a part of the day the entry lacks, the same edit sets the time. Each such edit stands before the additive ops on its entry, so it applies first. These edits are the nine "sets only n" warnings.

- June 11, 1964, the congress opening: 六月十一日下午四时 (July 7, 1964, 1). The time is now 4 p.m. Yang Shangkun's diary has 3 to 4 p.m. A Check names both.
- Oct. 29, 1964, Zambia (`cal.1964-10-29.china`): 二十九日下午, the afternoon, at Lusaka.
- Oct. 31, 1964: the king at the railway station (今天上午), the luncheon (午宴), Liu's talks (今天下午), the Algerian reception (今天下午), Ben Bella's reception of the delegation (今天上午), and the wreaths at Algiers (今天中午).
- "The words" cells that held no words of time (今天设宴, 今天举行) were taken out of the TSV and the notes.

## Duplicates and one act per entry (R17)

- **Struck as a duplicate:** the reader's `cal.1964-10-30.china-afro-asian`, Chen Yi's cables sent on the way to Algeria. The tree already has them as `cal.1964-10-30.china-leadership-13`. The paper's page is added there as a `cite`.
- **Split:** the June 11 reception and photograph of the congress delegates by Mao and the other leaders, before the opening, is a new entry, `cal.1964-06-11.china-mao`. The opening at 4 p.m. follows it.
- **Split:** Chen Yi's stop at Karachi early on Oct. 30 (landing, met by Bhutto and others) is a new entry, `cal.1964-10-30.china-foreign`. The talks with Bhutto, already in the tree as `-12`, follow it.
- **Split:** Chen Yi's talk with Hadj Ben Alla at the People's Palace in Algiers is a new entry, `cal.1964-10-30.china-afro-asian-2`. It follows the arrival at the airport (`-7`). The reader had put it in the arrival's line.
- **Kept as one, a default:** Luo Ruiqing's meeting with the Laotian minister of health on Dec. 19, 1963, and his banquet for him. The paper reports them in one item with one list of those present.
- Every same-day warning was checked. None is a duplicate.

## Errors of fact corrected (R59)

- The visit of the Vietnamese army troupe to the Military Museum on June 14, 1964 is reported on June 15, 1964, page 3, not page 2. The cite is corrected, and its "See" points to the banquet of June 13.
- The congress opening: the reader wrote "Politburo members including Kang Sheng, Bo Yibo, Luo". The page names twenty-five leaders on the rostrum and Liu Xiyuan's opening speech, and gives 2,396 delegates and 927 observers. The line now says that.
- Hu Yaobang's report: the page is 1, with the title and the five parts on page 2. The paper says it was given after the opening ceremony (开幕式后). The made-up time range is dropped; the report follows the opening.
- The congress's close: the votes are dated June 29 only by the word 最后, at the end. A Check says so.
- Ben Bella's reception of the delegation: the reader wrote that Chen Yi presented the delegation's members. The page does not say that. It says Ben Bella received the members, names four Algerian officials there, and tells of the gifts and that he saw them to the door. The line now says that.
- The wreaths at Algiers: the cemetery and the officials with the delegation are now as the page gives them.
- The Algerian reception at Peking, Oct. 31: the place, the guests and both speeches are added from pages 1 and 2. The guests include Liu Shaoqi, He Long and the Afghan court minister.
- The Peking opera evening of Oct. 31: the tree's Check asked whether 中阿友协 was the China–Afghanistan or the China–Algeria association. The page gives the full name, 中国阿富汗友好协会. The `edit` settles that Check. Zhang Xiruo is added to those present.
- The Algiers arrival: Hu Binfu is a senior colonel, not a colonel. Boumédiène's name is spelled as in the tree.
- "Made public" is taken out of three entries, because the paper reported each act the next day: Jan. 8, 1964 (2001), Oct. 31, 1964, Liu's talks (1993), and Oct. 30, 1964, the Karachi talks (1995). The three entries still carry the tags `vis:only:prc`, `vis:only:prc+af` and `vis:only:prc+pk`. The session should check whether those tags still hold.
- Names: Pino Santos is 皮诺·桑托斯, not 桑托斯 alone. The queen is Humaira, not Homaira. 罗查 is Raza, the Pakistani ambassador, who has a key. 坎京·苏万拉西 is Khamking Souvanlasy, the Laotian ambassador, who has a key.
- Foreign names the paper gives only in characters, and that the reader put in italics, are now in quoted pinyin, with a Check (R59.5). Examples: "Hadamu" 哈达姆, "Muhanmodi Saiyide", "Ajia Xiaxi" 阿加·夏希.
- The reader's `follows` from `cal.1964-10-31.china-economy-3` to `-2` had no ground on the page, and is taken out.

## Day order

- Oct. 31, 1964: the king's visit to the railway station now follows his visit to the Museum of the Revolution (`cal.1964-10-31.china-foreign-4`). The page reports them in that order, one after the other (先后).
- June 13, 1964: the reception of the Vietnamese troupe by He Long and Luo Ruiqing came before the banquet (宴会前), and the arts evening after it. Both are ordered by `follows`.
- Oct. 31, 1964, for the session: the tree sets the Algerian reception (`cal.1964-10-31.china-leadership-7`) after Zhou's talk with Edgar Snow at 6 p.m., on the printed order of the Zhou chronology alone. The paper says the reception was in the afternoon. Both hold only if the reception ran past six. The patch does not change that order.
- June 29, 1964: the tree has the congress's evening gathering at the gymnasium, 8 to 11 p.m. (`cal.1964-06-29.china-leadership-6`). The paper gives no hour for the close, so no `follows` is set between them.
- Jan. 8, 1964: the tree's entry says Mao is photographed with the members of five conferences, from Yang's diary. The paper's eight is in the patch's added words and in the Check.
- `day_order.py` was run for Dec. 1963 and Jan., June and Oct. 1964. Nothing else in those days needed a new order. `leaveouts.py` was run. The lines `leaveouts.py` printed from the reader's note are items the reader did not read. They are listed below as waiting for a Sonnet reader.

## Defaults taken (for `notes/minor-rulings.md`)

- The greetings to the Youth League congress from several bodies are one entry, since the paper reports them as one item, and it is entered under the month.
- Luo Ruiqing's meeting and banquet for the Laotian minister of health, Dec. 19, 1963, are one entry, since the paper gives one item and one list of those present.
- Zhang Wei 张维, the scientist at Douglas Jay's banquet, is left untagged (`ok:name-untagged`). The key `zhang-wei` is another man.

## For the merger

- Merge order: this patch alone. Run 2 (`inbox/2026-12-10-cuhk-waiting-other-2.yaml`) is merged. No other patch in `inbox/` touches this patch's entries. The run waiting-other-4 adds to Oct. 24, 1964, a day this patch only points to.
- Bases (the `edit` ops, read from `./bib show` after run 2's merge): 1964-06-11-3 298e2fb7; 1964-01-08-7 a1620503; 1964-01-02-6 b8076805; 1964-10-31-7 2672131b; 1964-10-30-12 72f1b994; 1964-10-31-18 718ad9ce; 1964-10-31-19 966ad741; 1964-10-29 (china) 1f2f35bd; 1964-10-31-6 e9c372c8; 1964-10-31-5 7ad5ccf7; 1964-10-31-4 aa8aa3db; 1964-10-31-8 36eda53a. All ids are `cal.<date>.china-leadership-N`, except 1964-10-29, which is `cal.1964-10-29.china`.
- Same-day warnings: `--take keep` for every one. None is a duplicate.
- The nine "sets only n" warnings are the time-word edits. They are meant.

## Persons with no name key (for `sources/people.yaml`)

All are polity prc unless named otherwise. The characters are the paper's.

- Tian Geng 田耕; Nan Hanchen 南汉宸; Wang Zhaohua 王照华; Zhang Xiruo 张奚若; Li Dequan 李德全.
- Cao Keqiang 曹克强; Ge Buhai 葛步海; Chen Zhongjing 陈忠经; Li Yingji 李应吉; Hao Ting 郝汀.
- Li Yimang 李一氓; Liu Shaowen 刘少文; Liu Xiwen 刘希文; Zhang Tiesheng 张铁生; Xie Li 谢黎; Zhang Huadong 张化东.
- Wang Ruojie 王若杰, ambassador to Yemen; Chen Zhifang 陈志方, ambassador to Uganda.
- Zhang Wei 张维, the scientist. He needs his own key, with `apart:` from `zhang-wei`.
- Douglas Jay 道格拉斯·贾埃, Britain.
- Saionji Kinkazu, Japan.
- Mohammad Shoaib Miskinyar, Afghanistan.
- The reader listed Ben Bella, Bouteflika, Swaran Singh, Faisal and Bhutto as having no key. All five have keys, and the patch tags them.

## Works with no card

- None. The patch cites only `w.renmin-ribao`, and the Zhou, Liu, Chen Yi and Yang Shangkun works already in the tree's entries.

## Waiting for a Sonnet reader

Items on the pages this patch cites that no op enters. Check the tree first with `./bib ledger find`. Each waits for a Sonnet reader, then an Opus audit.

- Dec. 18 and 19, 1963 (Dec. 20, 1963, 3): the commentary by 本报评论员 against the "new provocation"; Aidit's call on the Seventh Fleet; Sihanouk's three terms (Dec. 18); Johnson and Taylor on the Seventh Fleet; the US Senate and the Peace Corps; the article on the State Department and the Sino-Soviet dispute; the Korean thermal-power study group arrives; the Polish workers' dance troupe leaves; the Norwegian ambassador leaves (Dec. 19, morning); Nan Hanchen reaches Mali (Dec. 18, evening); the contract of the technical import corporation with SNAM for a refinery; the article on the Johnson administration's economic troubles.
- Dec. 31, 1963 to Jan. 2, 1964 (Jan. 3, 1964, 1 and 3): Zhou's talks with Hoxha and Shehu; Liu receives the Albanian health delegation (Jan. 2, afternoon); Zhu De receives the Japanese jurists (Jan. 2, afternoon; the tree's `cal.1964-01-02.china-leadership-9` has no time and no cite of the paper); Zhou's cables while flying over Algeria, Tunisia and Italy (Dec. 31); Zhou and Chen Yi receive the embassy staff at Tirana (Jan. 1); Zhou's New Year's Eve at Tirana; Zhou's wreath at Tirana (Jan. 1); Nie Rongzhen and Lin Feng receive Albanian guests (Jan. 2).
- Jan. 7 and 8, 1964 (Jan. 9, 1964, 1): the Albanian banquet for Zhou; Zhou and Chen Yi leave for Tunisia; the talks go on; the visits at Vlorë (Jan. 7); Korean men save a Chinese girl. The close of the industry conference on Jan. 7, which the reader did not find, waits too.
- June 13, 1964 (June 14, 1964, 1): the Chinese government's statement of protest; Chen Yi's letter to the Geneva co-chairmen; the arts evening for Kawawa; Souphanouvong's cable; Grippa leaves, seen off by Deng and Kang Sheng; Gao Yunpeng's funeral; Peng Zhen meets the PKI delegation and gives it a banquet. The list of generals and officials at the Defense Ministry's banquet, which the tree's entry lacks.
- June 14, 1964 (June 15, 1964, 3): Peng Zhen's and Kawawa's speeches at the rally; Kawawa and Zhou at the Summer Palace; the editorial on the China–Yemen treaty, 中也友好关系的历史性文件; the greetings to the second Asian economic seminar; the third session of the China–Mongolia boundary commission (Apr. 2 to June 14); the British mining exhibition closes; foreign guests leave.
- July 7, 1964, 1: the article on the Nanliu brigade, for the reader to judge under R26b.
- Oct. 27 to 30, 1964 (Nov. 1, 1964, 1): the send-off at Kunming on the evening of Oct. 29, with its names (the tree's `cal.1964-10-29.china-leadership-16`); the youth delegation reaches Algiers (Oct. 30); Chen Yu reaches Algiers (Oct. 29, evening); Kaunda receives He Ying (Oct. 27).
- Nov. 1, 1964, 2: the article "武装斗争——通向民族解放的道路" (whether it is an editorial); the text of Chen Yi's written statement at the Algiers airport, which the tree's `-7` gives from the chronology and could cite.
- Oct. 29, 1964 (Nov. 1, 1964, 3): Ambassador Zhang Haifeng's film reception in the German Democratic Republic, and Kurt Bork's farewell banquet.
- The reader's own list of items not read stays as it is, with the eleven items appended at its end, the May 8 or 9 variant on `cal.1964-05-08.china-leadership-8`, and the lines `leaveouts.py` printed from the reader's note (lines 11, 25, 34, 36 and 38).
