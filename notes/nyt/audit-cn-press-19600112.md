# Audit of the reader's patch for *Renmin ribao* and *Cankao xiaoxi* of Jan. 12, 1960

Auditor: Claude (Opus), Nov. 29, 2026. Patch audited: `inbox/2026-11-29-cn-press-19600112.yaml`, with its dating rows `notes/nyt/dating-2026-11-29-cn-press-19600112.tsv` and the reader's note `notes/nyt/read-cn-press-19600112.md`.

## What I read

I fetched all eight pages of *Renmin ribao* and all four pages of *Cankao xiaoxi* from cn.govopendata.com with curl. I read every item whole, in Chinese, from the page text, and set each against the reader's entry or ruling. The downloads are deleted.

The span is the owner's for this batch (Nov. 29, 2026: "Include events from January 1, 1960 on").

## The patch now

The patch holds 194 new entries and 4 additions of words to entries now in the tree, and patch-check shows 0 errors. The reader's patch had 148 new entries. I took out 2 that the tree now holds and added 48: 16 missed items and split acts, 9 news photographs, and 23 planned acts (below).

## Items the reader missed, now added

- `cal.1960-01-11.china-economy-23`: Anshan opens its second joint technical contest week on Jan. 11 (p. 1). The reader had put it in the line of the ten-day report. It is its own act, with its own day.
- `cal.1960-01-11.china-foreign-8`: the Foreign Ministry's 80th "serious warning" (p. 4). The reader had it in one line with the warship's intrusion. It is a second act, so it is its own entry, and it follows the intrusion.
- `cal.1960-01-12.china-agriculture-14`: the Baimao commune weather post, Changshu (p. 4). The reader passed the feature over as "a standing description of no public importance." That ground is not in R18, and R0 does not let a batch brief's words narrow what is an entry. The feature's dated past events are all of 1958 and 1959, before the span. But its present facts are dated by the report (R15a): two men, 22 items a day, forecasts at better than 97 percent, and the commune plans its work by them. That is now an entry "By Jan. 12."
- `cal.1960-01-11.comecon-3`: Albania's anniversary of Jan. 11 (p. 5). The reader's entry ran Jan. 10–11 and held two acts. The papers' comment of Jan. 10 stays in `cal.1960-01-10.comecon`.
- `cal.1960-01-11.jewish-diaspora-11`: *Trybuna Ludu*'s article "They Have Learned Nothing" (p. 6). The reader had it in the line of the Polish meetings.
- `cal.1960-01-10.china-foreign-8`: Brucker's press conference at Taipei (CK p. 1). It is split from his arrival, and it follows the arrival.
- `cal.1960-01-09.europe-and-the-alliance-federal-republic-5`: the Defense Ministry spokesman "last week" on Strauss's talks in Lisbon (CK p. 2). It is split from the flight of Jan. 10.
- `cal.1960-01-09.south-asia-4`, `-5`, `-6`: the Kerala item (CK p. 2) holds four acts. The reader entered only one. The new entries are Namboodiripad's article, the state party conference's resolution, and the Governor's adviser's pledge of more police.
- `cal.1960-01-08.south-asia-8`: the Burmese army and police patrol of the China border (CK p. 2). The reader passed it over as an event of late December. The column set out then, but *The Nation* of Jan. 8 reports the patrol as still going on. So it is an entry "By Jan. 8."
- `cal.1960-01-10.south-asia-2`: the Indian news agency's comment on Nehru's press conference (CK p. 1).
- `cal.1960-01-08.south-asia-9`: the Kyodo correspondent's report from New Delhi on a Khrushchev visit (CK p. 2).
- `cal.1960-01-09.space-4`: John Finney, a science writer, on a man in space (CK p. 3).
- `cal.1960-01-05.china-agriculture-2`: the *Globe and Mail*'s Peking correspondent's first article, of Jan. 5 (CK p. 4). The editorial of Jan. 6 said the article was "yesterday." The figures the reader had put in the editorial's line are the article's, so I moved them there.
- `cal.1960-01-06.africa-algeria-morocco-8`: the *News Chronicle*'s report of the Algerian commanders' meetings at Tripoli (CK p. 4). It is split from the paper's article on Chinese arms.

