# Book check: w.ddf-1960, tome I, nos. 109–139 (order 1), Haiku reader, ddf-1960-1d, 2026-12-23

**Copy.** *Documents diplomatiques français, 1960, tome I*, Drive file `1p5I428VSzEwsmc_Kv7OIMO2u14YSen2e`. The run's copy is the scan and its text layer (`runs/ddf-1960-1d/book.pdf`, `text.txt`), shared with the other reader and not changed here. Offset: printed page = PDF page less 70 (PDF 334 = p. 264; PDF 337 = p. 267; PDF 373 = p. 303; PDF 408 = p. 338), checked on the page headings of nos. 109, 110, 118, 121, 122 and 138.

**Pages read, whole, with their notes.** Nos. 109 (pp. 264–267), 110 (267), 111 (268–269), 118 (288–289), 121 (294–303), 122 (303–306: the covering letter and the annex), 125 (310–312), 128 (316–318), 130 (320–321), 131 (321–325), 132 (325–327), 133 (327–328), 137 (336–338), 138 (338–339, the annex letter of de Gaulle), 139 (339–340, the annex letter of the King). The span of the list, nos. 109 to 139 of order 1, is read in full; the pages between the documents (pp. 271–287, 290–293, 304–305 of other documents) are not this run's and are not read. No document read stopped before its end.

**Cites held up (C29).** No calendar entry cited nos. 109–139 before this run (checked by search of `lists/cal`). The DDF cites in the patch are new, and all are to printed pages as above. Corrections made in the course of writing: the Bad Godesberg telegram is no. 111 (pp. 268–269), not 268–270; no. 110 is on p. 267 alone; the King's letter of Mar. 24 is printed pp. 339–340, and the date of Mar. 24 (26 Ramadan 1379) is the letter's own, not the day of its delivery (Mar. 31).

**Cases that are not a plain "supports".** None against an existing cite. Two points settled against the document itself: the Moroccan Council's three-month evacuation intention is the King's account (no. 118), told as his word; the Chauvel–Lloyd talk on the WEU controls is dated "the other day" in the despatch (no. 131), so its entry is "By Mar. 24" with "Check: the day".

