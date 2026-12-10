# Audit of Li Zhisui, part 2f (Dec. 10, 2026; Opus)

The patch `inbox/2026-12-09-li-zhisui-2f.yaml` was corrected in place. It now has 120 ops: 7 new entries, 79 edits (each sets a gloss), 13 `add-words`, 8 `names`, 6 `cite`, 4 `check` and 3 `variant`. `./bib patch-check` shows 0 errors and 12 warnings. Every warning is a "one event?" or "a duplicate?" flag on a new entry (see "What the merger must do"). Every edit base was read again from `./bib show` at the end of the audit and matches.

## What was checked

- The English edition, printed pp. 431–530, every page (the text layer; p. 523 as an image). This is the whole span the reader covered, so the sample for missed judgments is the whole of it, not a part.
- The Chinese edition, as page images: pp. 420, 456, 474, 475, 496 and 497. The reader also read 419, 421, 429, 454–55, 471–73, 490–91 and 498; the audit did not read those again.
- The *Mao Zedong nianpu* (`[[w.zedong-mao-zedong-nianpu]]`), Aug. 12, 1966, for Mao's closing speech at the Eleventh Plenum.
- Every quoted phrase of every gloss, against its page, by script. All are on the page cited.
- Every op: dates, `at:`, places, words, names and tags, pinpoints, `on:`, Checks, variants, `follows`, and "Made public: 1994".
- Each new entry against the tree's entries of its day, month or year.
- A sample of the dated events on the pages, searched in the tree: the Shi Shuhan call, Mao's dinner remark on Deng's Secretariat, "Reactionaries" (Feb. 12, 1966), Ye Qun's flight from Suzhou, the Xiling letter, Qian Xinzhong, Mao Yuanxin's letter, the wildcats, the herpes, the pregnancy of 1969, Wang Guangmei, "haven for counterrevolutionaries", Zhou Enlai's complaint of 1964. All are in the tree.

## Changes, item by item

New entries:

- `cal.1965-11.china-leadership-28` became `cal.1963.china-leadership-36`, dated "By 1963". Li says only that Mao told him "several years earlier" than the shakeup of late 1965 (434; Chinese 420, 幾年前). The date November 1965 was wrong. The words "several years earlier" were taken out of the line, and the Check gives them with both pages. The year 1963 is a default, the nearest that "several years" before late 1965 allows; the Check asks for the day and the year.
- `cal.1965-11.china-leadership-29` became `cal.1965.china-leadership-44` ("1965, by November"). Its `follows` on the other entry was taken out: the order was backward (Kang told Mao before Mao told Li), and `follows` holds only within one day (R25c). Its note now points back to the 1963 entry, and its Check asks for the day and the year.
- `cal.1966-08-01.china-red-guards` (Mao at the plenum on parties, factions and mistakes) was struck. It repeats Mao's closing speech of Aug. 12, 1966, which the nianpu prints with both sayings, and which the tree has as `cal.1966-08-12.china-leadership`. Its span, Aug. 1–12, was also over a week (R17). The page goes instead to the Aug. 12 entry: two cites (English 471–72; Chinese 456), an `add-words` with Li's version of the saying on parties and factions, a Check that Li dates the words only to the plenum, and Li's comment in a gloss (472).
- `cal.1966.china-red-guards-2` (Li at the eight Red Guard receptions) was struck. It held eight events in one entry, over four months (R17). In its place, each of the eight reception entries takes "Li Zhisui is with Mao." (`add-words`, 471) and his name and tag. The eight: `cal.1966-08-18.india-and-china-cultural-revolution`, `cal.1966-08-31.china-leadership-2`, `cal.1966-09-15.china-leadership`, `cal.1966-10-01.china-leadership`, `cal.1966-10-18.china-leadership`, `cal.1966-11-03.china-leadership`, `cal.1966-11-10.china-leadership`, `cal.1966-11-25.china-leadership-2`. Li's judgment of Lin Biao at the receptions (471) goes in the gloss of the first, Aug. 18.
- `cal.1966.china-mao-cr` (Mao calls Liu Shaoqi a counterrevolutionary in private) took a Check: whether this is Mao's remark of July 29, 1966, behind the curtain, with Li beside him (`cal.1966-07-29.china-leadership-2`). Li does not say (471; Chinese 456).
- `cal.1967-07-18.china-wuhan-3`: the line now opens with the place, "Zhongnanhai." (490). The Check asks only for the time of day. The id and thread stay: the struggle meeting it follows is also filed under that thread.

