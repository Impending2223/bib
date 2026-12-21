# The place field: what a place is, and the gazetteer

How to set `place:` on a calendar entry (rule C15 of `rules/content.md`). The field's form: `notes/guide/entries.md`, "The place". The gazetteer: `sources/places.yaml` (`tools/bib/places.py`, its STYLE). Missing places are added by script where a script can find them; a reader sets the field from the record and never guesses.

## What a place is

P1. **Where the act was done**: where the actor was when acting. A meeting where it sat; a speech where it was given; a signature where the pen was; a vote where the body sat; a statement or communiqué where it was issued; a decision of a court where the court sat; an attack, a battle or an incident where it happened; an arrest where made; a publication (a newspaper's editorial, a magazine's article) the city it was printed in; a broadcast where it went out from.

P2. **Two places** where the act joined them: a telephone call (the caller's place first), an exchange of messages counted as one act (the sender's first), a summit held across a line. `place: [washington, moscow]`. A cable or letter alone: the sender's place only. A trip: the place the entry's act is done in (an arrival: where he arrived; a departure: where he left from; "flies from Peking to Hangzhou": `[peking, hangzhou]`, the departure first).

P3. **Only on the record.** The place must be stated or fixed by what the entry contains: its `c`; its note (a Public Papers title, "Remarks in Seattle"; "Hyannis Port"; a FRUS heading, "Moscow, March 3"; a cable's dateline; a source's parenthetical, "(at Lushan)"); its tags (`city:`, `state:`, `place:`), read as evidence, not as proof (a city tag can name the subject, not the scene: "Kennedy, at the White House, on Birmingham" is Washington). Or by **the seat** (P4). Never from what you know but the entry does not say; never from the thread alone; never a guess. An entry you cannot place stays without one: no op.

P4. **The seat.** An act a body does only where it sits takes the seat, basis `seat`:
- the Congress's floor acts (passage, votes, adoption, confirmation, a bill's introduction, a session convened or adjourned) and its committees' hearings and votes: Washington, unless the entry says a field hearing elsewhere;
- the Supreme Court's decisions and orders: Washington;
- the White House, the Oval Office, the Cabinet Room, the State Department, the Pentagon, named in the entry: Washington; Camp David: `camp-david`; the LBJ Ranch: `lbj-ranch`; Hyannis Port, Palm Beach, Newport, Key Biscayne, San Clemente: themselves;
- a foreign legislature's sitting (the Bundestag: Bonn; the Commons: London; the National Assembly: Paris; the Supreme Soviet: Moscow; the NPC: Peking);
- the Presidium of the CPSU Central Committee and the plenums of the Central Committee: Moscow, unless the entry says otherwise (Pitsunda, the Crimea);
- the French Council of Ministers: Paris; the Federal Cabinet: Bonn; the British Cabinet: London;
- the DRV's Politburo and National Assembly: Hanoi, unless the entry says otherwise; the RVN's government (the Palace, the National Assembly, a Saigon junta's meeting): Saigon;
- A paper of a government or a ministry (a report, a directive, a notice) that gives no place: the government's capital (Peking for China's Center and ministries), with "Check: the place" in the note.
- NOT the Chinese leadership's meetings (Mao and the Standing Committee met in Peking, Hangzhou, Wuhan, Shanghai, Lushan, Beidaihe, on trains): only where the entry names the place, or the note's source does ("at Hangzhou", "in the Yinian Tang", "Huairen Tang", "Zhongnanhai", "Diaoyutai", "the Great Hall of the People" are Peking);
- NOT a President's acts in general: a press conference, a signing, a statement, a message have no seat; place them where the entry or the Public Papers title says ("The President's News Conference" without a place: Washington only if the note's link or text says the State Department auditorium or the White House).
- NOT an election: a State's election (its returns) is the State (`state` places in the gazetteer, `kind: state`); a national election has no place (no op).

