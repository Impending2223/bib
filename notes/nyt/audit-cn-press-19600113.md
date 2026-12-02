# Audit of the reader's patch for *Cankao xiaoxi* of Jan. 13, 1960

Auditor: Claude (Opus), Dec. 2, 2026. Patch audited: `inbox/2026-11-29-cn-press-19600113.yaml`, with its dating rows `notes/nyt/dating-2026-11-29-cn-press-19600113.tsv` and the reader's note `notes/nyt/read-cn-press-19600113.md`. The span is the owner's for this batch (Nov. 29, 2026: "Include events from January 1, 1960 on").

## What I read

I fetched the four pages of *Cankao xiaoxi* for Jan. 13, 1960 from cn.govopendata.com with curl. I read every item on them whole, in Chinese: headline, dateline, text. There are 43 items: 7 on page 1, 10 on page 2, 14 on page 3, 12 on page 4. I set each against the reader's ruling, the tree and the ledger of new entries. The downloads are deleted.

I did not read or audit *Renmin ribao*. The owner (Dec. 1, 2026) put it aside until an earlier question is settled, and the reader entered nothing from it. So the parts of the brief about *Renmin ribao* do not apply here: the Lê Đức Thọ article, the Hanoi rally of Jan. 5, the Central Committee's telegram, the DRV statement on Laos, the counties 屯长县 and 西礼县, and the two "one-dragon" entries. The brief's counts (17 new entries, 7 cites, 1 variant, 1 check) are not this patch's. The reader's patch held 42 new entries and no ops on entries already in.

I worked on the branch checked out here, `ccr-29ad5edc-peju1y`, not the one the brief names. I committed nothing.

## The patch now

The patch holds 66 new entries, 3 new place keys (Kobe, Pandu, Gauhati), and 3 ops on entries already in the tree. `./bib patch-check` shows 0 errors. The 90 warnings are the merge's prompts for entries of one thread on one day ("one event?" and "a duplicate of"). I read each pair against the page and the tree. All are distinct acts, so each should be kept at the merge.

Of the 24 new entries, 11 are items or acts the reader missed or folded into another entry, and 13 are planned acts the items date (below).

## Items and acts the reader missed, now added

- `cal.1960-01-13.africa-algeria-morocco` (p. 1): the paper's own editors' note on Jaquet-Francillon's "China Has Come to Africa," and the start of its printing in parts. The reader passed the item over because *Le Figaro* printed the series in December 1959. But the editors' note is the paper's own comment, made on Jan. 13 (R13). The reader of Jan. 14 has entered the second part (`cal.1960-01-14.africa-algeria-morocco`). That entry should point back to this one.
- `cal.1960-01-13.vietnam-hanoi-2` (p. 2): Hồ Chí Minh's New Year poem, printed by the paper. The reader passed it over as an AFP dispatch of Dec. 29, 1959. The art audit of Nov. 30 entered a work printed in a socialist state's press on the day it was printed (R18, as the owner amended it on Nov. 29). This is such a work, so it is an entry of Jan. 13.
- `cal.1960-01-10.south-asia-9` (p. 1): Nehru lays the foundation stone of the Brahmaputra bridge. The reader had it in the line of the Pandu meeting. The item says he did it "soon after" the meeting, so it is its own act, and it follows the meeting.
- `cal.1960-01-07.middle-east-3`, `cal.1960-01-09.middle-east-2`, `cal.1960-01-10.middle-east-3` (p. 2): the Iraqi party items hold five acts. The reader entered three entries that mixed them. Now each act is its own entry: Daud tells a Baghdad paper on Thursday, Jan. 7, that he will found no party; the Iraqi Communist Party applies for a license on Jan. 9 (AP: "yesterday"); Daud's appeal "to all Iraqi Communists" in *Principle* on Jan. 10; his group's application (by Jan. 10); and the four parties' applications (by Jan. 10).
- `cal.1960-01-11.africa-3` (p. 3): Macmillan's speech at Balewa's dinner at Lagos. The reader had it in the line of his arrival. It is a second act of the evening, and it follows the arrival.
- `cal.1960-01-08.congress` and `cal.1960-01-08.economy-3` (p. 3): Rayburn's remark on a tax cut and Byrd's charge on the surplus forecast. Each is a member's own statement (R9), so each is its own entry.
- `cal.1960-01-11.europe-and-the-alliance-federal-republic-2` (p. 3): Adenauer's speech to West Berlin's city assembly. The reader had it in the line of his arrival. It is a second act, and it follows the arrival.
- `cal.1960-01-08.europe-and-the-alliance-france-2` (p. 3): Pinay's statement that he has not resigned. The reader had it in the line of the Debré–Pinay meeting, which has an hour ("this afternoon") the statement lacks (R25b).
- `cal.1960-01-08.europe-and-the-alliance-france-3` (p. 3): Fauvet's column in *Le Monde*, "last night" by the Reuters dispatch of Jan. 9. The reader had it in the Reuters entry of Jan. 9. It is a press act of its own day (R13), and it follows the meeting it comments on.

