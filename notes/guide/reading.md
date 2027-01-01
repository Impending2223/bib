# Reading: the mechanics

This guide gives the mechanics of the rules in `rules/content.md` (forms, commands, file formats, and the cases the owner has settled), for readers, auditors and mergers.

Read a section when your task touches it.

## The records

Cite the primary record, read and linked (C21), in these forms and from these places:
- The session laws; a treaty by U.S.T. and U.N.T.S. A public law is only named: a script adds its cite (`entries.md`, "House style").
- The Public Papers, "Title, [1961 Pub. Papers 1](…) (Jan. 20, 1961)" (`notes/guide/public-papers.md`). APP, linked, only where the Papers do not print the document (orders, proclamations, platforms, the campaign of 1960).
- The Federal Register. The Congressional Record by chamber and day, "[106 Cong. Rec. 13,819](…) (1960)".
- A hearing: govinfo; the Daily Digest's rows (`daybook/committees/`) give its day and page.
- A document that a volume prints, FRUS's among them, by the template in `documents.md`. The text is in `sources/frus-text/`. The link forms: "Citation forms".
- The case: the U.S. Reports at the Library of Congress; the Court's own site for its Journal, records and briefs, and the recent volumes; the lower courts on case.law (`notes/guide/entries.md`, "Markup inside text"). Not Justia or CourtListener, which refuse this host.
- The Attorney General's and OLC's opinions: `daybook/opinions.yaml`. The *Bulletin*: `daybook/bulletin/`, `sources/dsb-pages.json`.
- A recording: the Miller Center's free page (`daybook/recordings/millercenter.yaml`); PRDE's only where the Miller Center has none, marked "(PRDE only)". Never PRDE's transcripts.
- Johnson's Daily Diary (`daybook/diary.yaml`, 50 days): "[President's Daily Diary, Aug. 4, 1964](…), images 3, 5 (LBJ Library; National Archives Catalog)".
- The presidential library's file. A State's canvass or session laws: `sources/states.yaml`, `sources/state-law.yaml`.

Settled case (C21): a letter or cable in an archive file (the Hammarskjöld papers, say), linked to its scan, is a primary record. It is cited by `primary`, or by `add-words` with `text:`, and gets no card of its own. The one card made earlier, `w.tuomioja-letter-to-dag-hammarskjold`, stands.

Where no record is reachable, the work is the bibliography, and a detail only the work gives carries a "Check:". Not readable here: the newspapers' text (TimesMachine is a link by date, not a text), history.defense.gov, jcs.mil, HathiTrust's pages. How to fetch and read the rest: `notes/guide/reading-a-copy.md`.

A FRUS document. Classification and file stay out of the line. A file that a FRUS note cites goes behind "To check: … (cited by FRUS …, doc. N n.M)". No place or hour at the head of a line where the fields have them. A document FRUS prints as a heading only, its text "not declassified", is an entry for the dated act the heading records: the line gives the act; the note says the text is withheld.

What a source says about its own record goes in the note, in the parenthesis after that source's cite, never in the line: "not found", "not printed", "not declassified", "withheld", "the heading only", "the record gives no more", "the subject only", a name withheld or illegible. The line keeps the event ("A further matter of the meeting."; "a source" for a source whose name is withheld). These stay in the line: an event that was itself withheld or not printed at the time (aid withheld, a statement not released); a quotation as the source prints it; whose account it is ("by Lansdale's account").

## The press

The figures and journals taken in so far (C5, "The press"):
- Part III's press sections (K–J Cong. III.J, Opp. III.J, 1968 III.O, Cong. III.M): Lippmann, Reston, Krock, the Alsops, Pearson, Anderson, Evans and Novak, McGrory, Buckley, Rovere, Wicker, Sidey, Broder.
- Columnists: Kraft, Childs, David Lawrence, Drummond, Kilpatrick, Fleeson, Kempton. Anchors and correspondents: Cronkite, Huntley, Brinkley, Sevareid, Howard K. Smith, Reasoner, Safer, Kalb, Scali. News presidents and executives: Friendly, Stanton, Paley, Sarnoff, Kintner, Frank.
- In Vietnam: Halberstam, Sheehan, Browne, Arnett, Faas, Mohr, Ward Just, Braestrup, Beech. In national politics: White, Witcover, Germond, Apple, McGinniss, Newfield. On civil rights: Sitton, Karl Fleming, Gene Roberts. On diplomacy and the Court: Max Frankel, Chalmers Roberts, Anthony Lewis. Publishers and editors: Graham, Bradlee, Luce, Sulzberger, Otis Chandler, Ascoli, Podhoretz.
- Journals: *National Review*, *Human Events*, *The New Republic*, *The Reporter*, *Commentary*, *Foreign Affairs*, *The New Yorker*, *Life*, *Look*, the *Saturday Evening Post*; where two works treat them as a voice, *The Nation*, *Harper's*, *The Atlantic*, *The New York Review of Books*, *The Public Interest*, *Ramparts*.

A column, a broadcast, a cover story, an editorial decision (to air or drop, to hold a story) and an exchange with a public figure (a call, a dinner, a background session, an interview) are each an entry. In your leads, propose a Part III entry for each figure without one, and any other figure C5 takes in, with the works that treat the figure. An article a work cites is dated by the citation (the issue's day, month or year) and is also the work's witness row.

The daily list. Where a work gives a day's coverage, write it in your book-check file under "## The press", a line each: `date | outlet | broadcast, front page or cover | the items, clipped, matters of interest only | page`. The merger copies the lines into `notes/press.md`, by date. A run of the papers or broadcasts found open (an index, transcripts, scans, a catalogue of segments) goes in your leads, with its address, span and access.

Citing a newspaper. The author and the title where the item gives them, then the paper, its day, and the page where the copy shows one: `Paul P. Kennedy, "Cuban Bid to Mexico," [*New York Times*, July 3, 1960](https://timesmachine.nytimes.com/timesmachine/1960/07/03/issue.html), at 15.` An unsigned item: its title, then the paper. Where the copy shows no page, the cite has none and says nothing about it. A parenthetical after the cite names only the words the source supports or a reading that differs: never the author, the title, the dateline, the paper's time words ("yesterday", "last Friday"), "page not shown" or "the place not given". The dateline, the time words and the reasoning that fixed the day go in `notes/nyt/dating-<patch>.tsv`, a row an entry: the entry's id, the dateline's place and day, the paper's time words, whether a page shows. A fact the paper gives as background, with no act and no day, is a sentence of the line attributed to the paper ("Cuba uses some 26 million barrels a year, the *New York Times* reports.").

The place from a dateline. An act reported under a dateline is placed there (`place:`) unless the item places it elsewhere. An election's return is placed in the constituency (Aomori's governorship at Aomori, though the dispatch is from Tokyo). A place the record does not give is left unset, silently.

