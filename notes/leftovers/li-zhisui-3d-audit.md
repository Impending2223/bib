# Audit of Li Zhisui, part 3d (Dec. 9, 2026; Opus)

The patch is `inbox/2026-12-09-li-zhisui-3d.yaml`. The reader's account is "Reader 3d" and "Passed over (Reader 3d)" in `notes/book-checks/zhisui-private-life-of-chairman.md`. The audit corrected the patch in place. `./bib patch-check` now shows 0 errors and 2 warnings.

## What I read and checked

- The English edition, from the text layer: pp. 7 and 12 (the offset plus 36 holds there).
- The Chinese edition, as page images: pp. 12–13 (PDF page 37) and pp. 522–523 (PDF page 292).
- The Zhou nianpu, III (the 2020 volume 下), p. 233 and its notes, as an image (PDF page 237).
- The Mao nianpu EPUB, searched for 李震: July 3, 1969 and its note 31; Dec. 18, 1972. The reader's account of both holds.
- The tree and the open patches, for Wang Dongxing's post and for the entries each op touches.
- Every op against those pages; the passed-over list against R18 and R44; R59.

## Changes, op by op

- `cal.1966.china-organization-2` (Wang Dongxing leaves the vice-ministry). The line stands on the English alone: p. 12 says he was vice-minister of public security "until the Cultural Revolution", and the same page has the Cultural Revolution begin in 1966. The Chinese p. 12 is silent on the post; silence is no disagreement. The date holds as the year 1966. Following the 3c audit's default (an event dated after the last day the tree shows the state before it), it now reads "1966, after Apr. 23", `at: before 1966-05`: the tree has him still vice-minister on Apr. 23, 1966 (`cal.1966-04-23.china-leadership-2`, from the Deng nianpu's note). The wording is tightened: "ceases to be" kept, the doubled "a post he held until" turned into "by Li Zhisui's account, he held the post until the Cultural Revolution". The characters 汪東興 are taken out of the line: the entry cites only the English, and his name entry gives his characters (as the 3c audit did for Chen Yi). The note's order is put right: "See" stood after "Names:". The "See" to Apr. 23 is gone: that is another event, and the link ran forward; the Check now says the calendar has him vice-minister on Apr. 23.
- The same entry: the reader's Check on the Chinese p. 12 was wrong. The posts it gave Wang (deputy director of the General Office 中共中央辦公廳副主任, deputy head of the Guards Bureau 警衛局副局長) are Zhang Yaoci's 張耀祠 on that page. The Chinese gives Wang director of the General Office 中共中央辦公廳主任, head of the Guards Bureau 警衛局局長 and party secretary of the Central Guard Regiment 中央警衛團黨委書記. The Check now says so, and that the page omits the vice-ministry.
- `cal.1966-04-23.china-leadership-2`: the cite of English 12 is kept as the reader wrote it.
- `cal.1966-12.china-mao` (in part 2b's patch, not yet merged). Both `on:` texts match that entry's line, word for word, as 2b's patch now has it (the first sentence, and "He stays until weeks before he dies."). The first parenthetical now says p. 7 bears the move to the study beside the pool only: the page does not have "toward the end of 1966", the Chrysanthemum Fragrance Study or the new rooms. The second is cut to the move to Building 202 on July 28, 1976. The reader's added Check opened "Check: the date.", which the entry already has; it now reads "Check: Li also has the move "early in the Cultural Revolution" (7)." These ops wait in `inbox/deferred.yaml` until 2b lands.
- `cal.1968-03-24.china-leadership`, Chinese 523. The page bears the line's first three sentences: the evening of Mar. 24, 1968, cadres of regiment level and above (團以上幹部), over 10,000 (一萬多人), the Great Hall, the three removed from their posts, Yu Lijin arrested (逮捕法辦). It does not give the "errors". The reader's parenthetical restated the line and misread it ("Yu Lijin and Fu Chongbi as garrison commander": the page has Yu as former political commissar of the Air Force, 前空軍政委). It is now "(not the "errors")". The second cite, on `time`, is kept: 晚 bears the evening, not the hour, and its parenthetical says so.
- `cal.1968-05-29.china-leadership-2` (item 5). The Zhou nianpu, III, 233 prints 李震, and its note 1 reads 李震，时任公安部副部长. He is not Li Zhen 李贞 (`li-zhen`), so the tag goes. The reader's `tag` op left "Li Zhen" in the Names sentence and added a long Check. Both are replaced by one `edit` (base 93bf5074, `kind: correct`): the line gives "Li Zhen 李震, vice-minister of public security"; the note cites 233 n.1 for his post, says the note names him 李震, and drops him from "Names:". With his characters in the line, `ok:name-untagged` is not needed. That he is the minister of 1976 in Li's book is not in this entry: it rests on the name and the ministry only.
- `cal.1976.china-political-legal`: the reader's Check kept, the span of the posts corrected to 1968–72 (the Mao nianpu has him head of the ministry's revolutionary committee on Dec. 18, 1972).

## What the merger must do

- Merge after part 2b: three ops land on `cal.1966-12.china-mao`. If 2b's line has changed by then, rewrite the two `on:` texts to its new words.
- The two warnings are one case: `cal.1966.china-organization-2` against `cal.1966.china-organization` (Liu Xiangping made minister of public health). A distinct act: `./bib resolve cal.1966.china-organization-2 --take keep`. No duplicate to combine.
- Person rows for the session (I added none): `li-zhen-2: {name: Li Zhen, chars: 李震, polity: prc, apart: [li-zhen]}` (Zhou nianpu, III, 233 n.1; Chinese edition, 16). When it exists, tag and name him on `cal.1968-05-29.china-leadership-2`, `cal.1969-07-03.china-leadership` (named in its note), `cal.1976.china-political-legal` and `-2`, and take `ok:name-untagged` off the last two. The 3c audit's rows `zhang-bingchang` and `liu-xiangping` are still wanted.

## Passed over

The reader listed none. That holds for the items the reader was sent to do. The pages read hold no event that the earlier parts and audits have not entered, cited or passed over on R1, save the one below.

## Waiting for a Sonnet reader

- Chinese 523, the translator's note (譯註): Luo Ruiqing, after being struggled at the 1966 Shanghai meeting, jumped from a building and broke only his left leg. The tree has the act (`cal.1966-03-18.china-leadership-3`). A cite there, and a Check or a variant on "the Shanghai meeting" (the tree has the struggle in Peking in March 1966). An audit makes no first reading, so it waits.

## Leads (R50)

- The date of Li Zhen's 李震 death. Recalled, not verified: October 1973, which would put both 1976 entries outside R1's span. Where to look: the Zhou nianpu, III, for October 1973 (a scan without a text layer; I OCRed only eight pages of 1973 to look for his name and found none), the Ye Jianying nianpu, a biographical dictionary.
- The day Wang Dongxing left the vice-ministry.

## R0

Nothing in the brief or the message narrowed what is an entry; nothing was disregarded.
