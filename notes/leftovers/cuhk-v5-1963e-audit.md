# Audit of run v5-1963e (Qian Xiangli, *Lishi de bianju*, vol. 5)

Opus audit, Dec. 9, 2026. Patch `inbox/2026-12-09-cuhk-v5-1963e.yaml`, corrected in place; `patch-check` 0 errors, 12 warnings. The reader's section is "Run v5-1963e" in `notes/book-checks/qian-xiangli-lishi-de-bianju.md`; a paragraph there now lists the audit's changes.

## What I checked

I read again, as page images, printed pp. 333, 340, 341 (with note 1) and 354 (with notes 9 and 10), and p. 347. The PDF page is the printed page plus 10 on each. I looked at the front matter for a copyright page and found none in the scan, so the 内部 marking is not seen. I held each op to its page. I searched the tree by day, month and thread for each new entry, and read every flagged neighbour. Run v5-1963d merged while I worked, so its entries are now in the tree and I could link to them.

## Changes, with their pages

- 340, Togliatti's report (`cal.1962-12-02.china-polemic`): it is one act, the general report at the opening session, and the line gives what the report says, point by point, in the page's quoted words. Qian's own verdict at the foot of the page (that the words run wholly against the CCP's views) was not in the line and stays out. I made the line closer to the page: nuclear war means "the destruction of civilization" as well as the "suicide of mankind"; the paper tiger is a "simple" one; the renewed structure of the world is added to the points he urges. The characters after Togliatti came out, since he is known in the tree by his own name. The note's order was wrong ("To check" after "Names"); it is now works, "To check", "See", "Names", "Check". The Check on the hour came out, since the page gives no time and none is owed. It now points back to Togliatti's answer of Nov. 30 (`cal.1962-11-30.china-polemic-3`, v5-1963d).
- 341, the delegation's conduct (`cal.1962-12-02.china-polemic-2`): one act, done during the report, so its `follows` on the report stands. The line now quotes Zhao Yimin's words as the page quotes them ("sit still", "stirs the whole hall") instead of the sentence "The last part is in Zhao's words." Qian's praise of the delegates' firmness is not in the line. The empty Check on the hour came out.
- 341, the Milan paper: the reader dated it "Dec. 2–8", a full week, from Dec. 2. The page gives it no day and tells it after Pajetta's speech of Dec. 5. It is now "Dec., after the 2nd", `date: 1962-12`, `at: after 1962-12-02`, with a Check on the day naming the Dec. 5 entry. The id changed with the date: `cal.1962-12-02.china-polemic-3` is released and `cal.1962-12.china-polemic` claimed. The act is the paper's, so the place is Milan, not Rome, and "Rome." came out of the line. The name follows ruling 77: the quoted Pinyin reading, "Milan Wanyoubao", then the characters 米蘭晚郵報, which stay on the line. The page and its notes give no Italian name; the Check for the name in Latin letters stays. The comment's words are now in quotation marks as the page has them.
- 347, Hồ's mediation (`cal.1963-02.china-polemic-2`): the page says only "at this time" (這時), after the Soviet letter the CCP received on Feb. 21 and after the Hồ–Novotný statement ("胡還", Hồ also). The book does not say February. I kept "Feb., after the 22nd", the same dating as v5-1963d's joint statement, and the Check now asks for the month as well as the day. The note now points back to the joint statement (`cal.1963-02.china-polemic`), now in the tree. The two acts stand apart: the statement and the mediation are two things on the page.
- 347, the CCP's decision (`cal.1963-02.china-polemic-3`): the dating is the page's "at this time" too, and it follows the mediation on the page. The line now quotes the leaders' words as the page does ("do not tell right from wrong, speak only of unity and not of principle"), keeps "basically" (基本上) friendly, and drops "only" before the criticism, which the page does not say: they make unity the main thing and give "well-meant" (善意的) criticism. It is a private decision with no document cited, so it takes "Made public: [[w.qian-xiangli-lishi-de-bianju]] (2008; marking not seen)". `follows` cannot join two month-dated entries, so there is none.
- 354, the papers (`cal.1963-07-22.china-polemic`): "the delegation" now names whose: Deng Xiaoping's, home from the talks with the CPSU (353–354), with his tag and Names line. Notes 9 and 10 are on the welcome and on Mao's words, not on the papers' coverage, so the entry cites the page alone.
- 333, the three proposals: the page says only that after July the Chinese side three times proposed boundary talks and the Indian side refused. The cites on Aug. 4 and Sept. 13 stand, with a shorter parenthetical; the Sept. 13 cite now names its part with `on:` (the proposal of talks from Oct. 15), since the page does not bear the 20-kilometre withdrawal. The Check on Sept. 13 that the notes of July 21, Aug. 4 and Sept. 13 may be the three now links all three.
- 333, the Indian replies: the reader cited the page on July 26 and Sept. 19 "as possibly the refusals". The page names neither, and it calls the replies refusals while both entries have India willing to talk. A source that does not bear out the line is no cite for it (R32), so both cites came out and each entry takes a Check instead. The disagreement on Sept. 19 is kept as the reader wrote it, in that Check; July 26 now has the same kind of Check.
- 341, the congress (`cal.1962-12.soviet-union`): its cite of 340–341 held, in its parenthetical, the figures the line lacked (R33b). An add-words op puts them in the line: thirty-three parties, fifteen against both Albania and China, six against Albania alone, by Qian's account.

