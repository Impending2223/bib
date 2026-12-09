# Audit of Li Zhisui, part 2e (Dec. 9, 2026; Opus)

The patch `inbox/2026-12-09-li-zhisui-2e.yaml` was corrected in place. `./bib patch-check` shows 0 errors and 6 warnings. Every warning is a "one event?" or "a duplicate?" flag on the three new July 1963 entries, and each is a separate act (see "What the merger must do").

## What was checked

- The English edition, read again from its text layer: printed pp. 399–411 and 460, and the note to p. 460 on p. 647. The PDF page is the printed page plus 52 at all of these (the page heads checked at 409, 410, 411 and 460; p. 401 and p. 412 open chapters and print no number).
- The Chinese edition, read again as page images: pp. 386–87, 396–97, 442–45 and 449 (PDF page N holds printed 2N-62 on the right and 2N-61 on the left).
- Every op against its page: dates, `at:`, places, words, names and tags, pinpoints, `on:`, Checks, "See", `follows` and "Made public".
- Each new entry against the tree's entries of its month (Sept. and Oct. 1962, July 1963, Mar. 1968), the ledger, and part 2d's patch, which is not yet merged.
- The reader's "Passed over" list against R18 and R44, and the pages read for any dated event the list and the tree both lack.

## Changes, item by item

**Item 1: English 401, Chinese 387 (`cal.1962-10.china-four-cleanups`, struck).**
- The entry is struck and its ledger claim released. The "wide public notice" is no act of its own. Nobody does anything on a day: it is how the public took Jiang Qing's appearance once the paper printed it. One event is one entry (R17), and the tree already has the event in two entries.
- It belongs on the photograph's entry, `cal.1962-09.china-leadership-2`, not on the reception of Sept. 29. Chinese 387 sets the sentence beside the paper's earlier photographs of Wang Guangmei and says her appearance drew "even more" (更) notice than those. So the notice is the paper's readers'. An `add-words` puts "Jiang Qing's appearance draws wide public notice, by Li Zhisui's account." at the end of that line, cited to English 401, and a `cite` adds Chinese 387 for the same words.
- The rest of the reader's line was Li's later judgment of the appearance, kept in the gloss under R19b (nothing dropped): that the appearance broke a standing bar on her taking part in politics, which protocol overrode (English), or from then on broke the Party's rule that she not do so in the name of the Chairman's wife (Chinese). Under R19b it goes in a gloss. An `edit` (base `d9090d2a`) gives `cal.1962-09-29.china-leadership`, the appearance, a "Commentary" gloss with both editions' wording and pages. The English also has her appearance foretell an active political role over the arts; the Chinese, her power over politics, culture and the arts. Both are in the gloss.
- The month and the thread the session asked about no longer arise. Li gives no month for the notice. The tree's two entries are both filed under `china-four-cleanups`, as the reader's was; that is the tree's filing, not this patch's, and the session may wish to look at it.

