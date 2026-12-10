# Audit of run v5-1963d (Qian Xiangli, *Lishi de bianju*, vol. 5)

Opus audit, Dec. 9, 2026. Patch `inbox/2026-12-09-cuhk-v5-1963d.yaml`, corrected in place; `patch-check` 0 errors, 29 warnings. The reader's section is "Run v5-1963d" in `notes/book-checks/qian-xiangli-lishi-de-bianju.md`.

## What I checked

I read again, as page images, printed pp. 297, 301, 303, 309, 333, 340, 341, 343, 347, 354, 360 and 361, footnotes included. The PDF page is the printed page plus 10 on every one of them. I held each op to its page, searched the tree by day, month, name and thread for each new entry, and read every flagged neighbour.

## Changes, with their pages

- 297, `cal.1963.china-four-cleanups-4` (Jiang Weiqing): the line now says only that he has to make a self-criticism. Its second sentence, the judgment of the Jiangsu report, is already in the tree as `cal.1963-02.china-four-cleanups`. `when` is now "1963, after Feb. 28", since a plain year takes no `at:`. The Check on the year stands: the book says only "later".
- 301, Zhou Enlai's "do not run a movement": the reader's new entry `cal.1962-09-24.china-tenth-plenum` was the tree's `cal.1962-09-26.china`, Zhou's plenum speech, whose Zhou chronology cite already has "no campaign". The add is gone and the claim released. The words are now add-words there, with Qian 301, and a Check that Qian dates them only to the plenum.
- 303, `cal.1963-05.china-four-cleanups-5` (Tian Jiaying not told): a plain "May" with an `at:` is now "May, at the Hangzhou meeting". The words are closer to the page.
- 309, the two Taoyuan entries: the reader's Check set "after Nov. 23" against the tree's "before Nov. 21". That was no conflict. `before 1963-11-21` is only where "Nov., late" is shown, not a date. The book dates the team's arrival only to November, so both are now plain "Nov." with no `at:`. The line now names the commune, county and prefecture with the page's characters. "Hebei" came out, since the page names only Tangshan prefecture. The forward-looking dating sentence came out. I tried a `follows` between the two, but `patch-check` refuses one between month-dated entries, so there is none.
- 333, `cal.1962.china-india-war-2`: "the area" is now the area the Chinese army had pulled back from. Its "See [[cal.1961.china-india-war]]" is back, since that entry is now in the tree. A "first half" takes `at: before 1962-01`, not `before 1962-07` (that is the second half's place: `tools/bib/loose.py`).
- 333, `cal.1962.china-india-war-3`: the same fix to `at:`. Its "See" to July 21 pointed forward and came out. A Check now asks whether these are the patrols the note of Apr. 30 says will resume (`cal.1962-04-30.china-2`).
- 333, the five treaty cites: the parentheticals had the authors' motive ("to show good will") and "after 1960", which the page does not say. Each now says the page bears the signing only, undated.
- 340, the Rome entry of Nov. 30 held three acts. It is now three entries. `cal.1962-11-30.china-polemic-2` (new, claimed) is Zhao Yimin's arrival. `cal.1962-11-30.china-polemic` is the evening talk with the Pajetta brothers and Zhao's objection, one sitting. `cal.1962-11-30.china-polemic-3` (new, claimed) is the brothers' report to Togliatti and his answer, with his words on differing politely, now added from the page. `follows` runs arrival, talk, answer.
- 340, the evening: "當晚" is a part of the day, not an hour. The reader's `time: 20:00Z` with `time_approx` is now `time_range` for the evening band, Europe/Rome, with "The words: 當晚".
- 340: "To check: Wu Lengxi, 505" came out. Note 1 on p.341 is on Khrushchev at the East German congress, as the v5-1963b audit found. The "See" to the Dec. 2 entry pointed forward and came out.
- 341, `cal.1962-12-05.china-polemic`: the sentence on the Soviet delegates was not Pajetta's act. It is now add-words on the congress entry, `cal.1962-12.soviet-union`. The date's reasoning moved from the parenthetical to the Check.
- 343, Mao hears Liu Xiao, Wu Xiuquan and Zhao Yimin at Hangzhou: the reader's new entry `cal.1963-01.china-polemic-2` was the tree's `cal.1962-12.china-leadership-4` (Mao hears Wu at Hangzhou, by MacFarquhar). The add is gone and the claim released. Qian's words are add-words there: Liu Xiao and Zhao Yimin report too, and Mao encourages the "soldiers". A `names` op adds both. The reader's Check was no conflict: the summons had them at Hangzhou by Jan. 6, before Wu went to East Berlin.
- 347, `cal.1963-02.china-polemic` (Hồ Chí Minh and Novotný): "after the 21st" is now "after the 22nd", the day the tree's letter was handed over, so its "See" points back. The Check says the book dates the letter Feb. 21.
- 354, `cal.1963-07.china-polemic`: the line is plainer, and the date's reasoning moved from the parenthetical to the Check. No note of the book stands on that sentence.
- 360, the call for a world conference: the session asked whether the tree holds it. In part. The tree has the CCP ask for an early world conference through Wu Xiuquan at East Berlin on Jan. 18 (`cal.1963-01-18.soviet-union`). Khrushchev's refusal is not in the tree. `cal.1963.china-polemic-2` is now the refusal alone, with a Check naming the Jan. 18 call. Its `at:` is `before 1963-01` for "early". Its "See" pointed forward and came out.
- 360, Khrushchev's later call and the CCP's refusal were one entry, a call and its reply. They are now two: `cal.1963.china-polemic` (the call) and `cal.1963.china-polemic-3` (new, claimed; the refusal), linked by `follows`. A "second half" takes `at: before 1963-07`, not `after 1963-06-30`.
- 361, `cal.1964-02.china-polemic`: the sentence that the comments drew the parties' "left" is the authors' judgment. It moved to a Commentary gloss (R19b). The "See" named Yang Shangkun's dentist (`cal.1964-02-04.china-leadership-5`). It now names the Seventh Comment, `cal.1964-02-04.china-leadership-4`.

## The Pajetta key

`pajetta` is one row, "Pajetta", with no forename. The tree uses it for one man in 1960 and 1966. The Dec. 5 entry names one Pajetta, and the tag fits it, with its Check on which one. The two Nov. 30 entries name both brothers. The one key can stand for only one of them; the other has no key. The tags stay, since a bare surname names no one and the page gives no forenames.

## What the merger must do

- Release nothing more: the ledger already has the claims dropped (`cal.1962-09-24.china-tenth-plenum`, `cal.1963-01.china-polemic-2`) and the three new ones made (`cal.1962-11-30.china-polemic-2`, `-3`, `cal.1963.china-polemic-3`).
- The 29 warnings are 15 "one event?" notices and 14 duplicate flags. I read each flagged neighbour. None is the same event. Keep every new entry with `./bib resolve ID --take keep`: `cal.1963.china-four-cleanups-4`, `cal.1963-05.china-four-cleanups-5`, `cal.1963-11.china-four-cleanups`, `cal.1963-11.china-four-cleanups-2`, `cal.1962.china-india-war-2`, `cal.1962.china-india-war-3`, `cal.1962-11-30.china-polemic`, `cal.1962-11-30.china-polemic-3`, `cal.1963-02.china-polemic`, `cal.1963-07.china-polemic`, `cal.1963.china-polemic`, `cal.1963.china-polemic-2`, `cal.1963.china-polemic-3`, `cal.1964-02.china-polemic`. The three Rome entries of Nov. 30 are three acts. The two Taoyuan entries are two acts, and neither is Wang Guangmei's joining the team (`cal.1963-11.china-leadership-3`). The p.333 entries are each another act than the 1961 posts, the command structure (`cal.1962.china-leadership-18`) and Liu Ningyi's report (`-47`). The 1963 polemic entries are each another act than the *Hongqi* article, Wu Lengxi's Korean trip and the anti-revisionist group.
- Two edits set glosses, each on the rev read today: `cal.1963-07-21.china-leadership` (base 31d0f47d) and `cal.1961.china-india-war` (base 1875693d). If either entry has changed by the merge, set the gloss by hand from the patch.
- The 43 Indian posts of 1961 (`cal.1961.china-india-war`) are in the tree. The finding of 1962 is a later act and belongs beside it, pointing back with "See"; it does.

## Waiting for a Sonnet reader

Each waits for a Sonnet reader, then an Opus audit, since an audit makes no first reading (CLAUDE.md, "Models for reading and auditing"). Search the tree before entering each.

- 333: from July 1962 the Chinese side three times proposes border talks, and India refuses. Check them against the tree's notes (July 21, Sept. 13, and others) and cite or enter each.
- 340: Dec. 2, 1962, Rome: Togliatti's opening report itself (nuclear weapons change the nature of war; the paper tiger "wrong"; Soviet policy in Cuba; the Indian clash "absurd"; Albania; the warning to the Chinese on Yugoslavia; peaceful transition). The tree cites the page only on Mao's meeting of Dec. 2 and on the congress entry.
- 341: Dec. 2, 1962, Rome: the Chinese delegation stays seated and does not clap through Togliatti's report, by Zhao Yimin's words.
- 341: the Milan paper's comment on the Chinese delegates at the congress (Dec. 2–8).
- 347: 1963, after Feb. 21: Hồ Chí Minh mediates between China and the Soviet Union.
- 347: 1963, after Feb. 21: the CCP leaders, displeased with the Vietnamese stand, decide to put unity first and make only "well-meant" criticism.
- 354: July 22, 1963: the capital's papers give the airport welcome prominent coverage.

## People rows owed

No row is added by this audit. Wu Chen 吳臣, the Taoyuan branch secretary (309; also named untagged in `cal.1963.china-leadership-13` and `cal.1964.china-leadership-20`). The Pajetta brothers: two men under one key; rows with forenames when a source gives them. Liu Shunyuan 劉順元 (297) is still owed from v5-1963c; these entries do not name him.

## Works with no card

None. Wu Lengxi, *Shinian lunzhan*, is `w.lengxi-shinian-lunzhan-1956-1966`. No note on these pages cites another work.

## The reader's "Passed over"

The reader passed nothing over on R18. The items the reader called not events (the authors' judgments on 333 and 354, Wu Xiuquan's later explanation and recollection) are rightly not lines, but R19b puts later commentary in a gloss, not out. The 333 judgment (the clash not China's doing) is now a Commentary gloss on `cal.1961.china-india-war`, by an edit on base 1875693d. The 354 judgment (the talks a milestone toward the break) is a second paragraph of the gloss below. Wu's explanation of the couplet is already a gloss (v5-1963b audit). Wu's recollection of the airport welcome is later account and was in no gloss. It is now a Commentary gloss on `cal.1963-07-21.china-leadership` (354), by an edit on base 31d0f47d; the book gives no date for it. The reader's "No page of the assignment is left" holds for the items assigned, not for every event on the pages: see the list above.

## Rulings touched

Ruling 77: no transliteration of a foreign name from characters is made in these entries; Pajetta, Togliatti and Novotný are known in the tree. R0: nothing in the session's brief narrowed this audit; nothing was disregarded. R59 gone through: the duplicates (5, 8), the acts in one entry (4), the words the page did not bear (5: "Hebei", "after 1960", "to show good will"), the pinpoints (9), and the places (10).