Keesing's Contemporary Archives, and any press digest without usable sources (the BBC's *Summary of World Broadcasts*). It is read by date beside the press. It is cited as a newspaper is, by page and column ("18711 A"). The papers its list names go behind "To check:", for the day after the event ("To check: *Le Monde* and *Le Figaro*, Dec. 15, 1962"). Where its list names the *New York Times*, look up that day's *Times* and cite it if it supports the claim. No entry rests on the digest where a record in hand dates the same event. A page read from a copy online (the Stanford extracts of Keesing's) is cited as usual; give the copy's address and the PDF page of its first printed page in your report, and the session adds the row that links it (`sources/page-copies.yaml`).

A news photograph (C5): the cite names the caption, "(photograph)". A photograph of a work of art, or of recreation with no political trace, is passed over (C10); in the press of a socialist state the art is told.

## *Renmin ribao*

N1 (`rules/newspapers.md`), on *Renmin ribao*'s reports of China's own economic and social affairs, in full. Such a report is a unit, and is told, where it records:
- (a) a decision, a directive, a conference or a campaign of the Center, a ministry, or a province's or a large city's party committee or government;
- (b) a milestone of a project: begun, finished, in operation, or a national first;
- (c) a figure for the nation, a province, a large city or a sector;
- (d) the paper's own voice on policy: an editorial, a commentator's article, a note;
- (e) a sign of strain: shortage, hunger, disaster, unrest, a correction or a reversal, a purge, a mass mobilization of labor;
- (f) the arts.

It is not told where:
- (g) it records one workshop's, one worker's or one commune's tool, output record or model deed, or a photograph of one, unless it is the first of its kind in the country;
- (h) it reports a development already entered. Each development is entered once, at its earliest report; a later report is cited under that entry only where it adds an act.