**Made public (C28).** The French records of private acts (the Geneva instruction of Mar. 14, the Rabat audience of Mar. 18, the Dejean despatch of Mar. 19, the Messmer lunch, the Chauvel–Lloyd talk, the King's and de Gaulle's letters, the Aouad audience, the Rabat meeting of Mar. 30) carry "Made public: [[w.ddf-1960]], I (Paris, 1995)". Public acts (the Bad Godesberg conference, Khrushchev's Reims speech, the Königswinter colloquium, the Accra conference, the Hammarskjöld press conferences) carry none.

**Entries.** Patch `inbox/2026-12-23-ddf-1960-1d-haiku.yaml`: 19 new calendar entries (Mar. 14, Mar. 11–13, Mar. 18, Mar. 19, Mar. 23, Mar. 3–5, Mar. 24 (Ghana note; WEU talk; Messmer; King's letter), By Mar. 24 (the WEU talk), By Mar. 25 (Berlin subcommittee), Mar. 25–27 (Königswinter), Mar. 29 (Khrushchev at Reims), Mar. 30 (Scherpenberg; Le Roy), Mar. 31 (Aouad), Feb. 11 (Norstad's letter), Feb.–Mar. (Hammarskjöld press conferences), Apr. 7–9 (Accra conference); the Mar. 3–5 remarks, the Mar. 29 Reims speech); add-words on the Rambouillet entry `cal.1960-03-09.europe-and-the-alliance-britain` (nos. 109, 122, 128), on `cal.1960-03-11.west-germany-3`, `cal.1960-03-19.soviet-union`, `cal.1960-03-24.ghana-2`, `cal.1960-03-24.europe-and-the-alliance-6`, `cal.1960-03-30.west-germany-2`, `cal.1960-03-30.morocco-3`; a `cite` on `cal.1960-03-29.testing-2` (de Gaulle's letter of Mar. 29, the annex of no. 138). The claim on `cal.1960-03-29.morocco` was released: the letter is already told there. `./bib dupes` run on each id before its add. `./bib patch-check`: 0 errors; the warnings are "one event?" and "duplicate?" marks judged distinct: `cal.1960-03-03.africa-algeria-morocco-3` (de Gaulle's remarks to officers on the tour, by an AFP report) against `-2` (his Constantine remark, by FRUS): the tour remarks are a different occasion, but the two may be read together; `cal.1960-03-24.europe-and-the-alliance-france-2` (Messmer–Norstad), `cal.1960-03-25.berlin-and-vienna-8` and `cal.1960-03-25.west-germany-2` (Königswinter) are distinct from the entries named.

**Witnesses.** `inbox/witnesses/2026-12-23-ddf-1960-1d-haiku.yaml`: two rows, both open: the Norstad letter of Feb. 11, 1960 (described in the note to no. 131; not held, not read) and the *Kommounist* editorial of March 1960 (cited in the note to no. 121; not read). The volume's own printed documents have no rows. The edges from `w.ddf-1960` to these rows belong to `sources/witnesses/by-work/ddf-1960.yaml`, which its own reader writes; they are not written here.

**People rows added.** `sources/people.yaml`: `aouad` (Aouad, Moroccan Minister of National Defence; the full name is not on the page: "Check: Aouad's full name" in `cal.1960-03-31.morocco-2`). The chargé d'affaires Le Roy has no row: the register holds two Le Roys and the page does not settle which; he is named in the line of `cal.1960-03-30.morocco-3` with `ok:name-untagged` and a "Check:" in the note. A row was added and removed in the same run.

**Fields left unset.** Place: the lunch of Messmer and Norstad (no. 133, Mar. 24: the record gives no place); Bad Godesberg (no. 111: no gazetteer place for it; the entry is filed under West Germany); Königswinter (no place given beyond the colloquium); the Norstad letter of Feb. 11 (the letter's place is not given); the Hammarskjöld press conferences (no place given). Time: the hours of the telegrams are in each note (C15). Placed `ok:fields-place` on `cal.1960-03-25.west-germany-2` (Berlin in the line, not the place) and on `cal.1960-03-03.africa-algeria-morocco-3` (Independence in the line).

**Day's order (C15).** Set by `follows:` where the words show it: `cal.1960-03-30.morocco-3` after `cal.1960-03-29.testing-2` (the letter handed to the Crown Prince on the morning of Mar. 30); `cal.1960-03-31.morocco-2` after `cal.1960-03-24.morocco-2` (the letter's delivery). Not set: the other days of the patch where the order is not shown by the texts (Mar. 24: the WEU talk, the Messmer lunch, the Ghana note; Mar. 25: the Berlin subcommittee, Königswinter). The day's order of those days is for the merge.

**Threads.** Existing threads used: `testing`, `west-germany`, `morocco`, `soviet-union`, `africa-algeria-morocco`, `ghana`, `berlin-and-vienna`, `europe-and-the-alliance`, `france`, `britain`, `united-nations`, `africa`. `europe-and-the-alliance-france` is an alias of `france` (patch-check error, fixed). A thread wanting: Franco-German relations (the conferences and the summitry of Bonn and Paris in 1960 are filed under `west-germany`, `also: [france]`). No thread made.

## Passed over

Made by reading each document and its notes for dated units, and checking each against the calendar and this patch. Every unit told is in the patch; the one unit a source names and does not print is a lead, not a passed-over row.

| Page | Date | Unit | Ground |
|---|---|---|---|
| 122, 303 | Mar. 21 | Paul Henry's covering letter to Beaumarchais | covering paper that adds nothing (C10): its annex is told on the Rambouillet entry |
| 296–298 (no. 121) | 1958–59 | the Cairo secretariat's founding, the Ethiopian credit of July 1959, Liberia's 1956 offer | outside the span; named in the entry that recounts them (C3) |

## Leads

### Foreign
- No. 125, n.1: the Information Minister's communiqué on the Algerian tour, circular 2560/IP of Mar. 8, 1960; not printed in the volume; the circular of Mar. 23 is the only later statement of it read here.
- No. 128, n.2 (Chauvel's telegram of Mar. 15, not printed): a record of the Rambouillet talks taken by Tiné from Zulueta's indications, the second record of Mar. 12–13; to read in its file if the series holds it.
- No. 131, n.1: the Norstad letter of Feb. 11, 1960 itself; the calendar tells it from the note only (`cal.1960-02-11.europe-and-the-alliance-3`).
- No. 121, n.5: the *Kommounist* editorial of March 1960, the point of the Khrushchev tour's mission; not read.
- No. 137, n.3: Khrushchev's speech at Reims of Mar. 29: its text is not in the volume; the entry tells the note's account only.
- No. 130: the outcome of the Accra conference of Apr. 7–9: `cal.1960-04-07.ghana` carries "Check: that it took place as announced".
- No. 131 n.1 and 132: "Logan", the British delegate on the Berlin subcommittee; not tagged, not named in the line.
- No. 132: the despatch no. 472/P.A.N. of Apr. 4 (no. 149 of the volume, another run's) on the same subcommittee.
- No. 128: the Berlin remarks of Reilly, a British report from Moscow named in the Chauvel letter; not tagged.
- No. 139 n.2 and 138 n.3: the Moroccan message and the Crown Prince's telegrams nos. 1677, 1680–1681 (not retained); the entries tell the Prince's words only as the telegram of Mar. 30 reports them.
- The Le Roy of no. 138: which of the two register rows (`le-roy-jean`, `le-roy-de-la-tournelle-guy`) he is.