## Planned acts, now entered

The audit of Jan. 12 entered each planned act an item dates as its own entry, on its own day, month or year, with "Check: that it took place as announced." and a pointer back to its announcement. I did the same:

- the exchange of ratifications of the dual-nationality treaty, about Jan. 20 (`cal.1960-01-20.indonesia`);
- the Japanese diplomats' meeting on China at Hong Kong, Jan. 19–21 (`cal.1960-01-19.japan`);
- the visits to Japan of Segni in April, Adenauer in May, Kubitschek in May, and Ngô Đình Diệm in July or early September (`cal.1960-04.japan`, `cal.1960-05.japan-2`, `cal.1960-05.japan-3`, `cal.1960-07.japan`);
- Kishi's departure for Washington on Jan. 16 (`cal.1960-01-16.japan-and-korea-treaty-2`), which the tree lacks;
- *Bintang Timur*'s return on Jan. 12 (`cal.1960-01-12.indonesia-2`);
- Mohammed V's visit to Iraq from Jan. 31 (`cal.1960-01-31.africa-algeria-morocco`);
- Voroshilov's visit to India "this month" (`cal.1960-01.south-asia`); the tree has the Presidium taking up the trip on Feb. 9;
- the British act for Nigeria's independence, later in 1960 (`cal.1960.africa-2`);
- Eisenhower's visit to the Soviet Union in 1960 (`cal.1960.soviet-union-3`).

Not entered as planned acts: the visits of Macmillan and Macapagal, which have no date; the Middle East economic ministers, who are not named; Kawashima's meeting of party leaders, which has no date; a rail strike that "might" begin about Apr. 1; and the Dyna-Soar's use in 1968, which is an estimate.

## Cites under entries already in the tree

