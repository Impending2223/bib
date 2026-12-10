# Audit of Li Zhisui, part 2c (Dec. 9, 2026; Opus)

The patch is `inbox/2026-12-09-li-zhisui-2c.yaml`. The reader's account is "Reader 2c" and "Passed over (Reader 2c)" in `notes/book-checks/zhisui-private-life-of-chairman.md`. The audit corrected the patch in place. `./bib patch-check` now shows 0 errors and 19 warnings.

## What I read and checked

- The English edition, from the text layer, with the page heads checked: pp. 436–42, 449–51, 453–54, 457–62, 473–76, 481–84, p. 90 (Big Beard Wang) and p. 399 (the train talk as the tree has it), and the sketch of Mao Yuanxin on p. 659. The offset holds: the PDF page is the printed page plus 52 after the plates.
- The Chinese edition, as page images: pp. 422–25, 432–33, 436, 440–43, 459–60 and 467. The reader's rule holds: PDF page N holds printed pages 2N-62 (right) and 2N-61 (left).
- Every new entry's date, place, words, names and tags against those pages; the three add-words; the check and the variant; the two `follows`; "Made public".
- The tree and the ledger for each day and month the patch touches, and the open patch of part 2b, for duplicates.
- The "Passed over (Reader 2c)" section against R18 and R44, and the events on the reader's pages that neither 2b nor 2c entered.

## Mao Yuanxin's post: struck, outside the span

`cal.1966.china-army-2` and its variant are struck, and the ledger claim is released. Page 458 says only that Mao Yuanxin was made political commissar of the Shenyang Military Region "within a few years" of his letter of 1966. It says how long after, and the same book gives the year. Li's own sketch on p. 659 has him Liaoning party secretary in 1973 and political commissar in 1974. The Chinese (440) says "in a few short years" 短短幾年中, which agrees with 1974. Nothing in either edition puts the appointment in 1966. Setting it at 1966 gave the entry a date the book does not give, and contradicts the book's own year. By the book it falls in 1974, outside R1's span, so it is passed over under R1 (R18, out of the brief). Part 3c had passed it over on the same ground.

## Changes, entry by entry

