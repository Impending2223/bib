# Audit of Li Zhisui, reader 2h (Dec. 10, 2026; Opus)

The patch `inbox/2026-12-10-li-zhisui-2h.yaml` was corrected in place. It had 61 ops. It now has 73: 4 `add`, 25 `edit`, 29 `cite`, 8 `variant`, 2 `check`, 2 `add-words`, 2 `names` and 1 `follows`. `./bib patch-check` shows 0 errors and 8 warnings. All 8 are same-day or same-month warnings on the four new entries. Each new entry is a distinct act, so the merger takes `--take keep` on each. Every edit's base was read again from `./bib show` at the end of the audit, and all 25 match.

The brief named the patch `2026-12-09-li-zhisui-PART`. The patch on disk is dated Dec. 10 and is the one audited. Nothing was disregarded under R0.

## What was checked

- The English edition, pp. 440–445, 451–453, 457–458, 460–468, 476, 479, 486, 491, 502, 510, 517–518 and 530, as text, and 518 also as an image.
- The Chinese edition, as page images: pp. 425–430, 433–435, 440–441, 443–444, 447, 449–453, 460, 462, 469, 473, 483–484, 491, 497–498 and 508.
- Every quoted phrase of every gloss, against its page. All English quotations are on the page.
- Each entry the patch touches, as `./bib show` prints it.
- The patch merged in a scratch clone of the tree, with `./bib check` (0 errors) and `./bib claims show` on the entries whose lines change.

## The new entries

