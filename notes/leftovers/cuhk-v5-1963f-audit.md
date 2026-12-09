# Audit of run v5-1963f (Qian Xiangli, *Lishi de bianju*, vol. 5; the Mao nianpu)

Opus audit, Dec. 9, 2026. Patch `inbox/2026-12-09-cuhk-v5-1963f.yaml`, corrected in place; `patch-check` 0 errors, 2 warnings. The reader's section is "Run v5-1963f" in `notes/book-checks/qian-xiangli-lishi-de-bianju.md`; a paragraph there now lists the audit's changes.

## What I checked

I read again, as page images, printed pp. 333 and 347 of Qian. The PDF page is the printed page plus 10 on both. Neither page has a footnote. I read again the Mao nianpu (the EPUB), V, Nov. 30 and Dec. 2, 1962, with notes 119 to 122. I held each op to its page. I searched the tree and the ledger for Nov. 30 to Dec. 2, 1962, for February 1963, and for Løvlien by name. I read the two neighbours the patch-check flags.

## Changes, with their pages

- 347, the Vietnamese leaders (`cal.1963-02.china-polemic-4`). It stays an entry. The book dates the change "at this time", after the CPSU letter of Feb. 21. R18 says "a condition" is no ground to pass an item over. The entries guide says a gloss is not for a condition a source reports for a date. Minor ruling 159 dates a condition to its start, and this one starts here. It is not Hồ's mediation: the page tells the hesitation first, then the joint statement, then the mediation, as three things. So it is no gloss on `cal.1963-02.china-polemic-2`.
- 347, the same entry's words. The page opens the passage with some parties at the front of the struggle against imperialism growing anxious over the polemic, the Vietnamese leaders above all. The reader's line left the first part out; it is now in. The page's background (the Vietnamese need both China's and the Soviet Union's support; in earlier disputes they had views of their own but always leaned to the CCP) is the historian's account of a standing state, not the act. It moved from the line to a Commentary gloss, "Qian (2008)", by R19b.
- Nianpu, Dec. 2, the Norwegian delegation (`cal.1962-12-02.china-mao-foreign`). The day, the afternoon, Yinian Tang in Zhongnanhai, Liu Ningyi and the talk all hold. Three fixes. The chairman, 洛夫林, is Emil Løvlien: the tree's entries of the same delegation name him so (Nov. 5, Nov. 29, Dec. 1), so the line gives his name alone and the Check on the name came out (the entries guide, on foreign names in characters). The reader's "may be set aside ten or twenty years" misread 保留: the page says the unwilling may keep their views ten or twenty years, and are not forced to remake themselves so long as they do not rebel. The line now says that. The characters of the places and the Chinese names are added at first mention (R21), and "a fault" is now "a shortcoming" (缺点). The line names the generals as pardoned, as the page has it.
- 333, Oct. 12 (`cal.1962-10-12.south-asia-2`). The page has Nehru carry out a national general mobilization on Oct. 12 and order the Chinese troops "cleared". The cite on the order holds, in part. The variant holds: the page reads the day's act as a mobilization, the line as words to the press. I did not make the mobilization an entry of its own. The page tells one act in one sentence, the order being the mobilization's content, and the tree's entry is that order. The Check now names the card, since the entry cites three books and "the book" was not clear.
- 333, Oct. 20 (`cal.1962-10-20.india-and-china`). The page has the Indian army attack in both sectors at once on Oct. 20. The variant holds. The page does bear out the day, so I added a cite on the date field, as the entry already has for p. 517. The Check now names the card.
- Nianpu, Nov. 30 and Dec. 2: the variant and the Check on `cal.1962-12-02.china-leadership-3`. The variant's words now say what n. 121 says (Deng's relay of Dec. 4 is of the Nov. 30 meeting), not "the same four matters", which the Mao zhuan's entry does not list. The Check drops its last sentence, on `follows`, which is not a thing to check.