- `cal.1960-01-10.china-foreign-8` (Brucker at Taipei): the State Department item reports that Brucker said the United States would defend the offshore islands. It is cited by a `primary` op for the clause "he draws no line between the treaty area and the offshore islands;". The `cite` op takes only a work's card, so a newspaper goes in by `primary`, with `on:` naming the part it bears out.
- `cal.1960-01-11.laos` (the new government's declaration of peace and neutrality): the Vientiane radio item of Jan. 12 bears out the whole line. It is cited by `primary` with no `on:`, and an `add-words` adds that the radio broadcast it on Jan. 12 as a declaration to the allied powers.
- The reader's `cal.1960-01-12.laos` had held that declaration too. It now holds only the government's instruction to its ambassador in London and the letter for the Foreign Office, dated "By Jan. 12."

## Mends to the reader's entries

- Dates: the reports dated only by their dateline now read "By" that day, with "Check: the day" (R15a). These are the Japanese invitations (By Jan. 4), Kishi's plans on Okinawa (By Jan. 7), the plot against Qasim (By Jan. 7), the Moroccan ambassador's message (By Jan. 8), Kulin (By Jan. 8), the AP report on an Atlantic Economic Council (By Jan. 9), the Reuters report on the Debré–Pinay quarrel (By Jan. 9), the Iraqi applications (By Jan. 10), and the Hong Kong meeting's announcement (By Jan. 11).
- Places: Martynov's broadcast is placed at Moscow, not London, because the item says Moscow radio. The *Elseviers* article loses Bonn, the Xinhua dateline, because the item puts it in a Dutch weekly. The plot against Qasim loses Cairo, because the arrests were in Iraq; Cairo is only where the paper was. The bridge is placed at Gauhati, the dateline of the *Indian Express* report. Kulin has no place, as before.
- Times: the reader's time ranges did not match the bands. They are now drawn with `band_range`: Subandrio and Huang Zhen at noon, Jakarta; Macmillan's evening at Lagos; Menshikov's morning call; Debré and Pinay's afternoon; Fauvet's evening. Eisenhower's meeting with the congressional leaders is "toward evening" (傍晚), so its band is now "after-workday daytime", not "evening". Each timed entry now gives "The words:" with the page, as R25 asks.
- Names: every "Names:" line ended in two periods; now one. Ngô Đình Diệm now has his diacritics. White is tagged (`name:white-lincoln-p`) and named. Mohammed V is tagged and named, as patch-check asked. Khampao is now Prince Khammao, the tree's form; the characters 堪冒 read "Khammao", not "Khampao". Menon is written "Menon" as the tree writes him, with the page's characters. Suska is the tree's form, so its Check is gone. Daud is "Daud Asena", the tree's form for the editor of *Principle*, with a Check because this page prints different characters. The planetarium director 巴齐金 is now *Baqijin*, with a Check, because the tree names the director Bazhenov. Segni and Macapagal are now written without a Check. Pinay is the tree's spelling, so its Check is gone.
- Words: the Moroccan patients were struck by paralysis (瘫痪症), not polio. Not even *Principle* printed the founders' names; the line had said "the papers". Rayburn spoke for the Democrats; the page does not call him Speaker. Kawashima's "supra-party" policy is the one the new Democratic Socialist party urges, as the page says. Fauvet's words and the Kalimpong remark are now said to be the paper's and the *Times of India*'s. The Kalimpong remark has a Check, because the *Times of India* does not say where he made it.
- Checks that tested nothing are gone: the Hong Kong meeting's "the 19th or Tuesday" (Jan. 19, 1960 was a Tuesday, so the two agree); *Bintang Timur*'s closure "Jan. 7 against Jan. 8" (the order was given on Jan. 7, and the paper stopped from Jan. 8, so the two agree); the rail firemen's day (the dispatch says "today"); the Bohlen talks' "Monday"; the *Elseviers* issue ("today").
- Pointers: a note points back, never forward. The Dillon entries of Jan. 9 and 10 pointed forward to the Paris meeting of Jan. 12, so those pointers are gone; the entry of Jan. 10 now points back to that of Jan. 9. Pointers back are added where the tree holds the earlier act: Subandrio's trip (`cal.1960-01-08.indonesia-5`, with a Check that it gave two days, not five), *Bintang Timur*'s closure, Menon's departure from Moscow, the King's tour from Cairo, the State of the Union, Pinay's possible removal (Jan. 6), Macmillan's tour, Nehru at Umiam, Daud's earlier word (`cal.1960-01-05.middle-east-3`), and the Soviet rocket announcement for Dorodnitsyn and the planetarium director.
- Fields: `ok:fields-place` is set where a place named in the line is not where the act was done (Baade's Kiel and New Orleans, the Hong Kong meeting's announcement at Tokyo, and others). `polity:frg` is added to the Baade entry.

## The reader's doubts and choices, ruled

- Items dated before Jan. 1, 1960, passed over: held, except the editors' note and the poem (above). These stay out: the *Trybuna Ludu* article of Dec. 29, the *Chuo Koron* round table of the December issue, the Iraqi personal-status law (Dec. 31), and on page 4 the Harvard club, the hormone drug, the dog's heart, the heart camera, the artificial heart, salt-water farming, the baby trade, the USIS school figures and the "pencil" jet. Each is a report printed before 1960 and reprinted without comment. The jet's planned use in summer 1960 is not entered, because no actor is named.
- The cites as `primary` ops: there were none in the reader's patch. The three ops I added are above. The `primary` op on the Brucker entry names its part by `on:`. The Laos op stands for the whole line, so it needs no `on:`.
- The duplicate flags: all the flagged pairs are distinct acts. None is an event the tree or another patch already holds. I compared each entry with the tree and the ledger on its day and the days around it.
- English renderings of the titles: the reader gave the Chinese headline alone, as R26a allows ("the title where the item gives them"). The audit of Jan. 12 accepted the same form, so I kept it.
- Names written from the Chinese with a Check: held for Hasono, Sunaryo, Sulayman, Iseki's given name, Daud, Fauvet, Jaquet-Francillon and *Baqijin*. The others are mended above.
- Giscard's figures: they do not add up as printed. The Check stays.
- The R25c order of each day: links are added where the lines show the order (the bridge after the meeting, the dinner after the arrival, the assembly after the arrival, Fauvet's column after the meeting). Other pairs of the same day have nothing in the items to show which came first, so they have no link.

## Fit to merge

Yes. The patch shows 0 errors. Its new ids are claimed in the ledger. Its ops on the tree's entries name entries already in the tree. The merger should keep each flagged pair as distinct, and should point the Jan. 14 patch's second part of "China Has Come to Africa" back to `cal.1960-01-13.africa-algeria-morocco`.