## Events the calendar or another patch already holds

- The Soviet rocket announcement: the reader's `cal.1960-01-08.space` was the same event as `cal.1960-01-07.soviet-union` (the patch for Jan. 10, since merged). I took ours out. What this paper adds goes in as an `add-words` on that entry: the rocket flies without its last stage, and ships and planes are warned off for 30 days. That patch has since merged, so the 13 reactions again point back to it with "See [[cal.1960-01-07.soviet-union]]".
- Semarang: the reader's `cal.1960-01-10.indonesia` is the incident of `cal.1960-01-08.indonesia-3`, now in the tree. Both reports are Antara's, about the same city and the same week. I took ours out and added the stones and the nine arrests to that entry.
- Nehru's news conference of Jan. 8: the audit of Jan. 10 dropped its own entry (`cal.1960-01-08.south-asia-4`) in favour of ours, `cal.1960-01-08.south-asia-3`, and sends its further words there by `add-words`. I kept ours and mended it: "I am afraid it will come off" is now "it will probably come off" (恐怕会实现).
- Durdin's report: this is the paper's one cite of an entry already in the tree, `cal.1960-01-06.china-foreign`. The reader's `check` op named no disagreement. The paper's figures are something the page adds, not a reading that differs. So I made it a second `add-words`.
- Montgomery: the merged tree has his New Delhi remarks of the evening of Jan. 8 (`cal.1960-01-08.china-4`). UPI says he spoke "yesterday," which gives Jan. 9. I kept our entry and added a Check that names the Jan. 8 report. I also took out "tells reporters in London" and the place, because the item gives neither.
- None of these is in the tree or the ledger, and each is entered once: the State of the Union reactions (Moscow radio, Khokhlov in *Izvestia*, Alsop, the *Times* editorials of Jan. 7 and 9), Truman at Phoenix, Macmillan at Accra on Jan. 9 and 10, and the *Times* editorial of Jan. 8. Macmillan's earlier days in Ghana are in the tree on Jan. 6 and in the patch for Jan. 10 on Jan. 8.

## Mends to the reader's entries

