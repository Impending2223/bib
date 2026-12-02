# Audit: Zhonggong Zhongyang wenjian xuanji, vol. XXXIV, June 1960

Opus audit of the Sonnet reader's patch `inbox/2026-12-02-cc-wenjian-1960-06.yaml`, corrected in place. Wednesday, Dec. 2, 2026; the machine's clock read 4:48 a.m. Pacific when the brief was opened and about 5:10 a.m. at the last patch-check. Nothing merged, built or committed.

## What was read

- The copy: the Drive PDF of vol. XXXIV (650 pages, a scan with no text layer), fetched fresh into a scratch directory and deleted after. The printed page is the file's page less 26, as the reader said; every image shows its folio, and each one agreed. The contents for June are at file pp. 20–21, not 12–19 as the brief said (the reader said so too): 16 documents, pp. 301–373.
- Every page from 301 to 373, read as page images two at a time at 110 dpi, and the two contents pages at 80 dpi. No OCR was used.
- The calendar's China entries for every day the patch's entries fall on, the ledger, and the other open patch in `inbox/` (the sequence patch; it holds none of these documents).

## Verdict

The reader covered all 16 documents, kept forwardings and reports apart as ruling 126 says, and most figures held. The faults:

- Two adds were entries already in the tree. The Laobaidong mine disaster of May 9 is `cal.1960-05-09.china-leadership-8` (from Dikötter, who spells it Laobaitong and calls it an explosion, 677 dead). The Finance and Trade Office's report of June 15 is `cal.1960-06-15.china-leadership-10` (Dikötter's "State Council report", Zhongfa [60] 547; his tonnes are the volume's jin, 3.2 to 5.0 billion jin, 1956–59, and 6.03 billion in 1960). Both adds are struck and their ledger claims dropped. The first takes the volume's words by `add-words` and a Check on the name and the cause. The second is rewritten by an `edit` (`kind: correct`, base refreshed) from the report itself, the volume first in the note; the volume settles Dikötter's Check on which quarter (the third quarter, 1960's the shipment required), named in `settles`.
- Misread figures and words: coal-mine deaths on May 1–20 were 920, not 922 (p. 302). The Center asked the committees to discuss the accidents "in the near term", not "at once" (p. 301), and to make checking poisonings "an important part" of the fight against bureaucracy, not "a main part" (p. 319). The Peking and Harbin numbers in the ACFTU line had no subject; they are the cadres found with problems.
- A claim the page does not bear: the Hebei committee's telegram of June 28 was given as reporting Shandong's rain. The Center's reply of June 30 receives the telegram and then states Shandong's rain in its own words; it does not say what Hebei asked. The rain is now in the Center's line, and the telegram's entry says only that it was sent, with a Check. The Foreign Trade Ministry's report on exports was given the Finance and Trade Office's words on exports as its content; the line now says the Office names the report, with a Check.
- The statement at Bucharest: the reader's words left out the prior agreement to exchange views only and the "father and son" charge; they are rewritten from pp. 359–62 and cut to about 55 words, since the tree's line of that sitting already runs to about 120.
- Length: the add-words on June 12 (water) and June 28 (drought) ran 105 to 130 words on top of the tree's lines; each is cut to about 60 to 75. The May 28 report is now about 110, the Labor Protection report about 110. The ACFTU report (about 110), the wage report (about 120), the water report (about 120), the drought line (about 130 with the tree's words) and the Finance and Trade Office's report (about 125) stay over 100, because their figures and the record's several orders are the substance.
- Fields: the reader's late-May forum took `at: after 1960-05-20`; the house rule for "late" is `before 1960-05-21`. The ministries' reports took no place; by ruling 126 each now takes Peking with "Check: the place" (the State Economic Commission, Water, Labor twice, Communications and Foreign Trade).

## Ops

The reader's patch: 32 adds, 3 cites, 5 add-words, 1 check, 5 follows (46 ops). As it now stands: 37 adds, 3 cites, 6 add-words, 2 checks, 6 follows, 1 edit (55 ops). `./bib patch-check`: 0 errors, 47 warnings (duplicate flags and "one event?" notes). `./bib fields --patch`: 37 entries, 0 findings.

