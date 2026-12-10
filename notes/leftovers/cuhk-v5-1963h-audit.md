# Audit of run v5-1963h (the *Mao Zedong zhuan*, vol. V, ch. 71, from Apr. 4, 1963 to the chapter's end)

Opus audit, Dec. 9, 2026. Patch `inbox/2026-12-09-cuhk-v5-1963h.yaml`, corrected in place; `patch-check` 0 errors, 15 warnings (the same-day and same-month warnings on the new entries; all are distinct acts, below). The reader's account is "Run v5-1963h" in `notes/book-checks/qian-xiangli-lishi-de-bianju.md`; a paragraph after it now lists the audit's changes. Run g's patch has merged since the reader wrote, so every base and every `on:` was taken against the tree with run g in it.

## What I checked

I read again the reader's pages: the EPUB of the *Mao Zedong zhuan* (2011), vol. V, ch. 71, from the Secretariat's meeting of Apr. 4, 1963 to the chapter's end, notes 19 to 49, and the three paragraphs of Oct. 24 and Nov. 14–19, 1962 that run g left. The copy has no printed pages, so the cites are by chapter and note. I held every op to the text: each new entry's date, words, names, tags and fields; each cite's part; each Check and variant. I looked at every entry the patch touches with `./bib show` and `./bib claims show`, searched the tree and the ledger for each new entry's day and month, and searched runs e to g (`inbox/merged/`) for doubles. I checked the reader's list of acts "held" on entries already cited by a sample of about twenty of them. I read no page outside the reader's.

## Changes, with their place in the book

