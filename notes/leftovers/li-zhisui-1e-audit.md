# Audit of Li Zhisui, part 1e (English pp. 340–354; Chinese pp. 320, 326, 330–333, 337, 339), Dec. 9, 2026

The audit of `inbox/2026-12-09-li-zhisui-1e.yaml` and of the section "Reader 1e" in `notes/book-checks/zhisui-private-life-of-chairman.md`. Opus auditor; brief `notes/briefs/li-zhisui-audit.md`.

## What I checked

- The English edition, read again from its text layer, every page from printed 340 to 354 (the PDF page is the printed page plus 36; the page heads checked).
- The Chinese edition (Taipei, 1994), read again as page images: pp. 320, 326, 327, 330, 331, 332, 333, 337, 338 and 339 (two printed pages to an image; an even page is the right half).
- Every op of the patch against the pages: dates, `at`, times, places, words, names and tags, the cite's pinpoint and `on:`, the Checks, the `follows` links, and "Made public: 1994."
- Each new entry against the tree's entries of the same day, month or year, against the ledger, and against the pending patches in `inbox/` (1d above all, and 2b), for duplicates.
- Whether the patch restates what parts 1b, 1c or 1d hold. It does not. Su Zonghua's letter and suicide (English 354, Chinese 339) are in no merged entry and in no pending patch: the tree's `cal.1966.china-mao-4` holds only his jailing and his letters to Li. Part 1d's `cal.1961-02.china-mao-2` (Jiang Qing tells people Li has changed) is not restated here; the reader rightly left it to 1d.
- The reader's two "Passed over" rows against R18 and R44, and every page for events neither entered nor listed.
- The days the patch touches, read together for their order (R25c).
- `./bib patch-check` on the corrected patch: 0 errors, 28 warnings, all "one event?" and "a duplicate of ...?" notices (below).

## Changes to the patch, and why

### The new entries

