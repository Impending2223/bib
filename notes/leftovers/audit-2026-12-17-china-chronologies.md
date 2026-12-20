# Audit: inbox/2026-12-17-china-chronologies.yaml

Auditor: Claude (Opus), Dec. 17, 2026, under `rules/briefs/auditor.md`. Reader's book-check file: `notes/book-checks/jin-chongji-chen-yun-zhuan.md`. The patch is mended in place. patch-check: 0 errors, 13 warnings (the same-day and duplicate flags, each a distinct act: the merger takes `keep`).

## The copies

- **Jin, III, has a scan on the Drive.** `1XkGkExJCKm6p_hUsw3LE2okhZPx35VhU` ("[陈云传 3]", 450 PDF pages, 75 MB) is vol. III, and the "-1001" offset of the jin-3 notes holds on it: printed 1268 at PDF 267, 1258 at 257, 1285 at 284, 1311 at 310, 1239 at 238, 1277-86 at 276-85 (each folio read on the image). The reader took the text copy `1U-L9...` and the vol. II scan `1xHQ...` and found no folios; the vol. III scan is in `notes/drive-inventory-2026-12-01.tsv` (row 480). Every Jin pinpoint of the patch was checked on it: 1258, 1268 and nn.2-3, 1280 and n.1, 1311 bear out their words; 1285 does not bear the coal talks (they are on 1284; below).
- *Chen Yun wenji*, III (`1tuz4p...`): + 12, held (337 at 349, 338 at 350, 369 at 381, 372 at 384). Wengao (`14nrpl...`): + 9, held (189 at 198, 196 at 205). Chen Yi nianpu: + 13, held (801-803, 919, 936, 949, 977). Zhou Enlai waijiao huodong dashiji: + 13, held (348, 365, 372). Waijiao dashiji, II: + 9, held (131 at 140). Qian, *Lishi de bianju*: + 10, held (494 at 504). *Renmin ribao*, Jan. 6, 1960, 6, read on cn.govopendata.com.

## Faults, by kind (C-rule), with the op and the page

**C22, pinpoint (5).**
1. `add cal.1961-09-01.china-coal`: Jin cited at 1285 for Chen's asking Zhang Linzhi and Xu Daben; the sentence is on 1284. Mended.
2. `add cal.1961-09-01.china-coal-2`: the same, for Zhong Ziyun. Mended to 1284.
3. `add cal.1961-09-01.china-coal-3`: the quoted sentence (陈云曾向煤炭部张霖之...询问原因) cited at 1285; it is on 1284. The daily averages are on 1285. Both pinned.
4. `add cal.1961-04.china-leadership-23`: "1285-86", with a Check on the page break; the check-up passage is all on 1285 (struck, below, but its cite carried over at 1285).
5. `add cal.1960-11.china-leadership-33`: "1285-86"; 1285 alone. Mended.

**C8 and C25, the page misread (2).**
1. `add cal.1961-09-01.china-coal`: *Wenji*, III, 369 prints 他们都说行 ("they all said it could be done"); the patch quoted 他们都说 without 行, left the answer out of the line and set a Check on how the two answered. The line now gives the answer; the Check is gone.
2. `check cal.1960-01-04.laos`: the Check said *Renmin ribao*, Jan. 6, 1960, 6, "gives the broadcast of Jan. 4". The item (Xinhua, Hanoi, Jan. 5) has Vientiane radio broadcast 今天, Jan. 5, that Phoumi announced 在4日, and gives no broadcast by Phoumi. So the ground on which the reader kept the two entries apart (a broadcast and a written notice) is not on the page. The Check is rewritten: whether the announcement of the 4th is the note de service of `-laos-8`; if one act, combine, and the radio's report of Jan. 5 is an entry of its own. Not combined: no record settles it (C16).

