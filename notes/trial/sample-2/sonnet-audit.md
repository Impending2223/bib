# Zhonggong Zhongyang wenjian xuanji, vol. 36, March 1961: audit of the reader's patch (Opus-style audit, trial sample 2)

I read the reader's note and brief, the owner's rulings 126 to 131, and the patch copy `notes/trial/sample-2/sonnet.yaml`. I then read every page of the volume's March section, printed pp. 315–387 (file page = printed page + 24), as page images, figures at high resolution, against each op. All mends are in the copy. Nothing outside `notes/trial/sample-2/` was changed.

## Counts

- Ops the reader handed in: 63 (44 adds, 12 cites, 3 add-words, 3 place-keys, 1 follows). All 63 checked against the page.
- Changed in place: 29 adds (text, figures, pages, thread, place or `follows`), 2 cites (the Tanzhou title and page; the investigation letter's title), 2 add-words (the Bureau's and the Sixty Articles').
- Struck: none whole. The 1960 Tanzhou entry and the Shenyang entries were rewritten to the page, not removed.
- Added: 7 new entries (four at Tanzhou, three at Shenyang) and 8 `follows` links inside entries (the day's order).
- Unchanged and bearing the page: the five fires, the fires report and its forwarding, the Ningxia reply (text trimmed only), the Jan.–Feb. place-keys, the 1960 publication cites, the Mar. 15 and Feb. 23 cites.
- Patch now holds 70 ops (51 adds).

## Corrected

- Tanzhou, Yonghe for Yongle brigade (the page prints Yongle 永乐).
- The 1960 Tanzhou line: the page says the "three oppositions" were carried out but not thoroughly; the reader had it as done. Rewritten with the three pinpoints.
- Tanzhou -3: the peasants' first doubt and fear of reprisal, and the 10 percent of poorly laid roots, were missing.
- Tanzhou -4: the Hesheng delegates' pressing of the supply cooperative's director, with his three self-criticisms and payment, were missing; the commune Party secretary's sweat is on the page.
- Tanzhou -9: the 17 bad elements were listed in a way the page does not bear; now "landlords, rich peasants, counterrevolutionaries and bad elements", and some replacements were cadres sent down.
- Tanzhou -10: a repeated sentence dropped; the strike on feudal forces and the retaking of the leadership added.
- Tanzhou -17: at team level the group head attends the team committee or sits on it holding no other post.
- Tanzhou parent: the reason for the speed ("the masses let loose and the poor and lower-middle peasants organized first") restored.
- Shenyang January line: cut to about 100 words; "cases" for the repair counts, "chip ice and slip off" for the reader's skating, the frozen turntable and broken motor drum added.
- Shenyang Feb. 12 -2 held two acts; the leaders' change stays, the depot's self-examination is a new entry.
- Cite titles and pages: the Tanzhou forwarding is 《中共中央批转广东中山县坦洲公社整风整社运动的经验》 with the Center's comment on p. 315; the investigation letter is to "各中央局,各省、市、区党委".
- Mar. 2 tractors: "by six provinces' and Peking's count" (the reader had a flat count); trimmed to about 105 words.
- Mar. 27: "substitute foods"; thread moved to `china-industry-light`; trimmed to about 100 words.
- Mar. 30: "spring lean season"; the imports are "not assured", not arranged; about 115 words.
- Ningxia Feb. 21: the Check now says whether it went direct or by the Northwest Bureau, and notes that the Center's reply acknowledges receipt (352).
- Sixty Articles add-words: "former township or large township"; landlords and rich peasants of good conduct "may be admitted as members" (the reader had them admitted); about 85 words.
- Bureau add-words: the five provinces' progress added (p. 316).

## Added (missed or merged events)

- Tanzhou: the present state after the campaign (p. 318); the Party committee's self-criticism to the cadres (p. 330); the heart-to-heart meetings, talks and the cadres' families' meetings (p. 331); the pre-election meetings of cadres with the poor and lower-middle peasants (p. 332). All "By Feb. 9", place `tanzhou`, Check: the day.
- Shenyang: the depot's self-examination, layer by layer (p. 343); Su Jie's visit (p. 342; Names: Su Jie, tag `name:su-jie`); the 1960 transport task finished a month early ("By Dec. 1").

## Threads, places, order

- The Shenyang depot set moved from `china-economy` to `china-transport` (Railways and transport); the Mar. 2 and Mar. 6 tractor entries take `also: china-industry-machines`.
- The Bureau's Feb. 19 comment takes `place: shenyang` and "Check: the place"; its `ok:fields-place` is dropped. The Center's lines keep `ok:fields-place` (no place named).
- `follows` set: -9 (elections) after the cadres' meetings and the members' criticism; -8, -14 and -19 after -9; -4 after the Party committee's self-criticism; Su Jie's report after every act it tells; the Shenyang campaign after the leaders' change; the Tanzhou parent after the new entries.

## Duplicates

None of the reader's adds duplicates an entry the tree held before the reader. The merge's "one event?" flags (the many Feb. 9 Tanzhou entries, the Feb. 12 Shenyang set) are all distinct events: settle each `--take keep`. There is no true duplicate.

## Texts the reader's note lists as not printed

- Ningxia's Feb. 21 report: not printed; the Center's reply (351–352) gives its substance and acknowledges receipt.
- The grain notice's province table: not printed; the notice's text gives the totals.
- *Jianguo yilai zhongyao wenxian xuanbian* vol. XIV (1997) prints only Tanzhou (188–214), Mao's Mar. 13 letter, the Propaganda report, the Sixty Articles letter, the investigation letter and the Mar. 25 coal report. The Shenyang, fires, tractors, Ningxia, Mar. 27 and Mar. 30 documents are first printed in the 2013 Xuanji, so "Made public: 2013" stands, and the Tanzhou entries take "Made public: 1997".

## People and places

No new `sources/people.yaml` rows are needed: Su Jie, Song Renqiong and Huang Huoqing already have entries and are tagged. The Bureau's Feb. 19 comment takes Shenyang; the fires and Hongyuan places stand as the reader gave them.

## Checks and the patch

`./bib patch-check` on the copy gives 95 errors: 44 "the tree has it" (the patch's own ids are now taken) and 51 "not claimed in the ledger" (the new ids from -25 up and the Shenyang ids are free but unclaimed; I may not edit the ledger). No other error. Warnings are the one-event flags above.

## Leave-outs

`python3 tools/daybook/leaveouts.py` on the reader's note: 0 lines. On this note: see the end of the run; no leave-out phrases are used.

## Time

I did not log the whole month's time; the rendering, reading and mending took several hours of wall time, and the mend script and checks about 18 minutes. Tokens not known to me.

## R0

Nothing was disregarded under R0. I set nothing aside as not an entry; the one limit I applied was R1's own exclusion of the 1958 and 1959 examples the book gives as background.
