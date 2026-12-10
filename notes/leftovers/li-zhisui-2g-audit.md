# Audit of Li Zhisui, reader 2g (Dec. 10, 2026; Opus)

The patch `inbox/2026-12-10-li-zhisui-2g.yaml` was corrected in place. It now has 47 ops: 36 edits, 2 `add-words`, 2 `cite`, 1 `check`, 3 `names`, 2 `tag` and 1 `variant`. `./bib patch-check` shows 0 errors and 1 warning. The warning is on the edit of `cal.1966-08-12.china-leadership`, which sets only the note. That edit changes a sentence, so it cannot be an additive op, and the warning can stand. Every edit's base was read again from `./bib show` at the end of the audit, and all 36 match. The patch adds no entry, so the ledger is untouched.

## What was checked

- The English edition, the pages of every gloss, read again as text: pp. 438–445, 451–458, 460–468, 471–472, 474, 476, 479, 486, 491, 493, 497–498, 502, 510, 517–518 and 530.
- Every quoted phrase of every gloss, against its page, by script. All are on the page cited.
- The Chinese edition, as page images: pp. 422–429, 436–439, 458–459 and 478–479. These are the pages the reader says it read.
- Each entry the patch touches, as `./bib show` prints it, and the patch merged in a scratch copy of the tree, with `./bib claims show` on the entries whose lines change.

## Coverage

All 34 judgments on the 2f audit's list are now in a gloss. Each is on the entry it bears on, and each opens "Li Zhisui (1994):", with the page.

## Changes, item by item

Glosses:

- `cal.1966-01.china-mao-4`: the reader's new paragraph quoted "his arrogance and pushiness distasteful" (444) a second time. The entry's first paragraph already has it. The new paragraph now gives only "power-hungry" (445), and says that the Chinese edition has his arrogance unbearable, 狂妄自大令人難以忍受 (429).
- `cal.1967-09.china-mao-4`: the reader's edit dropped the gloss paragraph that 2f wrote. That paragraph is restored as it was. The reader's fuller quotation (493) and the Chinese words (475) follow as a second paragraph.
- `cal.1966-08.china-leadership-94`: the Chinese edition has no sentence on a marshal facing pain with courage (436). The gloss now says so.
- `cal.1966-04-16.china-leadership`: the Chinese edition has the meeting tense in the extreme, 會中氣氛緊張萬分, and nothing on Peng digging his own grave (437). The gloss now says so.
- `cal.1966-04.china-zhou`: the Chinese edition does not call Kang Sheng and Chen Boda two leftists who liked to stir up trouble (438). The gloss now says so.
- `cal.1966-12.china-may-sixteenth`: the Chinese edition does not say Kang Sheng was "masterminding the attacks" (439). The gloss now says so.
- `cal.1965-11.china-mao`: the gloss named Chinese 425 without saying what it holds. It holds the same judgment, 毛的失眠和政治總有密不可分的關係, and the gloss now gives it.
- `cal.1966-01-09.china-mao-cr`: the Chinese words at 426 are now given whole (敏感地嗅出戲劇家的所謂「反毛」傾向).
- `cal.1968-07.china-leadership-25`: "say plainly" was the reader's word, not the page's. The gloss now gives Zhou's words from Chinese 479, 不先請示毛不行.
- Ten glosses named the Chinese edition by page alone, inside the English cite. Each now cites the Chinese card, `[[w.zhisui-mao-zedong-siren-yisheng]]`, in a sentence of its own after the English cite, as the tree's other Li glosses do.

The other glosses hold as written. Each was read against its page and its entry.

New ops from the pages the reader read:

- `cal.1966-12.china-may-sixteenth`: a `variant` on the first sentence. The Chinese edition (439) has the letter written by a man of the Zhejiang provincial Public Security Department (浙江省公安廳一個人), where the English has a security guard.
- `cal.1966.china-may-sixteenth-2`: a `cite` of Chinese 459 and a Check. The Chinese edition dates Dong Bian's letter to mid-September, 九月中旬; the English gives no month. A `names` op tags Dong Bian, who is named in the line.
- `cal.1968-07.china-leadership-20`: an `add-words` from Chinese 479. Ye Qun brings the report and the medicine to Jiang Qing at Diaoyutai 釣魚台. The English gives no place.
- `cal.1966-01.china-mao-4` and `cal.1966-01-02.china-mao-3`: `names` ops tag Qu Qiyu, now that `sources/people.yaml` has his row (`qu-qiyu`, 曲琪玉). The Jan. 2 entry also tags Zhang Yufeng, who is named in its line and has a row. Both entries lose `ok:name-untagged`, by `tag` ops, since everyone named in them is now tagged.

