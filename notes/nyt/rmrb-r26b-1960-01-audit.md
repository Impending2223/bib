# Audit of the R26b pass over the Jan. 1–12, 1960 *Renmin ribao* entries

This audit checked the patch `inbox/2026-12-02-rmrb-r26b-1960-01.yaml`, the archive `notes/archive/rmrb-passed-over-1960-01.yaml` and the log `notes/nyt/passed-over-rmrb-1960-01.tsv`. It read all 370 entries in the three China threads (economy, propaganda, agriculture). It read the paper's page where an entry's own words could not settle the question. Nothing was merged, built or committed. Nothing in `lists/` or `sources/` was changed.

## The counts

- Before the audit: 136 removed (129 under R26b(g), 7 under R26b(h)).
- Removals held: 112.
- Removals restored: 24.
- Kept entries now removed: 6.
- After the audit: 118 removed, 113 under R26b(g) and 5 under R26b(h). By thread: economy 63, agriculture 43, propaganda 12.
- Kept: 252 of the 370.
- `patch-check`: 0 errors. Two warnings, both on `edit` ops that only strike a "See" from a note.

## How the audit read the rule

- R0 says only the reader's brief and the owner's words take an item out. So R26b(g) was read for its own words and no further.
- R26b(g) names one workshop, one worker and one commune. The audit read these as the basic units of work: a worker; a single workplace (a plant, mine, store, school, hospital, farm, institute or works site); a commune, with its brigades and teams. A page that groups several such stories is still (g).
- A county, a banner, a small city and a prefecture are levels of government, not basic units. R26b(g) does not name them. Their decisions, campaigns and figures are not in R26b(a) either, but no clause takes them out. So they stay, under R0.
- The reader had read (g) to cover counties. This was the reader's own widening of the rule, and it is disregarded here under R0. The reader also kept some counties that a note or a meeting had taken up. That test is not in the rule either. With counties kept, it is not needed.
- A first of its kind in the country stays, as (g) says. So does any item that also records an act of a ministry, a province or a large city.

## Removals restored (24)

- `cal.1960-01-08.china-economy-5`: the PO-40 speed governors. The paper says "我国第一批", China's first batch. A national first.
- `cal.1960-01-12.china-economy-3`: Harbin spreads the smokeless forge stove. The headline is "哈尔滨推广". A large city's campaign, (a).
- `cal.1960-01-11.china-economy-22`: the how-to on burning a honeycomb-briquette stove. It is not one worker's tool or record. No clause takes it out.
- `cal.1960-01-12.china-agriculture-4`: Wu Yikuang on directional blasting. A method, not one unit's tool. No clause takes it out.
- `cal.1960-01-12.china-propaganda-9`: the Xinjiang winter photographs. They show no single unit. A picture printed in the paper is an entry (R18, (f)).
- `cal.1960-01-10.china-agriculture-6`: Luo Wenwei, first secretary of the Guyuan prefectural committee, writes in the paper. It is an article of its own, not a later report of the Guyuan campaign. It gives labor of over 150,000, half the district's, which is (e). The Xuchang prefectural secretary's article was kept on the same footing.
- `cal.1960-01-09.china-agriculture-6`: Siyang County's deep plowing. A county, with 50,000 men at work (e), and the paper's own note on it (d). No other entry carries that note.
- County and city items, kept under the reading above: Xiuning (`cal.1960-01-09.china-economy-6`), Gejiu city (`cal.1960-01-05.china-agriculture`), Xili (`cal.1960-01-06.china-agriculture-17`), Huangyan's sows (`cal.1960-01-08.china-agriculture-11`), Suizhong (`cal.1960-01-08.china-agriculture-17`), Wanning and Qionghai (`cal.1960-01-08.china-agriculture-20`), Rui'an (`cal.1960-01-08.china-agriculture-8`), Yuxi (`cal.1960-01-09.china-agriculture-5`), She County (`cal.1960-01-10.china-agriculture-10`), Conghua (`cal.1960-01-10.china-agriculture-11`), Fu County (`cal.1960-01-10.china-agriculture-7`), Huangyan's orchards (`cal.1960-01-10.china-agriculture-8`), Yuyao (`cal.1960-01-11.china-agriculture`), Xinding (`cal.1960-01-11.china-agriculture-2`), Wuchang (`cal.1960-01-12.china-agriculture-9`), Heishan (`cal.1960-01-12.china-agriculture-10`). Several of these also report labor of 10,000 to 50,000 turned out at once, which is (e).
- `cal.1960-01-07.china-agriculture-5`: the multipurpose boat built by two Anhui provincial departments. A province's own work, not one workshop's.

## Removals held (112)

