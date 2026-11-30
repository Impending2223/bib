# Audit of the reader's patch for *Renmin ribao* of Jan. 11, 1960

Auditor: Claude (Opus), Nov. 29, 2026. Patch audited: `inbox/2026-11-29-cn-press-19600111.yaml`, with its dating rows `notes/nyt/dating-2026-11-29-cn-press-19600111.tsv` and the reader's note `notes/nyt/read-cn-press-19600111.md`. The span is Jan. 1, 1960 on, by the owner's ruling for this batch (Nov. 29, 2026: "An exception for this batch. Include events from January 1, 1960 on").

## What I read

I fetched pages 1 to 8 of *Renmin ribao* for Jan. 11, 1960 from cn.govopendata.com with curl and read every item whole, in Chinese: headline, byline, dateline, text and captions. I did not try *Cankao xiaoxi*; the reader found every page of it "not found" for this day, and the brief gave me no copy of it. The downloads were kept in a directory of my own and deleted at the end.

The reader's patch held 88 new entries (the reader's note says 90) and one set of ops on an existing entry. It now holds 94 new entries and ops on six entries held elsewhere.

## Items the reader missed, now entered

- `cal.1960-01-07.china-economy-4`: the Jiang'an Rolling Stock Plant's joint technical display of Jan. 7, with over 3,000 workers (p. 1). The reader had put it inside the plant's ten-day result of Jan. 10. It is its own dated act (R17).
- `cal.1960-01-11.china-agriculture-15`: Party and government bodies of Peking and Shanghai have "lately" held on-the-spot meetings in garrisons on the army's pig raising (p. 3). The reader had put this inside the army's own report.
- `cal.1960-01-10.china-united-front-2`: Xu Baoju's funeral committee is formed on Jan. 10 and sets the memorial (p. 4). The reader had put it inside the entry for his death.
- `cal.1960-01-10.japan-and-korea-treaty-9`: the Xinhua correspondent's article itself, which calls the new treaty an aggressive alliance (p. 6). The reader entered the facts the article reports but not the article.
- `cal.1960-01-11.soviet-union`: Xinhua's Moscow survey of the year's mechanization in Soviet industry (p. 5). See the rulings below.
- `cal.1960-01-11.korea`: the Chinese journalists' report from North Korea on farm mechanization, for the conditions it reports as present (p. 5). Its own visits and the meetings it names are of December 1959 and stay out.
- `cal.1960-01-11.china-economy-21` and `-22`: Chen Xiuzhen's account of her briquette stove, and Shao Liping's how-to on burning one (p. 2). See the rulings below.

## Entries that were already held elsewhere

Two of the reader's entries recorded events that other patches had already claimed. I took them out, released their ledger claims, and put the paper's words on the other entries instead (R17, R49).