## The add-words on `cal.1966-01-09.china-mao-cr`

Page 440 bears it out: when Li went in, Mao "was lying in bed reading a history of the later Han dynasty". The Chinese edition has the same, 毛躺在床上看《後漢書》 (425). The reader's words sat after "Li passes the order on." in the present tense, so the line read as if Mao took up the book after the order. The words now read "Li had found Mao in bed, reading a history of the Later Han." A `cite` adds Chinese 425 for them. In the patch, the `add-words` and the `cite` now come after the entry's gloss edit, so that the edit's base still holds when the merge reaches it. Merged in a scratch copy, the line has the new words as part 4, cited to English 440 and Chinese 425.

## The reword on `cal.1967-09.china-mao-4`

The reader's edit took the sentence "He still makes no move to stop his wife." out of the line, and marked the change `kind: reword`. A reword keeps the same facts in other words. This edit removes a claim, so `reword` was the wrong kind. The sentence is Li's comment on the months after the remark, not an act of the day (493). Under R19b it goes in the gloss. The edit is now `kind: correct`, and the note takes a sentence that says why the line was cut, with English 493 and Chinese 475. Merged in a scratch copy, `./bib claims show` gives two parts. Part 2, the remark, is cited to English 493 and Chinese 475. Part 4, "By Li Zhisui's account.", is cited to English 493. 2f's variant on part 2 stays. The merger should run `./bib claims show cal.1967-09.china-mao-4` after the merge, as the reader asks.

## "Made public" on `cal.1966-08-12.china-leadership`

The reader changed "Made public: 1996" to "Made public: 1994" for the whole entry. Li prints only Mao's words on factions and on mistakes (English 471–72; Chinese 456). He prints nothing of the elections, the vote or the communiqué. Those parts were first printed later, in the works the note cites, so each keeps its own date. The sentence now reads, part by part:

- Mao's words on factions and on mistakes: 1994 (Li, both editions).
- Lin Biao second and sole vice-chairman, Liu Shaoqi eighth, Ye Jianying, Xu Xiangqian and Nie Rongzhen in the Politburo: 1996 (the Liu Shaoqi nianpu, II, 649; Teiwes and Sun, 64). This is where the old 1996 came from.
- The new Politburo and Standing Committee: 1997 (MacFarquhar, *Origins*, III, 462–64).
- The vote, and Mao's words on the Ninth Congress: 2006 (MacFarquhar and Schoenhals, 94, 286).
- The alternates, the Secretariat's changes and the adoption of the communiqué: 2008 (Pu Weihua, 199–201).
- Mao's words on practice and the guarantee: 2011 (*Mao Zedong zhuan*, VI, ch. 74 n.61).

Each year is taken from the note's own description of each work and from the card's year. The audit did not open those works. One thing for the session: `tools/bib/vis.py` reads each item of a "Made public:" sentence as applying to the whole entry. So the visibility page will show the whole entry public from 1994. That was already so in kind, since before it showed the whole entry public from 1996, the vote included. The per-part dates are right in the note, but the tool cannot use them until the parts are tied to the items.

The card `w.macfarquhar-origins-of-the-cultural` has the year "1974–97". The visibility tool reads it as 1974 for volume III, which appeared in 1997. That is a card matter for the session.

## The lead

The reader filed one lead: Mao's criticism of Wu Han's *Beggar Turned Emperor*, his remarks in defense of Chiang Kai-shek's role, and Wu Han's change of the title at Mao's suggestion (441–42). It is not a lead. R50 says an event a source in hand dates, however loosely, is not a lead. R15a dates an event by its report where it has no day of its own. Li tells it as before the night of Jan. 9, 1966 ("had criticized", "Had he not followed Mao's suggestion"). So the book dates it "By Jan. 9, 1966". The Chinese edition gives Mao's words to Wu Han and says Li was present at many of their talks (426). These are two acts, so two entries: Mao's criticism, with his remarks on Chiang (441; Chinese 426); and Wu Han's change of the title at Mao's suggestion (442). Each is "By Jan. 9, 1966", with "Check: the day and the year" and "Made public: 1994". An audit makes no first entry, so both wait for a Sonnet reader. If a later source dates either act before Jan. 6, 1960, it then falls outside R1's span.

