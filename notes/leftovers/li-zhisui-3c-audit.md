# Audit of Li Zhisui, part 3c (Dec. 9, 2026; Opus)

The patch is `inbox/2026-12-09-li-zhisui-3c.yaml`. The reader's account is "Part 3c" and "Passed over (part 3c)" in `notes/book-checks/zhisui-private-life-of-chairman.md`. The audit corrected the patch in place. `./bib patch-check` now shows 0 errors and 14 warnings.

## What I read and checked

- The English edition, from the text layer: pp. 3–8, 12–17, 544–547, 557, 563, 613–614, 621–624, and p. 458 (the letter of Mao Yuanxin, to match it with p. 12). The offset is the book-check file's: plus 36 to p. 300, plus 52 after.
- The Chinese edition, as page images: pp. 3–4, 14–17, 522–523, 586–587, 595 and 597. The reader's rule for its pages holds: PDF page N holds printed pages 2N-62 and 2N-61 (checked at 14–17, 522–523, 586–587, 594–597); pp. 3–4 are on PDF pages 32–33.
- Every new entry's date, place, words, names and tags against those pages; each cite's page and `on:`; each Check; each `follows`.
- The tree, by date and by name, for each event: Tan Furen, Zhang Bingchang, Li Zhen, Liu Xiangping, the press in May 1976, the Gong Garden villa, Mao's health in April and August 1976, February 1967, and the June 1976 items on pp. 6 and 8.
- The passed-over rows against R1 and R18.

## R1's span: what goes and what stays

The span takes in 1972 only from March to August. January 1972 is outside it. Both editions date the first rehabilitations to the days just after Chen Yi's funeral of Jan. 10, 1972: the English "After Chen Yi's funeral, the rehabilitations began" (546), the Chinese "right after" it, 隨即平反 (523). So these entries are outside the brief (R1) and are struck, their ledger claims released:

- `cal.1972.china-leadership`: Yang Chengwu, Yu Lijin and Fu Chongbi reinstated. The pages date it to January 1972.
- `cal.1972.china-mao`: Mao's word on Yang, sent by Wang Dongxing. It is part of the same reinstatement, in the same passage (English 546; Chinese 523).
- `cal.1972.china-leadership-2`: Luo Ruiqing reinstated. The English has him "the next to come back" (546); the Chinese has him rehabilitated "also" (亦平反) in the same passage (523). Neither gives a later date. Dated by the first day the pages allow (R15), it falls in January 1972.
- `cal.1972.china-leadership-3`: Zhou Enlai put in charge of the rehabilitations. The Chinese dates the order to the wake of the Lin Biao affair of Sept. 1971 (523); the English puts it after the funeral (546). Both are before March 1972.

The reader had set these at the head of March (`at: before 1972-03`) because `patch-check` refused January. That put January events into March.

