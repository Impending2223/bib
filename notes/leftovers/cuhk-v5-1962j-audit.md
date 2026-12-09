# Audit of run v5-1962j (Qian Xiangli, *Lishi de bianju*, and the records run v5-1962g's audit used)

Audited by Claude (Opus), Dec. 9, 2026. Patch: `inbox/2026-12-09-cuhk-v5-1962j.yaml`, corrected in place. `./bib patch-check`: 0 errors, 3 warnings (below, "What the merger must do").

R0 of the reader's brief and the owner's own words are the only limits on what is an entry. Rules touched: R0, R5, R8a, R17, R18, R19b, R20, R21, R22, R25, R25a, R25c, R27, R31, R32, R33a, R33b, R35a, R44, R50, R59. Ruling 114 was read; it bears on the length of the July 26, 1963 sitting (below).

## What I read again

- Qian Xiangli, pp. 10, 11, 92, 93 (n.57), 94 (n.58), 119, 120 (nn.67–68), 121 (n.69), 122 (n.70), on the page images. Printed page = PDF page less ten on every page.
- FRUS 1961–63, VII, doc. 354, and FRUS 1964–68, XXX, docs. 25 and 49, whole, from the series' FRUS texts.
- Yang Jisheng, *Mubei*, II, 959 (n.71) and 960, on the images (PDF 950–951).
- Bo Yibo, *Ruogan zhongda juece yu shijian de huigu*, II, 929, on the image (PDF 363 of the file named for vol. I, which is vol. II).

I read nothing the reader had not read. Where a page or record outside the run would settle a point, it is listed below as waiting.

## Run g's lines against the records

Run g's patch merged while I worked (the tree now holds its entries). So each of its lines the records do not bear out is corrected in this patch by an `edit` with a fresh base.

- **"Their help stopped at an early stage"** (`cal.1963-07-26.china-nuclear-diplomacy`, base 3e50beb5). The reader is right. Doc. 354 has Harriman say the Soviets apparently helped until 1960, and Khrushchev confirm it "at initial stage" and not "comprehensive assistance." It does not say the help stopped. Now: "they helped until 1960, but only at the initial stage and not comprehensively." `kind: correct`, with a sentence in the note naming the telegram. The reader's Check on this point is dropped from the patch, as the edit settles it.
- **"Hopes to act with the Soviet Union"** (`cal.1964-09-15.china`, base fd63acc8). Run g's sentence was cited to Qian, 10, and Qian does say the United States "hoped" (希望) to join with the Soviets. But the entry is the record's day, and the record says something narrower: many possibilities for joint action "if that Government is interested" (a warning against tests, giving up underground testing, even preventive military action), and Rusk to explore it very privately with Dobrynin. The sentence is replaced by the record's words (`kind: expand`, FRUS doc. 49 still first in the note). Qian's row stays on that part, and a `src` row adds the record to it.
- **The five names** (`cal.1960-11-10.china-famine`). The reader is right that Yang Jisheng, II, 959, names no member: Tan's report says only that the Center has set up a five-man group "headed by the Premier himself," with an office. But run g's note already says so: its Yang parenthetical claims only the five-man group and the Premier, and the names rest on Qian, 41. So the line does not say more than its sources. No change. The Nov. 14 entry, which has the Center form the same group that day, takes a Check that now links run g's entry. The merger may ask whether the Nov. 14 line's second sentence is the same act; I read it as the directive announcing a group already formed, and left both.
- **The four plans** (`cal.1964-10-16.china-nuclear-diplomacy-2`, base aaa11428). Qian, 10, gives the four plans. Doc. 25, now read, prints only the paper's conclusions, and they do not list them. By R31 a record read that does not bear a claim out is no cite and not "To check": the "To check" of doc. 25 becomes a Check saying so, and "To check" now names the paper's 28 unprinted pages (Johnson Library, NSF, Country File, China, vol. I, from doc. 25 n.1). "See" now also names the paper's new entry.
- **The spy flights** (`cal.1964-10-16.china-nuclear-diplomacy-3`, base 1a1869a8). The line rests on Qian, 10, alone, which says the planes went "at risk" (冒險). Run g wrote "at risk of loss"; now "at risk" (`kind: reword`). Doc. 49's overflight is a flight being planned, not the flights Qian means, so it is no cite here. The reader is right not to put it there.

## The reader's work, item by item