## The Dec. 2 meeting: one event

The nianpu's Nov. 30 meeting (`cal.1962-11-30.china-leadership`) and the Mao zhuan's Dec. 2 meeting (`cal.1962-12-02.china-leadership-3`) are one event. Both rest on one record: Deng Xiaoping's relay to the Secretariat on Dec. 4, 1962 (nianpu n. 121; the Mao zhuan's ch. 71 n. 6, as the entry gives it). Both are a Standing Committee meeting under Mao on the Italian party's congress, the paper tiger and war and peace. The nianpu gives Nov. 30 an hour and a room, and gives Mao's afternoon of Dec. 2 to the Norwegians, with no meeting. So the nianpu's date is the better one.

For `./bib combine`: keep `cal.1962-11-30.china-leadership`, drop `cal.1962-12-02.china-leadership-3`. At the combine, the merger should:
- put the Mao zhuan's decisions into the kept line as that work's account (if criticized in public, China may answer; the delegation's greeting not to say "opportunism"; articles to answer point by point; Togliatti's words to be printed), cited to [[w.mao-zedong-zhuan]], V, ch. 71 n.6;
- leave out the sentence "Togliatti's report names the CCP" and its cite of Qian 340, which belong to the report's own entry (`cal.1962-12-02.china-polemic`, run e);
- write a variant on the kept entry, field date, the Mao zhuan reading Dec. 2;
- drop the variant (Nov. 30) and the two Checks on place and day that this patch and the earlier run put on the dropped entry, which the combine answers; keep the Check on the congress's number.

## The day's order

- Dec. 2: no record read orders Mao's Norwegian reception against the other Peking acts of the day; no link.
- February 1963: all the entries are month-dated, so `follows` cannot join them.

## What the merger must do

- Keep `cal.1963-02.china-polemic-4` against both warnings (`./bib resolve cal.1963-02.china-polemic-4 --take keep`): the Work Conference, the drafting group, the Hồ–Novotný statement, Hồ's mediation and the CCP's decision are other acts.
- Run e (`inbox/2026-12-09-cuhk-v5-1963e.yaml`) has not merged; its entries are claimed in the ledger only, so I made no links to them. After it merges: on `cal.1963-02.china-polemic-4`, the Check may name `cal.1963-02.china-polemic-2` for Hồ's mediation; on `cal.1962-12-02.china-leadership-3`, the meeting's line has the report sentence that is run e's entry (see the combine, above).
- The combine of the Dec. 2 meeting into Nov. 30, above.

## Persons with no name key

- Emil Løvlien, chairman of the Communist Party of Norway: `emil-lovlien: {name: Emil Løvlien, chars: 洛夫林}`. The tree names him on Nov. 5 and Nov. 29 without a tag. Once the row is in, tag `name:emil-lovlien` and add him to "Names:" on `cal.1962-12-02.china-mao-foreign`, `cal.1962-11-05.china-leadership-5` and `cal.1962-11-29.china-leadership-2`.

## Works

No uncarded work. Pages 333 and 347 have no notes; the nianpu's notes 119 to 122 cite no work.

## The reader's "Passed over"

None was listed. On the pages read, every dated event is in the tree or in this patch: the nianpu's Nov. 30 reception of Adjitorop is `cal.1962-11-30.china-leadership-2`; p. 347's other dated items (Jan. 9, Jan. 27, Feb. 20, Feb. 21) are earlier runs' work and outside this assignment.

## Waiting for a Sonnet reader

- Mao zhuan, V, ch. 71 (with n. 6): read the Dec. 2 meeting's page against the nianpu's Nov. 30, to confirm the combine above and to cite the decisions on the kept entry. The audit did not read it.

## Rulings touched

Ruling 114 (one sitting, one entry; about 100 words): the reception is one entry, a little over 100 words. Minor ruling 159 (a condition dated to its start), as the brief asked. R0: nothing in my brief narrowed the audit; nothing was disregarded.