- Trường Chinh's report of Jan. 5 is `cal.1960-01-05.vietnam-hanoi-4` (the Jan. 6 patch). The reader's `cal.1960-01-05.vietnam-hanoi` is gone. The paper now goes under `-4` by a `primary` op, with a parenthetical saying it bears out the report, its day and the meeting but not Hoàng Quốc Việt's reading of the telegrams. The report's content (the two lessons, the 1960 tasks, unification, the South's three aims) goes in by `add-words`. I corrected the South's aims to the page's words: national independence, democracy and the people's livelihood, and peace.
- Kishi's remarks to reporters on the train to Shizuoka are `cal.1960-01-10.japan-and-korea-treaty-8` (the Jan. 12 patch, from *Cankao xiaoxi*). The reader's `-6` is gone. The paper goes under `-8` by `primary`, for the parts it bears out; what it adds goes in by `add-words`; and a `check` says the paper puts some remarks in his talk of the day, not plainly on the train.

Three more events the paper bears on were held elsewhere, and now take the paper:

- `cal.1960-01-06.japan-and-korea-treaty` (the Jan. 7 patch): the end of the talks after twenty-two meetings, and the signing prepared for Jan. 19 at Washington. The reader's Jan. 9 entry had repeated this. It now holds only MacArthur's leaving for home with the draft on Jan. 9, and the draft's articles as Xinhua gives them. Kishi is no longer named in it.
- `cal.1960-01-09.south-asia-3` (the Jan. 12 patch): the Kerala Communists' statement in *New Age* and Namboodiripad's claim of support.
- `cal.1960-01-07.laos` (the tree): the provisional government. By `add-words`, the holders of defense and foreign affairs, said to be *Nhân Dân*'s account.

The links from the reader's entries to these pending entries cannot stand until those entries land, so I left them out. Once `cal.1960-01-10.japan-and-korea-treaty-8` is in the tree, `cal.1960-01-10.japan-and-korea-treaty-7` (the Shizuoka convention) should take `follows` on it, because the page says the train remarks came "before he reached Shizuoka". This is for the merger or the sequence pass.

## Mends to the reader's entries

- The cite form: *Renmin Ribao* is now *Renmin ribao* throughout, as the coordinator asked and as the tree writes it. *Xinhua ribao*, *Xi'an ribao* and *Xinwen zhanxian* follow the same form. The dating rows have the same change.
- `cal.1960-01-10.china-agriculture-3` (Jilunzhai brigade): the place was the dateline's Hefei, but the item places the brigade in Woyang county (R26a). Woyang is not in the gazetteer, so the place is now unset and the entry is tagged `ok:fields-place`.
- `cal.1960-01-11.china-economy-18` (the *Xinhua ribao* editorial): placed at Nanjing, the paper's seat, as the reader placed the *Xi'an ribao* editorial at Xi'an.
- `cal.1960-01-11.china-agriculture-8` (Liaoning): the page says "commodity meat" (商品肉), not pork.
- `cal.1960-01-11.china-agriculture-11` (Fushun): added from the page the 18,300 pigs and 545,000 chickens of the units' farms, and the meat ration that 58 units give from the start of 1960.
- `cal.1960-01-11.china-propaganda-5` (Tao Zhu in *Xinwen zhanxian*): took out "the *Renmin ribao* reprints it on Jan. 11". That reprint is the separate entry `-6`, which now takes `follows` on `-5`.
- `cal.1960-01-01.china-economy-6` (the Fengtai crew): the crew "discussed" Hu Yaobang's report (讨论), not "read" it.
- Names, from the register and the tree's tags: Winzer on the banquet and the talks; Montgomery on both New Delhi entries; Zasyadko on Bardin's funeral; Stoica on the Balkan committee; Hoàng Hữu Nhân on Haiphong; Desai on Kerala; Schröder on the *Izvestia* article; Earl Russell, added to the Britons' signers from the page (厄尔·鲁塞尔教授) and tagged as Bertrand Russell.
- The dating rows: renamed the two rows of the entries now held elsewhere, and added a row for each new entry and each new cite.

## The reader's doubts and choices, ruled

- The Youth League's broadcast rally with Hu Yaobang's report (p. 8). The reader's ground, "no date", is wrong: a report dates what it reports (R15a). But the item itself places the rally before the crew's run of New Year's Eve, so the rally falls before Jan. 1. It stays out, on R18 (outside the span), not for want of a date.
- The Soviet year-end survey (p. 5). "No dated act" is not a ground (R0). The survey reports the state of Soviet industry as of its report. It is dated by the report, "By Jan. 11" (R15a), as the reader dated the Chinese plants' results. Now entered.
- The how-to piece and Chen Xiuzhen's account (p. 2). Neither is private household routine (R18). Both are printed in the national Party paper as part of its briquette drive, which is something done for the public. Each is now an entry on the paper's day, as the reader's own rule made the paper's other signed pieces. The events Chen Xiuzhen tells of 1956 and 1957 stay out (before the span); her present use of the stove is dated by the report.
- `cal.1960-01-07.laos` left uncited: wrong. The *Nhân Dân* comment reports who holds which ministry in the new government, and that is part of the entry's act. Now added, said to be *Nhân Dân*'s account (R24).
- `cal.1960-01-14.china` left uncited: right. The page cannot bear on a statement made three days later.
- The Fengtai locomotive crew's first train: the crew left the shed on New Year's Eve night, but the run is "the first train of 1960" and was finished with the sunrise at Langfang and the depot's award on its return. Jan. 1 is the right day, and the reader's Check on the departure stays.
- The plant, farm and city reports dated "By" the dateline's day: right (R15a). Where an item gives its own day for an act inside the report, that act is its own entry (the Jiang'an display above). The results ending in 1959 (Taiyuan, Liaoning, Hebei, Fushun, Nanchong) stay as reports of January, because the release of the figures is the act in the span.
- Latin spellings of names the page gives only in Chinese: the Checks stay. I added Latin forms only where the series' register or tags already hold the man.
- The duplicate flags: patch-check flags every pair of new entries on one thread and day. I read each against the tree and the other patches' claims. All are distinct except the two above (Trường Chinh, Kishi on the train), now folded in. The tree's `cal.1960-01-11.china-leadership-4` (the militia conference), `cal.1960-01-08.china-2` (the paper's Laos comment of Jan. 8) and `cal.1960-01-08.berlin-and-vienna` (Kroll and Khrushchev) are other events. The Jan. 10 patch's `cal.1960-01-09.china-foreign-2` is Li Xiannian's dinner of Jan. 9, a different occasion from the large banquet of Jan. 10. The Jan. 7 patch's Fatherland Front meeting is its opening, not its close of Jan. 9.
- The cites by `primary`: the tool refuses `cite` for a newspaper link, so `primary` with `text:` is the only way to put the paper under an entry. The reader's one cite, under `cal.1960-01-06.testing`, names no part. That is right here, because the London dispatch bears out the whole line (the 58 signers, the Campaign, the setback to 1959 and the threat to 1960). Each of my five new `primary` ops names the parts it bears out in its parenthetical, as R32 asks; none names a part by `on:` because no part of those lines is one the page bears out word for word.

## Passed over, checked

Rightly passed over (R18): the poems and the story "Visiting Relatives at Shahe" (works of art); the photographs and the cartoon; the Angola item, whose reports and events are all of 1959 or earlier; the past events the Japan article recalls (Dulles in 1957, Eisenhower on Dec. 2, the Okinawa and Baguio meetings, the *New York Post* of Dec. 11); and the past events in the Korea feature (the December plenum, the meeting of Dec. 17–19, the visits).

## Checks

`./bib patch-check inbox/2026-11-29-cn-press-19600111.yaml`: 0 errors. The warnings are the polity tags, the same-day flags ruled above, and the duplicate flags for the merge (each distinct; the merger takes `--take keep`).

## Fit to merge

Yes, once the Jan. 6, 7 and 12 patches are merged or merged with it: six of its ops are on entries those patches add, and the merge defers them until those entries land.
