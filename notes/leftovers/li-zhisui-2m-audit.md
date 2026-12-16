# Audit of Li Zhisui, reader 2m (Dec. 10, 2026; Opus)

The patch `inbox/2026-12-10-li-zhisui-2m.yaml` was corrected in place. `./bib patch-check` shows 0 errors and 4 warnings: two same-day flags and the two duplicate notices that go with them, named under "For the merger". The held ops in `inbox/held/2026-12-10-li-zhisui-2m-held.yaml` hold against the pages and were not changed; "After the 2l merge" says what the merger does with each. Nothing in the brief was disregarded under R0. Three changes the owner made to the brief were followed: ruling 172 (a person with no row is added by the auditor; none was needed), ruling 114 as amended Dec. 10 (a sitting is one parent entry, each speech a part; a sitting with one speech is one entry), and ruling 77 as amended Dec. 10 (no Japanese or Korean name is on these pages).

## What was checked

- The English edition, printed pp. 422–455, from the text layer (PDF page = printed page plus 52). Each page was placed by its running head. Pp. 430–32 were looked at as images.
- The Chinese edition, pp. 410–15 and 419–38, as page images (PDF page = half the printed page, rounded down, plus 31; the even page is on the right).
- Every entry the patch and the held file touch, by `./bib show`, and the 2l patch and its held file, whose ops touch four of the same entries.
- For English 443–54: every entry of the tree that cites those pages, and the entries of each day and month they date (Jan. 9–15, Feb. 2, 8 and 12, late Feb., Mar. 1966, Aug. 1966; Dec. 21, 1965; Jan. 29, 1962).
- The held ops, in a scratch copy with today's revs in place of `FRESH`: patch-check gave 0 errors. The copy was deleted.

## Changes to the patch, and why