## What waits for a Sonnet reader

The Chinese edition, for these comments. The reader did not read the Chinese pages, and the audit did not make their first reading. The Chinese pages are given as found by the offsets above, so each is "about"; a reader finds the passage by its words.

- 445, Qu Qiyu "power-hungry": Chinese about 430.
- 451, Mao's "paranoia remained strong": Chinese about 434–435.
- 452, "the general admiration for his military genius": Chinese about 435.
- 457–58, "my heart sank" and the list of the new Group: Chinese about 440.
- 458, Jiang Qing's "vindictiveness": Chinese about 440–441.
- 460, Fu Lianzhang, "too little and too late": Chinese about 442–443.
- 461–62, Mao's letter and Lin Biao "whom Mao never fully trusted": Chinese about 443–445.
- 464–65, Chen Boda's "opportunistic support" and the seizure of Tian Jiaying's papers: Chinese about 446–448.
- 466–67, Qian Xinzhong's credentials and Tao Zhu's purge: Chinese about 448–450.
- 468, "His test of my loyalty was relentless": Chinese about 450–451.
- 476, "Wang was cavalier": Chinese about 460–461.
- 479, "goaded perhaps by the asceticism": Chinese about 462–463.
- 486, Wang Dongxing's alliances and hatred of Jiang Qing: Chinese about 468–469.
- 491, Wang Li "the ultraleftist" and Mao "more reserved": Chinese about 473.
- 502, "a milestone" and "a feisty bunch": Chinese about 482–483.
- 510, Zhou "an astute politician": Chinese 491.
- 518, Wang Dongxing's "political acuity was failing him": Chinese about 498.
- 530, "Wang remained stoic": Chinese 508.

The English edition. Reader 2f read pp. 431–530 whole, and 2f's audit read them again. Nothing is left unread. These items on those pages are still not in the tree:

- The two entries of the lead above (441–42).
- Cites of English 441–42 on entries the tree already has from other works: Ke Qingshi's death, April 1965 (Li has acute pancreatitis; the tree's entry has him die after surgery for lung cancer, so a `variant`); Peng Zhen, Lu Dingyi and Zhou Yang refusing Jiang Qing's demand for a campaign against the play; Zhang Chunqiao bringing Yao Wenyuan in to work with Jiang Qing; Mao seeing the article only in its final draft; the private talk at the 7,000 cadres' conference of January 1962 likening Peng Dehuai to Hai Rui. None of those entries cites Li.
- Seven comments neither 2f's audit nor the tree holds, each for a gloss: 441, Peng Dehuai and Hai Rui "both impeccably honest", Peng "the modern-day Hai Rui"; 442, "Only after the Cultural Revolution began did I understand" whom Mao meant by "they"; 452, "His paranoia persisted"; 465, "Lillian was right" that Mao was testing his loyalty; 467, "I liked and admired Qian"; 502, his loyalty "still under scrutiny"; 518, Li read Mao's dislike of the soldiers as a sign of "a growing struggle with Lin Biao".

## What the merger must do

- Merge the patch alone. It has no new entry and no claim in the ledger.
- Keep the warning on `cal.1966-08-12.china-leadership`; it is not an error.
- The merge needs the rows `qu-qiyu` and `dong-bian` in `sources/people.yaml`. They are in the working tree now but not yet committed. If they are lost before the merge, the three `names` ops fail.
- After the merge, run `./bib claims show cal.1967-09.china-mao-4` and `./bib claims show cal.1966-01-09.china-mao-cr`.
- There are no duplicate flags.

## Persons named

- Qu Qiyu has a row now (`qu-qiyu`, 曲琪玉). The Chinese edition prints 曲琪玉 at 423 and 429, but 曲祺玉 at 438. The row's characters follow the first two.
- Zhou Fuming's row has no characters. Chinese 423 prints 周福明.
- Yu Gang has no row. The Chinese edition (459) prints his name as what looks like 宇光, but the image is not clear enough to be sure. He is not tagged.

## R0

The brief and the message opened with R0 and set no other limit. Nothing was disregarded. The audit struck nothing.
