# Audit of run v5-1962i (Qian Xiangli, *Lishi de bianju*)

Audited by Claude (Opus), Dec. 9, 2026. Patch: `inbox/2026-12-09-cuhk-v5-1962i.yaml`, corrected in place. `./bib patch-check`: 0 errors, 0 warnings.

R0 of the reader's brief and the owner's own words are the only limits on what is an entry. Rules touched: R0, R1, R5, R15, R17, R18, R19a, R19b, R33a, R33b, R41, R44, R49, R59; the entries guide on glosses (*Estimates*, *Commentary*). Ruling 114 was read; it bears on the speech entry's length (below).

## What I read

The printed page is the PDF page less ten on all four pages. I read the page images of pp. 2, 3, 120 and 121 again, footnotes included (120 nn.67–68, 121 n.69). These are the reader's own pages. I read no other page of the book and no other work. I looked at the tree's entries and the open patches of runs d, e, g and h.

## Changes, by item

**`cal.1960.china-famine-26` (the drought of 1959–61 on the atlas's figures, 120–121): dropped, its claim released.** The figures are right on the page: more than half of China struck; crops hit on about 49 percent of the sown area, badly damaged on about 21 percent; over half the country's land under long drought; each year 30 to 40 million hectares hit and 11 to 13 million tons of grain lost. But it should not be a new entry, for four reasons.
- The event is already in the calendar. The natural disasters of 1960 and 1961 are `cal.1960.china-famine-11` and `cal.1961.china-famine-4`, on the State Statistical Bureau's figures. Run d's pending add-words give each year's drought by kind from Qian, 30–36. An event already in the calendar takes its cite and its figures there (R29, R44); it is not entered twice (R59, 8).
- Run d's pending add-words on `cal.1961.china-famine-4` already say that for 1959–61 the atlas puts the crop area hit at about 49 percent of the sown area and 21 percent badly damaged (from Qian, 30–31). So the new entry's chief figures were a second copy.
- The figures are a 2004 compilation's totals over three years, not any one year's. The entry stretched a three-year span into one entry (R17: an entry is an event-day; a week the limit). Its `when: 1960–61` also misstated the page, which says 1959–61 (R59, 5); and the year 1959 lies before R1's span, which opens Jan. 6, 1960. So `date: 1960` with "1959–61" in the line does not hold.
- The owner gave such totals a place, Nov. 21, 2026: "Put those numbers in too. Put them in the 'gloss' on the most appropriate entry" (the entries guide, *Estimates*).

Nothing is taken out (R18 is not used). The figures now go into the gloss of `cal.1960.china-famine-11` by an `edit` (base f720ee20). That entry already carries, as *Commentary*, Jin Hui's view (1993) that 1958–60 had no large national disaster and Chen Donglin's figures (2004) that serious disasters did occur in 1959–61. The gloss now reads, in date order: Jin Hui; Chen Donglin; "Estimates." the atlas (2004), as Qian gives it, 120–121; Qian (2008): the disaster of 1960–61 once in eighty years, chiefly drought; by the atlas's figures Lin Biao's "especially great" and "successive" disasters were fact; the party historians who say he played them up are unfair, with no meteorological support (121 and n.69, citing Zhang Suhua, 143). Qian's judgment answers the debate already in that gloss, so it goes there and not on the new entry. A `to-check` op adds the atlas and Zhang Suhua, 143, to the entry's note. The reader wrote "lost on about 21 percent"; the page says 成災, badly damaged, and the gloss says so.

**`cal.1962-05.china` (p. 2): the add-words is now a variant and a Check.** The page says the great majority of the crossers came from Guangdong and Fujian and were peasants (他們絕大多數是來自廣東、福建的農民). The line's last sentence, from Dikötter, 240, says the crossers tend to be young urban residents lately sent to the countryside. Run g's audit saw the conflict. Two readings of one part go in `variants` (R41), not side by side in the line. The variant is on that sentence, with Qian's words and page; the Check names both. The reader also wrote the provinces in simplified characters (广东); the book prints traditional (廣東), and the variant now has the book's form (R21). Dikötter's page was not read again (an audit makes no first reading). The line's first part (MacFarquhar: peasants first, then city people) agrees with Qian.

**`cal.1960-12-28.china-famine` (p. 121): an add-words, new.** The tree cites Qian, 35 and 121, for the Xinhua report. Page 121 also gives the report's words that some farmland, worst struck, gave no harvest at all. The line lacked it, so the audit added it (R33b).

**`cal.1962.china-15` (p. 3): the add-words stands.** Run g's pending entry. The page says that before this the U.S. government, at least in its public declarations, did not acknowledge the People's Republic's real existence (現實存在). "Existence" is now "real existence", as the page has it. It is said of the same change the entry records, so it belongs in that line. The op is `after: end`, so it applies whatever run g's line holds. Run g's ledger claim stands (the ledger, line of `cal.1962.china-15`), so if this patch merges first the op waits in `inbox/deferred.yaml` and applies when run g's entry lands (addops.py, STYLE 7). If run g merges first, it applies at once.

## The reader's "Passed over"

The reader passed nothing over, but called Qian's judgments on pp. 3, 120 and 121 "not events" and put them nowhere. They are not events, but R19b puts later commentary in a gloss, not nowhere. Two of them sit on entries that are pending or carry a pending gloss edit, so the merger adds them (below). Nothing in the list is an event left out. Qian's picture of the crossers on p. 2 (Hong Kong as heaven; food, money, freedom; the price they paid) is the author's color, not an act, and stays out of the line by the prose standard.

## What the merger must do

- Merge order: run g before this patch is best, but not needed: the add-words on `cal.1962.china-15` defers until that entry lands. Run d's add-words on `cal.1960.china-famine-11` and `cal.1961.china-famine-4` and this patch's gloss edit on `-11` touch different fields; either order works. No other open patch touches `cal.1960.china-famine-11`'s gloss or `cal.1960-12-28.china-famine`.
- Run d's last sentence on `cal.1961.china-famine-4` ("For 1959–61 the atlas puts ...") repeats the atlas's percentages now in `-11`'s gloss. It is run d's audited op; keep it, or drop that sentence if a single place is wanted.
- Same-day warnings: none. Duplicates to combine: none (`cal.1960.china-famine-26` was dropped before the merge).
- Ledger: the claim on `cal.1960.china-famine-26` is released. No claim added.
- After run g lands, add this gloss to `cal.1962.china-15` (an `edit` with its base; title Commentary): "Qian Xiangli (2008): in the early 1960s U.S. China policy began to show "realism," leaning toward acknowledging the Communist regime's real existence; the change of name meant American policy makers saw they must deal with "Red China" sooner or later, since to ignore a great power under Communist rule made no sense. This subtle change is not yet carefully taken up by the mainland's mainstream histories ([[w.qian-xiangli-lishi-de-bianju]], 3)."
- After run e's gloss edit on `cal.1962-01-29.china-leadership` lands (its base ed0665bc is old; the tree's rev is now aacc1fb3), append these paragraphs to that gloss, after run e's two:
  - "Qian Xiangli (2008): to court Mao within the set system was nothing abnormal; no one in the Party, not even Peng Dehuai, meant to part ways with him. Some upheld Mao without question; others saw the problems and still spoke in his support, and were not for that bad men. History cannot be read backward: a man's later fall does not taint what he did before, and so for Lin Biao ([[w.qian-xiangli-lishi-de-bianju]], 120)."
  - "Qian Xiangli (2008): Lin's tuition-fee words can be seen today as a typical case of an "ethics of intention" covering an "ethics of responsibility" ([[w.qian-xiangli-lishi-de-bianju]], 121)." The sentence runs on to p. 122 (see the reader's list below).
- Qian, 121, also gives Lin's example of the army: in peacetime it spends shells, bullets and fuel in training, a tuition fee that returns many times over. The speech is already entered; the example is an illustration of the tuition-fee point the line already gives, and ruling 114 (the owner, Dec. 1, 2026) keeps a rich record to about 100 words with "the asides cut", so the line was not lengthened. The merger may add it if the owner wants the example.

## Waiting for a Sonnet reader (not entered)

- p. 119: Qian's quotation of Zhang Suhua (140–141, 120 n.67) on Lin Biao's reckoning before his speech begins on p. 119; p. 120 shows only its end (Lin knew the Leap was Mao's and Mao must feel bad; one who spoke for him would win favor; so Lin knew what to say). Read the whole quotation and give it as a *Commentary* paragraph, "Zhang Suhua (2006), as Qian Xiangli quotes it", on `cal.1962-01-29.china-leadership`.
- p. 122: the rest of Qian's sentence on the "ethics of intention" (121), for the gloss paragraph above.

## Works with no card

- *Zhongguo zhongda ziran zaihai yu shehui tuji* 《中國重大自然災害與社會圖集》 (Guangzhou: Guangdong keji chubanshe, 2004), cited by Qian at 120 (and 28 n.8, 43 nn.40–42). Listed already by runs d and g. No card was made.

## Persons without a name key

None. The gloss names Lin Biao, Jin Hui, Chen Donglin and Zhang Suhua as authors or subjects; glosses take no name tags, and no line names a new person.
