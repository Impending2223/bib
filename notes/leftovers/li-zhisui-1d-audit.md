# Audit of Li Zhisui, part 1d (the pages the 1b audit left waiting), Dec. 9, 2026

The audit of `inbox/2026-12-09-li-zhisui-1d.yaml` and of the reader's sections "Reader 1d" and "Passed over (Reader 1d)" in the book's check file. Opus auditor; brief `notes/briefs/li-zhisui-audit.md`. The pages are the ones `li-zhisui-1b-audit.md` left waiting: English pp. 354–64, 374, 388, 393, 399–401, 403, 407–08, 416, 421, 424–29; Chinese pp. 342–48, 387, 389, 392–93, 401–02, 410–14. Part 1c's audit (pp. 331–353) ran at the same time; I kept to 1d's pages.

## What I checked

- The English edition, every page above, from its text layer (the PDF page is the printed page plus 36 up to p. 368, plus 52 after the plates). Pp. 423–25 and 433–34 were read too, for the dates of the Shixi stay.
- The Chinese edition, every page above, as page images, with p. 339 for the Jiang Qing entry.
- Every op of the patch against the pages: dates, `at`, times, places, words, names and tags, cites and their pinpoints and `on:`, Checks, `follows`, and "Made public: 1994."
- Each new entry against the calendar's entries of the same month or year, and against part 1b and part 1c as merged, for duplicates.
- The one "Passed over" row against R18 and R50, and every page for events neither entered nor listed.
- `./bib patch-check` on the corrected patch: 0 errors, 100 warnings. Every warning is a same-month or same-year notice ("one event?", "a duplicate of ...?") or a polity tag notice. Every flagged pair was read.

## What I changed, and why

The patch now holds 51 new entries (46 less 4 taken out, plus 9 new) and 20 additive ops. The ledger claims match: I released `cal.1961.china-mao-9`, `cal.1960.china-mao-15`, `-16` and `-17`, and claimed `cal.1961.china-mao-22` to `-27`, `cal.1963-09.china-four-cleanups-3`, `cal.1964.china-mao-5` and `-6`.

### A duplicate taken out

- `cal.1961.china-mao-9` (Room 118 of the Great Hall, English 356) restated part 1c's `cal.1961.china-mao-6`. I took it out. Two `cite` ops now add English 356 and Chinese 342 to 1c's entry, on its sentence about Room 118. The line's other sentence, that the room's furnishings surpass the Kremlin's, was Li's own comparison, not an event.

### The Jinjiang Hotel quarrel and the Railway Corps woman (English 360–62; Chinese 342–47)