Settled cases:
- A county, a small city or a prefecture is a level of government, not a unit of work: (g) does not take its report out.
- A big enterprise (Anshan, Baotou, Karamay) is one workplace: its records fall under (g) unless another clause keeps them (a national first, the paper's own voice, a sign of strain).
- The clause covers *Renmin ribao* only. A local act that the Center's documents print or forward is a unit under C5.
- An entry that also cites another source stays, with the paper's cite kept. Only an entry that rests on the paper alone is removed, and it is kept whole in `notes/archive/`.

The passed-over log. Log every item passed over under (g) or (h), one line an item, in `notes/nyt/passed-over-rmrb-YYYY-MM.tsv`. The columns, tab-separated, as in the file's header: `day	page	headline	clause	reports	id`. The headline in Chinese, as printed. The clause written `R26b(g)` or `R26b(h)`, the log's code for (g) and (h). "reports": five to ten words of what the item reports. `id`: the entry concerned, where there is one.

## Made public

The forms (C28): "Made public: [[w.department-of-state-bulletin]], Nov. 19, 1973, 640–645."; "Printed for internal circulation: [[w.zedong-jianguo-yilai-mao-zedong]], vol. 9 (1996)."; "Circulated in China: *Xin Beida*, June 28, 1967 (a Red Guard tabloid; suppressed from 1968; cited by [[w.y]], 205 n.44)."; "Circulated in China: *Wuchanjieji wenhua dageming cankao ziliao* (a work unit's compilation, 1966)."

The year and the work:
- Any work cited for the act counts, read or not; the year is not that of the work the entry was first read from.
- A bare year does not meet C28. Name the work: "Made public: [[w.x]] (1997)".
- Each work a scholar's note names stands for the whole passage (C25). "Made public:" names the earliest, with a Check naming the next in line in case its page does not print the act.
- A work a scholar names as the source of a whole section counts as cited for each act in it that has no note of its own.
- A cite added to an event's first entry may move its "Made public:" to an earlier printing it shows.
- A web article open to any reader is a printing. Name it with its year, and add a Check asking for a printed copy where a later book gives one.
- Where a later Zhu De or Chen Yun nianpu is cited and the first edition would be earlier, the first edition goes behind "To check:", with a Check, on every entry citing the later one.
- One entry with several acts first printed in different years: each act takes its own "Made public:". Within one act, one year serves.
- A private part of an entry of public acts takes "Made public:" by its part: "Made public (the word to Chen Yun): [[w.x]] (year)".
- Tie each "Made public:" that names a part to that part, with a `src` op: `src: {id, row: 'Made public (the word to Chen Yun)', on: 'He tells Chen Yun to rest.'}`. The row names the sentence by the first words of its label. Where one sentence gives each act its own year in its items ("Made public: Mao's words on factions, 1994 (...); the new Politburo, 1997 (...)"), write one op for each item, the row naming the item by its first words: `row: 'Made public: Mao''s words on factions'`. The visibility then gives each date to its own part. Until it is tied, the date counts for the whole line, and `check` counts the entry (`tools/bib/claims.py`, STYLE 10).
- A subentry or a part of a sitting (`part_of`) is an entry of its own. Its "Made public:" goes in its own note. A parent's "Made public:" counts for the parent's line only.
- Check a Chinese work's copyright page for 内部发行 and like markings; where you cannot, say "(marking not seen)".

"Printed for internal circulation" in its year of issue: a Central Committee directive (Zhongfa), and Mao's note on one where the note is the chief act; the Center's notices and forwardings; the Military Commission's circulations; a directive the Center sends down by telegram with the other central bodies; a notice of a provincial or county Party committee issued as a Party document; a ministry's document issued to its own system; a report printed by an army unit's office; a conference or work-group bulletin (简报) that prints the act; a scholar's text mimeographed and "circulated for opinions"; a speech released to lower-level cadres as a Party document. Taking a directive to mass rallies is not its printing.

Each country: "Made public: abroad, *Current Background*, no. 819 (1967); in China, [[w.x]] (1996)."
- A translation abroad counts where it was openly distributed and kept in libraries: the U.S. Consulate General in Hong Kong's *Survey of China Mainland Press* and *Current Background*, the 1975 Washington reprint of the Red Guard papers, a book. A scholar's book printed abroad counts the same way.
- Name a country instead of "abroad" only where a source shows a printing reached one and not another. Otherwise one year serves for all.
- A Hong Kong printing with no mainland printing cited is named alone. A Hong Kong printing after 1997 that came before any mainland printing is named on its own: "Made public: in Hong Kong, Bu Weihua (2008); on the mainland, [[w.x]] (2012)."

When an act is public (C28). In a noncommunist state, an act done before the public at large or the press is presumed public. In a communist state, only open publication makes an act public: printed openly, in an enduring form, not for internal or limited circulation, and not in a form or manner liable to later suppression. Either presumption gives way, event by event, to evidence named in the note.
- Public in any state: a published editorial; an act the open press reported at the time, even where the only printing cited is an internal compilation of those reports.
- Not public in a communist state without an open printing: a rally, a street shooting, a rail stoppage, queues, hoarding, rumors, fires seen by all; a wall poster, even the Peking University open-letter poster; a school Red Guard paper; an act done before a village, a work unit or an army unit; a killing shown in public in a rural county; a crime, an escape or a cadre's abuse known only from records or an archive file. Each takes "Made public:" with the first open printing, unless the note names evidence that the act was public at the time (a foreign press report of the day, say).

A public figure in custody. Acts inside the compound or in custody, and family occasions, are closed; where a work cited prints one, "Made public:" names it (Peng Dehuai: *Peng Dehuai zhuan*, 1993). Acts in the custody years done before others (tours, life among villagers, transport under escort, a struggle rally) follow the paragraph above: in a communist state, they take "Made public:".

## Citation forms

The run of cites. A semicolon within a run of cites. A period ends the run: before "Made public:", "To check:", "See", "Names:", "Check:", and before a sentence of the note's own. A sentence that opens with a label ("Votes:") stays a sentence of its own.

A work is its card with its pinpoint after it: `[[w.gibbons-u-s-government-and]], II, 84–85`. Pinpoints in Bluebook's form ("123–25"; "45, 211"). A work cited for the event as a whole goes at the end of the run; the build orders the run.

Titles. Inside a title the word "from" is written in lower case, as the Bluebook's rule 8(a) has it, unless it is the title's first word or follows a colon: "Telegram from the Embassy in Saigon to the Department of State", "Return from the Moon", a headline, ours in English included (the owner, Dec. 19, 2026; `./bib tidy` writes it, by `tools/cites/title_case.py`).

FRUS. A single document, linked whole: "[FRUS 1958–60, XIV, doc. 127](…)". Several documents in one cite, the numbers alone linked: "FRUS 1958–60, XII, docs. [297](…), [298](…)".

Chinese-language citations (L7 in `rules/languages.md`; the owner, Dec. 16, 2026):
- First citation on a page (the long form): each author in transliteration (the author's preferred form, else pinyin) and characters; each title in pinyin, characters and an English translation in parentheses. No 〈〉 or 《》 around a title. Characters as the source prints them: simplified for the PRC's own publications from the mid-1950s, traditional for Taiwan, Hong Kong, overseas and earlier works.
- Every later citation on the same page (the short form): the transliteration alone.
- A periodical or compilation and its item are cited severally and shortened severally. An unsigned item in a periodical, first time on the page: "Wujiang zuida de xiantan datong" 乌江最大的险滩打通 ("The biggest rapids of the Wu River are cleared"), *Renmin ribao* 人民日报 (*People's Daily*), Jan. 8, 1960, 1. A second item from the same paper on that page: "<item pinyin>" <item characters> ("<translation>"), *Renmin ribao*, <date>, <page>. Any later citation of the first item: "Wujiang zuida de xiantan datong," *Renmin ribao*, Jan. 8, 1960, 1.
- On the page (the owner, Dec. 19, 2026), an item's pinyin title is in italics without quotation marks, a quotation inside it in double marks: *Wujiang zuida de xiantan datong* 乌江最大的险滩打通 ("The biggest rapids of the Wu River are cleared"), *Renmin ribao* 人民日报 (*People's Daily*), Jan. 8, 1960, 1; short, *Wujiang zuida de xiantan datong*, *Renmin ribao*, Jan. 8, 1960, 1. A *Cankao xiaoxi* or *Renmin ribao* citation with a linked date links whole, the paper through the page, as the *New York Times*'s do: [*Cankao xiaoxi*, Jan. 13, 1960, 3](…); one without a link to a copy keeps the card's link. The data keeps the quotation marks and the card (below); the build makes both changes (`tools/bib/zhcite.py`, STYLE 5; `tools/bib/markup.py`, WHOLE LINK).
- A card for a work in a non-Latin script (Chinese, Russian, Japanese, Korean, Arabic, Hebrew) that lacks its transliteration's script, its English or an author's script, and a card in Vietnamese that lacks its English, draw a warning, card by card (`./bib check`, rule [script-card]; `tools/bib/zhcite.py`, STYLE 6; the owner, Dec. 20, 2026: "Only for works in non-Latin scripts and Vietnamese, at least for now"). A card that has its Cyrillic draws the same warning where its title in Latin letters is not the table's (L9; `tools/bib/cyrillic.py`, STYLE 4, which gives the title to write). No translation is asked of a title or corporate author in French, German, Italian, Spanish and the like. The script comes from a source that prints it, never from the transliteration. A Japanese or Korean title in romanization alone is not found, nor uncarded cites outside the four papers: those in Chinese are listed (the next rule).
- A Chinese work a note cites in words, with no card, is listed page by page with what its first citation on the page lacks: `notes/cjk/uncarded-cites-for-reader.tsv` (`python3 tools/works/zh_cites.py --uncarded --write` makes the list afresh). Its rows stand together by work. Where the row names a card, link the cite to it. Otherwise make the card, or put in what is missing from the page. The list's pinyin marked "(script)" is the script's.
- Inside a headline, a book or paper named keeps the source's own 《》; a quotation takes 「」, and a quotation inside that 『』. Only the marks the series put around whole titles go. `python3 tools/works/zh_cites.py --italics --write` takes them off after a title in italics; what it leaves is in `notes/cjk/italic-titles-for-reader.tsv`.
- A true author comes first: the transliteration, the characters, then a comma. A dispatch's "Xinhua," is dropped, and so is every other credit to Xinhua on a *Renmin ribao* item (below). A collective or institutional byline stays as the author and, in the long form, takes an English translation in square brackets: "Pinglunyuan 评论员 [Commentator]", "Guanchajia 观察家 [Observer]", "Renmin ribao bianjibu 人民日报编辑部 [Editorial Department of the People's Daily]"; the short form drops the characters and the translation.
- The same holds for a corporate author in any language other than English (L2): "Viện Lịch sử Quân sự Việt Nam [Military History Institute of Vietnam]" first, "Viện Lịch sử Quân sự Việt Nam" after. A card gives the translation once, for every cite.
- A translation is provisional: write it plainly; whoever reads the item again may improve it.
- A CUHK history is cited by its full title, span included.
- These forms are applied by script and held by a check, not by readers and audits (Dec. 17, 2026: `tools/works/zh_cites.py`; `tools/bib/zhcite.py`; `./bib check`, rule [zh-cite]). In the data the paper is its card and every item is written long: `"Wujiang zuida de xiantan datong" 乌江最大的险滩打通 ("The biggest rapids of the Wu River are cleared"), [[w.renmin-ribao]], [Jan. 8, 1960, 1](https://cn.govopendata.com/renminribao/1960/01/08/1/)`. The card prints the paper's long form at its first citation on a page and `*Renmin ribao*` after; the build prints an item's short form after its first citation on the page. A reader who enters an item from one of these papers writes this form; the pinyin may be left to the script (`python3 tools/works/zh_cites.py --write` converts what the reader wrote in the old forms). What the script could not supply waits for a reader: `notes/cjk/zh-cites-for-reader.tsv` (English, characters, an item's title) and `notes/cjk/corporate-authors-for-reader.tsv` (a card's corporate author's English, in square brackets after the name).
- The *Hongqi* 红旗 (*Red Flag*) and the *Guangming ribao* 光明日报 (*Guangming Daily*) take the same forms (the script of Dec. 22, 2026). The *Hongqi* is cited by number: `[[w.hongqi]], no. 14 (Nov. 1, 1966), 1–3`, or `no. 24 (1960)` where the day is not known. The *Guangming ribao* is cited by day and page.
- A Chinese title in a calendar entry's line (`c`) is written the same way: `"Kunming xinnian" 昆明新年 ("New Year at Kunming")`. On the page the line shows the English alone; the rest goes to the citation (`entries.md`, "Chinese in the line").
- No credit to Xinhua on a *Renmin ribao* item (the owner, Dec. 19, 2026), whether in parentheses after the cite, in a sentence after the paper's words, or on a photograph. The dateline's place goes to `place:` where it is where the act happened and the entry has no other. The dateline's place and day go to the dating record ("Citing a newspaper"). A credit to another agency stays, and so does Xinhua as the publisher of its own bulletins (*Neibu cankao*, *Cankao ziliao*). What the script was not sure of waits for a reader in `notes/cjk/xinhua-credits-unsure.tsv`.
- The pinyin the script makes comes from `tools/works/zh_pinyin.py`. A name it gets wrong is put right by a row in `sources/zh-pinyin-words.tsv`; the next `--write` then mends every title the script itself made (listed in `notes/cjk/machine-pinyin-2026-12.tsv`). It never changes pinyin a reader wrote.
- The *Peking Review* cites whose Chinese original is still to be found are listed, with what each entry already gives of it, in `notes/cjk/peking-review-cites.tsv` (`tools/works/peking_review_cites.py`).

A page, its note, and the record the note cites (C26). "88" cites the work's body; "88 n.32" the text of the note; "88; 88 n.32" both, where each supports the words. Sentences of one entry that differ in this are sourced differently, and each keeps its own footnote.

No unmarked citation unless the cited matter was read. A claim-map row "work, page, note" that leads to a record is never printed as a citation (`tools/bib/footnotes.py`); it only links the entry to the registry. For each such row, choose one: (1) cite the record itself, in the copy the series has, where you read it and it supports the words; (2) cite the note, where its own text supports the words; (3) neither, and the record stays behind "To check:" with its "cited by". The rows still to read: `notes/via-read/rule-2026-11-25.tsv`.

## The claim map

A source is cited for the whole line or for a part of it (C25).
- Name a part by its words: `cite: {id, item, on: 'first words … last words'}`. The words as the line has them, found in the line once: a short part whole, a long one by its first and last words with three dots between.
- A part begins where a sentence or a semicolon clause begins and ends where one ends; never inside a quotation, parentheses or brackets.
- With no `on:`, the source is for the whole line as it stands when the patch merges.
- When you add a sentence, tie every source already on the entry to the part it supports, with `src: {id, row: '…', on: '…'}`; a source the map shows as `?` is tied to nothing: the page prints it apart, "Not yet matched to a sentence:", and `patch-check` refuses a patch that leaves one more (`changing.md`).
- A source for the date, the hour or the place names the field: `on: date`, `on: time`, `on: place`.
- `primary`, `variant` and `src` take `on:` the same way.

The cuts. The merge stores a numbered cut in the line at the part's end: `'... on Monday;{1} Moscow will send Zorin.{2}'` (`tools/bib/cuts.py`). The map's row names the number: `'w.x 123: 2'`. You never write a number. In a line you copy for an `edit`, keep the marks, each after its words. The page never shows a cut.

The `src` rows, the hidden map: `{c: <hash of c>, rows: ['w.caro-passage-of-power 492: 1', 'via w.dallek-flawed-giant 70 n.36: 2', '<a link's address>: all']}`, written only by patch. Every row names an item the note or `c` prints; `check` keeps the two together [claims]. A row may name a field, `date`, `time` or `place`. Keep the rows other runs wrote.

The commands. `./bib claims show ID` prints the parts and the entry with its sources as footnotes (`--inline`: inline); read them in a scratch copy with your patch merged. `./bib claims seed ID` prints the mechanical map to start from; `./bib claims stats` the count; `./bib claims untied` the entries that tie some sources to a sentence and leave others at `?`. A patch may not add one: name the words (`src: {id, row, on}`). The STYLE: `tools/bib/claims.py`.

Adding words (C18): `add-words: {id, after: 'Yang Shangkun attends.', words: 'Zhu De and Chen Yi are on the rostrum.', item: '[[w.card]], III, 1900'}`; `after: end` for the end of the line. The source is then cited for those words alone. Tag and name each person added (a `names` op). The parenthetical is then left for a reading that differs (a variant). Not for another act of the day (its own entry), a later judgment (the gloss, C16), or detail past the house's compression. Each such edit is a row in your book-check file.

The audit. `./bib check` counts the entries where a parenthetical names a tagged person, a quotation or a figure the line lacks [note-substance]. `python3 -I tools/notes/substance.py` lists them, strongest first. An entry read and left as it is takes the tag `ok:note-substance`.

Checking the cites already made (C29). Each case that is not a plain "supports" is a row of your book-check file: entry id, what the entry says, what the source says (page), any third record, your ruling.

The old letter parts. The build still labels the parts of `c` A, B, C, split at the ends of sentences and at semicolons. An op that names parts by letter (`units: 'A, C'`, a variant's `unit`, a `src` row's letters) carries `base:` the rev `./bib show` printed, and is refused where the line has changed since (`tools/bib/addops.py`). Write new ops with `on:`.

## Witnesses

The registry (C30): `tools/bib/witnesses.py` (schema and check [witnesses]); the memo, `notes/extensions/memos/witnesses.md`. A witness is anything that supports or disputes a claim, a print, edition or translation of one included. Works are witnesses (their cards). A documentary collection (FRUS, JMZW, *Current Documents*) is the print of each document it prints.

The rows: `sources/witnesses/<year of its date>.yaml` (`undated.yaml` without one). Fields: `id` (`x.<date>.<slug>`, permanent); `what`; `kind`, `date`, `where`; `agent` (whose account); `made` (contemporaneous, or later and when); `form`; `knows` (for each claim, whether firsthand); `from` (upstream edges); `open` (why a root ends: closed archive, not found, not held, none known; not deposited, of an interviewer's own); `copies` (a copy the series has: the daybook's FRUS document, the Papers' item, the recording); `read`. Describe each witness as it gives itself, nothing graded.

New witnesses go to `inbox/witnesses/<your patch name>.yaml`, never the shared year files; the merger folds them in (`tools/witnesses/fold.py`). Look first: grep the year's file by date and words; find a FRUS document by its `copies`. A witness already there takes your edge, never a second row. Near matches: `notes/witnesses-near-matches.md`.

The edges. A work's edge is a row of `sources/witnesses/by-work/<card without w.>.yaml`: `{at: '251 n.14', of: x.…, kind: citation}`. The anchor `at`: numbered notes, "251 n.14"; a note of several items, "108 n.22a", "n.22b", lettered in the note's own order, every item counted, from the first reading, so a later reader adds without renaming; unnumbered notes, the page and the note's first words, "452 Bigart's survey"; a volume's Roman numeral first, "IV, 228 n.46". A work with a card is an edge to the card (`of: w.…`) with the page the author cites. A FRUS volume has no card, and its edges the same kind of file: a record that a FRUS note cites is `{at: 'd326 n.4', of: x.…, kind: citation}` in `by-work/frus1961-63v13.yaml`, the document and its note as printed (the source note is n.0 in the volumes of 1961–63, n.1 in those of 1964–68); `at: d326` alone where the document's own text names the record, as an editorial note does. `where` is the repository and file alone, never who cites the record ("cited by w.…", "cited by FRUS …": the edge says it) nor "not held" or "not read" (`open` and `read` say it): check stops a new row that says so, and `python3 tools/witnesses/where_words.py --write` takes the words out. Nor does it say "published" or "as cited": for a print it is the publication, and empty where `what` names it. `where: not given`, which the page does not print, is for an archival record alone, and only once someone has looked at the note and it names no place; a row nobody has looked at stays blank. A study the series does not have is a row, `kind: study`, `open: not held`. A passage of a study that quotes or reports a document is a witness of its own: `part_of` the study's witness or card, `pin` its page, its own `from`.

Edge kinds: copy, print, edition, transcription, translation, quotation, citation, recollection, report. A copy of a registered witness (the same text) is its edge to that witness: never counted as support, never dropped. A source the text names (a letter quoted, an interview held) is a witness as the text gives it; an event told without naming a source makes none.

Roots and branches. A root has nothing identifiable and recoverable upstream for the claim; a claim often has several. A branch is followed through a card you have, the daybook's FRUS, the Public Papers, a recording, the Diary, an open scan. An open upstream is named exactly, with why the branch ends, and is a lead. The tree is drawn for each part of `c`.

Tying a witness to the line: a `src` op, `{id, row: 'via x.1965-02-07.bundy-to-johnson', on: '…'}`, or through the work's edge, `via w.dallek-flawed-giant 251 n.14`. A witness the series has: read it; if it supports its parts, cite it in `n` as the primary record and set `read: true`. An unread one goes behind "To check:": "To check: Bundy to Johnson, Feb. 7, 1965, NSF, LBJ Library (cited by [[w.dallek-flawed-giant]], 251 n.14)." A witness that disputes a part is a variant, never a `via` row. Where the entry cites the note by its number ("[[w.aapd-1962]], 1200 n.15"), the build looks the note up in the registry and puts its unread records behind "To check:" without a row (`footnotes.py`, STYLE 7): register the note, and no row is needed. So for a FRUS note the entry cites by its number ("[FRUS 1961–63, XIII, doc. 326](…) n.4") whose edge is in the volume's by-work file, where the record is plainly the entry's (two telling words of it in the line, three where it bears another day, or the note's only record and of that day) and no typed "To check:" cites that document (STYLE 7a): a reader still types the line where the record is not registered. A stored row for that note stands alone in their place; a record older than the event by more than a day is left out; `x:via:<witness id>` on the entry puts off one that is not its source.

Amending a witness, or joining two that are one record: a row in your pending file, `{amend: x.…, set: {…}, add_from: […], add_copies: […], absorbs: x.…, why: …}` (the docstring of `witnesses.py`). FRUS duplicates: `tools/witnesses/join_frus.py`.

Variants: the additive `variant` op, `{id, on or field, witness, reads, at}`, each reading in the witness's words with its page; for a field, `field: time` with `value:` the reading in the field's form. No `edit` is needed. "Check: … gives …" stays in the note. A variant in wording with the same sense goes in where the line quotes either wording.

The record that is the act (C30) also includes the regulation, the release of a figure as first reported, and the journal of a confirmation. The parts it constitutes (the act, its text, its date, its number, the figure) need no tree; its circumstances keep theirs. A compilation, or a print of a text that is not the act (the Clerk's *Statistics*, CQ, the *Directory*, FRUS, the Record's text of a speech), closes nothing. Witnesses that agree with the record are not sought; one that disagrees is a variant. Where the record itself is in question (a contested election, a document dated other than the act, a disputed validity), the part is `disputed` and takes a tree. A witness to an entry already in goes into that entry's map.

The notes pass. After each run of text, every item of the notes of every page cited is a row or an edge, its `at` the page of the text where the mark stands, never the page of the Notes. `tools/works/endnotes.py` finds a page's notes where the text layer loses them. Tie each item to the part of the line it supports as you read (the `via` rows, whence "To check:"; a note cited by its number needs none). A note that closes a paragraph with several records gives each to the sentence it is for, not all to every sentence. Where a scan has lost a note's mark, find it on the page image. `tools/witnesses/join_notes.py` ties by shared words and writes a draft only (S14), for a book read before its records were tied; `tools/witnesses/notes_left.py CARD` lists the entries on a numbered note whose record the page still lacks. Before handing in, `./bib notes-coverage <card>` lists no page cited, or the book-check file says the page has no note.

`./bib stemma ID [--part 3]` prints each part's tree to its roots, counting roots and agents; `./bib stemma --leads` the open branches.

## Times and the day's order

The words (C15) stay in `n` even where a field is also set (上午, 下午, 晚上, 夜, 凌晨; "в ночь"; "before the session opened"). For a call, cable or letter, each end, and whose clock the time is ("10 p.m. Hanoi time").

The fields, settled before an op is written, from wherever the entry or its source gives them (`when`, `c`, `n`, the page):
1. The date (`date`, `when`): the day; else the month or the year.
2. The position (`at:`) on an entry dated to a month or a year, from the date or the narrative. `when` takes the qualifier in the house form ("July, early"; "July, after the convention"), and `at:` the day between, by `archive/briefs/loose-pass.md` and `tools/bib/loose.py`, STYLE.
3. The time. An hour: `time:` in UTC, a full ISO instant, turned from the local time with Python's `zoneinfo` by the place's IANA zone and its history, not today's offset; `time_zone:` the zone used; `time_approx: true` where the hour is loose ("about 7"). A part of the day with no hour: `time_range:` from `band_range` (`tools/bib/dayorder.py`, BANDS), with `time_band:` and `time_zone:`, e.g. `band_range('1964-08-04', 'evening', 'America/New_York')`. No hour and no cue: no field (the build's own guess is `range_basis: kind`; never write one). An entry of several days takes its first act's time, and its note says "The time is the first day's."
4. The place (`place:`): a gazetteer key (`sources/places.yaml`), or two for a call or an exchange. The rules: `notes/guide/places.md`. A missing key by a `place-key` op.

Settled case: the time zone is the place's zone as Python's `zoneinfo` gives it for that date, even where older tables differ. Bathurst (the Gambia) in 1963 is UTC+0 (`Africa/Banjul`), though older tz data put the Gambia at UTC−1 until 1964.

A field your source gives, on an entry you cite, goes in by an `edit` with `base:`. `./bib patch-check` flags a new entry whose text has a clock time, a part of the day, a position word or a gazetteer place without the field: set it, or tag the entry `ok:fields-time`, `ok:fields-at` or `ok:fields-place` where the words are not the act's (a city named as a subject, not the scene). `./bib fields ID...` or `./bib fields --patch P` prints the findings alone. It also refuses a document's form and number in a calendar line ("telegram 480", "Deptel 660", "cable no. 117") [doc-number]: C9 puts them in the cite.

An entry of several days takes its first act's time, and its note says so. Before a patch is handed in, print each day it touches and ask of each entry whether it comes after another of that day; where the lines leave a pair open, read the sources' pages for that day before leaving it. Further defaults: a comment after the act; the watching or hearing of an event after the event; a signing after the passage.

One day, two acts, one timed (C7). Split the entry. The act with the hour is its own entry and takes the hour; the other has no hour, or the part of the day the record gives it. `follows:` on whichever came later, its basis in the note. The first entry keeps the id and the bibliography; the new one points back ("See [[id]]").

The procedure:
1. Print each day the patch touches, the tree's entries and your own: `python3 -I tools/times/day_order.py YEAR --from YYYY-MM --until YYYY-MM` (`--full` for the whole sheet).
2. Where the entries' words show the order ("named by Truman", "in reply to"): `follows: {id: <the later>, add: [<the earlier>]}` on the later entry, naming the entry it comes directly after (a reply to a reply names the reply).
3. Where only a source shows it: `follows: {id: <the later>, add: [<the earlier>], basis: '[[w.card]], 541–42 ("that night")'}`. The op writes "The order: after [[the earlier]], <basis>." into the note, with no edit and no base.
4. A pair the lines leave open: read the pages both entries cite for that day. Leave a pair only when the pages give no order; the note names each pair left, with the pages read.
5. A link the record shows wrong: `follows: {id: <the later>, remove: [<the earlier>], why: <the record or the words that show it>}`. A link across days needs the record's own words for it ("delivered", "in reply to"); the build prints "See" both ways (C7).
6. The auditor reads each day of the patch the same way and adds, corrects or strikes links.

Further default orders, beside C15's: an announcement of a decision after the meeting that took it; a denial after the charge; an arrest after the act; a second session after the first; an act done during an event whose own line names the event ("during the Hoover–King meeting") after the event's entry.

No order: the serial numbers of one body's acts of a day (Proclamation 18 and 17); an agenda's item order. A "See [[id]]" to an entry of the same day is a reason to ask, not an answer; an account shared by two acts of one hour is no order. Without a link, the site sorts the day by chief thread and first word; a weak presumption, labelled, is better.

The printed order, the weakest presumption:
- Where a chronology or volume is otherwise in the order of time, an item printed after another of the same day follows it, unless something goes against it on that pair: the items' words (a stop named as next or past, "this morning", "tonight"), an hour or part of the day, the route, a diary, any other source.
- The basis says "the printed order alone", with the page: "the printed order alone ([[w.card]], II, 482)".
- It is defeated pair by pair, not volume by volume: a chronology that puts the day's chief item first keeps it on its other pairs. A volume shown not to keep the day's order carries none on those days (*Freedom of Communications*, Part 1, on Oct. 3, 12 and 22, 1960). Take the order from the volume's page, not from an earlier reader's entries.
- A narrative book is not a chronology: its page order counts for a day only where it tells that day through in order, and the basis names it as a narrative.
- The order within one item counts at the same rank. Where one item of a chronology, or one sentence of a diary, names two acts that are separate entries, the later-named follows: "the printed order alone ([[w.card]], II, 482, its order in the item)". No link where the item says otherwise (an hour, "before", "earlier", a retelling, acts at once) or another volume or the times go against it.
- Another's act printed among a leader's own (a cable or gift sent to the leader, a broadcast abroad, a joint communiqué, a death notice) takes a link the same way: "the printed order alone ([[w.card]], page, its order on the page)".
- A day's entry and an entry of several days may be ordered within the span's first day, where the page prints the span's item, headed with that day alone, after the other item. A span headed only with two dates: no link.
- For a pair whose text has no date of its own, a day's heading up to three pages back, with no other heading between, counts. A heading of two dates ("9月29日至10月4日") is not the day's.

Other bases:
- The Congressional Record's pages within one chamber's proceedings of one day are the order of the debate, unless they print a section apart (statements submitted for the Record, executive business) or something goes against them. Where its words or a clock give the order ("the hour of 2 o'clock having arrived"), the link rests on those.
- A diary's order of sentences within one part of the day counts, as the weakest kind of basis, where the hours and parts of the day on the pages read stand in that order and nothing goes against it; the basis says "the diary's order alone". A nianpu or dashiji is not a diary. A diary shown not to keep a day's order (Yang Shangkun, Feb. 22, 1965) gives no link that day.
- A note-taker's record of a session (Malin's notes of the Presidium) counts, as the weakest kind of basis, only where it is in the note-taker's own hand throughout and nothing goes against it. Item headings typed beforehand give the agenda's order, which is no order.

