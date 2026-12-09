# Audit of run v5-1963b of Qian Xiangli, *Lishi de bianju* (vol. 5), Dec. 9, 2026

Patch: `inbox/2026-12-09-cuhk-v5-1963b.yaml`. The audit ran on Opus. It reread, by page image, every page the patch cites: printed pp. 294, 312, 335–345, 347, 349, 353–354, 357–358, 360 and 516–520 (the PDF page is the printed page plus 10). `./bib patch-check` now gives 0 errors and 6 warnings, the three "one event?" flags settled below.

## What was checked

For each new entry: the date, the place, the words, the names, the tags and the characters. For each cite: the page and the part of the line the page bears out. Each Check was compared with the page. Each new entry's day was compared with the tree and the ledger.

The book prints traditional characters. The new text in the patch now carries them in that form (Zhao Yimin 趙毅敏, Sun Yefang 孫冶方, 大事記, "Observer" 觀察員). Words quoted from a tree entry in `on:` keep the tree's form.

## Changes, by page

- 335, 517: the cite on `cal.1962-10-20.india-and-china` said "the Chinese counterattack". P.335 has the Chinese attack, which the book calls a large counterattack in self-defense; the cite now says so, with the prisoners. P.517, the book's chronology, has the Indian army attack first on both sectors and China strike back. That disagrees with the entry, so it is now a Check.
- 336: the Check on `cal.1962-10-12.china-leadership` reworded. The page has Zhou visit Korea and talk with Kim Il Sung at Pyongyang on Oct. 21; the entry has him there Oct. 12. The reader's words that the entry has Zhou at Peking on Oct. 21 are not in the entry and came out.
- 340: the cite on `cal.1962-12-02.china-leadership-3` named "the Bufalini brothers". The page has the Pajetta 巴葉塔 brothers. The cite also held the talk of Nov. 30 at Rome, a separate act not in the tree. It is now narrowed to Togliatti's report of Dec. 2, with `on:` naming that sentence. The talk of Nov. 30 waits for a reader (below).
- 340–341: a new cite on `cal.1962-12.soviet-union` (the Italian congress): Dec. 2–8; Togliatti's report names the CCP and Mao; 33 parties there, 15 against both Albania and China.
- 341: the new entry `cal.1962-12-04.china-polemic` (Zhao Yimin at the Italian congress; Ibárruri at the rostrum) now has `place: rome` and no `ok:fields-place`. Its "To check" for Wu Lengxi II, 505 was about Khrushchev at the East German congress, not about Rome. It came out, and goes to `cal.1963-01-16.berlin-and-vienna`, with a cite of Qian 341 there.
- 343: the cite on `cal.1962-12-25.china-leadership` (Mao calls the delegates to Hangzhou) now says only what the page says: Mao calls Liu Xiao, Wu Xiuquan and Zhao Yimin to Hangzhou to report after their return, with no day.
- 343: the new entry `cal.1963-01.china-polemic` (Kang Sheng's doggerel couplet). The book has it written "about" the time of the Hangzhou reports, so "Jan., after the 6th" and its `at:` came out; it is now "Jan." with a Check on the day. The transliterations are quoted, in roman, before the characters ("Zhao zaijian" 趙再見, "Juma" 驟馬; ruling 77). Wu Xiuquan's later explanation is recollection: it moved from the line to a Commentary gloss (R19b).
- 344: the Check on the editorial's day was on the wrong entry, `cal.1962-12-25.china-leadership`. The editorial is `cal.1962-12-15.china-leadership`. The Check and a cite of 344 (the title Mao's own; Mao, at Wuhan, approves the draft by a note to Deng Xiaoping) are now on that entry.
- 347: the cite on `cal.1963-01-09.china-polemic` said that over forty parties "had passed resolutions"; the page has over forty parties issuing resolutions, statements and articles over that winter, not before Jan. 9. The cite now gives the statement's charge alone. The cite on `cal.1963-01-27.china-leadership-2` now gives what 347 says of the editorial; the page 360 half (the call for a world meeting, which Khrushchev refused) did not fit the editorial and came out.
- 353: the cite on `cal.1963-07-20.china-leadership-3` said "Suslov's protest". Suslov's protest came after Kang Sheng's speech, at an earlier meeting. At the ninth meeting he defends the Open Letter and again asks an end to the polemic. The cite now says so.
- 353–354: the cite on `cal.1963-07-21.china-leadership` gave Mao's words that the quarrel with the Soviet Union is now a contradiction with an enemy. The page gives those words "after the talks", with no day. They came out of the cite and wait for a reader.
- 360: the cite on `cal.1963-01-29.china` (Khrushchev at the Presidium, Jan. 29) was removed. P.360 says only that Khrushchev refused a world meeting in early 1963; it does not treat the Presidium of Jan. 29.
- 516: the cites on `cal.1962-04-27.china-leadership` and `cal.1962-05-25.china-leadership` were the same page as run c's cites on those entries. They came out of this patch; run c's stay.
- 517: the new entry `cal.1962-12-29.china-3` (the Ministry of Public Security's bulletin): "Gaoxiong" made Kaohsiung, the gazetteer's form; the island quoted, in roman, before its characters, "Huotoupen" 火頭盆; single quotes made double.
- 518: the cite on `cal.1963-05-06.china-leadership-3` gave the chronology's day, May 7, inside the parenthetical. A different day is a Check (R41); it is now one.
- 520: the new entry `cal.1963-09.china-economy` (Sun Yefang criticized). The report's title is given in English and in the book's characters. Its "See" pointed forward, to 1964; it came out (a note points back).

The other cites were reread and stand: 294, 312, 338, 339, 341–342, 345, 349, 353 (the banquet), 357, 357–358, 516–520.

## The 6 warnings

Each flagged entry is another act. The merger keeps each with `./bib resolve ID --take keep`:

- `cal.1962-12-29.china-3` (the security bulletin), against the founding of the China–Cuba Friendship Association the same day.
- `cal.1963-08-10.china-nuclear-diplomacy` (the "Observer" article), against Zhou's talk with Shermarke the same day.
- `cal.1963-01.china-polemic` (Kang Sheng's couplet), against Mao's lyric "Man Jiang Hong" and the writers at the Eighteen Buildings.

## What the merger must do

- `--take keep` for the three entries above.
- Nothing else. The patch has no claims dropped.

## Waiting for a Sonnet reader

Not entered. An audit makes no first reading. Search the tree before entering each.

- 340: Nov. 30, 1962, Rome: Zhao Yimin arrives; that night the Pajetta brothers tell him the congress will discuss the differences with China in public; Zhao objects; Togliatti holds to it.
- 341: Dec. 5, 1962: Pajetta's speech at the Italian congress, again criticizing the CCP.
- 343: Mao hears Liu Xiao, Wu Xiuquan and Zhao Yimin at Hangzhou (no day; the tree has the summons for "by Jan. 6").
- 347: the joint statement of Hồ Chí Minh and Novotný calling for an end to the polemic (no day; the reader's lead).
- 354: Mao, after the Moscow talks of July 1963: the differences with the Soviet Union are now a contradiction with an enemy, still handled as one among the people.
- 360: Jan. 17, 1964, Mao to foreign guests on the CPSU and on stopping the polemic (left by the reader to the 1964–65 run).

## People rows owed

No row is added by this audit. Persons named on these pages with no key in `sources/people.yaml`: Sun Yefang 孫冶方 (the new entry is untagged); Beqir Balluku; Williams 威廉斯; Fedor Burlatsky (pp. 337–338). The reader also listed V. G. Wilcox, already named in `cal.1963-05-22.china-leadership`, and the members of the fifteen-man commission (358); of those, He Long, Li Fuchun, Li Xiannian, Nie Rongzhen, Bo Yibo, Lu Dingyi, Luo Ruiqing, Zhao Erlu, Zhang Aiping, Wang Heshou, Liu Jie, Sun Zhiyuan, Duan Junyi and Gao Yangwen are checked by key at the merge; Gao Yangwen has the key `gao-yangwen`, and Ibárruri `ibarruri`.

## Works with no card

None. Wu Lengxi, *Shinian lunzhan*, cited at 341 n.1, 344 nn.2–4, 345 nn.5–6, 349 n.8 and 354 nn.9–10, is `w.lengxi-shinian-lunzhan-1956-1966`.

## The reader's "Passed over" and "Pages left"

The reader passed over nothing on R18. Of the pages left, run c entered the CPSU's internal paper of Dec. 1963 (`cal.1963-12.soviet-union-2`) and cited 289–334. The date of the Hakamada talk (342) is in the tree as Jan. 6, 1963, and the cite of 342 there stands.