- `cal.1965-07-02.china-four-cleanups` (Mao sends Li Na with the team). The English pinpoint was 424–25; the words "also sent his daughter Li Na, accompanied by a staff member" are on 423. The cite is now 423–25, with the page of each quoted phrase. The Check said Li Na is with the team at Qianshan "(424)"; it is 423. The Chinese date of the team's start, July 2, is on 410, not 410–11. The gloss said the Chinese "says it flatly"; it now says plainly that the Chinese gives proving no privilege as Mao's purpose (411). The line, the date "By July 2" and the tags hold. Mao's sending and Wang Dongxing's finding someone to look after her are one act, the sending with an attendant, as the English gives it (423).
- `cal.1965-11.china-four-cleanups-2` (the winter at Qianshan). The line holds against 433 and Chinese 419. Both books give the want of outside news at the time of Wang's summons, as the reason no one knew what the meeting was for; it is a standing state of the team in the villages. The line now says "Isolated in the villages" (433, "We were isolated in our villages"), and the parenthetical says where on the page the phrase stands.
- `cal.1966.china-red-guards-2` (the slogan "Dragons beget dragons ..."). Four changes. (1) "Made public: 1994" is struck: a slogan spread among the young in 1966 was not done in private; the Chinese calls it once prevalent, 曾盛行一時 (415). (2) The date's place in the year is now set, `when: 1966, the Cultural Revolution's start`, `at: after 1966-05-16`, as the tree places its other entries dated to the beginning of the Cultural Revolution. (3) The line's second sentence, which said the dragons and phoenixes are the cadres' children and the rats the landlords', is Li's exposition; it is struck from the line and stands in the gloss, which now gives it whole (429). The line now names the cadres' children as the Chinese does, cadres' children and above all high cadres', 幹部子弟，特別高級幹部子弟 (415). (4) The Chinese parenthetical now says that its third phrase is 老鼠生兒會打洞, a rat's son can dig holes, where the English has "rats beget rats". The Check no longer says Li gives no school; it says he names no school, person or day.
- The test of this entry under R17 and R40. It holds as an entry of its own. The July 29, 1966 couplet (`cal.1966-07-29.china-leadership-6`) is another text, 老子英雄儿好汉，老子反动儿混蛋, posted by one school's Red Guards on one day; Li gives a different slogan, spread by cadres' children at large, with no day, no school and no word of how he knew it. Described as a witness (R40), Li's account is later (1994) and not firsthand, and it bears on no part of the July 29 line: a cite there would make it stand for a posting it does not report (R32). No entry of the tree holds this slogan. So the reader's choice stands.
- The `check` op on `cal.1966-07-29.china-leadership-6` is struck. It set a Check on that entry saying Li "gives a different slogan". Li does not dispute anything that entry says; a different slogan is not a detail of the July 29 posting to verify (R23, R41). The new entry keeps its pointer to the couplet, which says what it is, as the house style allows of a link to a later entry.
- `cal.1965-07.china-four-cleanups-3` (gloss, English 426; Chinese 412): holds. The Chinese has the peasants envy the team's unpatched clothes, 羨慕, and no sentence on luxury. Base f41f26c2 is the current rev.
- `cal.1965-12.china-zhou` (gloss, English 437; Chinese 422): holds. The Chinese half now reads "no telling what he would find on his return to Peking", nearer to 會是什麼局面 than "what Peking would be". The first paragraph is the tree's own, kept whole. Base ae2e195f is the current rev.
- The patch's `by:` line now records the audit. The three ledger claims are the patch's and stand.

## For the merger

- `./bib merge --auto inbox/2026-12-10-li-zhisui-2m.yaml`. It does not depend on 2l: no op in it touches an entry 2l adds or edits.
- `./bib resolve cal.1965-11.china-four-cleanups-2 --take keep`. The winter halt of the field work is a different matter from Wang Dongxing's summons of early November (`cal.1965-11.china-four-cleanups`).
- `./bib resolve cal.1966.china-red-guards-2 --take keep`. The flag lists every year-dated entry of 1966 under the Red Guards thread; none holds this slogan (searched by its words in English and in characters, and by 血統論).
- There are no duplicates to combine.

## After the 2l merge

Do this once "Merge 2026-12-10-li-zhisui-2l" is in `git log`, and only after 2l's own held ops (`inbox/held/2026-12-10-li-zhisui-2l-after-2k.yaml`, which carry 2l's paragraph on `cal.1965-12.china-leadership-27`) have been moved into 2l and merged with it, as the 2l audit directs (2k has merged). Each of the four ops below holds against the pages: English 425, 427, 429 and 434; Chinese 411–12, 414, 415 and 420. In each, the paragraphs before the last are exactly the ones the tree and 2l will by then have given the entry (checked by script against the 2l patch and its held file); the last paragraph is 2m's.

1. Run `./bib show cal.1965-07.china-leadership-5 cal.1965-07.china-four-cleanups-9 cal.1965-07.china-four-cleanups-12 cal.1965-12.china-leadership-27`.
2. For each, check that the entry's gloss holds exactly the paragraphs the held op repeats before its last one: on `cal.1965-07.china-leadership-5`, 2l's one paragraph (the mission "wrong", "absurd"); on `-four-cleanups-9`, 2l's one (corruption at team level "absurd"); on `-four-cleanups-12`, 2l's two ("This was Mao's class struggle"; the depression and silence); on `cal.1965-12.china-leadership-27`, the tree's one ("most far-ranging") and 2l's one (his fear for himself). If an entry's gloss then holds anything more, keep it too, in its place, and put 2m's paragraph last.
3. Put each rev in place of `base: FRESH`.
4. Move the four `edit` ops, unchanged but for the bases, into a new patch `inbox/<that day>-li-zhisui-2m-after-2l.yaml` (`patch:` its name; `by:` the held file's, saying it came from there). No op of the held file adds an entry, so nothing is claimed in the ledger.
5. `./bib patch-check` it until it shows 0 errors (expect none, and no same-day warning), then `./bib merge --auto` it, and delete the held file.

## Persons with no name entry

None. Every person the new entries name or tag (Mao Zedong, Li Na, Wang Dongxing, Li Zhisui) has a row in `sources/people.yaml`. No row was added.

## English 430–32 and 438–42

- 430 is blank, 431 is the title page of Part IV (1965–1976), 432 is blank. They hold no text, so nothing waits on them.
- 438–42 are covered by earlier readers' sections of `notes/book-checks/zhisui-private-life-of-chairman.md`: Part 2 and Part 2b (431–530, read whole), Reader 2f (431–530), Reader 2g (the judgments on 438–530), Reader 2h (441–42), Reader 2j (440) and Reader 2l (433–38). Each was audited. The tree's entries cite each of 438, 439, 440, 441 and 442. Nothing on them waits.

## What waits for a Sonnet reader

These are on pages read for this audit and are not in the calendar, on no ground R18 gives. An audit makes no first reading, so each goes to a Sonnet reader and then an Opus audit. The reader's statement that English 443–54 "held no event the calendar lacks" does not hold.

On the reader's own pages (English 424–29; Chinese 411–15, 419):

- Li's later judgments not yet in a gloss (R19b). English 426, the peasants of Shixi "poor beyond my imagination" (Chinese 412, 我做夢也沒有想到), for `cal.1965-07.china-four-cleanups`. English 426–27, "We were working like animals" (Chinese 413, 將人變成牛馬), for `-four-cleanups-6`. English 427, the campaign treating corruption, not the Great Leap's policies, as the cause of the "three bad years" (Chinese 413, 不是錯誤的政策引起饑荒), for `-four-cleanups-9`. English 429, the high cadres living in luxury while the peasants barely lived, "What good had the Communist party done?", and the team to leave the peasants no better off and the treasury drained (Chinese 415, 錦衣玉食, 一如往昔), for `-four-cleanups-12`.
- Chinese 428 n.1, the note to 419 (Yang Shangkun sent to Guangdong): Yang formally removed as director of the General Office in November 1965; Luo Ruiqing formally removed in December 1965; both removed from the Secretariat in May 1966. The note's own text is a cite (R35a) on the tree's entries for those three acts, or an entry where the tree has none. The reader read 419 but not its note (R3, step 3).

On English 443–54 and the Chinese of them (427–37):

- Jan. 1966, Wuhan (Chinese 429): Li and Wu Xujun first tell Zhang Yaoci they mean to go back to the village; Zhang, reluctant, says that only since they came has he learned anything of Mao's state, Qu Qiyu and the others telling him nothing. An act the tree lacks; it comes before `cal.1966-01-15.china-mao`.
- Jan. 15, 1966 (English 445; Chinese 430): Mao has Zhang Yaoci send for their clothes from Peking and says they will go when he tells them. Not in the line of `cal.1966-01-15.china-mao`, which also lacks the Chinese cite. Li's figure for the Four Cleanups (445: hundreds of thousands of urban cadres sent down, "one of the largest" campaigns since land reform; Chinese 430: over ten million, 上千萬, the largest since land reform) goes in that entry's gloss, as his estimate, with the variant between the editions.
- Feb. 8, 1966 (English 446–48; Chinese 431–32): `cal.1966-02-08.china-leadership` is one sitting with several speeches in its line. Under ruling 114 as amended it is a parent entry with a part for each speech. Li's speeches not yet in it: Mao's opening (on Dec. 21 he told Chen Boda and Kang Sheng that Yao Wenyuan's article was good but missed the point: the dismissal; Peng Dehuai the Hai Rui of today); Mao's call to air different opinions; Lu Dingyi's warning that the labels would bring silence, 鴉雀無聲. The split rests on the entry's other sources as well, so it is for the queued pass; Li's parts wait for a reader.
- Dec. 21, 1965 (English 447; Chinese 431): Li's report of Mao's words to Chen Boda and Kang Sheng on Yao's article. `cal.1965-12-21.china-leadership` does not cite Li, and its line does not have Kang Sheng present; a cite and a variant.
- Jan. 29, 1962 (English 452; Chinese 435): Li, backstage at the 7,000 cadres' conference, hears Lin Biao's speech and sees him only from behind. An act of hearing, after `cal.1962-01-29.china-leadership` (R25c); the tree has no entry for it.
- Feb. 2–20, 1966 (English 452; Chinese 434–35): the Shanghai forum on the army's literature and art. `cal.1966-02-02.china-leadership` does not cite Li, who gives the summary's words on the literary world since 1949 as a black line (Chinese 435).
- Feb. 1966, late, Hangzhou (English 451–52; Chinese 434): Jiang Qing's first visit. Her following cut to a nurse, an attendant and a Shanghai public-security guard; the Chinese has her stay one night and leave the next day. Neither is in `cal.1966-02.china-mao-3`, which also lacks the Chinese cite.
- Mar. 1966, early, Shanghai (Chinese 435–36): Lin Biao's call on Jiang Qing came toward evening, 傍晚, of the day after Li arrived, and lasted nearly three hours. `cal.1966-03.china-leadership-21` lacks the part of the day (R25a) and the Chinese cite.
- Mar. 15, 1966 (English 454; Chinese 437): Mao reaches Shanghai, by Li's account. The tree has this only as a Check on `cal.1966-03-17.china-leadership`, which has the meeting at Hangzhou. It is an entry of its own, with a Check against the record.
- Aug. 1966 (English 453; Chinese 436): Li's reading that Wang Dongxing was then trying to draw close to Lin Biao, Mao's coming successor (汪東興正設法接近). For the gloss of `cal.1966-08.china-leadership-94`.
- Chinese 434 n.1 (on Ye Qun's talk with Mao) and 435 n.2 (on Lin Biao's cap): the notes stand at the end of the Chinese chapter, past p. 438, and were not reached. They wait for a reader's notes pass.

One more matter for a reader, though the tree has the event: `cal.1966-01-09.china-mao-cr` holds several acts in one line (Mao hands Li the Yao pamphlet; Li proposes the glucose capsules and Mao agrees; Mao calls the guesthouse poisonous and orders the move to Wuhan; Li passes the order on). Under R17 and R25b these are separate entries, the hour (about midnight) going with the act it belongs to (English 440–43; Chinese 425–28).

## Scratch

The two copies, the text dump and the page images were in a directory of the scratchpad, deleted before this report.