`cal.1966-01-09.china-mao` (Mao's criticism of *Beggar Turned Emperor*):

- The date "By Jan. 9" with "Check: the day and the year" is right under R15a. Li tells it as before the night of Jan. 9, 1966, and gives no day.
- The line said "rogue" does not fit Zhu. Only the Chinese has that (無賴, 426). The English (441) says Wu Han had not portrayed Zhu's part in the Red Turban Army rightly. The line now says only what both editions say: the book is untrue to history and wrong on Zhu's part in the Red Turban Army. The Chinese words on "rogue" and on Chiang's first unification of China are now in the Chinese cite's parenthetical.
- The line said "Wu Han accepts the criticism." That is a second act, and the Chinese has no such sentence. It moved to the second new entry.
- The second Check said the Chinese prints 紅軍, "the Red Army", against the English "Red Turban Army". That Check is dropped. In a sentence about Zhu Yuanzhang, 紅軍 means the Red Turban army of the Yuan dynasty's end. The two editions agree.
- The first Check now names the 1963 entry in which Mao asks Wu Han about the book's revision (`cal.1963.china-leadership-4`).

`cal.1966-01-09.china-mao-2` (the new title):

- The line now opens with Wu Han's acceptance of the criticism (English 441, "had accepted"). The cite is 441–42.
- The Check says the Chinese has neither the acceptance nor the new title (426).
- The order basis was "the printed order alone". The English says Wu Han "had accepted Mao's criticisms", and that is now the basis.

`cal.1969-05.china-mao-3` (Mao's complaint of the soldiers):

- The line holds on both pages (English 518, Chinese 497).
- Its `follows` on `cal.1969-05.china-mao-2` is removed, with the note's sentence on the order. The two entries are two standing conditions of one trip. Nothing shows one after the other.
- The `follows` op that puts `cal.1969-05.china-leadership-7` after it now has no basis sentence. The later line's own words ("Told of Mao's complaint") show the order (R25c).

`cal.1962-01.china-seven-thousand-8` (new, from the audit; claimed in the ledger):

- English 441 and Chinese 426 both say that at the Seven Thousand Cadres Conference of January 1962 delegates in private likened Peng Dehuai to Hai Rui. The tree did not have it. It is dated "Jan., after the 11th", the conference's first day, with a Check for the day and the speakers.
- Li's own judgment, that Peng and Hai Rui were both "impeccably honest" men, moved from the third gloss paragraph of `cal.1966-01-09.china-mao-cr` into this entry's gloss. The Chinese has the likening but no sentence on the two men's honesty.

## Changes to the other ops, item by item

Glosses:

- `cal.1966-01.china-mao-4`: the Chinese at 430 reads 曲祺玉在毛四周築起, with no 圍. Fixed.
- `cal.1966-05.china-mao-cr`: the gloss restated the differences in the group's list. The two variants already hold them, so the gloss now points to the variants. "Tightened" was set in quotation marks, but it is a translation of 內心緊張起來, not Li's printed word. It is now plain words: his heart grew tense.
- `cal.1966-05.china-mao`: "loyalty" was in English quotation marks as a translation. The marks are removed. 「忠心」 stays.
- `cal.1966-09-03.china-leadership`: the death in March 1968 is in note 1 on 449. The pin is now "449 n.1".
- `cal.1966-07-08.china-leadership`: "at first" and "very pleased" were translations in quotation marks. The marks are removed.
- `cal.1966-05-23.china-leadership-3`: the gloss said the Chinese has no such inference. It does have the "sure sign", 這是要批鬥田的確定訊號 (450). What it lacks is the guess that Zhou or Mao gave the order. The gloss now says so.
- `cal.1966-07.china-may-sixteenth-4`: "exposures" and "June 26 directive" were translations in quotation marks. The marks are removed, and the Chinese words 這種「揭露」 are given (452).
- `cal.1966-12-26.china-leadership-15`: "tottering" was a translation in quotation marks. The marks are removed.
- `cal.1966-07.china-leadership-41`: the Chinese reads 要看看我的態度 (451). The reader had dropped one 看.
- `cal.1967.china-leadership-161`: the gloss now adds that Chinese 469, later on the page, has Li say he never liked Lin Biao's leadership, 我從不喜歡林彪的領導.
- `cal.1966-01-09.china-mao-cr`: the third paragraph now holds only the "they" passage (English 442, Chinese 427). The Peng and Hai Rui part went to the new 1962 entry.

The other glosses hold. Each is dated (1994), opens "Li Zhisui (1994):", quotes only Li's printed English words, and says where the Chinese differs. No gloss drops a paragraph the entry had.

Cites and variants:

- `cal.1965-04-09.china-leadership-3`: the English parenthetical restated the variant. It is now "(his sudden death, April 1965)". The Chinese sentence on Ke's death is on 426, not 427. The variant now reads only what Li says: he died suddenly in April 1965 of acute pancreatitis.
- `cal.1962-07.china-leadership-11`: the English cite's parenthetical held a claim the line did not make (the refusal by Peng Zhen, Lu Dingyi and Zhou Yang). That claim is now in the line, by `add-words` with English 441 ("Li Zhisui has her demand refused by Peng Zhen, Lu Dingyi and Zhou Yang."), and a `names` op adds the three and Li Zhisui (R33a, R33b).
- `cal.1965-03.china-leadership-3`: the Chinese too puts Zhang's naming of Yao after Ke's death (426–27). The Check now says the two editions agree on that order. The Chinese cite is 426–27.
- `cal.1965-02-24.china-leadership-2`: the English variant lost its gloss "(not Ke giving them to her in February)". A Chinese variant on part 3 is added (426–27): Mao prompts Jiang Qing to go to Ke Qingshi; Ke dies in April 1965; she then goes to Zhang Chunqiao, who names Yao Wenyuan. A Chinese cite on part 1 is added, for Mao's prompt (426).
- `cal.1965.china-hai-rui-2`: the variant is removed. Li says Mao saw the article only in its final draft. The line says Mao read "the settled article" three times. The two agree. The cites stay, with a parenthetical that says what they hold.
- `cal.1962-01-30.china-leadership`: "Li gives no words" is dropped from the parenthetical. It said nothing the cite needs.
- `cal.1966-01-09.china-mao-cr`: the Chinese cite is now 425–28. The midnight is on 425, and Mao's order to leave for Wuhan and Li's passing it on are on 428. Its `on:` names part 2, the first part of the line, word for word. In the scratch merge, `./bib claims show` gives part 2 the English 440–43 and the Chinese 425–28, as meant.
- `cal.1966-05-23.china-leadership-3`: the cite's parenthetical held Zhou Enlai's arrangement and Qi Benyu, which the line did not. They are now in the line, by `add-words` with Chinese 450 ("In the Chinese edition Wang acts by Zhou Enlai's arrangement and sends Qi Benyu and others."), and a `names` op adds Zhou Enlai and Qi Benyu.
- `cal.1966-07-20.china-mao-cr`: the Chinese cite now notes that Mao says "you and Li Na", 你同李訥, and names no nurse (453). The line has the head nurse Wu Xujun from the English.
- `cal.1966.china-may-sixteenth-4`: "the name printed 逢先知" is removed from the cite. See the surname, below.
- `cal.1967.china-leadership-161`: the knitting mill talk is all on Chinese 469. The pin was 468–69.

The other cites hold. Each `on:` names a part the page supports. The two date variants (July 22 and July 23, Chinese 453), the Check on `cal.1966-07-08.china-leadership` (447) and the two list variants on `cal.1966-05.china-mao-cr` (440) are right.

New ops from the pages read:

- `cal.1969-05.china-leadership-7`: a Chinese variant on the first sentence. In the Chinese, Li tells Wang his own reading, that Mao's hostility to the soldiers comes from his discontent at Lin Biao's growing power, 我認為毛對軍人的敵意，來自於他對林彪日益坐大的不滿。我將這話告訴了汪東興 (497).

## Ye Qun's visits to Hangzhou (Chinese 440–41, note 1)

This is not a lead (R50). The note says Ye Qun saw Mao twice: first in November 1965, when Li was not there, and again "early 1966", the visit Li tells. It does not say February. Both visits are in the tree:

- The first is `cal.1965-12-01.china-leadership` (Hangzhou, Dec. 1, with a Check on Li's November). Two Chinese cites are added on its part 1: 425 (at the end of November Ye Qun hurries to Hangzhou and accuses Luo Ruiqing) and 440–41 n.1 (the first visit, Li not present).
- The second is told in two entries, `cal.1966-02.china-mao-2` (her call from Suzhou) and `cal.1966-02.china-mao-5` (her flight and the meeting of more than three hours). Chinese cites are added: 434 on each, and 440–41 n.1 on the meeting.
- The date "Feb., late" stands. The tree has Mao at Changsha Feb. 21–23, and Li puts the call shortly after Mao reached Hangzhou.

No new entry is needed.

## The surname

Pang Xianzhi stays. The reader's reason was wrong: 逄 (Páng) and 逢 (Féng) are two characters, not forms of one. Printers often set the common 逢 for the rare 逄. Even at 900 dpi the scan of Chinese 460 does not show which one is printed. The person is the same: the English edition has Pang Xianzhi, the register row `pang-xianzhi` has 逄先知, and an earlier entry gives 逄先知 from Chinese 459–60. So nothing is changed but the cite's parenthetical.

## For the merger

- Merge after 2g, which is merged (commit 0fbe6fdb). This patch alone; no other patch depends on it.
- After the merge, `./bib resolve ID --take keep` on `cal.1966-01-09.china-mao`, `cal.1966-01-09.china-mao-2`, `cal.1969-05.china-mao-3` and `cal.1962-01.china-seven-thousand-8`. Each is a distinct act.
- On `cal.1962-07.china-leadership-11`, the rows marked "?" (Pu Weihua 78, Qian Xiangli 379, 412 and 276) print under the last part of the line, now Li's words. Before the merge they printed under "By Ye Yonglie's account." This is how unplaced rows always print. A reader who places them will fix both.

## Persons with no name entry

None. Every name tag in the patch resolves.

## What waits for a Sonnet reader

These were seen in the course of the audit. They have not had their first reading, so they go to a Sonnet reader and then to an Opus audit.

- English 441 and Chinese 426: Mao's talks with Wu Han on Ming history, at which Li says he was present many times. Undated; an entry "By Jan. 9, 1966".
- English 441, Chinese 426: whether the Chinese also likens Mao to the Jiajing emperor at the 1962 conference, as the delegates' words or as Li's. The new 1962 entry leaves it out until it is read.
- English 442: Wu Han wrote *Hai Rui* in answer to Mao's call to learn from Hai Rui. A cite for the tree's entries on the play.
- English 442: Mao's word that the Peking papers print Yao's article ("only after I sent my word"). A cite for the entries of November 1965 on the reprint.
- Chinese 447: Jiang Qing had the letter of July 8 printed and sent to leaders; Mao had it called back; Li copied it. Is it cited on `cal.1966-07.china-mao-cr-6`?
- Chinese 462: Mao's moves in July 1966, against `cal.1966-07.china-mao`.
- Chinese 451, note 2, on Tao Zhu's arrival in Peking: not yet found on the page.