**New entries.** Each is one act; I checked day, time, place and names.
- `cal.1964-04-14.china-bomb` (doc. 25). The line said "the USSR will not agree to or help with action"; the paper says it is "most unlikely" to. Fixed, and the same for arms control. Added that covert action's technical feasibility is "a real question." The reader's "Check:" was not a check (it explained the date), so it is gone; the date of sending is in the parenthetical. "See" now names the February discussion too.
- `cal.1964-02.china-bomb` (doc. 25 n.1). Its note pointed forward with "See"; now "The paper: [[cal.1964-04-14.china-bomb]]," the guide's form for an earlier entry naming a later one.
- `cal.1964-09-15.china-bomb` (doc. 49, the Cabinet Room). A separate sitting from the luncheon, later the same day: kept as its own entry, `follows` the luncheon. The line now names Dobrynin (the record names him) and is tagged; "a plane the record does not give" is now "a plane of a kind not declassified." The record gives no hour: `ok:fields-time`, the word "later" in the note.
- The luncheon (`cal.1964-09-15.china`). The reader's `edit` used a base (d1e5d7c7) that run g's merge made stale, so it would have conflicted. Its new words now go in by `add-words` after the first sentence: the test preferred to action now; close attention to action should hostilities break out; the overflight; McCone's proposal in the afternoon; the luncheon at State. The reader's "McCone later proposes a staged flight" misread "be staged [from somewhere]"; now "proposes where such a flight might be staged from." The record's "lunch" gives the band: `time_range` 16:00–18:00Z, `workday midday`, `range_basis: record`. McCone's afternoon proposal is told inside the luncheon's third point, with no hour of its own; I kept it in the line.
- `cal.1961-05-20.china-sixty-articles` (Bo Yibo, II, 929). The page reads "调查组杨尚昆同志5月20日报告": Yang Shangkun reports, of an investigation group. The line said "Yang Shangkun's investigation group reports"; now "Yang Shangkun, of an investigation group, reports." The sentence begins on p. 928, which no one has read: Check. "Made public" is now in the house form, 1993 with the card. Yang Shangkun's diary for the day was in a Check; it is now in "To check."
- `cal.1966.china-seven-thousand` (Qian, 92). The sentence is on p. 92 alone; the pinpoint was 92–93. Otherwise right.
- `cal.1963-07-25.europe-and-the-alliance-france` (doc. 354). De Gaulle's visit in January or February was Harriman's remark at the sitting, not the letter's content: moved from the line to the note. The record says "yesterday afternoon," but not where the letter was delivered, so not whose afternoon: `ok:fields-time` stays, and the Check says why. "To check" names the letter itself.
- `cal.1963-07-26.soviet-union` (doc. 354 and n.3). The walk is in the telegram's body; the handshakes and words are in n.3, Harriman's memorandum as FRUS gives it. The note now cites both (R35a). It now `follows` the sitting and points back to it. Time: about 5:45 p.m. (14:45Z, `time_approx`), from the meeting's end and "now dinner time."