The script. `tools/sequence/page_order.py` reads the printed order from the pages; a held link the page's own text confirms goes in. Held links are ops in `inbox/held/`, which no merge reads.

Entries of one month, and across days. Two entries with the same month or year in `date`, whatever their `at:`, take `follows:` where the record gives their order (Wu Lengxi: the Standing Committee met "later" than the Secretariat, April 1960). So do two entries of different days, where the record shows the later one comes of the earlier (a letter dated one day and delivered another: two entries, the delivery `follows:` the letter). `check` refuses a link to an entry dated wholly after the follower (`tools/bib/dayorder.py`, STYLE 2, 4). The build prints "See" both ways for every link (C7). To say what is seen, give the entry a few plain words in `see_as:` (at most six): `see_as: delivered` on the delivery, `see_as: dated` on the letter, and the letter's note shows "See Mar. 4 (delivered)" (STYLE 8). A link the note already has (a "See [[id]]" written by hand, "The order: after [[id]], ...") is not printed twice.

## People rows

Anyone who tags a person adds the row (C13): the session, a reader, an auditor or a merger. No leave is needed; do not ask first.
1. Search first: `./bib find`, `sources/people.yaml`, the name entries, by the name in pinyin and in characters. A name that is a form of a person already in is that person, tagged by that key.
2. Where there is no row, add one at the end of `sources/people.yaml`: `key: {name: Name As Written}`, the name in its own order as the record writes it; the key that name lowercased with hyphens ("Jan Kotlicki", `jan-kotlicki`).
3. `chars:` the characters, where the record gives them.
4. A bare surname names no one: give the name in full as the record writes it, or with the title the record gives.
5. Another person of the same name: the row carries `apart:`.
6. The row passes `./bib check`; its facts (the name's form, the polity) are checked against the source (the file's header; `notes/guide/names.md`).
7. List the rows you added in your note. `patch-check` refuses a tag that no row supports.