- `cal.1966-01-02.china-mao-3` (the new staff at Nanchang). Mao is named in the line ("Mao's staff") and was not tagged: `name:mao-zedong` and "Mao Zedong" in Names added. The words hold against English 438 and Chinese 423–24. The Check on Zhang Yaoci holds: the Chinese has him in overall charge, 負責全面工作 (423).
- `cal.1966-01-02.china-mao-4` (Big Beard Wang retired). The line had "Wang Hui 王鬍子", which put the nickname's characters after the real name. 王鬍子 is "Big Beard Wang" (Chinese 424), so the characters now follow the nickname. "From Group One" struck: neither page says it. Mao tagged and named, as above. The real name and "since the late 1930s" hold (English 90).
- `cal.1966-01-02.china-mao-5` (new; Wang Dongxing goes back to the village that evening). The reader had these words as an add-words on `cal.1966-01-02.china-mao-2`, the entry in which Mao sends Wang back. Wang's leaving is a second act, with a part of the day of its own ("that evening", English 439; 當晚, Chinese 425), so by R17 and R25b it is its own entry, with the evening's time range, `follows` the entry in which Mao sends him back. The Chinese has Wang say afterwards that Mao asked not a word about the Four Cleanups (425); that is in the note.
- `cal.1965-11.china-mao` (the dose raised from November 1965). The "See" pointed forward to Dec. 1; a note points back. The Dec. 1 entry is now named inside the Check, said for what it is. The Chinese note on p. 440, which has Ye Qun's first visit to Mao in November 1965, is now cited for the month. The Check on the Chinese wording is kept: the Chinese has the dose grow from the time politics grew tense (425), and does not tie its start to Ye Qun's visit.
- `cal.1965-12-08.china-mao` (Mao barely sleeps during the Shanghai meeting). Holds against English 440 and Chinese 425. `follows` the meeting's entry added: the line says it is during the meeting (R25c).
- `cal.1966-01.china-mao` (Li finds the dose ten times the normal). Holds. The Check now gives the Chinese's timing too: after three more days of treatment, when the cough had gone (425). This is a separate act from 2b's `cal.1966-01-09.china-mao-cr`, in which Li raises the dose with Mao at midnight a week later.
- `cal.1966-02-08.china-mao` (Mao sleepless after the Feb. 8 meeting). Split. It held two acts: Mao's sleeplessness and Li's raising of the dose. The first stays here, with Mao back to normal after a week. The second is the new `cal.1966-02-08.china-mao-2`, which follows it. The edition difference goes with it: the English has Li raise the dose a little (450); the Chinese has him rearrange the times of the pills, 重新安排安眠藥的服用時間, and says nothing of a larger dose (433).
- `cal.1966-06-18.china-mao` (the swims at Shaoshan). Holds against English 460. The Check on the Chinese holds: its pp. 442–43 have no swims in 1966; the reservoir swim is Mao's of June 1959, with his remark about a thatched hut (442).
- `cal.1966-06-28.china-leadership-4` (Mao leaves Shaoshan). The add-words reworded to read as part of the line, and the Chinese cited for the same words (443: no air-conditioning, only a few electric fans; Mao decides to move to Wuhan).
- `cal.1966-08.china-mao-5` (Li tells Mao of Lin Biao's troubles). The troubles are those Ye Qun told Li (English 453–54), so the line now says so, and Ye Qun is tagged and named. "As telling would be a political crime" struck: it is Li's reason, not an act. The pinpoint is now 453–54. A `follows` on the visit's entry was tried and refused by `patch-check`: both are dated only to the month, and a link runs within one day.
- `cal.1967.china-mao-6` (Jiang Qing's charge against Li). The line had "In the Chinese edition ..." in it. The line now says what she said, and the note says which edition bears which part (English 483 for the first sentence; Chinese 467 for the whole). The Check said that the Chinese has Mao send Li because of the charge. The Chinese says Mao "probably" did, 大約是聽了江青的這些話 (467); the Check now says so. The Chinese has her spread it about, 宣揚.
- `cal.1963-05.china-four-cleanups-3` (the 1963 train talk). The add-words checked against English 475. They now record what Li said, as Pang Xianzhi reported it and Li confirms: that Mao does not want the people to have a moment of peace and would stir things up just as they begin to have enough to eat; and that Mao is a philanderer who takes advantage of young women. The reader's "as the harvests were improving" was not the page's: the page has the people starting to produce enough food. Pang is now in the line, so a `names` op tags him. The Check on the Chinese holds word for word against 459–60, except "afterwards": the Chinese has Lin Ke tell Tian Jiaying and Pang after the return to Peking (460), and the Check now says so. 475 and 399 are one talk: both have Li with Wang Dongxing and Lin Ke on Mao's train in 1963, against the socialist education campaign.
- `cal.1966-01.china-mao-2` (Mao's women companions). The Check that the English gives no count is struck. English 438 names the same four as the Chinese (a nurse, two confidential clerks and Zhang Yufeng), only without a number. So there is no difference between the editions.

## The four edition differences kept as Checks

I read both pages again for each. All four hold: Zhang Yaoci in overall charge (Chinese 423); the dose raised or the times rearranged (English 450, Chinese 433); no swims in 1966 in the Chinese (442–43); the train from Wuhan in the Chinese, after Hangzhou in the English (459; 399). The pension in the English only (Chinese 424) holds too.

## What the merger must do

- Keep every same-day and same-month warning with `./bib resolve ID --take keep`. Each is a separate act: the staff, Wang Hui's retirement and Wang Dongxing's return on Jan. 2, 1966; the finding of the dose and the women companions in Jan. 1966; Mao's sleeplessness and Li's dose on Feb. 8, 1966; the swims and 2b's couriers on June 18, 1966; Li's report on Lin Biao and He Long at the plenum (`cal.1966-08.china-leadership-55`) and 2b's four August entries; Jiang Qing's charge and Yang Chengwu's summer trip (`cal.1967.china-leadership-142`) and 2b's five 1967 entries; the dose of Nov. 1965 and Mao's train south (`cal.1965-11.china-leadership-4`). Nothing is a duplicate to combine.
- Merge part 2b first. `cal.1966-01.china-mao` sits beside 2b's `cal.1966-01-09.china-mao-cr` (Li raises the pills with Mao); they are two acts.
- The ledger matches the patch: 12 adds, 12 claims; `cal.1966.china-army-2` released.

## Persons named with no name key

For `sources/people.yaml` at the merge, in the series' form (characters as the Taipei edition prints them):

- Qu Qiyu 曲琪玉, head of Mao's security guards (Chinese 423).
- Zhang Yufeng 張玉鳳, train attendant (Chinese 424).
- Wang Hui, "Big Beard Wang" 王鬍子, Mao's barber (English 90; the Chinese gives only the nickname).
- Wu Xujun 吳旭君, head nurse (in the notes only here).
- Zhou Fuming has a key, `zhou-fuming`, with no characters; his are 周福明 (Chinese 423–25). The same key is on `cal.1969-04-07.china-leadership` (Mao sees Zhou Fuming, head of the Erqi locomotive works). That may be another man; if so, the register needs a second row with `apart:`.

## What waits for a Sonnet reader

An audit makes no first reading. These events are on the reader's pages and have no entry, here or in part 2b:

- English 458; Chinese 440: after Mao Yuanxin's letter of apology (1966, when the Cultural Revolution began), Jiang Qing takes him under her wing as her chief lieutenant (江青將毛遠新納為麾下大將).
- English 460: at the Dishuidong, June 18–28, 1966, Mao talks of his childhood there (the rock he kowtowed to on Big Drum Hill; the Tiger Resting Pavilion). The reader should rule whether R18 (private remarks) takes it out.

## Passed over

The reader passed nothing over. The audit adds one row:

- 458, 659; Chinese 440 | 1974 | Mao Yuanxin made political commissar of the Shenyang Military Region | outside the brief (R1)

## R0

The brief opened with R0, and nothing in it narrowed what is an entry. The only ground used to strike is R1.