- Cites with no `on:` that claimed a whole line the chapter does not bear out. Each now names the part the book gives, with a parenthetical for what it does not give:
  - Nov. 14, 1962 (`cal.1962-11-14.south-asia`): the first sentence only; the book has India attack Nov. 14–16, and names no Kaul, sector or outcome.
  - May 7, 1963: the sentence on Mao's meeting at Hangzhou on the draft decision; the book gives May 2–12 and a small meeting, not those present or May 7–11.
  - June 3: the clause on the two groups; the book has the Politburo members in Peking in two groups for several days from late May, with no day or hour.
  - July 7: the clause on Mao's meeting; the book says only that Mao met Zhou Enlai and others almost daily during the talks.
  - July 10 and July 12: "Third meeting." and "Fourth meeting."; the book gives only that Suslov, then Deng, spoke at length.
  - July 15, the test-ban talks: the first sentence; the book names no delegates.
  - July 25, the treaty: "Underground tests left out;" (the book names the three environments).
  - Nov. 29, the CPSU letter: the sentence on the offers, and a second cite for the date (dated Nov. 29, handed over Dec. 3); the book does not give "serious concern" or the stop to the polemic's "growth".
  - Feb. 29, 1964: three cites, on the five matters, on "Dated Feb. 29." (signed Feb. 29, sent Mar. 1), and on the meeting of 17 parties (with n.34, the book's list of them).
  - Mar. 10, 1964: the first sentence (Mao and others receive the Romanians); the book gives no day, hall, hour or words.
  - June 15, 1964: the first part, without the 17 parties.
  - Oct. 15, 1964: the removal and the successors, not the reason "age and health", which the book does not give (said in the parenthetical).
  - Mar. 2, 1969: "Zhenbao Island." only; the book gives a large clash there and nothing of the ambush or the figures.
- The cite on `cal.1964-10-16.china-leadership-8` (Zhang Aiping's telegram) was on the wrong entry: the book says only that the bomb was exploded that day. It moved to `cal.1964-10-16.testing`, on the first sentence, not the tower, place or hour.
- Cites replaced by `add-words`, because the book gives a part of the act the line lacks and nothing of what the line says:
  - June 25, 1963: "Mao convenes it." (the book: Mao called meetings on the talks June 25, 28 and 29; the line's recall of Deng from Chengdu is Yang's diary).
  - July 5: the statement was short and firmly worded, drafted quickly under Deng before Mao's meeting of the afternoon of July 4, and Mao approved it (会前在邓小平主持下); Deng and Mao named and tagged; a cite for the date.
  - Sept. 11: the reader's plain cite stood for the hour and the note to Kang Sheng, which the book does not give; it is out, and the reader's `add-words` on the passage about the Soviet people carries its own cite. I reworded "has never been shown" to "still dares not show" (至今不敢拿出来). Stalin and Khrushchev named and tagged.
- Additions by R33b from the reader's pages: July 4, the Soviet statement's stand for the line of the Twentieth to Twenty-second Congresses (the reader had it only in the parenthetical); Mar. 10, 1964, the Romanians' purpose, to mediate, and the Chinese leaders hearing them and explaining.
- July 28: "Mao convenes it." moved to the end of the line, where it reads; the reader's `names` op for Mao is out, since the entry already names and tags him.
- The three disagreements:
  - The test-ban treaty: the reader's Check is now a variant on "The test ban treaty initialed, 7:15 p.m." (the book: signed, 签署, July 25). The Public Papers' joint statement, cited first, settles it as initialed; the entry already carries Pleshakov's like variant and a Check on Qian.
  - Feb. 29, 1964: the variant now names only the clause "talks in Peking Oct. 10–25;". The book has Oct. 10–15, and so does Wu Lengxi as the entry's own parenthetical gives him (681–687). Which source gave the 25th is for a later reader of the nianpu.
  - Nov. 14–16 against Nov. 14: no real conflict (the entry has the attack's first day). The Check stays, worded as a span.
- New entries, held to the text:
  - Oct. 24, 1962 (India rejects the proposals) and the two speeches of Nov. 18, 1962: they hold. The Nehru entry is sound: the book names Nehru as Prime Minister a few lines up. The President's entry kept the name Radhakrishnan, but its note pointed forward to Nov. 19. It now says in a Check that the book gives only "the President" and the name is the one the entry of Nov. 19 takes from the Wengao. Its cite now says it is not for the name.
  - Sept. 21, 1963: the line said the statement answered China's of Sept. 1 as a fact; that is the embassy's reading, and the line now says so. The AFP comment was in the same line. A press comment on an act is its own entry (R13, R17), so it is now `cal.1963-09.china-polemic-3`, Sept., after the 21st (the book gives no day).
  - Sept. 25, the embassy's analysis: the line gave the embassy's reading as fact; it now opens "By its reading". The note's "not a record of Soviet intent" is out (comment).
  - The halt of the commentaries, "Sept., after the 26th": it holds as a dated act of the Center (R5, R15). "The fourth appears Oct. 22" was another act in the line and is out; the note keeps it.
  - July 15, 1964, Mao's revision of the reply: it holds, word for word against the page.
  - Zhou and the Hungarians, Nov. 1964: it holds, at Moscow, after Nov. 5. The note said the talks were "before the Soviet state banquet of Nov. 7"; the book only tells them before it, so the note now says that, and the Check is on the day alone.
  - The Soviet build-up "from Mar. 1966": it stays. The book dates it ("一九六六年三月以后"), and a stretch or a condition is no R18 ground (R5, R15, R18).
- The second commentary (`cal.1963-09-13.china-leadership`). On R17 the revisions of the Sept. 2 and Sept. 5 drafts are entries of their own: each is a separate act on its own draft, with its own manuscript (nn.26, 27), as the Sept. 11 revision already is. I split them:
  - `cal.1963-09.china-polemic-2`, Sept., after the 2nd: the new title, the opening (the Stalin question; no verdict this century; most still miss Stalin, in the Soviet Union too), Stalin's errors as a lesson, comrades who err, and Liu Shaoqi's name beside Mao's. About 110 words (R8a, ruling 114). It takes the units and the cites of Wu (645–646) and the Wengao (XVII, 63–68) that bore on them.
  - `cal.1963-09-06.china-polemic`, Sept. 6: Kang Sheng and Wu Lengxi send the Sept. 5 draft that day, and Mao adds the two sentences on Bebel, Luxemburg and Stalin. Kang and Wu's sending is a transmittal (R18), so it stands in the line as the revision's occasion, not as an entry.
  - The Sept. 13 entry keeps the nianpu's account, three revisions early to mid-September (now naming the drafts of Sept. 2, 5 and 10 and the last on Sept. 11), and Mao's closing words to Khrushchev, which no source places in one draft. The edit is `kind: correct` with a sentence saying why. Its claim map is rewritten to the two parts left; Liu Shaoqi's name and tag left it with his words.
- Fields: none of the new entries has an hour or a place in the book but the Hungarian talks (Moscow); `ok:fields-time` and `ok:fields-place` stand.

## What the merger must do

- Merge after run g (already merged) and keep these same-day and same-month warnings (`./bib resolve ID --take keep`), each a distinct act:
  - `cal.1962-10-24.south-asia-5`: India's rejection, not the Chinese statement or Zhou's letter.
  - `cal.1962-11-18.south-asia-2`: the President's speech, not the Prime Minister's.
  - `cal.1963-09-06.china-polemic`: Mao's second revision, not the first commentary's printing or Yang's hearing of it.
  - `cal.1963-09.china-polemic`, `cal.1963-09.china-polemic-2`, `cal.1963-09.china-polemic-3`: the halt, the Sept. 2 revision and the AFP comment, not each other or the series' entry `cal.1963-09.china-leadership`.
  - `cal.1964-11.china-polemic`: Zhou with the Hungarians, not the month's talks with the Soviet leaders (`cal.1964-11.china`).
- No duplicates to combine.
- The witness edges the reader did not write, for `sources/witnesses/by-work/mao-zedong-zhuan.yaml`:
  - n.4 (*Renmin ribao*, Nov. 22, 1962): no witness row exists; it needs a row, `x.1962-11-22.renmin-ribao-nov-22` (kind press), and the edge `{at: 'V, ch.71 n.4', of: that row, kind: citation}`.
  - n.7 (the *Renmin ribao* editorial of Dec. 15, 1962), from run g's part: the row `x.1962-12-15.renmin-ribao-dec-15` exists; only the edge is missing.
  - n.23, n.34 and n.35 name no record: they are the book's own notes (the six Chinese expelled in late June 1963; the 17 parties; the 26 parties). By R38 they make no witness. They are cited as the note's text where they bear on a line (n.34 on Feb. 29, 1964 in this patch; n.23 already on `cal.1963-06.soviet-union`).
  - n.49 (*Deng Xiaoping wenxuan*, III, 291, 294–95): it bears on no line in the calendar now, so no edge is needed until a reader enters Deng's remarks as a gloss (below).
- Persons with no name key: Bebel 倍倍尔 and Luxemburg 卢森堡, named in `cal.1963-09-06.china-polemic` by surname only (August Bebel and Rosa Luxemburg in the series' form, if the session adds rows; a bare surname cannot take a row by R20). They are left untagged. Every other person the patch names has a key.
- Works: *Deng Xiaoping wenxuan*, vol. 3 (Renmin chubanshe, Oct. 1993), n.49, has no card (the card `w.xiaoping-deng-xiaoping-wenxuan-1938` is the 1938–65 volume). The reader called *Mao zhuxi lun jiaoyu geming* (n.43) uncarded; it has a card, `w.mao-zhuxi-lun-jiaoyu-geming`.

## Waiting for a Sonnet reader

On the reader's own pages, items the run neither entered nor cited (an audit makes no first reading, so I did not enter them):

- n.25: the comment of the Cambodian news agency's paper (the book: hopes of a Sino-Soviet compromise wiped out by Khrushchev's approach to the West), printed in *Renmin ribao* Aug. 1, 1963. It is an entry of its own (R13), dated by its report (R15a). The ch. 71 cite and n.25 also belong on `cal.1963-07-31.china-leadership-2` (Mao's note on printing it).
- n.44: Mao, presiding over the discussion of the ninth commentary's draft (Wu Lengxi, 781): Khrushchev's peaceful evolution a warning to every socialist country and party, China's included; the imperialists' hope in the third and fourth generations, Dulles's words; successors to be trained. The tree's entry is `cal.1964-07-05.china-leadership`, which has Wu 779–784 but not the Mao zhuan, and its line lacks these words.
- R19b, the gloss: later commentary goes in an entry's gloss, not out. Two kinds of it on these pages:
  - Deng Xiaoping's remarks on the polemic "twenty-odd years later" (n.49), which the reader passed over as out of span. R1 is not the ground for a later reflection on an event in the span; it is a gloss, dated 1989 in the source, for the polemic's entry (`cal.1963-09.china-leadership`).
  - The book's own judgments: the third commentary pushing Mao's view of class struggle "left"; the seventh's additions and the road to the Cultural Revolution; the ninth's fifteen points as "left" guidance; the Chinese party also imposing its views (after the reply of July 1964); the closing lesson. Each is a gloss for its entry.
- The two speeches of Nov. 18, 1962: the Wengao, XVI, 435–436 and its notes, read for `cal.1962-11-19.south-asia` by another reader, gives the occasions (Nehru on National Defense Volunteers' Day; Radhakrishnan at a university) and the President's name. A reader should read those pages and cite them on `cal.1962-11-18.south-asia` and `-2`. The Checks on the name and the occasions stay until then.
- The Feb. 29, 1964 reply: which source gave "Oct. 10–25" (the Mao nianpu, or another of the entry's sources), read against the book's and Wu's Oct. 10–15.

## Rulings touched

Ruling 114: the Sept. 2 revision's line is about 110 words, kept whole; the split follows the separate acts (separate drafts and manuscripts), not speakers or points. R0: nothing in my brief narrowed the audit; nothing was disregarded.