**C7, a second entry for an event already entered (2).**
1. `add cal.1961-04.china-leadership-23` (the April check-up at Shanghai, Jin 1285) is the check-up of `cal.1961-03-30.china-leadership-11` (the nianpu, III, 80: Shanghai, Mar. 30-Apr. 1, the heart somewhat worse, less work): `./bib dupes` ranks it at 5.35. Struck; Jin 1285 cited on the March entry (`on:` the examination), with a Check giving Jin's April, after the Hangzhou forum, against the nianpu's dates. The ledger claim is released.
2. `add cal.1964-10-15.china-opera` (Qian 494's Oct. 15, 1964 performance of *The East Is Red*): Qian's reading is already in the tree twice, as a `variant` (date 1964-10-15, at 494) on `cal.1964-10-02.china-leadership-2` and as a Check on `cal.1964-10-15.china-leadership`. A third entry for it is one of those two events (or, by `./bib dupes`, near `cal.1964-10-16.china-leadership-5`, Mao and Zhou receiving the cast on the 16th). Struck. A Check on `cal.1964-10-15.china-leadership` now records what 494 gives (Oct. 15, 首度公演, the Great Hall, Mao and the leaders; no hour, evening or foreign guests). Its characters were also given simplified where Qian prints traditional (C13). The ledger claim is released.

**C26 and C28, a note's record taken as read; Made public (2).**
- `add cal.1961-06-27.china-sixty-articles`: the note gave Lu Kaiti's recollection "438" as if read. It is now Jin 1268 and n.3 (Jin quotes it), with the recollection behind "To check:" (cited by Jin 1268 n.3) (C26). Made public: 2015 became 2000, the recollection in 《缅怀陈云》 that Jin's note names (C28).

**C14, place (1).** The same entry: `place: qingpu` for Shihudang station, which the page does not put in Qingpu county. Kept, with "Check: the place".

**C17, a cite's own matter not in the line (2).**
- `cite cal.1961-06-15.china-leadership-15`: *Wenji* 337 names Qian Zhiguang 钱之光 (338 n.4: vice-minister of the Textile Industry) for the viscose output. Added by `add-words` and `names`, and characters added to his row in `sources/people.yaml`.
- Wengao 196, read by the reader for the Li Fuchun part: Chen Yun quotes Li Xiannian, "just now", on a bicycle at 650 yuan still scrambled for. Added to Li Xiannian's part, `cal.1962-02-26.china-leadership-4`, by `add-words`.

**C31 and C9, items read and neither entered nor given a ground (2), entered by the audit.**
- *Wenji*, III, 337 (the letter of June 15): "yesterday", talking on fertilizer, Chen asked Chai Shufan 柴树藩 to tell Li Fuchun of the matter. New entry `cal.1961-06-14.china-economy` (claimed in the ledger).
- Jin 1280 (in the row "PDF 1214-16"): heavy industry's gross output value at the end of 1961, 46.6 percent below 1960. Added to the year's output entry `cal.1961.china-leadership-83` by `add-words`.

**C21, a work written as text (1).** `check cal.1961-06-19.china-sixty-articles`: "Jin 1268" became the card and page.

Counts: C22 5; C8/C25 2; C7 2; C26/C28 2; C14 1; C17 2; C31/C9 2; C21 1. **17 faults.**

## Ops checked

24 ops in the reader's patch, each against its page: 3 `follows`, 9 `add`, 8 `check`, 1 `cite`, 1 `add-words`, 1 `names`, 1 `follows` on Xiaozheng. Held up as written: the three printed-order `follows` (919: inscription, then afternoon, then evening; 936: the cable, then midday and afternoon; 348 and 949: the Cuban reception before the evening of arts); the Checks on July 26, 1963 (365 meeting first; 977 the delegation, 下午, first) and Sept. 30, 1963 (372; the cycle); the anniversary Check (348 12周年, 949 4周年); the U Chan Tun Aung Check (801-803: Jan. 29, morning, Ne Win seen off; dashiji II 131: Jan. 24-28 and 27 only); the `cite` and settling Check on June 15 (*Wenji* 337-38, one letter, from the copy in the Central Archives; 338 n.5 Zhou Taihe; Jin 1239 n.1 and 1268 n.2 cite it); June 16 (the letter's 明晨七时半车离京); the Zhong Ziyun entry (369, 372 n.4); the Li Fuchun part (Jin 1311; wengao 196, "刚才先念同志说", has Chen after Li Xiannian); Wu Fulin (Jin 1268: 同陈云常有联系的农民吴福林等); the June 17 and June 19 Checks. Tags, places and threads: all nine adds checked (polity, vis, name tags; the people rows exist: Xu Daben, Wu Fulin, Gu Fusheng, Lu Quan, Zhong Ziyun, Lu Kaiti, Zhang Linzhi with 张霖之, Chai Shufan).