- `cal.1960.china-mao-19` (Group One's privileges; English 340–41, Chinese 326). The line had "Zhongnanhai." as its scene and `place: peking`. The acts it names are done on travels and by coastal provinces' public security departments, so neither page places them in Peking. The place and the opening word are struck; the entry takes `ok:fields-place`, since Zhongnanhai is named only as where the other cadres resent it. The sellers are now the coastal provinces' public security departments, as the Chinese 326 has them (公安廳); the English 340's "public security officials" and its "Taiwan spies arrested on the mainland" stay in the Check. "Good goods" is now "goods out of town free or at low prices". The other cadres' resentment (English 340–41; Chinese 326, 側目以視) is in the line. "See" pointed forward to the October rectification; it is now "The rectification: [[...]]".
- `cal.1960.china-mao-20` (Jiang Qing's staff and Li's mediation; English 347, Chinese 332). The line said the staff were unhappy "with her"; the pages say they were unhappy and full of grievances, and that she complained of them constantly. The line now says that. Its "See" pointed forward to Li's arrival in late December and is struck. The `ok:fields-place` tag, which silenced nothing, is struck.
- `cal.1960.china-mao-21` (Tian Jiaying's remark; Chinese 320). The page has "as Tian Jiaying told me" before "already too left; to oppose right deviation now must go further left", and then "it seems the losses are not yet enough, more tuition must be paid". The page does not show whether that last clause is Tian's or Li's. The line kept it as Tian's ("he says"). It is now out of the line and in a Check, with its words. "See" pointed forward to the Jan. 7 meeting; it is now "The Shanghai meeting: [[...]]".
- `cal.1960-10.china-mao-3` (Wang's report to Mao that Ye should stay out; Chinese 326) and `-4` (Wang tells Li why he spares Ye; English 341, Chinese 326). Neither page says where either talk took place. "Zhongnanhai." and `place: peking` are struck from both (R59, 10; R25a). In -3, "(the entry above)" now names `cal.1960-10.china-leadership-26`, and "See" is "The rectification: [[...]]". The character 爲 is now as printed.
- `cal.1960-12.china-mao-10` (the daily round at the Islet; English 348, Chinese 333). The line repeated the dancing parties of the tree's `cal.1960-12.china-mao-7` ("dancing parties or films fill the evenings") and the hour activities began, which only the English gives. It is compressed to what both editions give: her rising and her nap, the films, walks, photographs and weekend dances, the meals apart. Its `follows` on -9 stands (Chinese 333, 於是).
- `cal.1961.china-mao-19`, `-20`, `-21` (the Garrison Corps grows; Corps cadres into the Guards Bureau; the Eighth Bureau's merger prepared; English 344–45, Chinese 330–31). Kept as written. Their place, Peking, is the seat of the Guards Bureau and the Corps, as in the tree's `cal.1961.china-leadership-87`. The Chinese 330–31 bears each line.
- `cal.1961-01-18.china-mao` (Li goes from Mao's bedroom to Wang; Chinese 337). The page dates the visit to Mao "一月十八日夜" and has Li go to Wang "立刻", at once. The entry now takes the night, as `cal.1961-01-18.china-leadership-6` does: `time_range` 14:00–16:00Z, `time_band: night`, `time_zone: Asia/Shanghai`, with "The words:" in the note. The `ok:fields-time` tag is struck. The Check "Wang's answer is not given on the page" is struck: it asked for nothing to verify, and the parenthetical says the page refers back to Wang's later account.
- `cal.1961-02.china-mao-4` and `-5` (the doctors' plea to Li; Li relays it and Jiang Qing's retort; English 352, Chinese 337). Checked; they stand. They are distinct from 1b's and 1c's late-February entries (-22, -28, -33, the new `cal.1961-02.china-mao`, -27, -34).
- `cal.1966.china-mao-12` (Li's letter for Su; English 354, Chinese 339). The line had Li attest that Su "was conscientious in treating Jiang Qing at Guangzhou". On the Chinese 339 that is what Su's three letters said; the English 354 has Li attest "to his innocence". The line now says Li attests that Su is innocent of the "anti-party, anti-Jiang Qing" charges (English 353–54; Chinese 339). "He has no reply" is "No reply comes". Shanghai in the line is the addressee, not the scene, so the entry takes `ok:fields-place`.
- `cal.1966.china-mao-12` and `-13` (Su's suicide). They carry no `follows`, and cannot: two year-dated entries can be linked only where both stand at one `at:` point (tools/bib/dayorder.py), and neither page places the letters, the letter for Su or his death anywhere in the year. Their notes now state the order in words, with its page: "After Su's letters: [[cal.1966.china-mao-4]]" (English 353–54) and "After Li's letter: [[cal.1966.china-mao-12]]" (English 354, "shortly thereafter"). The year itself stays a Check: both editions say only "the Cultural Revolution".

### The ops on tree entries

- The three `edit`s (`cal.1960.china-mao-14`, `cal.1960-12.china-mao-8`, `-9`) change only the script, simplified to traditional, as the Chinese edition prints. Bases checked fresh. They stand.
- The `add-words` on -8 ("Her face darkens.", Chinese 333: 面色沉下來沒有說話) stands.
- The `cite` on `cal.1960-10.china-leadership-26`: its `on:` named the sentence on Ye and the sentence on Li Yinqiao's woman friend. The Chinese 326 says nothing of the woman friend. The `on:` now names only "Ye Zilong 叶子龙 is spared public attack, criticism of him in writing only;".
- New `follows`: `cal.1960-10.china-leadership-26` (the rectification opened with Mao's agreement, Ye spared) after `cal.1960-10.china-mao-3` (Wang's report to Mao), on the Chinese 326, where Mao's view answers Wang's report.
- New `edit` on `cal.1961-01.china-mao` (Jiang Qing's grade): a gloss, *Commentary*, with Li's reading of her illness as political (English 349). The reader listed it as owed (R19b) and did not add it.
- The `follows` putting `cal.1961-02.china-leadership-22` after `cal.1961-02.china-mao-5` (Chinese 337, 後來) stands.

## The reader's "Passed over" rows, tested against R18

- 349–50, Li's reading of Jiang Qing's illness: the author's later judgment. R19b puts it in a gloss, now added (above).
- 354, Jiang Qing tells people Li has changed: already entered, as part 1d's `cal.1961-02.china-mao-2` (pending), with both editions cited.

## What the merger must do

- Take `--take keep` on every "a duplicate of ...?" warning of this patch. I read each flagged pair; none tells the same act. The one exact-day pair is `cal.1961-01-18.china-mao` (Li asks Wang) and `cal.1961-01-18.china-leadership-6` (Li's talk with Mao, which it follows). The rest are entries of one month or one year in `china-mao`: `cal.1960-10.china-mao-3` and `-4`, `cal.1960-12.china-mao-10`, `cal.1960.china-mao-19`, `-20`, `-21`, `cal.1961.china-mao-19`, `-20`, `-21`, `cal.1961-02.china-mao-4` and `-5`, `cal.1966.china-mao-12` and `-13`. No pair is to combine.
- Merge 1d before or after this patch in either order: the two claim no common id and add no common event.
- After the merge, `cal.1960-10.china-leadership-26` should follow `cal.1960-10.china-mao-3`, and `cal.1961-02.china-leadership-22` should follow `cal.1961-02.china-mao-5`.
- Script: the reader's new entries and the three edited lines are in traditional characters, as the Chinese edition prints. The other entries of parts 1b, 1c and 1d on these pages keep simplified forms (`cal.1960-10.china-leadership-26` among them). That is for the session.

## Persons named with no name key, for sources/people.yaml at the merge

- Su Zonghua 粟宗華, president of the Shanghai Psychiatric Hospital, psychiatrist and neurologist (English 352; Chinese 337). Suggested row: `su-zonghua: {name: Su Zonghua, chars: 粟宗華, polity: prc}`. Once it is in, `cal.1966.china-mao-12` and `-13` take `name:su-zonghua` and "Su Zonghua" in their Names (and the tree's `cal.1966.china-mao-4` and `cal.1961-02.china-leadership-22` too).
- Every other person in the new lines has a key: Li Zhisui, Jiang Qing, Mao Zedong, Wang Dongxing, Ye Zilong, Li Yinqiao, Tian Jiaying.

## What waits for a Sonnet reader

These are on the pages of this run and are neither entered nor listed. R18 takes none of them out.

- English 347, Chinese 332: from Li's return to Group One at the end of 1959, talk runs in Group One that Jiang Qing is "too nice" to Li, and Ye Zilong and Li Yinqiao add to it. The tree has the rumor only as what Li told Jiang Qing (Jan. 10, 1961) and Mao (Jan. 18, 1961) and as what Mao heard (`cal.1960-12.china-mao-5`); the spreading of it is not an entry.
- English 343: Mao has just received a report from Xinyang blaming counterrevolutionaries when he names Xinyang at the dinner of Dec. 26, 1960. The tree has the Xinyang reports of December 1960 (`cal.1960-12-22.china-leadership-5` and after); the page is not cited on any of them.

## Under R0

I limited nothing by any ground but R0, the reader's brief and the owner's words. I set nothing aside as of less use. Nothing in the brief I was given narrowed the work, so nothing was disregarded.