- Dating. Li gives no year. He tells the story before his account of the Wuxi visit of December 1961, and the Chinese edition, 344, has Mao close in 1961 to the woman clerk who came on this Shanghai stay. So every entry of the chain is now "1961, before Dec.", `at: before 1961-12`. The reader's repeated Check said the Chinese edition places the stay in 1961; it says only that Mao was close to the clerk in 1961. I rewrote the Check to say what the page says.
- `follows` fields now link the chain, since all its entries share one date and one `at`: `-12`, `-13`, `-14`, `-22`, `-15`, `-23`, then `-16`, `-17`, `-18`.
- `cal.1961.china-mao-13`: the line held two acts (Li tells the guard to be discreet; Mao calls the guard in to witness). The second moved to `-14`.
- `cal.1961.china-mao-14`: now the guard called in, Wang Dongxing brought in, Mao's order for a staff meeting, and the woman's threat: one scene in one room (ruling 114). "Wang, fearing his efforts to protect Mao's name will fail" was Li's reading of Wang's mind; struck. Wang's request to Li is a separate act and is now `cal.1961.china-mao-22` (English 361; Chinese 346, where Wang proposes that Li talk to her first).
- `cal.1961.china-mao-15`: now Li's talk with the woman alone. The staff meeting itself, where she criticizes herself (in tears, Chinese 346) and Mao accepts it and still will not let her marry, is a separate act and is now `cal.1961.china-mao-23`.
- `cal.1966.china-mao-11`: "Mao turns to another young woman" was struck. On p. 361 that turn comes "after that," that is, after the 1961 episode, and it is `cal.1961.china-mao-16`. The entry now has only her marriage, `when` "1966, after the Cultural Revolution began", `at: after 1966-05-16`.
- `cal.1961.china-mao-16`: cut to the first night. That she later moved in whenever Jiang Qing was away and traveled with Mao is a separate matter; it is listed below as waiting. Chinese 342 (the troupe's name) added to the cite. Tagged `ok:fields-place`, since Hangzhou is named only as where Jiang Qing was.
- `cal.1961.china-mao-17`: says now that she travels with Mao, so the line reads without the cut words.

### The infection (English 363–64; Chinese 348–49)

- The reader dated these 1960 from the Chinese edition's "since 1960," which is said of Mao's license in general, not of the infection. The Chinese edition, 348, names the infected woman as "that woman of the troupe," the Railway Corps woman of 1961, and both editions tell it after the Wuxi visit of December 1961. The entries are now 1961, with new ids: `cal.1961.china-mao-24` (the infection and treatment), `-25` (Mao refuses to stop or to wash; one talk, Chinese 349), `-26` and `-27`.
- The old third entry held two acts: Li's request to the guesthouse staff, which they took for an insult (Chinese 349: too much trouble, and the Chairman's rooms always clean), and his orders to Group One's own staff. They are now `-26` and `-27`.
- `cal.1960.china-mao-18` (Wang Dongxing on Mao's fear of death) stays 1960, since the Chinese edition sets it with the "since 1960" passage. Its Check now says that the English, 363, tells it after the Wuxi visit of December 1961.

### Other entries

- `cal.1961.china-mao-11` (English 358): the parenthetical "his note cites Wile, *Art of the Bedchamber*" was struck. It is the book's explanatory footnote, not a witness to the event.
- `cal.1961-02.china-mao-3` (*High Noon* with Zhu De, English 374; Chinese 360): `follows: cal.1961-02.china-leadership-31`, the Foshan visit it took place during; same date and `at`.
- `cal.1962.china-organization` (Hua Guofeng, English 388; Chinese 375): "Mao likes what he does there" was struck, with Mao's name and tag. It is Li's summary, not an act.
- `cal.1962.china-mao` (Wang: the party is united, English 393; Chinese 379): reworded so that Li tells Wang his suspicion and Wang answers, one talk. The Check now gives both sides: the talk closes Li's chapter on the first half of 1962, before Mao's attack of the summer, 394, but it follows his account of the attacks on Lin Ke, which the page before carries to 1964.
- `cal.1963-05.china-four-cleanups-3` (the train, English 399; Chinese 384): "to Peking" was struck (the page does not say where the train went); "check the communes' books" became "look into the communes' economic and financial affairs," as the page has it; made one line of Li's words. Tagged `ok:fields-place`, since Hangzhou is named only for the meetings.
- Lillian (English 399–400; Chinese 385): `cal.1963-09.china-four-cleanups-2` held two acts. It is now Li's complaint to Wang, and the new `cal.1963-09.china-four-cleanups-3` is the Central Bureau of Health's word to her superior (a joint letter with Wang, by the Chinese edition) and her return. Both are now "Sept., late", `at: before 1963-09-21`, the same as her departure, so the order is in `follows` fields: departure, complaint, letter.
- `cal.1962.china-mao-2` and `-3` (Xijiao and the Jinjiang Club, English 407–08; Chinese 393): the Check pointed to an entry that has Mao in Changsha, not in Peking. It now says the calendar has Mao leave Peking on Dec. 9 and in Shanghai on Dec. 22, 1962. The `ok:fields-time` tags came off `-2`, which names no hour.
- `cal.1964.china-mao-3` (English 416; Chinese 402) held three acts. It is now Mao's call at three in the morning; `cal.1964.china-mao-5` is his remark to Li the next day; `cal.1964.china-mao-6` is Li's bed in his Zhongnanhai office. They are plain-year entries, so the order is in "The order:" sentences, not fields.
- Shixi (English 425–29; Chinese 410–14): the repeated Check said Li gives the stay "to the year's end." It now says what the pages say: the team is in Qianshan county from July 1965 (423–25) and still there at the end of December (433–34). Double spaces and doubled "See" were mended in `-2`, `-11` and `-12`. `-12` follows `-11` by field (same date and `at`). `-9`'s Check adds that the Chinese edition, 413, has the team look over the bookkeeper's accounts, a muddle no one could read, where the English, 427, says no books were kept.

### Additive ops

- `cal.1962-09-23.china-leadership-5` (Hartini Sukarno's arrival): the Check put "the day the Tenth Plenum closed" in the Chinese edition; it is the English, 401. Rewritten.
- `cal.1961-02.china-leadership-7` (the militia poem): the add-words held two acts. It now says only that Mao wrote the poem on the back of a woman clerk's photograph (Chinese 344). Her wish to publish it and Mao's refusal are listed below as waiting.
- `cal.1961-12.china-leadership-19` (Wuxi): the place of the banquet, the Plum Garden on an island in Lake Tai (Chinese 347), was a Check; it is now add-words, since the source states it.
- `cal.1961-12.china-leadership-5`: the Check is cut to what Chinese 348 says of December 1961; the clause on the summer of 1962 is another time.
- `cal.1962-01.china-leadership-13`: the Chinese pinpoint is now 410–11.
- `cal.1965-07.china-leadership-5`: the add-words now says Zhang Zhenhe and the county secretary join "Li's and Wang Shengrong's group," as English 425 has it.
- Checked and kept: the cites and Checks on `cal.1962-09-23.china-leadership-6` and `cal.1962-09-29.china-leadership` (Chinese 387), and on `cal.1962-01.china-leadership-14`.

### Kept as the reader wrote them

`cal.1961-02.china-mao-2` (Chinese 339 checked), `cal.1961.china-mao-7`, `-8`, `-10`, `-12`, `-18`, `cal.1963.china-four-cleanups`, `cal.1963-09.china-four-cleanups`, `cal.1961-08.china-opera` and `cal.1963-03.china-opera` (against Chinese 389 and 392 n.1), `cal.1964.china-mao-2`, `cal.1964.china-liu` (Chinese 407), `cal.1962-01.china-mao` and `-2` (not in Chinese 410–11, as their Checks say), and the Shixi entries other than the mends above.

## What the merger must do

- Every "a duplicate of ...?" warning on this patch is a distinct event: take `--take keep` on each. The pairs read include `cal.1962.china-organization` with `cal.1962.china-leadership-24`; `cal.1963-03.china-opera` with `cal.1963-03.china-leadership-5` (the Ministry's report, not the Central Committee's instruction); `cal.1963-05.china-four-cleanups-3` with the May 1963 entries; `cal.1963-09.china-four-cleanups` with `cal.1963-09.china-leadership-3`; `cal.1964.china-liu` with `cal.1964.china-leadership-23`; and `cal.1962-01.china-mao` and `-2` with `cal.1962-01.china-leadership-13` and `-14`.
- Nothing to combine. The one true duplicate (Room 118) is gone from the patch.
- Add to `sources/people.yaml` the persons below, then tag them.

## Persons with no name key

- Liao Mosha 廖沫沙 (in `sources/name-order.yaml` only): `cal.1961-08.china-opera`, `cal.1963-03.china-opera`.
- Li Min 李敏, Mao's daughter: `cal.1962-01.china-mao-2`.
- Wang Shengrong 王生榮, deputy director of the Central Bureau of Guards: `cal.1965-07.china-four-cleanups-4`, and the add-words on `cal.1965-07.china-leadership-5`.
- Zhang Zhenhe 張鎮和, a public-security official of Shangrao prefecture: the add-words on `cal.1965-07.china-leadership-5`.
- Lillian, Li Zhisui's wife (嫻 in the Chinese edition; her full Chinese name is not on these pages): `cal.1963.china-four-cleanups`, `cal.1963-09.china-four-cleanups`, `-2`, `-3`.

## Waiting for a Sonnet reader (then an Opus audit)

- English 359 (Chinese 344): the young guard who fondles one of Mao's women in the duty office; she runs to Mao; Mao calls Wang Dongxing and orders the guard's pistol taken and the guard jailed; Wang takes the gun but sends him to a public security bureau in a coastal town (Chinese 344: out of Peking two days later). The reader passed it over as "a lead (R50)" for want of a year. R50 makes a loosely dated event an entry, and R18 does not take it out: these are Mao's and Wang's acts and Mao's private conduct. Date it from its place: it sits in the chapter on 1961, after the 1960 and 1964 asides of the same page and just before the 1961 Shanghai stay, in both editions. Enter it as "1961" with "Check: the year", one act to an entry.
- Chinese 344: the clerk wants the militia poem published, and Mao stops her (1961, after February).
- English 361 (Chinese 346): the Railway Corps woman moves into Group One's quarters whenever Jiang Qing is away, and travels with Mao (1961, before December).
- English 362: the Railway Corps woman brings Mao to meet her relatives (1961, before December).
- English 354 (Chinese 339): Li writes the Shanghai Psychiatric Hospital that Su Zonghua is innocent and gets no reply; Su kills himself in jail. The calendar has his imprisonment and his letters to Li (`cal.1966.china-mao-4`) but not these.
- English 401 (Chinese 387): *Renmin ribao*, Sept. 30, 1962, prints the photograph of Mao, Jiang Qing and Hartini Sukarno, Jiang Qing's first published photograph, Zhou Enlai half seen behind. No Sept. 30 entry holds it.
- English 408: Zhang Yufeng tells Mao of her parents, and Mao at first suspects her of being a Japanese spy (after October 1962).
- English 363: when the Cultural Revolution began, some of the women Mao had cast aside used their tie to him to take power (1966, after May 16). For the reader to read and enter as the page allows.
- English 357 names the mango worship of the Cultural Revolution in passing; the calendar has it in August 1968 from Li, 502, and other sources. Nothing more is needed from this page.