Glosses:

- `cal.1965-11-10.china-leadership-2`: "his position made him a likely target" is not on the page. The gloss now gives what is: after the bugging Mao "never trusted Yang Shangkun", whom he blamed (433–34).
- `cal.1966-01-09.china-mao-cr`: "neither accepted criticism" was said of the Jiajing emperor and Mao, not of Hai Rui and Peng Dehuai (446). Corrected.
- `cal.1966-02-12.china-leadership-2`: now Li's words, the Outline taken as "a rebuke to his views", Peng Zhen "about to be toppled" (449).
- `cal.1966-07-16.china-leadership`: now Li's own judgment of the swim, Mao "had only floated", and the swims "acts of defiance against the party leadership" (463).
- `cal.1969.china-mao-8`: the famine figures were taken out. They bear on the famine, not on this entry. The gloss keeps "collective mantra" and "into chaos" (507–08).
- The famine figures go to the famine thread's last entry, `cal.1966.china-famine`, as an Estimates gloss: "the worst famine in human history", "at least 25 or 30 million", some "as high as 43 million" (507 and its footnote).
- `cal.1969-04-28.china-leadership`: the gloss is now titled Commentary. Li's paragraph (1994) comes first, then "Estimates." for Bu Weihua's, by the order of their dates.
- `cal.1969-12.china-mao-2`: the Chinese 遠交近攻 is Li's own phrase in the Chinese edition (496), not Mao's. The gloss now gives it as Li's and cites the Chinese page; the English cite is 516.
- `cal.1967-07-21.china-mao-3`: the gloss was struck. It only said again what the line says.
- `cal.1969-12.china-mao`: the gloss was struck. Li's reason at the time for asking for the journals is not a later comment. It goes into the line as an `add-words` instead: he feels cut off from medical science as Mao grows older (515).

Other ops:

- `cal.1969-05.china-mao`: the `add-words` now says only that new young women appear at each stop (517). The clause on the soldiers of the 8341 Corps was about Zhongnanhai, not the trip.
- `cal.1967-09.china-wuhan`: the cite of Chinese 474 now carries `on:` (the line's sentence on the plane) and gives Mao's words on the plane, which that page has. The date it gave went to a `variant`: the Chinese has Aug. 20, against the tree's mid-September.
- `cal.1967-09.china-mao-4`: the cite of Chinese 475 now carries `on:` ("He still makes no move to stop his wife.") and gives the Chinese words for it (他還是沒有採取任何阻止她的行動). The remark it gave went to a `variant` on the first sentence: the Chinese has Mao's words on Ye Qun and Jiang Qing with no word on who A Jin is.
- `cal.1969-05.china-mao-2`: a `variant` on the sentence on the two singers gives the Chinese reading of 497: two women of the Zhejiang provincial troupe made Mao's "close friends" (密友), their sisters brought from Wenzhou and Shaoxing as his attendants.

## The three variants of the Chinese edition

- 474: 八月二十日由上海動身，乘飛機又到武漢. Mao leaves Shanghai for Wuhan by air on Aug. 20, 1967. The English has no day; the tree has "Sept., mid-". A `variant` on `date`.
- 475: 葉群是阿金式的人物，江青也差不多. The Chinese has the remark and Mao's daily reading of Lu Xun, with no account of A Jin. The scene is at Meiyuan, Wuhan, as the English has it. A `variant` on the first sentence.
- 497: the troupe is the Zhejiang provincial cultural work troupe (浙江省文工團); the sisters come from Wenzhou and Shaoxing (溫州, 紹興) as attendants (服務員); the attendants wear army uniform (穿軍裝, 496). A `variant` on the singers' sentence; the reader's Check and cite stay.

## What the merger must do

- The 12 warnings: keep each flagged new entry with `./bib resolve ID --take keep`. Each was read against the entries named, and none repeats an act already entered. The entries: `cal.1963.china-leadership-36`, `cal.1965.china-leadership-44`, `cal.1966-01.china-mao-3`, `cal.1966-01.china-mao-4`, `cal.1967-07-18.china-wuhan-3`, `cal.1969.china-zhou-2`. None is a duplicate to combine.
- The ledger is in order: 7 adds, 7 claims under the patch. Four claims were released (`cal.1965-11.china-leadership-28` and `-29`, `cal.1966-08-01.china-red-guards`, `cal.1966.china-red-guards-2`). Two were claimed (`cal.1963.china-leadership-36`, `cal.1965.china-leadership-44`).

## What waits for a Sonnet reader

An audit makes no first reading. Each judgment below is on a page the reader read, and is not in the patch. Each waits for a Sonnet reader, to set it in the gloss of the entry it bears on, and then an Opus audit:

- 438: Xu Yefu, an "opportunistic secretary".
- 439: Li "the only doctor Mao trusted".
- 440: Mao's "insomnia and politics were always linked".
- 441: Jiang Qing's "suspiciousness".
- 442: Zhang Chunqiao "anxious" to do Mao's bidding; Jiang Qing "looked down upon by the political elite".
- 443: Mao's "paranoia" tightening its grip; his "irrational fear of poison".
- 445: Qu Qiyu "power-hungry", one who "liked to stir up trouble" (for the gloss of `cal.1966-01.china-mao-4`).
- 451: Mao's "paranoia remained strong".
- 452: Li's earlier "admiration for his military genius" (Lin Biao).
- 453: Li expected a marshal "to face such pain with courage".
- 454: Jiang Qing's visitors, an "aura of mystery, intrigue, and conspiracy".
- 455: Li "naive enough to hope"; Peng Zhen to "dig his own grave"; the April meeting "extraordinarily tense".
- 456: Kang Sheng and Chen Boda, "two leftists who liked to stir up trouble".
- 457: Kang Sheng "masterminding the attacks"; "my heart sank" at the list of the Central Cultural Revolution Group.
- 457–58: "the leftist Chen Boda", "sycophantic Wang Renzhong", "all radical leftists".
- 458: Jiang Qing's "vindictiveness".
- 460: Mao's help to Fu Lianzhang "too little and too late".
- 462: Lin Biao, "whom Mao never fully trusted".
- 464: Chen Boda's "opportunistic support" of the Great Leap.
- 465: "a sure sign that Tian was about to be purged"; "Either Zhou Enlai or Mao himself".
- 466: Qian Xinzhong's credentials "impeccable".
- 467: Tao Zhu purged "because he was too independent".
- 468: Mao's "test of my loyalty was relentless".
- 474: Yu Gang "a good and reasonable man"; Zhou Enlai "still loyal to Mao".
- 476: "Wang was cavalier".
- 479: "goaded perhaps by the asceticism".
- 486: Wang Dongxing's alliances "with whoever would further his goal"; his "hatred of Jiang Qing".
- 491: Wang Li "the ultraleftist"; Mao "more reserved", a "sign of displeasure".
- 497: Ye Qun "had the foresight".
- 498: "Zhou waffled".
- 502: "The students were a feisty bunch".
- 510: Zhou Enlai "an astute politician"; "Real loyalty to Mao required siding with her".
- 518: Wang Dongxing's "ordinary political acuity was failing him".
- 530: "Wang remained stoic" (November 1970, within the span), for the gloss of `cal.1970-11.china-leadership-4`.

The reader's three judgments with no entry (520, 522, 529) stay as the reader left them: their events are outside R1's span.

## Left as found

- The line of `cal.1967-09.china-mao-4` (another run's) ends "He still makes no move to stop his wife." This is close to Li's comment, not an act. The audit did not change another run's line; the next audit of that entry should weigh moving it to the gloss.
- The Aug. 12, 1966, entry says "Made public: 1996". Li's book (1994) gives Mao's words on parties and factions two years before. The audit did not change it; the next reader of that entry should weigh it.

## Persons named with no name key

The audit changed nothing in `sources/`. Qu Qiyu, in `cal.1966-01.china-mao-4` (the entry carries `ok:name-untagged`); the series' form is "Qu Qiyu". His characters are not given: the audit did not read Chinese 429, and the reader did not give them.

## Works with no card

None. Every work cited has a card: `w.zhisui-private-life-of-chairman`, `w.zhisui-mao-zedong-siren-yisheng`.

## R0

The brief and the message opened with R0 and set no other limit. Nothing was disregarded. No item was struck on any ground but R17 (an entry over a week, or several events in one) and the plain repeat of an act already in the tree; each struck item's matter went into the tree's own entries.