- The papers' names: the patch wrote *Renmin Ribao* and *Cankao Xiaoxi*. The tree writes *Renmin ribao* and *Cankao xiaoxi*, so the patch and its dating rows now do too. A bare "Renmin Ribao:" at the head of a line is now italic.
- The dates: 21 reports dated only by their dateline now read "By" that day, with "Check: the day." The reader gave them the dateline's day as their own. But the items give no day for the act: the ten-day production results, "recently" built, "now" in use, the Kerala statement. Their `date` and ids are unchanged.
- The Nepalese official: the dateline is printed "1日," and the item says "yesterday." Taken as printed, that gives Dec. 31, 1959, which is before the span. The items around it are of Jan. 10 and 11. So the entry is now `cal.1960-01-10.south-asia-3`, "By Jan. 10," and its Check sets out both readings.
- The AP item on the allied powers has no dateline. It is now dated by the paper, `cal.1960-01-12.space`, "By Jan. 12." The reader had chosen Jan. 9 with no ground.
- The warship's intrusion is placed off Fujian, not at Peking. The clock words are in the note.
- Shimen Reservoir lies in Ruichang County, as the item says. So the dateline's Nanchang is not its place.
- The West German metalworkers' union: I took out the place Bonn. The item does not give it.
- Karamay: the New Year's Eve act is of Dec. 31, 1959. The line now gives it only as the standing fact since that night.
- Rau: 共进午餐 is "lunches with them," not "gives lunch."
- Mazowsze: the item says the ensemble performs in China from Jan. 25. It does not name Peking. I added Markowski and Kim Hak-in, who were also at the station, with a Check on the names.
- Niijima is "off Tokyo Bay" (东京湾外), not "in" it.
- The Polish mine 拉格夫尼基 is Łagiewniki, not Rydułtowy.
- The *Stuttgarter Zeitung* entry: Schröder is now tagged (`name:schroder-gerhard`, the Interior Minister named by the item). The reader's "Check: ... is not tagged" is gone. The Tel Aviv entry now tags Ben-Gurion, the Kabul entry Naim, and the *News Chronicle* entry Abbas.
- The Thai exercise: I took out "*Renmin ribao* calls it a 'provocation'." That is the paper's word, not the act. In its place goes the U.S. ships' call at Bangkok, which the item reports.
- Toyoda's article: the line now names the Kishi Government, since "Names:" lists Kishi.
- The *Globe and Mail* editorial and the *News Chronicle* article: their lines now hold only their own words.
- Kerala: the line keeps the party's statement only. Nehru's visit of Jan. 18 is in the patch for Jan. 11 (`cal.1960-01-10.south-asia`).
- Toki: the page prints 土岐善 and a garbled character. The line now says "Toki 土岐, head of the Japanese linguistic society," and the Check gives the likely given name. R19a says a name the page does not settle is written as the page has it.
- Taiwan's places and people take the spelling used there (R19a): Hua-t'an, Yüan-lin, T'ien-chung, Hsin-ying, and Tso Shun-sheng. The item does not say *Lianhe pinglun* is a Taipei paper, so "Taipei" and the place are gone. A Check asks where it was published.
- The price rises in Taiwan "from 1960" now carry "Check: the day."
- Checks that verified nothing are gone: the Cuba sugar contract's span note, the Gao Feng speech's note, the Korea patrol's note, and the Watkinson and Schröder tag notes. The Cuba sugar entry is the announcement of Jan. 11. The signing of Dec. 31, 1959 is before the span and stays only as part of what was announced. The Gao Feng entry is the paper's reprint of Jan. 12. Its line now says it is reprinted from *Xinwen zhanxian*, 1960, no. 1. The speech of Oct. 20, 1959 is before the span. Macmillan's Chinese words are now "The words:", not a Check.
- The Ying Yanhua feature is the paper's act of Jan. 12, so "Check: the day of the visit" is gone.
- Fields: I set Washington on Finney's report (the Reuters dateline) and Pingtung on the crystal find. I tagged `ok:fields-place` where a place named in the line is not where the act was done, and `ok:polity-tag` on five tags that are right.

## Threads moved (the owner, Nov. 29, 2026: "New threads for Thailand and Malaya. North Korea is part of the Korea thread.")

- To `thailand`, with `also: defense`: the Thai–U.S. mine exercise (`cal.1960-01-08.defense`), the SEATO exercise at Rayong (`cal.1960-01-08.defense-2`), and Sarasin's statement on the SEATO Council (`cal.1960-01-05.defense`). The coordinator first placed Sarasin's statement under `malaya`, then agreed that `thailand` is right: Sarasin is Thai and spoke at Bangkok. The two planned exercises below are filed under `thailand` too.
- To `burma` (the owner, Nov. 29, 2026: "Create new threads for Burma and the Philippines."), with `also: china-foreign`: the border patrol, `cal.1960-01-08.south-asia-8`. No item of the day is Philippine.
- To `malaya`, with `also: jewish-diaspora, press-and-broadcasting`: the *Malay Mail* editorial (`cal.1960-01-05.jewish-diaspora`).
- To `korea`: the two *Rodong Sinmun* pieces, `cal.1960-01-10.japan-and-korea-treaty-3` (also `japan-and-korea-treaty`) and `cal.1960-01-09.china-foreign-4` (also `china-foreign`, `south-asia`).
- The ids are unchanged. The tree already has ids whose thread differs from the entry's.

## The reader's doubts and choices, ruled