`sources/people.yaml` is the one file of `sources/` a reader or auditor may edit, by small exact edits.

Tagging. The President is tagged for his own acts: his message, address, press conference, signature, order, proclamation, NSAM, meeting, or a poll of his approval. A title that stands for a person ("the President", "the Shah") names that person: tag it, and "Names:" gives the surname; where the record does not say who held the office, "Check: who". An author whose own act the line records is tagged; one named only as the source of an account goes in the note as a card. An eponym is tagged only where the line also records that person's act.

The "Names:" line (C20). Where tagged persons share a surname, the given name ("Martin Luther King", "Frank Johnson"). A son or father with his suffix ("Harry F. Byrd Jr."). A name in its own order ("Ngô Đình Diệm", "Satō", "Haile Selassie"). A justice only where the entry quotes his opinion or is about him, not for writing or joining one. Chinese, Japanese and Korean names take their characters after the romanization in `c` and `n` ("Liu Shaoqi 刘少奇"); in "Names:" the name alone (`notes/guide/entries.md`, "Characters").

## Reports and sittings

What a report tells (C5, "A report") includes a survey made, an office or conference set up, a count taken, a dam that cracked, a telegram, a plan adopted, and a state of things at a named place (a reservoir in danger, a plant's lost hours). A figure tied to no place and no day (a national average) is never left out.
- Dated by the report (C6): `when: 'By July 2'` (the month's form, "July, by the 2nd"), `date:` the report's day, "Check: the day". "By July 2" goes in `when` only, never in `c`.
- A figure partial, unofficial or estimated (early returns, a crowd, a toll): the source's figure, said to be the source's, and "Check:" for the final one.

A report the Center forwards is an act of the body that made it, and a unit, told whether or not the volume prints it. With a date of its own, it is entered on that day; without one, "By" the Center's day, with "Check: the day". The Center's forwarding is its own entry; its line names the report and points to it. The report's text, where unprinted, stays behind "To check:" in the report's own entry.

A sitting (C7): one entry naming every item, speech or statement. Only when its line would pass about 100 words does each discussed item and each speech of substance become an entry with `part_of:` the sitting; the sitting's line then keeps the rest, and what those entries tell it says briefly in a plain sentence about the event ("They also take up cotton and Mexico's economy."), never by a pointer to our entries: "Told apart: ...", "In parts: ...", "Parts: ..." and the like are refused.

Settled cases (C1, C7, C8):
- Talks on separate days during one visit are separate entries, one a day. A part shares its sitting's day.
- An event after a banquet or a rally (an arts evening, a performance) is an entry of its own.
- An act of a named person at an event (a handshake after a match, joining a dance during a performance) is told, with the person named, and may head an entry of its own (C7).
- A speech reported with no words of its own is named in the sitting's line. An inscription made at a sitting is part of the sitting.
- An opinion written at the time (in a letter or a cable) is told, as what the writer wrote, in the entry of the letter or cable, whether it stands alone or comments on another entry's act (C1, C8). Later commentary goes in the gloss (C16).

NSC meetings. An item opens with its subject or speaker: "Minuteman. Gray briefs." The head keeps the meeting's number and drops item numbers ("Item 1"); items do not repeat "The NSC, 439th meeting,". An entry that stands alone keeps its number. Where `patch-check` counts a number leaving the line as a changed fact, mark the edit `kind: expand`.

Visibility within one entry. One entry may have parts of different visibility. A Soviet report of a partner's words is Soviet-only for the report and Soviet-and-partner for the words ("Alekseyev to Moscow:" against "Guevara says ..."). An entry that mixes a private Soviet act with its public form is not split on that ground. A visibility ruling (`vis:only`) is scoped to a part. An act done in secret on a power's ground (an underground's deliberations, a clandestine operation) is not that power's by territory until exposed or made public: rule it `vis:only` for that part.

## Errors readers make most

Before you report, check your patch and book-check section for each:
1. *Passing an event over on a ground C10 does not give.* "No date", "dates thin", "no day", "a lead" for an event the work dates however loosely (C6, C32: a month, a season, "after the plenum" is a date); "already in the calendar" without citing it there (C22); "adds nothing"; "no trace"; "family matters" or the health of a principal (C5: they go in); "out of span" for a date inside C3's span. None of these is a ground. Only C10 and C11 take anything out.
2. *Running out of room and calling it passed over.* Want of room is not a ground. Stop at a page boundary and say exactly which pages you entered and which are left, so another reader takes them (C31).
3. *Matching a sample.* Search the calendar for every dated event on your pages (`./bib find` by date range, by name, by thread; `./bib ledger find DATE [--until DATE]`), not a handful of keywords. An event not searched for is not "not found".
4. *Words the page does not support.* A reading of a foreign name the source does not give (a guessed Hepburn, Arabic or Burmese form): give the Pinyin reading of the printed characters, in roman and in quotation marks, not italic, before the characters, and a Check asking for the name in Latin letters (C14). A place, an hour or a figure not on the page; the author's judgment of a person or the scene's color (C12); a word misread from the characters. Read the page again before you write the line.
5. *Not searching before saying "none".* A person with "no row" or a work with "no card" usually has one: search `./bib find`, `sources/people.yaml`, `./bib works list`, in pinyin and in characters.
6. *Names and tags out of step with the line.* The "Names:" sentence and the `name:` tags name every person in `c` with a row and no one else; one "Names:" sentence, not two (C13, C20).
7. *Duplicates of entries already in the tree.* Find the day's and the month's entries before you add one; where the tree has the event, cite and correct it there (C7). An event another reader has claimed in the ledger is not added again: add to it by additive ops on its id, which the merge applies once that entry is in.
8. *Pinpoints.* The printed page, not the PDF page; the page the words are on (a passage that runs over takes both pages); a footnote as "312 n.2" (C23).
9. *Places.* A meeting of the Center or the Politburo has no seat unless the record gives a room or a city; a paper of a government or a ministry that gives no place takes its capital, with "Check: the place" (C15); an act done in a province takes the province's place, not Peking (C15). The series' spelling of every place (L3 in `rules/languages.md`: Guangzhou, not Canton).
10. *"Made public:"* The year of the work you cite, not one copied from another entry; only on an act not public at the time (C28).
11. *The span.* C3's, whatever a batch brief says.