**Item 2: English 410–11, Chinese 396–97 (the July 1963 entries).**
- `cal.1963-07.china-leadership-6` (edit, `kind: correct`, base `f24b891b`, still current). The cut to one act holds: Li gives Mao's rebuke as a talk of its own, after the incisions had begun to heal, and it is now `cal.1963-07.china-mao-2`. The pinpoints were 410–11 and 396–97; the act is on English 410 and Chinese 396 alone, so the note now says so. Li's reason, which both pages give, goes into the line: he feared Mao would swim at Beidaihe and the wound be infected again (410; 396). `place: peking` is set: both editions have Mao ill in Peking (English 411; Chinese 397). The tag `ok:fields-place` is taken off. The note's sentence on the cut names the pages of the rebuke and no longer says "is its own entry".
- `cal.1963-07.china-mao` (Jiang Qing's complaint). "Irritated" and "grumbles" are cut to "displeased" and "complains"; the line now gives all she says: the other leaders will not go without Mao, cannot take a holiday while he is ill in Peking, and the summer is lost. The Chinese pinpoint is 396–97, not 397: 江青十分不高興 is on 396. `at: before 1963-07-11`, as on `-6`, and `place: peking`. "See" now names `cal.1963-05.china-leadership-9`, the episode's first entry, which every other entry of the illness names (part 2d's included), in place of `-6`. A `follows` op sets it after `-6`: her displeasure is at Li's act, and the line says so. The Check on the editions is rewritten: both have the point about a holiday while Mao is ill; only the English has her ask what Mao would do if he wanted to meet the leaders.
- `cal.1963-07.china-mao-2` (Mao's rebuke). The line now has Mao's own ground, that on the train Li had called the illness no problem and it turned serious (English 411; Chinese 397, 你起先給我看，說得毫無問題). "Check: the day and the month" was wrong in its reason: neither edition puts the talk at the end of June. It is now "Check: the day", with Li's placing of it beside the mid-July complaint. `place: peking`. "See" now names `cal.1963-05.china-leadership-9`.
- Order: the rebuke and Zhang Yufeng's item are left without `follows`. Li tells them in that order, but a memoir's narrative is no chronology, and nothing on the pages gives the order. Part 2d's entries end at the end of June, a month before these; a link runs within one day, so there is none across the months.

**Item 3: English 411, Chinese 397 (`cal.1963-07.china-mao-3`, Zhang Yufeng).**
- Held to R18, it is an entry. It is the Chairman's illness and who was held to blame for it, among the staff who treated him. R18 puts a principal's health in, and the line records an act: Li's refusal to clear her.
- The wording is held to the page. "Upset" is the English page's word (Chinese 憤恨不平); "Mao blames her too, until his death" is the page's report, given as Li's. "Infection" is now "illness", the English page's word. Li's view that she must have squeezed it unwashed, and his own lasting grudge, stay out of the line (the prose standard). The quoted Chinese is now the sentence as printed, 推卸搔、擠的責任 (the reader dropped 搔 and wrote 為 for the page's 爲).
- The Check now says why July: the page gives no time, and the passage follows Mao's talk of July. Zhang Yufeng has no name key (below).

**Item 4: the note to English 460, Chinese 449 n.1 (`cal.1968-03.china-leadership-3`).**
- The reader's `edit` of the note is withdrawn. It took a word out of the parenthetical on p. 460 that says the text page gives no month. That word is right: the text page (460) gives the death and the lost body; only the note gives the month. Only the note gives March 1968.
- The English cite was "460 n.", which reads as a footnote on p. 460. The book's notes are at the back, keyed to the text page; this one is printed on p. 647. The cite is now "647 (the note to p. 460: the death, and the month)".
- Both notes say only that Fu died in March 1968. They do not bear out "president of the Chinese Medical Association" or "persecuted to death", which are the Wengao's. Each cite's parenthetical now says what it is for: "the death, and the month". The Chinese cite keeps the note's words.

## The reader's list of items passed over (R18, R44)

The reader passed nothing over. The audit found no dated event on the pages read that is missing from both the tree and the open patches. Checked by id: the airport welcome and the banquet for Hartini Sukarno (`cal.1962-09-23.china-leadership-5`, `-6`, which already carry Chinese 387's date of the 27th as a Check); Tao Zhu's villa at Dishuidong (`cal.1960.china-mao-9`); the first edition of the *Quotations* (`cal.1964-05.china-leadership-4`, citing English 412, which is the right page); Fu Lianzhang's letter, Mao's reply and his seizure (`cal.1966-09-03.china-leadership`, `cal.1966-12-28.china-leadership-5`, `cal.1966.china-leadership-129`); and the June 1966 days at Hangzhou, Shaoshan and Wuhan on Chinese 442–45 (the tree's June and July 1966 entries).

## What the merger must do

- Part 2d was merged while this audit ran; patch-check was run again after it and shows 0 errors. The July entries name only ids in the tree (`cal.1963-05.china-leadership-9`, `cal.1963-07.china-leadership-6`).
- The 6 warnings: keep `cal.1963-07.china-mao`, `-2` and `-3` with `./bib resolve ID --take keep`. Each is a separate act from the others and from `cal.1963-07.china-leadership-5` (Mao on Chen Yun) and `-6` (Li keeps Mao from Beidaihe). None is a duplicate to combine.
- The two edits carry bases `f24b891b` (`cal.1963-07.china-leadership-6`) and `d9090d2a` (`cal.1962-09-29.china-leadership`), read from `./bib show` during this audit.
- The ledger: three claims under the patch, for its three adds. The claim on `cal.1962-10.china-four-cleanups` was released with `./bib ledger drop`.

## A question for the owner, and the default taken

- The question: is a public reaction that a memoir reports, with no actor of its own and no date apart from the act's ("aroused widespread public attention"), an entry of its own, or a part of the entry of the act it reacts to (R17: one event, one entry)?
- The default taken: a part of that act's entry, put into its line by `add-words`. The memoirist's judgment of what the act meant goes into the gloss of the act's entry (R19b).
- Where it applies: `cal.1962-09.china-leadership-2` and `cal.1962-09-29.china-leadership`. To overrule, the struck entry comes back from the reader's patch as it stood before this audit, dated "Sept., after the 30th" rather than October, since Li ties the notice to the paper of Sept. 30 and gives no month.

## What waits for a Sonnet reader

Nothing. The audit found no unentered event on the pages read.

## Persons named with no name key

The audit changed nothing in `sources/`. Zhang Yufeng, named in `cal.1963-07.china-mao-3` (and in part 2d's `cal.1963-05.china-mao`), has no key; the entry carries `ok:name-untagged`. The form the series uses: "Zhang Yufeng", key `zhang-yufeng`, characters 張玉鳳 as the Taipei edition prints them (张玉凤 in the simplified form the register mostly uses). The 2d audit listed her too; one row serves both.

## Works with no card

None. Every work cited has a card: `w.zhisui-private-life-of-chairman`, `w.zhisui-mao-zedong-siren-yisheng`.

## R0

The message and the brief opened with R0 and set no other limit. Nothing was disregarded. One entry was struck, not as passed over but as the same event as two entries already in the tree (R17); its words were moved into them, nothing dropped.