## The reader's C31 list, row by row

- Jin, PDF 1205-06 (the forums, Zhou Taihe's complaints, the Sanguan Bridge): cited in `cal.1961-06-27.china-leadership-7` and `cal.1961-07-26.china-leadership-12` (1269-70). Holds.
- Jin, PDF 1214-16 (printed 1277-81): each item set against the tree. Already entered and cited at its page: the talk with Mao at Hangzhou (`cal.1961-07.china-leadership-10`, 1278), the Jiaxing, Suzhou and Xiaoshan heads (`-07-13`, `-07-17`, `-07-18`, 1277-78), Shanghai and Ke Qingshi (`cal.1961-07.china-leadership-12`, 1278-79), Nanjing (`-07-26-12`, 1279), Tianjin (`-07-27-9`, 1279-80), the three reports and the Aug. 8 letter (`-08-08-9`, 1280), Deng's order (`-08-12-12`), the Lushan conference (`-08-23`), the work groups and the Seventy Articles (`-08-15`), the industrial directive of Sept. 15. Not entered: the 46.6 percent, now added (above).
- Jin, PDF 1219-20 (printed 1281-85: the Sept. 1 words, Mao's praise): cited in `cal.1961-09-01.china-leadership` (1281-85) and `cal.1961-09-01.china-industry` (*Wenji* 367-71, Mao's two interjections); the leaving of Lushan, Zhou's coal study, the Xiyi sittings and the Xiangshan forum (1285) are entered (`cal.1961-09-02.china-leadership-6`, `cal.1961.china-industry-coal` to `-coal-4`, `cal.1961-10.china-leadership-2`). Holds.
- Chen Yi nianpu 801-803, 919, 936, 949, 977, the dashiji 348, 365, 372, Waijiao dashiji II 131: the tree cites each page as often as the page has items (919: 14; 936: 10; 949: 11; 977: 9; 348: 12; 365: 15; 372: 13; 801-803: 27; 131: 4). Already entered. Holds.

No item was passed over on C9 or C10; nothing disregarded under C1.

## Pages left unread, for the next batch

- r-rmrb-1963, all of it: *Renmin ribao*, Sept. 11, 1963, 5; Sept. 29, 4-5; Oct. 7, 1 and 3 (Bellaouni, Kiouane and the other visitors); Oct. 8, whole; Oct. 9, 3-6 (Njoto).
- r-cuhk-open-questions, all but Qian 494: the two Checks of v5-1962l; leadership-62 on Huang Yao (Drive `1rDuz4eenV6ntJH3KYAuD9wNpUsOIhMaD`); Wu Lengxi 779-84 (no Drive id found); the Fourteen Points date; the day of the Feb. 1964 border talks; china-propaganda-4 and *Renmin ribao*, Oct. 16, 1964. The Made public 1981 item (Deng Liqun) has no copy.
- Waijiao dashiji, II, 132 (PDF 141), for Jan. 29, 1960 (U Chan Tun Aung).
- Jin 1277, the passage just before the reader's row: Xue Muqiao's account (*Xue Muqiao huiyilu*, 1996, 268) of Chen gathering old peasants at Qingpu (no state grain to add; less double-cropped rice, more private plots, pigs, fish; one dry meal a day next year, two the year after, three the year after that). Not found in the tree; the audit read it only to place the row; it waits for a Sonnet reader.

## The audit's figures

Tokens: about 170,000 (an estimate). Pages opened: Jin III 1239, 1258, 1268, 1277-86, 1311 (14); *Wenji* III 337-38, 369, 372 (4); wengao 189, 196 (2); Chen Yi nianpu 801-803, 919, 936, 949, 977 (7); Zhou waijiao dashiji 348, 365, 372 (3); Waijiao dashiji II 131 (1); Qian 494 (1); *Renmin ribao*, Jan. 6, 1960, 6 (1). 33 pages. Faults: 17 (C22 5, C8/C25 2, C7 2, C26/C28 2, C17 2, C31/C9 2, C14 1, C21 1). Entries the audit added (C31 items): 1 new entry, 1 add-words.