- The items dated before Jan. 1, 1960, passed over: held. These are the death of Nov. 15, the railway cuts of Dec. 26, the Taitung report of the 22nd, the doctorate, Xu Kan, the two films, Li Zuyong, the Hong Kong Governor, Chen Lifu, and the Paris piece of Dec. 25. The Burmese patrol is the one exception, given above.
- The Cuba sugar contract and Gao Feng's speech entered as their later announcement or printing: held, as mended above.
- *Socijalizam*, no. 6, came out in late December 1959. The entry is Xinhua's report of it, "By Jan. 12," and so it is in the span.
- The Franco–Tomás meeting: held as an entry (R50).
- The names with no name entry stay untagged. These are Ōno, Toki, Khokhlov, Verner, Wandel, Watkinson, Green, Siauw Giok Tjhan, Namboodiripad, Franco, Tomás, Moniz, Dahanayake and Garstecki. The Checks on Ōno and Green name the likely persons, which is all R4 allows. The *Herald Tribune*'s Alsop keeps "Check: which Alsop." Humphrey is named only inside UPI's guess about the rocket, so he is not tagged.
- The duplicate flags: patch-check flags every pair of entries in one thread on one day. I read each flagged pair against the items and the other patches' claims. All are distinct acts except the two taken out above and the Nehru pair. Each Nehru entry gives the press conference from a different paper, and the note asks the merger to combine them.
- Planned acts: an announcement and the act it announces are two events (CLAUDE.md; R17). So each planned act an item dates now has its own entry, on its own day or month. Each says "Check: that it took place as announced." and points back to its announcement with "See [[id]]". There are 23: the Japanese rallies of Jan. 14 and 16, the Thai–U.S. mine exercise (Jan. 18–23), the SEATO exercise at Rayong (from Jan. 28), the SEATO Council at Washington (May 23), Mazowsze in China (Jan. 25), the Japanese academic delegation (early March), the Kabuki at Peking (Feb. 15), the Japanese writers (May), the Japanese modern theater (late summer, set to late August with a Check), the National Assembly at Taipei (Jan. 20), Khrushchev in India (February), Nasser in Brazil (May), Naim at Rawalpindi (Jan. 10), Adenauer in Rome (Jan. 19), the Kerala election (Feb. 1), Nehru in Kerala (Jan. 18), Desai and Patil in Kerala (the second week of January), Ceylon's general election (March), Macmillan in Italy (Mar. 22–24), the Taiwan Railway's second staff cut (by the end of May), and Czechoslovakia's reorganization of its regions and its elections (both in 1960).
- Planned acts the tree already holds as events got no second entry: the treaty signed at Washington on Jan. 19, Montgomery in China from May 24, Khrushchev at Jakarta on Feb. 18, the Ten-Nation Committee from Mar. 15, and the summit of May 16. Kishi's Shizuoka meeting of Jan. 10 is also already in the tree.
- Not entered: plans with no date of their own, such as the Mazowsze stop in North Korea, the U.S. ships' call at Bangkok, and the exhibitions. Also not entered: production targets for the year, such as Xinding's 1960 plan and Albania's 1960 targets. These are goals, not acts.

## Passed over, checked

These were rightly passed over (R18): the coal-shoveling song, the cartoon, the Xihe dagu story, the Guilin essay, the Mongolian painting, the skating records and the ice meet, and the Xinjiang winter photographs. These were also passed over: the paper-cut on page 8 and the Mongolian painting, both works of art; and the photographs of children playing in the Xinjiang snow, which are recreation with no political trace.

## The news photographs

Following another audit is no ground for passing an item over (R0). So I ruled each caption by R5, R15a and R18. A caption that reports an act or a present condition is now an entry dated by the paper, "By Jan. 12" (or "By Jan. 9" for the Cuban one, printed with the Havana dispatch of that day), with "Check: the day". There are 9:
- Hu Shiyao's tool (`cal.1960-01-12.china-economy-7`).
- The Anshan furnace repair (`-8`).
- The Guiyang savers (`-9`).
- The Shenqiu work sheds (`cal.1960-01-12.china-agriculture-15`).
- The Miyun gathering (`-16`).
- The Guishan carts (`-17`).
- Albania's cotton industry (`cal.1960-01-12.comecon-2`).
- The Echeverría student militia regiment (`cal.1960-01-09.cuba-3`).
- The Japanese joint exercise under U.S. advisers (`cal.1960-01-12.japan`).
The tractor photograph belongs to its article's entry. The diagrams belong to theirs.

## Fit to merge

Yes. Patch-check shows 0 errors. The 293 warnings are the duplicate flags read above and the polity tags patch-check prints. The entries that the four `add-words` go to are now in the tree.