P5. **A span or a series** (a week's hearings, a run of raids): the place of the entry's acts if one; a run across places, or a campaign day across several cities: every place, in the entry's `c` order, no cap, basis `c`.

P6. **Basis**, on each op: `c` (the entry's text names it), `n` (its note does), `tag` (a tag, read with the text, is the only evidence and the text does not contradict it), `seat` (P4). Give `note:` a few words where the basis is not plain (`note: 'the PPP title, "Remarks at Fort Worth"'`).

## The gazetteer

G1. A place the gazetteer (`sources/places.yaml`) lacks takes a `place-key` op in your patch, before the ops that use it: `- place-key: {key: anniston-al, name: 'Anniston, Ala.', zone: America/Chicago, st: AL}`; abroad `- place-key: {key: hangzhou, ...}` with `in:` the polity key of `sources/polities.yaml` (`prc`, `ussr`, `rvn`, `drv`, `laos`, `frg` ...). Check the gazetteer first (`grep -n "key: hang" sources/places.yaml`, by name too), and your own earlier `place-key` ops; never two keys for one place (Peking is `peking`, not `beijing`).

G2. **Keys**: the place's name folded, lowercase, hyphens (`st-augustine`, `ho-chi-minh-trail`); a U.S. town that shares its name with another: its State's code after (`albany-ga`, `oxford-ms`). **Names** as the calendar writes them (the house style, `notes/guide/entries.md`, "Places"): Peking, Guangzhou, Saigon, Hanoi, Huế, Đà Nẵng (Vietnamese with diacritics but for the English names the guide lists); Hangzhou, Wuhan, Beidaihe, Lushan, Tianjin (Pinyin as the calendar has it); a U.S. city or town of under 75,000 by the Census Bureau's 2020 base with its State's Bluebook abbreviation ("Anniston, Ala."); a military base with its State ("Fort Benning, Ga."). The seeded rows from the Vietnam `place:` tags carry names without diacritics where the seed had none (`phu-bai` "Phu Bai"): give the right form in a `place-key` op with the same key and `fix: true`, and it replaces the row's name.

G3. **Zones**: the IANA zone of the place's clock (`zone:`), the series' usage for its own places: `Asia/Shanghai` for all of China; `Asia/Ho_Chi_Minh` for the RVN (Saigon kept UTC+8 in the span; the zone database has it); `Asia/Bangkok` for the DRV (Hanoi, UTC+7); `Asia/Vientiane`, `Asia/Phnom_Penh`; `Europe/Moscow` for Moscow and Leningrad; a U.S. place its State's zone (`sources/daylight-time.yaml`, `states:`, `zones:`; in a State of two zones, the zone of that county, `zones_split:` gives the line). A ship at sea or an aircraft: no place, unless the entry names the waters (`gulf-of-tonkin`) or the base.

## About: the places a line names

A1. The place field is where the act was done (C15): the place's "In". A place the line names is its "About": a hidden tag, `a:place:<gazetteer key>` (a city, a State, a province, a region) or `a:polity:<code>` (a nation named by name), never shown on the site. `python3 -I tools/places/about.py` writes them for every calendar entry from its `c`, by script (tools/bib/about.py, its STYLE); the build reads them for the "Places:" line and the places' pages. Run it again after a merge that adds or changes lines; a second run changes nothing. Do not write these tags by hand, but for the second pass below.

A2. Exempt names: a name that may name no place here (a person's name, a name of fewer than four letters, "Germany", "Jordan", "Congo" beside Brazzaville, a common word at a sentence's head or in a quotation) is tagged only where the entry's place field or place tags give that place. The rest are listed in `notes/places/about-exempt-<date>.tsv` for a second pass by eye: where the name is the place, `./bib tag ID +a:place:KEY` (or `+a:polity:CODE`); else nothing. The script keeps a tag the eye added.

A3. Regions: a Land or Bezirk of the two Germanys, a State of India, Việt Bắc are gazetteer rows `kind: region`; a place in one carries `region:` its key (dated where it changed: Bombay). A new place in those nations takes its region in its `place-key` op (`region: bavaria`). The "Places:" line pairs each place with its region, each region with its nation, a semicolon between nations ("Munich, Bavaria, West Germany; Vienna, Austria"); Syria stands under Egypt while the union lasted (to Sept. 28, 1961).

## Parents

R1. A place is parented to its de facto sovereign (C15 [7eb5]): the state that governs it on the ground; a colony's, a protectorate's or a trust territory's, the power that rules it. Where control on the ground is contested by armed force or acts of government there, it is parented to each contestant while the contest lasts. A claim, a diplomatic note, fighting offshore or a raid is not control. The place takes its parents' "place:" tags.

R2. The cases decided (the owner, Dec. 20-21, 2026; open ones in `work/questions.md`):
- Taiwan, the Pescadores, Quemoy and Matsu: the Republic of China.
- South Vietnam: the RVN; ground the NLF held or fought for, the RVN and the DRV (the NLF's acts are the DRV's).
- Syria: the United Arab Republic (Egypt), Feb. 22, 1958-Sept. 28, 1961; itself before and after.
- Zanzibar: the United Kingdom to Dec. 10, 1963; itself to Apr. 26, 1964; then Tanganyika (Tanzania from Oct. 29, 1964).
- Tanganyika: the United Kingdom to Dec. 9, 1961; itself after.
- Singapore: the United Kingdom to Sept. 16, 1963 (its self-government from June 3, 1959 was internal only: Britain kept defence, foreign affairs and the power to suspend its constitution); Malaysia to Aug. 9, 1965; itself after.
- Sabah (North Borneo) and Sarawak: the United Kingdom to Sept. 16, 1963; Malaysia after. Indonesia's raids of 1963-66 are not control.
- Northern Rhodesia and Nyasaland: the Federation of Rhodesia and Nyasaland, under the United Kingdom, to Dec. 31, 1963. Southern Rhodesia: the Federation to Dec. 31, 1963; the United Kingdom to Nov. 11, 1965; itself after (its government ruled it from the declaration of independence on).
- Goa, Daman and Diu: Portugal to Dec. 19, 1961; India after.
- West New Guinea: the Netherlands to Oct. 1, 1962; Indonesia from May 1, 1963. The paratroop drops of 1962 are not control.
- Kashmir: each side of the ceasefire line of 1949 its holder (India; Pakistan); "Kashmir" as a whole, both. Aksai Chin: the People's Republic of China.
- Gaza, Sinai, the West Bank with East Jerusalem, and the Golan Heights: Egypt, Jordan or Syria to the war of June 1967; Israel after.