**The sitting of July 26, 1963, the rest of it** (add-words on run g's entry). Checked line by line against the telegram. "Both sides congratulate Gromyko" was not quite right and is the meeting's courtesies (R8a): cut. "FRUS prints no text of them" was wrong for Germany, which FRUS prints in vol. XV, 539–544: now "They also discuss ..." with vol. XV in "To check." Added from the telegram: who sat with whom; Harriman's wish that the less said in public on France the better; the United States to try to keep any other country from the bomb and hoping to work with the Soviets to that end, and Khrushchev's answer that such efforts stay weak until disarmament. The line is now long (some 200 words with run g's part). Ruling 114 asks about 100 words for a rich record, split only where acts were separate; this is one sitting of many matters, so I kept it one entry and cut the courtesies and the asides (the Fiat model, the ore, the senators). Names and tags: Gromyko, Dobrynin, Kohler, Kaysen, Kennedy, de Gaulle.

**Roosevelt.** Khrushchev called the June 10 speech the best by any President "since Roosevelt." `./bib find Franklin Roosevelt` finds only Franklin D. Roosevelt Jr.'s name entry, and no `name:roosevelt-franklin-d` tag is in use. So the President has no key, and the reader was right to leave his name out rather than tag a key that does not exist. Once the session adds his row (below), the merger may change "He praises Kennedy's June 10 speech." to "He calls Kennedy's June 10 speech the best by any President since Roosevelt." with the tag.

**Zhou, Jan. 19, 1962** (Qian, 93 and n.57). The words are on the page. The reader's add-words repeated a clause the line already had ("the Chairman corrected early, else a worse fall"): taken out. The words now go straight after Zhou's sentence, not after the diary's sentence at the end. Kept the Check on the order of speakers and Zhang Suhua, 109–110, in "To check."

**Yan Hongyan, May 9, 1961** (Bo Yibo, II, 929). The add-words holds. The Check now adds that if Bo's report and Yang Jisheng's letter are one text, "Made public" is 1993 (Bo Yibo), not 2008. The cite of Article 36 on `cal.1961-06-15.china-leadership-2` holds.

**Tan Zhenlin, Nov. 10, 1960** (Yang Jisheng, II, 959). The words are in the page's body, not in n.71, which gives only the report's title and day; the item now says so. "Organs and bodies" (機關、團體) added; 營養價值還高 is "richer in nourishment," not "worth more as food." The two Checks hold. Everything else on pp. 959–960 is in the tree: the Academy's proposal (`cal.1960-11-09.china-leadership-8`), the Center's forwarding (`cal.1960-11-14.china-leadership-3`), the insect proposal (`cal.1960-11.china-leadership-10`) and the Northeast Bureau's notice (`cal.1960-11.china-leadership-11`).

**Day order (R25c).** The Cabinet Room follows the luncheon (the record's "later"); the walk follows the sitting (the line's "After the meeting"). The de Gaulle letter and the treaty's initialing on July 25: nothing gives an order. May 20, 1961, and the 1966 and February 1964 entries: no pair.

## The glosses for `cal.1962-01-29.china-leadership` (Qian 119–122)

I read the pages. The reader's first paragraph misread 三七開 as "seven openings"; it is the "three parts to seven" judgment of errors to successes. The merger, once run e's gloss edit lands (its base ed0665bc is stale; settle the conflict by taking e's gloss), builds the gloss in this order, others' dates first:

1. "Zhang Suhua (2006), as Qian Xiangli quotes him, giving the reading of party historians, some elders' recollections among them, of men like Lin who "took great pains to please Mao": Liu's speech, though it named no fault of Mao's, did not give the Three Red Banners a full and confident affirmation either, and its "three parts to seven" (三七開) hinted at holding the Party and Mao responsible. Lin Biao knew that Mao had launched the Leap and that many of the decisions criticized at the conference were Mao's own or backed by him, so that Mao must feel bad deep down. Anyone who spoke up for him then would win his favor, perhaps be seen as a confidant. With that reckoning Lin knew what to say ([[w.qian-xiangli-lishi-de-bianju]], 119–120 and n.67, citing Zhang Suhua, 140–141)."
2. "Zhang Suhua (2006), as Qian Xiangli quotes him: the "tuition fee" was not Lin's invention, but Lin blew it up on purpose. After a year and more of crushing difficulty, with Mao himself admitting his errors and telling senior cadres "we lacked experience," Lin's "tuition fee," a thing even Mao found hard to say, gave Mao some backbone (底氣) ([[w.qian-xiangli-lishi-de-bianju]], 122 and n.70, citing Zhang Suhua, 144)."
3. Run e's first paragraph (Qian, 116–117).
4. Run e's second paragraph (Qian, 120 n.68, 149).
5. The audit of run i's first paragraph (Qian, 120: courting Mao was nothing abnormal; history cannot be read backward).
6. In place of run i's audit's second paragraph: "Qian Xiangli (2008): Lin's tuition-fee words can be seen today as a typical case of an "ethics of intention" covering an "ethics of responsibility," and even called sophistry: responsibility is responsibility, losses must be counted, the materials spent are already in the cost, and a failed deal cannot be explained as the value of the next. But where the ethics of intention is always taken for right and the value judgment of error always blotted out by ideology, Lin's words undoubtedly had full ethical support ([[w.qian-xiangli-lishi-de-bianju]], 121–122)."
7. "Qian Xiangli (2008): Zhang's judgment is a guess with no historical proof. "Lack of experience" was the Party's general account of its errors before the conference (though delegates there already doubted it: the First Five-Year Plan had less experience and no such errors), and the "tuition fee" grew out of it and was nothing new. Lin's talk differed in tone from Liu's, but that does not prove a plot, still less that Lin was already Liu's opponent ([[w.qian-xiangli-lishi-de-bianju]], 122)."

Glosses take no name tags. The words of the paragraphs are the house's English; no more than a few words of the book are quoted.

## Passed over

The reader's four rows hold: the telegram is the sitting's record and is cited there; Rostow's covering memorandum of Apr. 22 is a covering note (R18); 1955, 1959 and 1971 on Qian, 11, and Feb. 6 and Aug. 19, 1959 on Bo Yibo, II, 929, are outside R1's span. One row added from the reader's own pages:

| Page | Date | Event | Why |
|---|---|---|---|
| Qian 94 | Aug.–Sept. 1970 | Mao at Lushan: he and Chen Boda have known each other for decades and never worked well together | Outside R1's span (the Second Plenum at Lushan; November 1970 is the only month of 1970 inside it) |

The reader also left out the Policy Planning Council's draft statement of Oct. 15, 1963 (doc. 25 n.2) because "no word of its content is in hand." That is not an R18 ground: its title says what it is. It waits for a reader (below).

## Waiting for a Sonnet reader (not entered)

- FRUS 1964–68, XXX, doc. 14 and its n.2: the Policy Planning Council's draft statement "A Chinese Communist Nuclear Detonation and Nuclear Capability," Oct. 15, 1963, a dated paper to enter (R8).
- FRUS 1961–63, XV, 539–544: the Germany passages of Harriman's telegram of July 27, 1963, for the sitting of July 26.
- Bo Yibo, II, 928: the start of the sentence on Yang Shangkun's report of May 20, 1961 (which group, which counties); and Yang Shangkun's diary, II, for May 20, 1961.
- Qian, 119: Lin Biao's speech not discussed by the Standing Committee; Luo Ruiqing's group's draft "cast aside"; Lin's slips most likely finished the night before the speech. Run e's entry `cal.1962-01.china-seven-thousand-6` has the draft and Lin's dissatisfaction; the casting aside and the eve wait for a reader (the reader read p. 119 only for the gloss).
- Qian, 122–123: Lin's next quotation (the difficulties due "in some respects" to not following Mao's instructions), which runs onto p. 123, unread.
- Qian, 94: Zhou's letter to Mao from his Hebei investigation, which Mao at once circulated in the Party, is in the tree (`cal.1961-05-07.china-leadership` and the days after); Qian, 94, is not cited there.

## Leads

The reader's three stand: where Yang Shangkun's report of May 20, 1961 is printed; Harriman's memorandum on the walk (State, Central Files, DEF 18-4); the draft of Oct. 15, 1963 (now also a waiting item: FRUS 1964–68, XXX, doc. 14, a document of February 1964, is in the series' FRUS texts). Added: Kennedy's letter to de Gaulle delivered July 25, 1963, not located.

## What the merger must do

- Run g has merged. Merge this patch after it; nothing here waits on another patch except the gloss above.
- Warnings: `cal.1964-09-15.china-bomb` beside `cal.1964-09-15.china`: two sittings of one day, the Cabinet Room after the luncheon. `./bib resolve cal.1964-09-15.china-bomb --take keep`. The edit of `cal.1964-10-16.china-nuclear-diplomacy-2` sets only `n` because it takes a "To check" out as well as adding a Check; the warning is expected.
- Still to do from run g's audit: `./bib combine cal.1963-07-26.china-nuclear-diplomacy cal.1963-07.china-nuclear-diplomacy-2`, once run v5-1964-65g's entry is in the tree.
- The gloss of `cal.1962-01-29.china-leadership`, as set out above.
- Ledger: the reader's seven claims stand; none added or dropped.

## Persons with no name key

- Roosevelt, the President Khrushchev names (Franklin D. Roosevelt): `roosevelt-franklin-d: {name: Franklin D. Roosevelt, polity: us}` for `sources/people.yaml` (see "Roosevelt" above).
- Akalovsky, with Harriman at the sitting (doc. 354, which gives no given name): in the note only. A row needs his name in full from a record that gives it, if a line ever names him.

Robert Johnson of the Policy Planning Council has a key (`johnson-robert-h`), as have Rostow, Foster, Kohler, Kaysen and Dobrynin; none of the first three is in a line.

## Works with no card

None among the works this run cites.

## R0

Nothing was disregarded. The reader's reason for leaving the draft of Oct. 15, 1963 unentered narrowed what is an entry; it is set aside above.