- Held as written (21 adds): Mar. 11 and May 7 (Anshan), Apr. 7 (Mudanjiang), April (Tianjin), May 1 (timber), May 17 (derailment), May 10 (ACFTU conference), the late-May forum (but its `at`), June 2 (water report, but its place), June 12 (railways), June 14 (paper), mid-April (Changsha conference), June 16 (both forwardings), June 7 (wages, one word), June 19 (both), June 23, Apr. 20 (Li Fuchun), June 3 (trucks, but its place), June 27; all 3 cites; the add-words of June 6 and June 8; the June 6 Check; all 5 follows.
- Corrected (9 adds, 4 add-words): May 17 (Ma'anshan), May 28, June 2 (forwarding), May 26 (ACFTU report), June 8 (poisonings), May 12 (labor protection), June 28 (Hebei telegram), June 30 (Center's reply), June 15 (Foreign Trade); the add-words on June 12, 26 and 28; and the June 19 approval's back-link, now to the tree's June 15 entry.
- Struck: the adds `cal.1960-05-09.china-economy` and `cal.1960-06-15.china-famine` (duplicates; turned into ops on the tree's entries).
- Added (7 entries, all claimed in the ledger; 1 edit, 1 add-words, 1 check, 1 follows):
  - `cal.1960-03.china-economy-2`: the promotions of teachers the Center approved take effect from March (pp. 347–48).
  - `cal.1960-04.china-organization`: Chongqing's Qixinggang commune; the Party sends Yi Xingzhen back to run its children's shoe factory, April (p. 311).
  - `cal.1960-05-26.china-organization-2`: Harbin's Daowai commune, lately set up, with democratic personages on its committee, by May 26 (p. 313).
  - `cal.1960-05-26.china-organization-3`, `-4`: the Peking survey of the Chunshu and Beixinqiao street communes and the Harbin survey of commune plant cadres, by May 26 (p. 311).
  - `cal.1960.china-economy`: the Labor Ministry's document early in 1960 raising the comprehensive bonus cap from 15 to 20 percent (p. 349).
  - `cal.1960-06-30.china-agriculture-2`: floods in the Huai basin, Huaibin county inundated, by June 30 (p. 373), with a follows putting the Center's 1 a.m. directive after it.
  - The edit on `cal.1960-06-15.china-leadership-10`, the add-words and Check on `cal.1960-05-09.china-leadership-8`, above.

## Duplicates

Two true duplicates, settled in the patch as above. Every flag patch-check now raises (22) is a distinct event: settle them all with `--take keep`. The tree entries they name are the Center's other documents and the leaders' acts of the same day (the Anshan committee's technical report of Mar. 11, the Jinzhou and electron-tube forwardings and the Zhengzhou conference of Apr. 7, the Coal Ministry approval of Apr. 20, Chen Yun at Shanghai on May 1, the cloth and fiber forwardings of May 7, the Shanghai rest notice of May 17, the Secretariat and Zhu De on May 28, the Liaoning market instruction of May 12, Yang Shangkun and Li Fuchun on June 3, the cooperation regions on June 15, Zhu De at Hefei on June 27, the Xinyang tally and the Yunnan work group on June 8, the *Hongqi* reprint and Chen Yun's return dated 1960); within the patch the flags fall between separate documents of one day. Close relations that are not duplicates: Zhou Enlai's review of the draft (`cal.1960-06-19.china-leadership`) and the Center's approval issued the same day; Peng Zhen's forwarding of the Culture Ministry's request on May 11 and the Center's agreement of June 14; Zhou's June revision of the water circular and the directive of June 12.

## What was left, and why

- The tree's June 8 line (`cal.1960-06-08.china-leadership-11`, from Yang Jisheng) carries the document's number, "Zhongfa [60] 522", against R8a. A `kind: reword` edit taking it out was refused by patch-check, which counts a dropped number as a correction, and the line's claim parts could not be placed in the edit. Left for a pass that can move a document number out of a line under R8a.
- The June 6 title: the volume prints 指示 where the tree's line, from the chronologies, has 通知. The reader's Check stands; the Center's own text settles the date and the act, not which title the issued copy bore.
- Acts before Jan. 1, 1960 stay out (R1; ruling 121): the 1959 Suizhong dam failures (p. 335), the March 1959 forwarding and the 1959 safety drive (p. 339), Shanghai's pooling of trucks in late 1959 (p. 364). Benxi's two blast furnaces, overhauled in February and again in April and May (p. 303), are a condition the report gives; a later pass may enter the February overhaul.
- Undated items told only in their reports' lines or notes, not entered for want of any date but the report's and of an act: the Luoyang tractor plant's cooperation and the Tianjin Huidui commune's seven plants (p. 316), the model mines and plants with years without a death (p. 340), Changsha's pooled trucks (p. 365). A later pass may enter them "By" the report's day under R15a.
- The day's order was read day by day against the tree's entries; no new pair shows an order but the flood and the Center's reply of June 30. `tools/times/day_order.py` was not run, since the patch's entries are not yet in the tree.
- R0: nothing in the brief narrowed the work, and nothing was disregarded. The brief's page reference for the contents (file pp. 12–19) was wrong for June; that is a fact about the copy, not a limit.

## The cost of the month

By the machine's clock, about 25 minutes from opening the brief to the last patch-check; each patch-check took about 15 seconds. About 37 two-page images (1,364 by 989 pixels, roughly 1,800 tokens each) and the contents were read, some 70,000 tokens of images. The reader's brief, the guides, the earlier audits, the patch, the tree's entries and the writing took roughly 170,000 more. I cannot count exactly; about 240,000 tokens in all is my estimate.