## The day's order

- Dec. 2: the delegation's conduct follows the report (kept).
- Dec. 2: the report and Mao's Standing Committee meeting at Peking that afternoon (`cal.1962-12-02.china-leadership-3`) are left with no link. Qian 340 gives no order. I did not read the Mao biography's page. Peking's afternoon and a Rome opening session may overlap.
- That Mao entry says in its own line that "Togliatti's report names the CCP". That sentence is now this run's entry. It is not a duplicate of the meeting; nothing to change.

## What the merger must do

- The ledger is right: `cal.1962-12-02.china-polemic-3` released, `cal.1962-12.china-polemic` claimed, the five other claims standing.
- The 12 warnings are 6 "one event?" notices and 6 duplicate flags. None is the same event. Keep each with `./bib resolve ID --take keep`: `cal.1962-12-02.china-polemic` and `-2` (the report and the delegation's conduct, each another act than Mao's meeting at Peking and than each other); `cal.1962-12.china-polemic` (the paper, not Liu Shaoqi's Standing Committee after Dec. 8); `cal.1963-02.china-polemic-2` and `-3` (the mediation and the CCP's decision, each another act than the Work Conference, the drafting group and the Hồ–Novotný statement); `cal.1963-07-22.china-polemic` (the papers' coverage, not the communiqué).
- v5-1963d's flags on `cal.1963-02.china-polemic` and the Nov. 30 entries are its own; that audit's note says to keep them.

## Waiting for a Sonnet reader

Each waits for a Sonnet reader first, then an Opus audit. Search the tree before entering each.

- 347: "at this time" (after Feb. 21, 1963), the Vietnamese leaders, who had always leaned to the CCP, begin to waver. A reader should decide whether this is the party's act, to enter, or Qian's later account, to put in a gloss (R19b).
- 333: Oct. 12, 1962: Qian has Nehru order a general mobilization and the "clearing" of the Chinese troops. The tree's `cal.1962-10-12.south-asia-2` does not cite the page; hold it against the page and cite it, or add a variant.
- 333: Oct. 20, 1962: Qian has the Indian army attack on both the eastern and western sectors. Hold it against the tree's entries of Oct. 20 and cite it, or add a variant.

## Persons and works

No person without a name key is named: Togliatti, Mao Zedong, Zhao Yimin, Hồ Chí Minh and Deng Xiaoping all have keys. No row was added to `sources/people.yaml`. No uncarded work: the notes on these pages cite only Wu Lengxi, *Shinian lunzhan*, `w.lengxi-shinian-lunzhan-1956-1966`.

## The reader's "Passed over"

None was listed, and none is owed for the items assigned. The three items above are on the pages but were not in the assignment; they are listed for a reader, not counted against this run.

## Rulings touched

Ruling 114: Togliatti's report is one entry for one report, a little over 100 words, the asides and Qian's verdict cut. Ruling 77: the Milan paper's name. R0: nothing in my brief narrowed the audit; nothing was disregarded.
