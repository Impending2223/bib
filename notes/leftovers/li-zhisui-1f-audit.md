# Audit of Li Zhisui, part 1f, Dec. 9, 2026

The audit of `inbox/2026-12-09-li-zhisui-1f.yaml` and of the sections "Reader 1f" and "Passed over (Reader 1f)" in `notes/book-checks/zhisui-private-life-of-chairman.md`. Opus auditor; brief `notes/briefs/li-zhisui-audit.md`. Rulings touched: 77, 114; the reader's brief, R0 and R59. Ruling 156 does not apply.

## What I checked

- The English edition, pp. 343, 347, 358–63, 400–02 and 407–10, from the text layer (the PDF page is the printed page plus 36 to p. 368, plus 52 after the plates; the head of each page checked).
- The Chinese edition, pp. 327–28, 331 (the chapter's note on Xinyang), 332, 343–48, 387 and 394, as page images, read by eye. The PDF page is half the printed page plus 31; the even page is the right half of the spread.
- Every op of the patch against those pages: dates, `at`, places, words, names and tags, cites and their pinpoints, Checks, the variant, the order sentences and "Made public: 1994."
- Each new entry against the tree's entries of the same year or month in `china-mao`, against the ledger and against the open Li Zhisui patches (2b, 2c, 3d), for duplicates. Every pair that patch-check flags was read.
- The six disagreements between the editions that the reader kept as Checks, against both pages. All six hold as the reader states them. I added two the reader missed (below: the order of Wang's scene with the guard, and "some" against "many").
- The "Passed over" rows against R18 and R44, and the reader's pages for events neither entered nor listed.
- `./bib patch-check` on the corrected patch: 0 errors, 26 warnings.

## What I changed, and why

The patch now holds 13 new entries (13 less 3 taken out, plus 2 from splits) and 14 other ops. The ledger matches: I released `cal.1961.china-mao-34`, `cal.1960.china-mao-16` and `cal.1964.china-mao-7`, claimed `cal.1961.china-mao-35` and `-36`, and re-claimed `-9` and `-28` with words that fit their new lines.

### Two duplicates of the tree, and one of the Wuxi entry, taken out

- `cal.1960.china-mao-16` (a guard refuses Mao the groin massage, English 359) restated the tree's `cal.1960.china-leadership-122`. Taken out. A `check` on `-122` now says that, by English 359, the guard said "This is a job for a woman" to Li just before he left, not to Mao, and that the Chinese edition, 343–44, does not tell it.
- `cal.1964.china-mao-7` (Mao and the guard on the train, English 359) restated the tree's `cal.1964.china-leadership-59`. Taken out. A `check` on `-59` says the Chinese edition does not tell it. Li's later reading of the incident ("a homosexual strain", then an appetite "for any form of sex") was passed over by the reader as the author's judgment. R19b puts later commentary in a gloss: an `edit` now gives `-59` a *Commentary* gloss with it.
- `cal.1961.china-mao-34` (Mao and the woman's sister, English 362) is the Wuxi visit of December 1961. The English sentence on the "dalliance" with the sister leads straight into the Wuxi story, and the Chinese, 347, has the second sister 二姊 only at Wuxi, kept three nights. The tree's `cal.1961-12.china-leadership-19` holds it ("spends three days with the two women") and cites both pages. Taken out.

### The guard incident (English 359; Chinese 344): one act an entry

- `cal.1961.china-mao-9` held three acts: the fondling in the duty office, the woman's report to Mao in his bedroom, and Mao's call for Wang. It is now the fondling alone, with her curse and her leaving. "Count out" the pills became "has come for" them (the Chinese has 取, fetch). Wang came off its names and tags.
- New `cal.1961.china-mao-35`: she goes to Mao's bedroom and tells him; that night Mao sends for Wang (當夜毛將汪東興叫來, Chinese 344). One sitting.
- `cal.1961.china-mao-28` held two acts in two rooms: Wang's scene with the guard, and Mao's talk with Wang on what to do with him. It is now the scene alone: Wang shouts at the guard, stops his duty and takes his pistol (the duty stopped is the Chinese's alone).
- New `cal.1961.china-mao-36`: Mao and Wang confer; Mao wants the guard jailed; Wang proposes a routine transfer out of Peking; by the Chinese, Mao agrees. "Mao agrees to Wang's proposal" was in the reader's line as plain fact; the English has only Wang demur, so the assent is now the Chinese edition's.
- A Check the reader missed: the editions differ on the order of the scene and the talk. English 359 has Wang shout at the guard, then confer with Mao, then take the gun; Chinese 344 has Wang come out of Mao's bedroom (汪從毛臥室出來後) before he goes to the guard. So `-28` and `-36` carry no order between them, and `-28`'s note says why.
- `cal.1961.china-mao-29` (the transfer two days later) is unchanged in substance; the Chinese cite now comes first, since the two days and the formal talk are the Chinese's alone.
- Order. Plain-year entries with no `at` cannot take a `follows` field: patch-check refuses it as "an entry of another day" (I tried). The reader was right. The order stays in "The order:" sentences: `-35` after `-9`; `-28` and `-36` after `-35`; `-29` after `-36`. The same holds for `cal.1961-02.china-mao-6`, whose month-dated pair has no `at`.

### The Railway Corps woman (English 361–62; Chinese 346–47)

- `cal.1961.china-mao-30`: the characters 鐵道兵政治部文工團 stood after "the Railway Corps woman", which they do not gloss (they name the troupe). Dropped; `-16` carries them. "In Group One's quarters" added from the Chinese, 346 (住在一組).
- `cal.1961.china-mao-32`: "tells Li she is tired of living" was a reading; English 362 has her ask Li what kind of life it is, "half in the dark and half in the open", and the Chinese, 347, has her say it to Li. The line now gives her question. The second sentence, that she meant to use the trip to make the relation open, is Li's account of her aim, not an act: it moved to the Chinese cite's parenthetical. Mao is no longer named in the line, so his name and tag came off. The pinpoint for her words is 362.
- `cal.1961.china-mao-33`: "no longer young or pretty" and "an older woman and plain" were Li's judgments of a woman's looks; struck. The Chinese has Mao have her bring the sister-in-law (毛曾讓她將大嫂帶來見過一次); the line now says so. A Check gives what each edition has.
- Order. `cal.1961.china-mao-17` (Wang has her lodged apart) followed `-16`. With `-30` and `-31` now between them, and `-17`'s own words "who now travels with Mao", it follows `-31`: one `follows` op takes out the link to `-16`, with its reason, and one adds `-31`, with its page.

### Other new entries

- `cal.1960.china-mao-15` (the talk in Group One on Li and Jiang Qing, English 347; Chinese 332): "Mao grows suspicious" was Li's reading of Mao's mind, not an act; struck, with Mao's name and tag (the same ruling as the 1d audit's on Wang's mind). "Too kind" became "unusually kind" (太不尋常). `when` is now "1960, by Dec.", to fit its `at: before 1960-12`. The "See" to the December entry pointed forward; it moved into the Check.
- `cal.1962.china-mao-4` (Zhang Yufeng's parentage, English 408; Chinese 394): the line put 1944 on her mother's service in both editions. The English has her born in 1944 of the liaison; the Chinese has her mother a servant in 1944. The line now gives each. "Mudanjiang county" became "Mudanjiang" (the Chinese has 牡丹江區). "He never learned" became "Li never learned" (R57). Mao's suspicion stays in the line as the outcome of her telling, by Li's account, which the Chinese says he had from Mao.
- `cal.1966.china-mao-15` (the women of the Cultural Revolution): the Check now adds that the English has "some" and the Chinese many (許多).
- Held as written: `cal.1961-02.china-mao-6` (Chinese 344: 她當時就想拿出去發表，被毛阻止了).

### The *Renmin ribao* photograph, `cal.1962-09.china-leadership-2`

- The words added hold against English 401 and Chinese 387, with two fixes. The first add-words read as if Mao shook hands at the time of the photograph's printing; it now opens "In the photograph". The second now gives Deng's and Zhou's characters as the Chinese prints them (鄧穎超, 周恩來), and "half his face showing" for 只露出半面.
- The cites' parentheticals now say only which claims each page bears: the photograph, and (English only) that it was the first of Jiang Qing published; neither page gives the paper's pages.
- The Check said nothing the add-words do not now say about Deng and Zhou. It is now one sentence on the day: Li has the photograph printed the day after the meeting of Sept. 29, on Sept. 30.
- The variant is in the right form for a field (`field: date`, `value: '1962-09-30'`, witness, reads, at), as `tools/bib/addops.py`, STYLE 9, and the tree's other date variants have it. Its `reads` now quotes Li's words. A second variant gives the Chinese edition's reading (三十日, 387). The entry stays dated September: a memoir does not settle the day (R22).

### The Xinyang report, `cal.1960-12-22.china-leadership-5`

- The `cite` of English 343 on the sentence "The report calls the matter a counterrevolutionary restoration and half a year of class revenge, and aims to finish the democratic revolution by the spring festival and the five winds by the end of May" was taken out. Li's page says only that Mao had just received a report from Xinyang county blaming counterrevolutionaries and feudal elements. It does not bear out the class revenge, the spring festival or the five winds, and does not show the report is this one (R32: a source that does not bear out a claim is no cite for it).
- The Check stays, reworded: Li's report, the dinner of Dec. 26 it precedes (`cal.1960-12-26.china-mao`, which already cites 343 for the receipt), and that the page does not show it is this report. The Chinese, 327–28, names no report: its one note on Xinyang (Chinese 331, note 1) says only that the county was ruined by famine.
- The 1e audit's item is settled by this: Mao's receipt of the report is in the line of `cal.1960-12-26.china-mao`, cited to English 343.

## The reader's "Passed over" rows, tested against R18

- 358–59, Li's reading of Mao's sexual appetite: later commentary; now the gloss on `cal.1964.china-leadership-59` (R19b).
- 362, the woman's pride and Wang's concern: Li's characterization, no act. Wang's act on it is the tree's `cal.1961.china-mao-17`.
- 363, Wuxi: in the tree and cited (`cal.1961-12.china-leadership-19`).
- 363, Li on the women as corrupted: the author's reading of persons, no act.
- 354, Su Zonghua: entered by part 1e.
- Added by the audit: 358 (Chinese 343), two remarks to Li by young women of Mao's circle about Mao, undated: private (R18), no bearing on public business.

The reader's section also says the two events on p. 359 are new; they were already in the tree, as above.

## What the merger must do

- Take `--take keep` on every "a duplicate of ...?" warning of this patch: `cal.1961.china-mao-9`, `-28`, `-29`, `-30`, `-31`, `-32`, `-33`, `-35`, `-36`; `cal.1961-02.china-mao-6`; `cal.1962.china-mao-4`; `cal.1966.china-mao-15`; `cal.1960.china-mao-15`. I read each flagged pair. None tells the same act. The near pairs: `cal.1961.china-mao-30` and `-31` against `-16` and `-17` (the first night and the lodging apart are other acts); `cal.1961-02.china-mao-6` against `cal.1961-02.china-leadership-7` (the writing of the poem, not the wish to publish it); `cal.1966.china-mao-15` against `-11` (one woman's marriage); `cal.1960.china-mao-15` against `cal.1960.china-mao-6` (Ye Zilong's gossip about Mao's private life, not about Li and Jiang Qing). No pair is to combine; the true duplicates are out of the patch.
- The patch's `follows` ops on `cal.1961.china-mao-17` name `-31`, which this patch adds: merge it whole.
- Script: the new lines are in the traditional characters the Taipei edition prints, as in parts 1d and 1e.

## Persons with no name key

- Zhang Yufeng 張玉鳳 (already owed): `cal.1962.china-mao-4`. Once she has a row, the entry takes `name:zhang-yufeng` and "Zhang Yufeng" in its Names.
- No one else named in the new lines lacks a key. The guard, the woman friend, the Railway Corps woman, her sisters and her sister-in-law are unnamed in both editions.

## Works with no card

None. Both editions are carded.

## What waits for a Sonnet reader (then an Opus audit)

These are on the reader's pages and are neither entered nor listed. R18 takes none of them out.

- English 409–10 (Chinese 394–95): Wang Dongxing presses Li to let other doctors come, against Li's view; Li tells Mao, who agrees that Ji Suhua may come; Mao talks with Ji on the train. The tree's `cal.1963-05.china-leadership-9` bundles several acts (Li's first treatment, the call to Shi Shuhan, Shi's word to Zhou Enlai, Ji's flight to Nanjing, the first incision), and `cal.1963-05.china-leadership-10` two incisions: a reader should split them, one act an entry.
- English 401 (Chinese 387): once Jiang Qing takes up political work, she calls on Li far less with her complaints and her quarrels with her nurses (from late 1962). Also on 401 and 387: her appearance draws wide public notice.

## Under R0

I limited nothing by any ground but R0, the reader's brief and the owner's words. I set nothing aside as of less use. Nothing in the brief I was given narrowed the work, so nothing was disregarded.
