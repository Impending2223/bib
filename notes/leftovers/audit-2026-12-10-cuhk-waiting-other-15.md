# Audit of run waiting-other-15 (Opus, Dec. 16, 2026)

Patch `inbox/2026-12-10-cuhk-waiting-other-15.yaml`, mended in place. `patch-check`: 0 errors; the warnings are "one event?" and "a duplicate of ...?" notices on same-day, same-thread entries, each read against the entry it names and found to be another act (see "For the merger"). The patch now holds 92 new entries (the reader's 59, less 3 whose ids changed, and 36 new) and 3 ops on the tree entry `cal.1963-10-08.china-leadership-6` (an `add-words`, a `names` and a fields-only `edit`, base 7515b2e5). The reader's plain `cite` on that entry is gone (see C24 below).

## What was read

- *Renmin ribao* at cn.govopendata.com, every page the patch cites, read again whole: Oct. 8, 1963, pp. 3, 4, 5, 6; Oct. 9, 1963, pp. 1, 2. Oct. 9, p. 5, for the reader's two passed-over rows on it, the items "“续谱”记" and the farming columns only.
- The tree and the ledger for every day the patch touches (`./bib ledger find`), and the tree entries named below.
- `rules/content.md`; `notes/guide/reading.md`, "*Renmin ribao*" and "Citation forms"; `notes/guide/entries.md`, "Characters" and "Loose dates".

## Faults, by kind

### C13, names written from memory or misread (14 entries)

The reader gave Latin forms the page does not print and nothing in the tree supports. Each is now the Pinyin of the characters in italics, with a Check (the form for a foreign name the evidence does not identify), or the tree's own form.
- `cal.1963-10-05.china-foreign-4`: "Márton Ferenc" is Martin Ferenc, the tree's form for 马尔丁·费伦茨 (Apr. 1962 entries). The people row is renamed `martin-ferenc`.
- `cal.1963-10-06.malaya`: "Laurence Michelmore" is *Laolunsi Miqieermoer* 劳伦斯·米切尔莫尔.
- `cal.1963-10-05.soviet-union`: "Kondrashov and Mikhailov" are *Kangdelashaofu* 康德拉绍夫 and *Mihayiluofu* 米哈伊洛夫.
- Algeria (`cal.1963-10-04.africa-algeria-morocco` and its parts, `-09-25`, `-09-19`): "Ben Hadj", "Brikki", "Layide Lashiga", "the Aletti", "Maury" are *Ben Haji* 本·哈吉, *Buliji* 布里基, *Layide Lashijia* 拉伊德·拉什加 (加 is jia), the *Aledi* 阿勒迪 hotel, the *Moli* 莫里 company.
- `cal.1963-10-04.trade`: "Resat Sinamati" is *Leishate Xinaimadi* 雷沙特·西奈马蒂.
- `cal.1963-10-08.south-asia`: "the Massy Gate" is the *Maxi* Gate 马西门.
- `cal.1963-10-05.middle-east-yemen`: "Muhammad Ali Uthman", "Abd al-Rahman al-Iryani" and "Amri" are *Muhanmode Ali Aosiman*, *Abudule Lahaman Yilianni* and *Amuli*.
- `cal.1963-10-08.china-foreign-6`: "*Basuji Lisuoboyu*" misreads 巴苏基·里索博沃: *Basuji Lisuobowo*.
- `cal.1963-10-01.korea`: "Hyopsong Shipping" is a Korean reading of 协成 with no source; now "Xiecheng" 协成, quoted (a Korean name in characters).
- `cal.1963-10-05.japan`: "Tokyo Shoko Shinyojo" is a Japanese reading with no source; now the bureau's name in English, with its characters.
- `cal.1963-10-08.china-propaganda-11`: "(Lekra)" is not on the page and not in the tree; out.
- `cal.1961-09.black-nationalism`: *Negroes with Guns* is not on the page and not in the tree; now the page's 《带枪的黑人》 with an English gloss.

### C7, two acts in one entry (8 entries split, 11 new entries)

- The Williams interview held the Kennedy government's offer to Williams before the FBI's warrant: now `cal.1961.black-nationalism` (1961, before August, his account).
- The DRV spokesman's statement held Rusk's meeting with the Saigon observer on Oct. 2: now `cal.1963-10-02.vietnam-diplomacy`. The Liberation Press Agency's statement of Oct. 4 protests the observer's speech to the Assembly, an act of its own: `cal.1963-10-04.vietnam-diplomacy-2`, which the statement now follows.
- The PTI report of US military aid to India held the USIS bulletin, reported "some time ago": now `cal.1963-10-07.south-asia-2`. The aid entry's line now gives the US decision, by PTI's report; its New Delhi place, the report's, is out.
- The TASS item on *Izvestia* held Gromyko's remarks to reporters in New York: now `cal.1963-10-05.soviet-union-2`, which the *Izvestia* item follows. Rusk's remarks, which the paper names and does not give, stay named in the *Izvestia* line.
- The Algerian takeover of Oct. 4 held three acts: the nationalization (now "By Oct. 4", as the dispatch gives none of its own; its afternoon time band, which belonged to Ben Haji's speech, is out); Ben Haji's speech that afternoon (`-2`, following the nationalization); the cork factory's reopening "yesterday" (`-3`).
- Taiwan, `cal.1963-09-14.china` (id dropped): it dated by the tax deadline an order the page dates "the day after the typhoon", Sept. 12, and held the price rises and the court summonses. Now `cal.1963-09-12.china-2` (the order), `cal.1963-09.china-3` (the price rises, after Sept. 11), `cal.1963-09-16.china-2` (the summonses, by Sept. 16).
- The São Paulo railway strike "begun Oct. 3": the beginning is now `cal.1963-10-03.labor-disputes`. Both entries had Rio de Janeiro, the dispatch's dateline, as place; out, with `ok:fields-place`.
- `cal.1963-10-08.china-foreign-5` (Zhu De's reception of the troupe's leaders) held the handshake on stage after the show, which belongs to the performance, `cal.1963-10-08.china-propaganda-11`; moved there.

### C5, acts a report tells, missing from both the patch and the log (8 new entries)

- *Classe Operária*'s commentary cites three press items: the *Washington Post* on a CIA-run network in Cuba (`cal.1963-09.cuba-2`), the AP on recruiting centers (`-3`), the *New York Herald Tribune* on a battalion of exiles in Miami (`-4`). The commentary's note points to them ("See"); `patch-check` refuses an order link between month-dated entries.
- The Nicaraguan papers' report that the regime set aside coastal jungle for training (`cal.1963-10-08.cuba-2`).
- Taiwan: the Nationalists' relief drive and relief loans at 1.2 percent a month (`cal.1963-09.china-4`); US forces selling spoiled canned food on the black market, with poisonings in Taipei (`cal.1963-09.china-5`).
- Lantian: the other fossils and paleoliths found and the further survey planned (`cal.1963-10-09.china-2`).
- Pan Jiezi met Zhou Lin at Lijiang "the year before last", 1961 (`cal.1961.china-propaganda-12`).

### C14, date, place, time and order (12)

- *Classe Operária*: the commentary is in the issue of Sept. 16–30; the reader dated it by the Xinhua dispatch (Oct. 6). Now `cal.1963-09.cuba` (id changed from `cal.1963-10-06.cuba`), at "after 1963-09-15".
- The Taiwan order of Sept. 12, the Algerian nationalization's time, the places taken from datelines (the Liberation Press Agency's statement, the aid decision, the Pusan strike, the São Paulo strike): above.
- `cal.1963-10-08.china-foreign-5` followed the performance on the reader's reasoning; the page says only "this evening" of the reception. The link is out and a Check asks the order.
- Order links added where the lines show it: Ben Haji's speech after the nationalization; the Liberation Press Agency's statement after the observer's speech; *Izvestia* after Gromyko; Wang Chao's reply after his son's letter. Links across days that `patch-check` refuses ([day-order]) are written as "See" instead: the Xinhua comment of Oct. 7 on the AAPSO statement of Oct. 2, the court summonses after the order, the strike's spread after its start, Wang Shaonan's return after his father's reply.
- `cal.1963-10-08.china-leadership-6` (tree): the page gives the meeting "this afternoon" (今天下午); the `edit` sets the time band and Peking.

### C4, threads (2)

- The Oroqen anniversary of Sept. 10 was filed under China's foreign affairs; it is a nationalities matter: now `cal.1963-09-10.china-united-front-2` (id changed from `cal.1963-09-10.china-foreign-6`).
- Williams at the Havana conference of January 1962 (`cal.1962-01.latin-america-2`) now has `also: [black-nationalism]`.

### C8 and C17, the record's substance and what the cites give (17)

- `cal.1963-10-08.china-propaganda-11`: the line named four of the persons present, and the note's "Names:" named a fifth (Zhou Erfu) the line did not. The line now names all fifteen, the chargé d'affaires (*Sufulei Youshufu*, the tree's form) and the delegation; eight are tagged (`huang-zhen`, `burhan-shahidi`, `sa-kongliao`, `zhou-weizhi`, `tian-han`, `lu-ji`, `zhao-feng`, `zhou-erfu`).
- `cal.1963-10-08.china-foreign-5` and `-6`: Huang Zhen, Zhou Erfu, Sa Kongliao and the chargé were present and not named; the deputy leaders of the troupe are named. `-6` cited the troupe's item; the delegation's reception is the item below it with its own headline, now cited.
- `cal.1963-10-09.china-economy-2`: "Qamdo's herders sell over twice last year's wool" misreads 增加了二倍多, an increase of over two times; now "over three times", the words quoted. The Nagqu down and combs added.
- `cal.1963-10-08.china-agriculture-2`: "In Hebei, Henan and Anhui" is "Hebei, Henan, Anhui and other provinces" (等省); the Shaanxi and Shanxi figures added.
- `cal.1963-10-08.china-foreign-2`: Williams shows a photograph of the wanted poster, not the poster; the four attempts on his life are the paper's narration, now said so. `state:nc` on `cal.1961-08.black-nationalism` rested on nothing the page says of the warrant; out.
- More of the record's own points added: the Malayan Monitor's charge against those who preach "peaceful coexistence"; Chaudhri Muhammad Ali on India's preparations aimed at Pakistan; the JCP's call to voters; *Akahata*'s three causes of the bankruptcies; Mai Yuan's population figures; Pan Jiezi's criticisms; the museum's purpose; the four Taiwan counties; the Xinhua comment on China's stand; the substance of Bai Ye's "Change"; the Nanmu commune.

### C24, what a cite stands for (1)

- The reader's `cite` of Oct. 9, p. 1, on `cal.1963-10-08.china-leadership-6` had no `on:`, so it stood for Zhu De's words, which the paper does not print (the tree has them from the Zhu De nianpu). It is now an `add-words` with what the page does give: the afternoon, and Hu Yuzhi and Zhao Boping present, tagged by a `names` op.

### Citation form (all entries)

- Each cite now opens with the item's title in Pinyin, then the characters and the English (`notes/guide/reading.md`, "Citation forms"). The "International briefs" items cite their own subheads. The Pinyin titles were made with `pypinyin` and divided into words by hand.

## "Passed over" (C9, C30)

The reader's log, `notes/nyt/passed-over-rmrb-1963-10-other-15.tsv`, had five rows. Tested against C9:
- Qipan middle school (Oct. 9, 1): one school's model record, C9's Chinese domestic clause, (g). Upheld.
- The rice mill (Oct. 9, 2): one mill's model record, (g). Upheld.
- The children of Shanxi's model workers (Oct. 9, 1), "(g)": reversed. The item names the families of Li Shunda and Chen Yonggui and reports a provincial Youth League congress and an admission to the Party; it is not one worker's model deed. Entered: `cal.1963-10-09.china-models`, `cal.1962.china-models-2`, `cal.1963-10-09.china-models-2`, `cal.1963-10-09.china-organization`. The deeds of the farm work itself stay under (g), logged.
- "“续谱”记" (Oct. 9, 5), "(a)–(f), no dated event": reversed. The piece dates acts from the autumn of 1961 to 1963. Entered: the reportage (`cal.1963-10-09.china-propaganda-10`), Wang Shaonan's letter, Wang Chao's reply and the return (`cal.1961.china-models`, `-2`, `-3`), the cashier's post (`cal.1962.china-models-3`), the Daxian award (`cal.1962-12.china-organization`), the elections of spring 1963 (`cal.1963.china-organization`), the Sichuan Youth League congress (`cal.1963.china-organization-2`), the branch post and work report (`cal.1963-10-09.china-organization-2`). Wang Chao's farm deeds stay under (g), logged.
- The farming columns (Oct. 9, 5), "(a)–(f), farming advice": the rape-variety column dates two trials, now entered (`cal.1961.china-agriculture-7`, `cal.1962.china-agriculture-5`). The sweet-potato column and the Cold Dew column date no act. Run 16 claimed ledger ids for these columns as publications (see "Others at work").
- One item the log lacked: the photograph of a Dingxian team hauling manure (Oct. 9, 1), (g), now logged.

The log is rewritten in the guide's columns (day, page, headline, clause, reports, id). The "(a)–(f)" ground is no ground C9 gives; I disregarded it under C1.

Outside the span (C3), by the pages read; the reader gave no rows for these:
- Oct. 8, 3: Williams elected president of the NAACP's Monroe branch, 1955; his armed self-defense group, from 1957.
- Oct. 8, 6: the Oroqen settle, 1953; over half of 400 Oroqen die under Manchukuo; *The Great Land Reform* filmed "over ten years" before.
- Oct. 9, 2: Zhao Yanxing branch secretary from 1945; Peking Man jaws found at Zhoukoudian before 1949 and in 1959.
- Oct. 9, 5: Wang Chao and Hou Anquan join the Red Army, 1932 and 1933; Wang Chao asks in 1957 to go to the countryside; the rape variety "363" bred in 1957.

## Leads

- `cal.1961-04-10.cuba-bay-of-pigs` and the Puerto Cabezas entries: the paper (Oct. 8, 1963, 4) says part of the invasion force trained in Nicaragua and sailed from Puerto Cabezas. A later account; for a gloss there (C15), by whoever next edits that entry.
- "Baohui" 宝会: a reader with a source that romanizes the Saigon observer's name should settle the two Checks.

## Others at work

- Runs 13 and 14: none of this patch's ids is theirs; no op here names one of theirs.
- Runs 16 and 17 hold ledger claims for Oct. 8 and 9, 1963 (Oct. 9, pp. 3–6 among them: the commentary "要有这样的爱子之心", the Guangzhou street-history exhibitions, the woodcut, the two farming columns) but no patch of either is in `inbox/` or `inbox/held/`. Their claims do not collide with ids here.

## Pages for a new reader

Oct. 9, 1963, pp. 3, 4 and 6 whole, and p. 5 but for the two items settled above. The reader read them and entered nothing; I did not read them. Run 16's ledger claims cover some of their items and must be checked first.

## For the merger

- Every "a duplicate of ...?" warning is a distinct act; resolve `--take keep`. The tree entries flagged: `cal.1962-01.latin-america` (Joint Chiefs' list), `cal.1963-07-19.china`, `-2`, `cal.1963-09-11.china` to `-5` (the Nationalists' raids and aide-mémoire), `cal.1963-09-12.china`, `cal.1963-09-16.china` (Foreign Ministry notes), `cal.1963-09.china`, `-2` (Korea communiqué; the Algiers exhibition), `cal.1962.china-models` (Dazhai's yield), `cal.1963-10-04.africa` (the Gambia), `cal.1963-10-09.china` (a note to India), and the Oct. 8 entries of China's foreign affairs and propaganda.
- People rows: `martin-ferenc` (was `marton-ferenc`, this run's), `pan-jiezi`, `zhou-lin`, `li-shunda`, `wang-chao`, `wang-shaonan`, added to `sources/people.yaml`.

## Counts

Ops checked: 60 (59 adds, 1 cite). Faults: C13 names, 14 entries; C7, 8 entries split; C5, 8 acts missing; C14, 12; C4, 2; C8 and C17, 17; C24, 1. Entries made from the log's rows: 15. New entries in all: 36.