- The plants, mines, stores, works sites, schools, workers, communes, brigades and their photographs: (g).
- `cal.1960-01-07.china-economy-3`, the "Changchun 195" locomotive and the rail truck. A new product of two plants. The paper does not call it the first of its kind.
- `cal.1960-01-07.china-agriculture-18`, five simple earth-moving machines. Each is one site's tool, though one comes from the Shandong water-conservancy department. Held as (g), but see the doubts.
- `cal.1960-01-08.china-agriculture-21`, the deputy county head Song Qingping and his pig farm. One man's model deed, (g).
- (h), held: the Jianxi Bridge photograph; the Liaoning winter-vacation figures (the same item as `cal.1960-01-05.china-propaganda`, entered twice); the Guyuan features page; Anshan's ten-day figure and its second contest week. Each `earliest:` is right.

## Kept entries now removed (6)

All six are one workplace's record or model deed, (g):

- `cal.1960-01-01.china-economy-7`: the Peking Electron Tube Plant's first day of 1960.
- `cal.1960-01-06.china-economy-7`: Bai Tao, the plant's Party secretary, on the same day.
- `cal.1960-01-09.china-economy-10`: the Daye Steel Works Party committee on its six campaigns. Hubei's order to spread the method stays (`cal.1960-01-09.china-economy-9`), with the *Hubei ribao* comment.
- `cal.1960-01-11.china-economy-7`: Karamay oilfield's ten-day targets.
- `cal.1960-01-11.china-propaganda-7`: Su Buqing on Fudan University's research. The Center's conference that he reports stays (`cal.1960-01-11.china-propaganda-8`). The Harbin Institute of Technology's article was removed on the same ground.
- `cal.1960-01-12.china-agriculture-11`: the Beekeeping Research Institute's network. The editor's note on it stays (`cal.1960-01-12.china-agriculture-12`).

With the Electron Tube Plant's first-day entry gone, its ten-day report (`cal.1960-01-11.china-economy-10`) is now logged and archived under (g), not (h).

## The reader's doubts, ruled

- Anshan's first contest week (`cal.1960-01-01.china-economy-10`) stays. The front-page report calls the joint contest "鞍钢职工的一项重大创造", a new form begun at Anshan. That makes it a first of its kind. Its later reports stay out under (h).
- The Electron Tube Plant: both its entries go, (g). It is one workplace. Its call to enterprises nationwide was made before this span and is not entered here.
- Xushui's harvest, Qaidam, the Irrigation Research Institute and the Xiongyue institute stay. Xushui is a county and Qaidam a region. The Irrigation Research Institute argues against those who blame water works for salinization, which is (e). The Xiongyue article is advice on orchard care, not a record or a deed. The Beekeeping Research Institute goes, as above.
- The Panchen Lama's tour and Xu Baoju's funeral are not China's economic or social affairs. They were rightly left alone.
- County entries: kept, as above.
- Same-day reports under (h): the five (h) items were checked one by one and are right.

## Links

- `cal.1960-01-12.china-propaganda-2`: the reader's edit, dropping the "See" to Tsinghua's evening university, is kept.
- `cal.1960-01-12.china-agriculture-12`: an `edit` drops "See [[cal.1960-01-12.china-agriculture-11]]".
- The link from Bai Tao's entry to the first-day entry goes with both.
- No other `[[id]]` or `follows` in the lists points to a removed entry.

## The archive and the log

- Each archived entry is the entry as the list holds it, unchanged, with `passed_over:`; each (h) entry also has `earliest:`. This was checked by script for all 118.
- The log has one line for each of the 118, and each line's clause matches the archive.
- 73 headlines were corrected against the page's own table of contents. Where the script had cut a headline short, the full headline is given. Where an entry came from one part of a round-up, the round-up's headline is given with the part's own heading after it in brackets. Twenty-six photographs now read "photograph," with the first words of the caption, in place of "图片" or the photographer's name.
- The Gejiu item has no headline of its own. It is printed under the Chuxiong item. It is now restored, so its row is gone.

## Doubts for the owner

- Counties and small cities: the audit keeps them, because R26b(g) does not name them. If the owner means (g) to cover them, the 17 county and city entries restored here go back out, and the seven county entries the reader kept go too (Zhenning, Tunchang, Zhalaite, the Jiangyou secretary's article, Changge, Changyuan and Xushui).
- Big enterprises: Baotou, Benxi, Maanshan, Karamay and the other plants were read as one workplace under (g). A steel company of 100,000 workers is far larger than a workshop. If the owner wants the big plants' records in, about twenty entries come back.
- Bundles: a page of several single-unit tools (`cal.1960-01-07.china-agriculture-18`) and a page of several profiles were held as (g). Read strictly, "one" is not several.
- Anshan's second contest week (`cal.1960-01-11.china-economy-23`) may add an act, the opening of a new week. If so, (h) says it should be cited under the first week's entry, not passed over. It is a week later, so joining it would stretch that entry past a week (R17). It is held as passed over.
