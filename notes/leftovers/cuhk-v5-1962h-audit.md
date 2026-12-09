# Audit of run v5-1962h (Qian Xiangli, *Lishi de bianju*)

Audited by Claude (Opus), Dec. 9, 2026. Patch: `inbox/2026-12-09-cuhk-v5-1962h.yaml`, corrected in place. `./bib patch-check`: 0 errors, 14 warnings (the same-date warnings on the seven new entries; see "What the merger must do").

R0 of the reader's brief and the owner's own words are the only limits on what is an entry. Rules touched: R0, R15, R17, R18, R19b, R25c, R27, R32, R44, R59; ruling 114 (a single sitting is one entry, not split by speaker).

## What I read

The printed page is the PDF page less ten on every page I read. I read the page images of pp. 2, 3, 77, 105 (with n.63), 120 (with nn.67 and 68) and 149, the reader's pages. To test the entries for doubles I also read pp. 67–68 (Liu's talk to the drafting group, Dec. 22, 1961, in run b's patch), p. 104 (the opening of the section on the three speeches) and pp. 116–117 (Luo Ruiqing's group drafting Lin Biao's speech, in run e's patch).

## Changes, by entry

**`cal.1962-05.china-6` (p. 2; U.S. intelligence's first reading of the flight).** Kept as an entry. The page says the Americans had "many doubts", put as five questions; "The Americans ask" is now "The Americans' questions". "Counterattack" is now "counterattack the mainland", as the page has it. The Check now says Qian dates the assessments only by the flight of 1962.

**`cal.1962.china-16` (p. 2; the conclusion on hunger and disorder).** The page gives this to "the Americans", not to U.S. intelligence by name. The line now says so. The page puts it "later" than the first reading of the May flight. The `when` is now "1962, after May", with `at: before 1962-06`, so it shows after May's entries.

**`cal.1962.china-17` (p. 2; "cool observation").** The page has "the American top level" (美國高層). The line now says "The American leaders". The same `when` and `at` as -16, since the page ties it to that conclusion. Qian's verdict that the attitude was wise (p. 2) is his later judgment: it is now this entry's gloss (R19b), not left out.

**`cal.1962.china-18` (p. 3; the digests to the President).** The line now says what the page says happened: through the refugees U.S. intelligence gets true reports of conditions inside China, in the early and middle 1960s, and sends them, collated and analyzed, to the President as digests. The sentence "They are now open in the U.S. archives" is not an act of the span. It moved to the note, beside "Made public:". Qian's judgments on p. 3 (the digests bore on the highest decisions; the "dandelion phenomenon") are now this entry's gloss. The date stays 1962, the year the page ties the reports to, with the Check.

**`cal.1961.china-liu` (p. 77; Liu on Lushan, early 1961).** Kept. The `at` was `before 1961-04`. "Early" on a year-dated entry is `before 1961-01` by the house rule (`tools/bib/loose.py`, a year's thirds). Corrected. The page gives the remark beside Wu Lengxi's recollection, with no note. The Check now names both candidates the tree holds: the Central Work Conference of Dec. 24, 1960, to Jan. 13, 1961 (Liu spoke on Jan. 9, `cal.1961-01-09.china-leadership-6`), and the Guangzhou conference of Mar. 15–23, 1961 (Liu spoke on Mar. 19, `cal.1961-03-19.china-leadership-3`).

**`cal.1962-01.china-seven-thousand-8` (p. 77; Liu "in drafting this report") — dropped as a double.** The page says Liu made the remark "in drafting this report", with no day. Pages 67–68 give, from the same recollection of Wu Lengxi, Liu's talk to the drafting group at Diaoyutai on Dec. 22, 1961, whose fourth point is that Lushan opposed only the right, so that many errors were not corrected in time. That talk is already run b's pending entry `cal.1961-12-22.china-seven-thousand`. The reader's "Jan., before the 27th" was wrong too: the drafting began in December. I dropped the add, released its ledger claim, and put in its place a cite of p. 77 on the Dec. 22 entry, on its Lushan clause, and a Check that Qian gives no day, so the talk could be another of the drafting.

**`cal.1962-01.china-seven-thousand-9` (p. 105; Mao's own explanation) — dropped as part of Mao's speech of Jan. 30.** The page gives no day, place or source. But Mao's words are spoken to the delegates ("you", "most of you are nearer the lower levels"). The tree's Jan. 10 entry (`cal.1962-01-10.china-leadership`) already notes, from MacFarquhar, III, 143 n.17a, that Mao gave his own account of the draft's going to the delegates in his speech of Jan. 30. So the explanation is the first part of that speech ("how the conference is run"), one sitting, which ruling 114 keeps as one entry. I dropped the add and released its claim. In its place: an add-words on `cal.1962-01-30.china-leadership`, after "unity.", with Mao's explanation (p. 105), and a Check saying why it is put there and asking that it be read against *Jianguo yilai Mao Zedong wengao*, XVI, 210–211. The audit of run e called these Mao's words at the time; the page bears that out, and the day is Jan. 30 by the tree's own record, not by Qian.

**`cal.1962-01.china-seven-thousand-10` (p. 149, 120 n.68; the urging of Lin Biao).** Kept as its own entry. It is not a double of run e's `cal.1962-01.china-seven-thousand-6`: that one is Luo's group drafting the speech and Lin's dislike of the draft (pp. 116–117); this one is the marshals, Luo and the army and local leaders pressing Lin to speak at all (149; 120 n.68). The page gives no order between the two, so there is no `follows`. The line names Mao ("Mao's standing"), so I added `name:mao-zedong` and Mao in "Names:". The parenthetical on 120 n.68 now names the part it stands for: Lin at first unwilling, the army and local leaders, the Military Commission, Mao's standing.

**`cal.1962-01-29.china-seven-thousand` (p. 149; Lin's private remark).** Kept, dated Jan. 29 as the first day of "after the speech", with the Check (R15). The `follows` on the speech, `cal.1962-01-29.china-leadership`, is right: the line's own words, "after Lin Biao's speech", show it. The Check now says the day may be a later one. "Made public:" now gives the source of Qian's date (120 n.68). There is no order between this remark and Mao's question to Luo after the speech (`cal.1962-01-29.china-leadership-2`); the page does not give one.

## What the merger must do

- **Run e's gloss on `cal.1962-05.china` (edit, base 0de6b316).** Every sentence of it is now an event entered: the first reading of the flight (`cal.1962-05.china-6`); the conclusion on hunger and disorder (`cal.1962.china-16`); "cool observation" (`cal.1962.china-17`); the formal use of "People's Republic of China" about 1962 (run g's `cal.1962.china-15`); the digests to the President (`cal.1962.china-18`). Trim all five sentences, which leaves the gloss empty. So skip that one op of run e's patch (the `edit` of `cal.1962-05.china` that sets `gloss`), and apply the rest. Qian's own later judgments on these matters are now glosses on `cal.1962.china-17` and `cal.1962.china-18`. His judgment on the change of name (that it meant Washington knew it must deal with "Red China" sooner or later, p. 3) is in no gloss; the merger or the audit of run g may add it to `cal.1962.china-15`.
- **Order.** Merge run b before this patch: the cite and Check on `cal.1961-12-22.china-seven-thousand` wait in the deferred queue until that entry lands. Run e and this patch both touch `cal.1962-01-29.china-leadership` only by additive ops or by e's gloss edit; either order works.
- **Same-date warnings: all `--take keep`.** Each is a distinct act:
  - `cal.1962-05.china-6` (U.S. intelligence's reading) against `cal.1962-05.china` (the flight itself), `-2` (Henan's lent land), `-3` (the press on the Indian border), `-4` (Fucheng county).
  - `cal.1962.china-16`, `-17`, `-18` against each other (the conclusion; the leaders' stance; the digests) and against `cal.1962-01-11.china`, `cal.1962.china`, `-2`, `-3`, `-6`, `-11`, `-12`, `-14`, `-15` (Taipei's plans, agents, *Shijie zhishi*, Lin Liheng, Chiang's words, Wang Cuiwen, Chiang pressing Kennedy, the change of name): none is a U.S. assessment of the flight.
  - `cal.1961.china-liu` against `cal.1961.china-leadership-10` (Liu's inscriptions for the military museum).
  - `cal.1962-01.china-seven-thousand-10` against the month's Seven Thousand Cadres entries, run e's `-6` (the drafting by Luo's group) among them.
  - `cal.1962-01-29.china-seven-thousand` against `cal.1962-01-29.china-leadership-2` (Mao asks Luo) and `-4` (Yang Shangkun on the reception).
- **No duplicates to combine.** The two doubles were dropped before the merge (above).

## Persons and works

- No person without a name key. Liu Shaoqi, Mao Zedong, Lin Biao, Luo Ruiqing and Wu Faxian have keys; `patch-check` accepted every tag.
- No new work wants a card. Wu Faxian's memoir is `w.wu-faxian-suiyue-jianan`; the card gives 2007 and Qian cites a printing of Sept. 2006 (said already in the audit of run e). Zhang Suhua's book (105 n.63, 120 n.67) is `w.zhang-suhua-bianju-qiqian-ren-dahui-shimo`. Wu Lengxi's recollection behind p. 77 has no note on that page; on pp. 67–68 Qian cites Wu Lengxi, "Tong Jiaying gongshi de rizi (zhong)", *Dang de wenxian* 1996, no. 5, which run b names in its note. Run b's note gives the title as "Tong Tian Jiaying ..."; the page prints 同家英共事的日子, "Tong Jiaying gongshi de rizi" (68 nn.22–23). The merger may correct it.

## "Passed over"

The reader passed over nothing but Qian's own judgments (pp. 2–3, 77, 105). That is sound under R19b, but those judgments belong in a gloss, not nowhere. Those of pp. 2–3 are now glosses on `-17` and `-18`; that of p. 77 and that of p. 105 are in run e's glosses on `cal.1962-01-27.china-leadership`.

## Waiting for a Sonnet reader (not entered)

- p. 2, top: most of those who fled were peasants of Guangdong and Fujian. To be cited on `cal.1962-05.china` or entered.
- p. 120: the drought of 1959–61 by the *Zhongguo zhongda ziran zaihai yu shehui tuji* (crops hit on about 49 percent of the sown area, lost on about 21 percent; more than half the country's land), running on to p. 121. A figure for the famine years: to be entered or put as an *Estimates* gloss on the famine thread's entry, with the next page read.
- p. 3: before about 1962 the U.S. government did not, in its public word, recognize the People's Republic's existence. To be cited on run g's `cal.1962.china-15` if it bears on it.