The Gong Garden villa stays (`cal.1972.china-zhou`). The English has it built "in early 1972" (622). The Chinese has it built after Mao's grave illness of 1972 (595). The book has that illness from Jan. 18 (547) to his treatment from Feb. 1 (557), and he was much better by Feb. 21 (563). So the pages put the building in February to spring 1972, most of it inside the span. It now sits at the head of March, `when: 1972, after Mao's illness`, with a Check that it may have begun in February. The reader had it at the head of January (`at: before 1972-01`), which the Chinese page does not allow.

Li Zhen's autopsy and Zhang Bingchang's jailing stay. The pages date Li Zhen's death to 1976: "Not long before" Sept. 9, 1976 (English 16), "some days before" 前些天 (Chinese 16). Zhang's jailing of over two months was over by Sept. 9 (English 17; Chinese 16), so by the book the autopsy was before about July 9, 1976, which is inside the span. The tree does not date his death: its only Li Zhen of the Ministry of Public Security is at work on May 29, 1968 (`cal.1968-05-29.china-leadership-2`). The two readings of the book do not agree, and that is in the Check. A source other than Li that dates his death is a lead below. If it dates the death outside the span, both entries go.

## Changes, entry by entry

- `cal.1968-12.china-ninth-congress` (Tan Furen killed). Characters put in the traditional forms the Chinese page prints (譚甫仁, 昆明軍區, 軍區保衛處處長). The place set to Kunming: the Chinese has him killed "in Kunming" (14). The Chinese has the head of the region's security section (保衛處處長), not a "department chief". The date's basis is now plain in the note. The page gives only "during the Cultural Revolution" (English 15), before the friend's visit of spring 1974 (Chinese 14). The entry stands at the first date the calendar allows, after Dec. 25, 1968, where the tree has Tan at work (from Yang Jisheng). It may fall later, outside the span. `ok:fields-place` removed, the place being set.
- `cal.1968-12.china-ninth-congress-2` (his visitors questioned). Characters in traditional (隔離審查). "Held apart and questioned", the Chinese's word. The Check says the entry stands with the killing.
- `cal.1966.china-political-legal` (Zhang Bingchang called out at night). The reader said the Chinese has no death certificates. That is so, but the line gave only the English. The line now gives both: certificates in the English, dissection and tests in the Chinese (16). The Chinese adds Zhang's figure: someone killed or a suicide every two or three days (三天兩頭有人自殺被殺, 16). Characters in traditional (張炳常, 中國醫學科學院: the Chinese prints that name on p. 15).
- `cal.1966.china-political-legal-2` (Zhang beaten). The reader wrote that the Chinese has no beating. It has one: 我們就要被鬥, 打一頓倒沒有什麼 (16). The Check "whether he was beaten" is removed; the line stands on both editions. A `follows` between the two 1966 entries was tried and refused by `patch-check`: a link runs within one day, and these have only a year.
- `cal.1976.china-political-legal` (Li Zhen's autopsy). The reader wrote that the Chinese does not name Li Zhen. It does: 公安部部長李震自殺死亡 (16). So the characters 李震 are from a page, and they stay, now in the line. The Chinese has him minister, dead by suicide; the English "former minister", dead of an overdose of sleeping pills. The line gives both.
- `cal.1976.china-political-legal-2` (Zhang jailed). Characters in traditional; the Chinese quoted as printed (我被關在公安部裏兩個多月才放出來).
- `cal.1966.china-organization` (Liu Xiangping made minister). The reader wrote that the Chinese states that Jiang Qing backed her. It does not: it says "I think" (我想) as the English says "I assumed" (Chinese 15; English 15–16). The line now says Li supposes it, for both. "Widow of" changed to "married to": the page calls her Xie Fuzhi's widow in 1976, not at her appointment. Characters in traditional (劉湘屏, 謝富治).
- `cal.1976-05.china-propaganda` (the press says Mao is well). The sentence on the last photograph with Kaysone is struck: the tree has it in `cal.1976-05-11.china-mao`, citing p. 3. Kaysone's tag goes with it. "Made public: 1994" is struck: the press's word was public at the time (R59.11). The Chinese now quoted from 3–4 in traditional.
- `cal.1972.china-zhou` (the villa). As above; characters in traditional (官園, 周恩來); the forward "See" to a 1976 entry removed (a note points back).
- `cal.1976-04.china-mao` (Mao's urine). The Chinese pinpoint is 587, not 586–87: p. 586 is Apr. 5–7. Characters in traditional (三〇五醫院).
- `cal.1976-08.china-mao` (Mao restless). The Chinese has the dose of the heart drugs adjusted (調整了心臟用藥的藥量, 597) and a relief for a time; the line now says so. Characters in traditional.
- `cal.1967-02.china-seizures-2` (the campaign). Unchanged but the quotations trimmed.
- `cal.1967-02.china-seizures-3` (Chen Yi forced from office). The simplified 陈毅 removed: the entry cites only the English, and his name entry gives the characters. The `follows` basis is now "the printed order alone (545)", which is all it rests on.
- The cite on `cal.1967-02-25.china-leadership-5` (545) kept, its parenthetical cut to the Politburo. The Military Affairs Commission's ceasing to function, which the reader had put only in the parenthetical, goes into the line by `add-words`, cited to 545 (R33b).

## Part 2b's ids: what the merger must check

Three ops land on entries of the part 2b patch (`inbox/2026-12-09-li-zhisui-2b.yaml`), which is under audit now. They wait in `inbox/deferred.yaml` until those entries are in the tree.

- `cal.1966.china-mao` (Mao Yuanxin's letter). The reader's `on:` ("Mao Yuanxin ... quarrel with Jiang Qing.") would have failed: the line has "Jiang Qing:" there, not the end of a sentence. It is now the whole first sentence, `Mao Yuanxin, then a student ... most loyal student.`, with a parenthetical saying p. 12 bears the letter only. An `add-words` after the same sentence adds what p. 12 gives that the line lacks: he writes that he is joining her. P. 458 confirms it is the same letter.
- `cal.1966-07.china-mao-2` (Diaoyutai). The `on:` is the sentence `Jiang Qing, Chen Boda and others live in nearby villas, Jiang in villa 1.`; the parenthetical says p. 7 bears Jiang Qing in a Diaoyutai villa only.

After 2b's audit merges, the merger checks three things. Both ids are still in 2b's patch and not struck or renamed. The two first sentences above still read the same, word for word (the `on:` and `after:` text must be in the line once). If either has changed, the merger rewrites the `on:` or `after:` to the new words, or moves the cite to the entry that took the matter. If 2b's audit struck either entry, these ops go with it, and p. 12 or p. 7 waits for a reader on whatever entry replaces it.

## The patch's warnings: for the merger

Every warning left is "one event?" or "a duplicate of" on a new entry. Each is a distinct act: keep them with `./bib resolve ID --take keep`. They are `cal.1968-12.china-ninth-congress` and `-2`; `cal.1966.china-political-legal` and `-2`; `cal.1976.china-political-legal` and `-2`; `cal.1967-02.china-seizures-2` and `-3`. None is a duplicate to combine.

## Names with no key (for the session to add to `sources/people.yaml`)

- `zhang-bingchang: {name: Zhang Bingchang, chars: 張炳常, polity: prc}` (Chinese 16). Then tagged and named on `cal.1966.china-political-legal`, `-2`, `cal.1976.china-political-legal`, `-2`.
- `li-zhen-2: {name: Li Zhen, chars: 李震, polity: prc, apart: [li-zhen]}` (Chinese 16). `li-zhen` is Li Zhen 李贞, another person. Then tagged and named on `cal.1976.china-political-legal` and `-2`, and their `ok:name-untagged` taken off.
- `liu-xiangping: {name: Liu Xiangping, chars: 劉湘屏, polity: prc}` (Chinese 15). Then tagged and named on `cal.1966.china-organization`.

Found in the tree, not this patch's: `cal.1968-05-29.china-leadership-2` names "Li Zhen of the Ministry of Public Security" and tags him `name:li-zhen`, the key of Li Zhen 李贞. That is likely the minister of these entries. The session should check that entry's source (the Zhou nianpu, III, 233) for his characters and retag him.

## Passed over: the rows tested

The reader's six rows are all outside the span, and each ground is R1's: Mao Yuanxin at Shenyang (1974 by the sketch, 659); his attending the Politburo (late 1975); the friend's visit (spring 1974); Chen Yi's death and funeral (Jan. 1972); the announcement and Wang Dongxing's order of Sept. 9, 1976; Li's calls of the night of Sept. 9. They hold. Four rows are added, R1, for the entries struck above, all January 1972 (English 546; Chinese 523): the first reinstatements, Mao's word to Yang Chengwu, Luo Ruiqing's return, Zhou put in charge.

## Waiting for a Sonnet reader

These are on pages the reader read and did not enter or cite. An audit makes no first reading, so each waits for a reader, then an audit.

- English 12: Wang Dongxing is vice-minister of public security "until the Cultural Revolution", which ends with its start in 1966. Search the tree, then cite or enter.
- English 7: Mao moves to the study beside the indoor pool "early in the Cultural Revolution". A cite for part 2b's entry of that move (from 477–79) once it is in the tree.
- Chinese 523: Lin Biao's meeting of the evening of Mar. 24, 1968, at which Yang, Yu and Fu are dismissed and Yu Lijin arrested. A cite for `cal.1968-03-24.china-leadership`, which cites the English 546 but not the Chinese.

## Leads (R50)

- The date of Li Zhen's death, in a source other than Li (a chronology of the Center or of Zhou Enlai). The book's two editions do not agree with themselves. If it falls outside R1's span, `cal.1976.china-political-legal` and `-2` go.
- The date of Tan Furen's killing, in a source other than Li. If it falls outside R1's span, `cal.1968-12.china-ninth-congress` and `-2` go.
- The year Liu Xiangping became minister of public health, in a source other than Li; Li gives only "in the midst of the Cultural Revolution".
- English 15: Li's family moves out of Zhongnanhai; the page gives it no year. It waits for a Sonnet reader, who may find it dated elsewhere in the book.

## Defaults taken (for the session; one case each)

- An event the pages date only by its order after an act outside the span (Luo Ruiqing "the next"; Zhou put in charge) is dated by its first possible day and struck when that day is outside the span. The owner may rule that such an event is entered at the head of the span's next month instead.
- An event the pages date to a stretch that runs into the span (the villa, February to spring 1972) is entered at the span's first day, with a Check.
- Tan Furen's killing stands after the last day the tree shows him alive, not at 1966, which the page alone would give: the tree's record of Dec. 25, 1968 rules out the earlier years.

Nothing in my brief or in the message that sent me narrowed what is an entry, so nothing was disregarded under R0.
